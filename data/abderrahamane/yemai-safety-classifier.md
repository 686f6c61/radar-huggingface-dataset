# abderrahamane/yemai-safety-classifier

## Resumen

YemAI Safety Classifier es un clasificador de texto multi-cabeza orientado a la seguridad en conversaciones de salud materna, desarrollado por el usuario abderrahamane. Parte de dos encoders Transformer multilingues (`UBC-NLP/MARBERTv2` y `FacebookAI/xlm-roberta-base`) a los que se anaden dos cabezas lineales de clasificacion: una de 4 clases de riesgo (`routine`, `consult`, `urgent`, `emergency`) y otra binaria de escalado (`False`, `True`).

El modelo recibe como entrada el mensaje actual del usuario y el historial previo de conversacion (con `max_length = 192`), y produce una etiqueta de riesgo y una decision de escalado. Su proposito en el proyecto YemAI es actuar como capa suplementaria de triaje: no puede rebajar ni anular reglas deterministas de emergencia ni historial urgente no resuelto.

Es relevante por su enfoque en darija/arabe y frances para un dominio muy especifico (salud materna) y por su publicacion bajo licencia MIT, aunque el propio autor lo etiqueta como experimental y advierte de que se entreno con etiquetas debiles, sinteticas y no validadas. El repo ocupa 1,8 GB e incluye dos checkpoints completos (encoders en safetensors, tokenizers y cabezas en `heads.pt`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (MARBERTv2 y XLM-R Base) con dos cabezas lineales de clasificacion (`dropout = 0.1`) |
| Parametros totales | no disponible (dos checkpoints: `UBC-NLP/MARBERTv2` y `FacebookAI/xlm-roberta-base`; el repo pesa 1,8 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 192 tokens (`max_length = 192`) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | arabe (`ar`) y frances (`fr`); la model card menciona darija y Arabizi en el dominio |
| Licencia | MIT |
| Formato de pesos | safetensors para los encoders (`encoder/model.safetensors`) y PyTorch (`heads.pt`) para las cabezas |

## Arquitectura y entrenamiento

Cada checkpoint comparte un unico encoder Transformer con dos cabezas lineales: `risk_head` (4 clases: `routine`, `consult`, `urgent`, `emergency`) y `escalation_head` (binaria: `False`, `True`). La entrada es el mensaje actual (`input.message.text`) junto con el historial de conversacion disponible (`input.conversation_history`), truncado solo despues de la pregunta actual. Las respuestas, etiquetas heredadas y metadatos de seguridad no se usan como entrada del modelo.

El entrenamiento emplea una longitud maxima de 192 tokens, tamano de lote efectivo 32 (`batch_size=4`, `grad_accum_steps=8`), tasa de aprendizaje `2e-5` con warmup lineal de 0,1 y weight decay de 0,01. Se aplica ponderacion de clases por frecuencia inversa amortiguada (`power=0.5`, tope 10,0), hasta 4 epocas con early stopping (`patience=2` sobre macro-F1 medio de validacion) y semilla 42. No se documenta el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO; el autor indica que las etiquetas son debiles, sinteticas y no validadas.

## Capacidades

- Clasificacion de texto en 4 niveles de riesgo (`routine`, `consult`, `urgent`, `emergency`) mediante `risk_head`.
- Decision binaria de escalado (`False`, `True`) mediante `escalation_head`.
- Clasificacion consciente de contexto conversacional: incorpora `conversation_history` hasta 192 tokens, truncando solo tras la pregunta actual.
- Procesamiento de arabe, frances y, segun la model card, darija; se senala una brecha conocida en algunas formulaciones de intencion de emergencia en Arabizi.
- Integracion con la libreria `transformers` y compatible con endpoints (tag `endpoints_compatible`).
- Uso previsto como filtro suplementario de seguridad en YemAI, con despliegue en CPU o GPU via Docker Compose.
- No se documentan tool calling, function calling, modo de razonamiento, vision ni audio.

## Casos de uso

- Triaje de mensajes de salud materna en YemAI: el clasificador etiqueta cada turno como `routine`, `consult`, `urgent` o `emergency` para priorizar la respuesta del sistema, usando el historial reciente para evitar perder contexto.
- Escalado a revision humana: la salida `escalation_head` (binaria) permite enrutar conversaciones con `True` a un operador o a un flujo de revision cualificada sin esperar a una regla determinista.
- Capa de seguridad previa a la generacion: en lugar de exponer una regla de emergencia aislada, se usa como senal adicional que no puede rebajar ni declarar resuelta una urgencia determinista ya detectada.
- Soporte multilingue en conversaciones arabe-frances: al estar entrenado sobre `MARBERTv2` y `xlm-roberta-base`, permite clasificar mensajes mezclados o alternantes en ambos idiomas sin cambiar de modelo.
- Monitorizacion de calidad y auditoria: al registrar las etiquetas de riesgo y escalado de cada turno, se pueden construir metricas de distribucion de urgencias y revisar casos `emergency` mal clasificados en produccion.
- Prototipado rapido en CPU: con despliegue via Docker Compose (`SAFETY_CLASSIFIER_DEVICE=cpu`), sirve para entornos de desarrollo o demos donde no hay GPU disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas finales de macro-F1, matriz de confusion ni comparaciones numericas con otros modelos; solo describe la configuracion de entrenamiento y la metrica usada para early stopping (macro-F1 medio de validacion).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con encoders tipo base (MARBERTv2/XLM-R Base) y `max_length = 192`, la inferencia en FP32/FP16 es viable en GPU de consumo; no se documentan cifras de VRAM ni cuantizaciones.
- GPU recomendadas: no se indica una GPU concreta; el despliegue documentado ofrece dos modos: CPU (`SAFETY_CLASSIFIER_ENABLED=true SAFETY_CLASSIFIER_DEVICE=cpu`) y GPU NVIDIA (`docker-compose.gpu.yml`).
- Cabe en GPU de consumo: si, previsiblemente, al tratarse de encoders base con secuencia corta (192 tokens); no se confirma en la documentacion.
- Opciones de despliegue: `transformers`, servidor compatible con endpoints de Hugging Face, y despliegue en Docker Compose dentro de YemAI. No se documentan vLLM, llama.cpp, Ollama ni TGI (los pesos de las cabezas estan en `heads.pt`, no en GGUF).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas en la informacion disponible. Los unicos componentes comparables referenciados son los encoders base empleados:

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YemAI Safety Classifier (MARBERTv2) | no disponible | 192 tokens | Seguridad en salud materna (ar/fr/darija) | MIT | Repo de 1,8 GB con encoder + cabezas |
| YemAI Safety Classifier (XLM-R Base) | no disponible | 192 tokens | Seguridad en salud materna (ar/fr/darija) | MIT | Incluido en el mismo repo |
| `UBC-NLP/MARBERTv2` | no disponible | no disponible | Arabe/darija generico | no disponible | Hugging Face |
| `FacebookAI/xlm-roberta-base` | no disponible | no disponible | Multilingue generico | no disponible | Hugging Face |

## Limitaciones y advertencias

- Entrenado con etiquetas debiles, sinteticas y no validadas: el rendimiento en datos reales de produccion no esta garantizado.
- No sustituye reglas deterministas de emergencia ni evaluacion medica cualificada; en YemAI es estrictamente suplementario y no puede rebajar ni limpiar reglas de emergencia deterministicas ni historial urgente no resuelto.
- Brecha de sensibilidad conocida en algunas formulaciones de intencion de emergencia en Arabizi: por ejemplo, `marbertv2` ha clasificado previamente un mensaje de lesion en Arabizi como `routine`.
- Riesgo de alucinacion: no aplica como generador de texto (es un clasificador), pero si existe riesgo de falsos negativos en la clasificacion de riesgo, con impacto directo en seguridad.
- Limitacion de contexto: 192 tokens, con truncado del historial solo despues de la pregunta actual; conversaciones largas pueden perder informacion relevante anterior.
- Sesgos conocidos: no disponibles de forma explicita; al emplear ponderacion de clases por frecuencia inversa amortiguada, la calibracion entre clases puede estar sesgada hacia las clases minoritarias.
- Restricciones de licencia: MIT, por lo que el uso comercial esta permitido con atribucion y sin garantia; el autor marca el modelo como experimental.
- Caveat de produccion: repo de 1,8 GB con dos checkpoints completos; conviene descargar solo `marbertv2/best/**` con `hf download --include` para reducir el peso del despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/abderrahamane/yemai-safety-classifier
- Encoder base MARBERTv2: `UBC-NLP/MARBERTv2` (referenciado en la model card)
- Encoder base XLM-R: `FacebookAI/xlm-roberta-base` (referenciado en la model card)
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion disponible.
