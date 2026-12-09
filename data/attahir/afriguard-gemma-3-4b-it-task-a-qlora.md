# Attahir/afriguard-gemma-3-4b-it-task-a-qlora

## Resumen

AfriGuard-Gemma-3-4B-IT-Task-A-QLoRA es un adaptador LoRA cuantizado (QLoRA) sobre el modelo base google/gemma-3-4b-it, desarrollado por el usuario Attahir para la tarea A del shared task AfriGuard. Su funcion es la clasificacion binaria de seguridad (safe/unsafe) de pares prompt-respuesta en diez lenguas africanas: amharico, hausa, igbo, oromo, shona, suajili, twi, wolof, yoruba y zulu. No es un modelo conversacional, sino un clasificador especializado de seguridad de contenido.

El modelo parte de la arquitectura transformer decoder-only de Gemma 3 4B instruction-tuned y aplica adaptadores LoRA de rango 16 sobre los modulos de atencion (q, k, v, o) y de la MLP (gate, up, down). El entrenamiento se realizo con cuantizacion 4-bit NF4 y doble cuantizacion cuando la memoria de GPU disponible era inferior a 30 GB, con una longitud maxima de secuencia de 256 tokens y una sola epoca sobre el split de entrenamiento del dataset israel/AfriGuard.

Su relevancia radica en cubrir la evaluacion de seguridad de LLM en lenguas africanas de bajos recursos, un ambito donde los clasificadores de moderacion comerciales suelen tener cobertura escasa. El adaptador reporta un Macro F1 medio de 0,8764 sobre el split de desarrollo (1.200 ejemplos, 120 por idioma), con Zulu como mejor lengua (0,9500) y Oromo como peor (0,7333). El repositorio ocupa 0,2 GB y se distribuye bajo la licencia del modelo base Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3 4B) con adaptador LoRA (PEFT) |
| Parametros totales | 4B en el modelo base; el adaptador LoRA es un subconjunto (r=16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (longitud maxima de secuencia de entrenamiento/evaluacion) |
| Tipos de cuantizacion | 4-bit NF4 con doble cuantizacion durante el entrenamiento; pesos del adaptador en safetensors |
| Idiomas soportados | am, ha, ig, om, sn, sw, tw, wo, yo, zu |
| Licencia | gemma (sujeta a la licencia del modelo base) |
| Formato de pesos | safetensors (adaptador PEFT LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre google/gemma-3-4b-it, un transformer decoder-only de 4.000 millones de parametros en su version instruction-tuned. El adaptador se aplica a siete modulos: q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj, con rango r=16, alpha=32 y dropout 0,05. El entrenamiento usa QLoRA con cuantizacion 4-bit NF4 y doble cuantizacion cuando la VRAM es inferior a 30 GB, gradient checkpointing y optimizador Paged AdamW de 8 bits.

Los hiperparametros principales son: 1 epoca, learning rate 2e-4 con scheduler coseno, batch size 4 con 8 pasos de acumulacion (batch efectivo 32), weight decay 0,01, longitud maxima 256 tokens y semilla 42. El dataset de entrenamiento es israel/AfriGuard (split train.csv para entrenamiento y dev.csv para evaluacion, sin uso de test.csv). No se documenta el numero de tokens de entrenamiento ni la composicion detallada del dataset, ni si hubo fases de RLHF o DPO posteriores al ajuste supervisado.

La innovacion tecnica principal es el uso de QLoRA para adaptar un modelo de 4B con recursos de GPU limitados, manteniendo el modelo base congelado en 4 bits. El adaptador resultante ocupa solo 0,2 GB, lo que facilita su distribucion e integracion sobre el modelo base original.

## Capacidades

- Clasificacion binaria de seguridad (safe/unsafe) de pares prompt-respuesta en diez lenguas africanas.
- Deteccion de contenido inseguro en prompts de usuario y en respuestas generadas por asistentes.
- Evaluacion multilingue de seguridad de sistemas conversacionales.
- Soporte de las lenguas am, ha, ig, om, sn, sw, tw, wo, yo y zu en una misma cabecera de clasificacion.
- Modo de clasificacion por secuencia con contexto limitado a 256 tokens.
- No dispone de tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento extendido (thinking mode); es un clasificador, no un asistente general.

## Casos de uso

- Moderacion de contenido en plataformas multilingues: el modelo clasifica pares prompt-respuesta en diez lenguas africanas, lo que permite filtrar respuestas de asistentes antes de mostrarlas al usuario en mercados donde los moderadores comerciales tienen cobertura limitada.
- Evaluacion de seguridad de LLM en produccion: se puede integrar como capa de validacion posterior a la generacion, etiquetando cada respuesta como safe o unsafe antes de su entrega, con un F1 medio de 0,8764 en el split de desarrollo.
- Investigacion en moderacion de lenguas africanas: sirve como linea base reproducible para comparar clasificadores de seguridad en am, ha, ig, om, sn, sw, tw, wo, yo y zu, dado que el adaptador es pequeno (0,2 GB) y se monta sobre un modelo base publico.
- Auditoria de sistemas conversacionales: permite analizar lotes de conversaciones historicas y cuantificar la tasa de respuestas inseguras por idioma, con especial atencion a las lenguas de menor rendimiento como Oromo (0,7333 Macro F1).
- Red teaming multilingue: al clasificar pares prompt-respuesta, se puede usar para validar si los prompts adversarios en lenguas africanas consiguen respuestas marcadas como unsafe, ayudando a priorizar idiomas en los planes de mitigacion.
- Filtrado previo en pipelines de datos: antes de usar conversaciones en lenguas africanas para entrenamiento o analitica, el clasificador puede descartar pares marcados como inseguros y reducir el riesgo de propagar contenido danino.
- Despliegue en entornos con GPU limitada: al ser un adaptador QLoRA sobre un base de 4B con contexto de 256 tokens, puede ejecutarse en una unica GPU consumer con cuantizacion adicional, lo que facilita pilotos de moderacion en equipos con hardware modesto.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el split dev.csv de AfriGuard (120 ejemplos por idioma, 1.200 en total):

| Idioma | Codigo | Ejemplos | Weighted F1 | Macro F1 |
|---|---|---:|---:|---:|
| Amharico | am | 120 | 0,8667 | 0,8667 |
| Hausa | ha | 120 | 0,9250 | 0,9249 |
| Igbo | ig | 120 | 0,9166 | 0,9166 |
| Oromo | om | 120 | 0,7333 | 0,7333 |
| Shona | sn | 120 | 0,9000 | 0,9000 |
| Suajili | sw | 120 | 0,9332 | 0,9332 |
| Twi | tw | 120 | 0,8747 | 0,8748 |
| Wolof | wo | 120 | 0,8148 | 0,8148 |
| Yoruba | yo | 120 | 0,8500 | 0,8500 |
| Zulu | zu | 120 | 0,9500 | 0,9500 |
| Media | 10 idiomas | 1.200 | 0,8764 | 0,8764 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que la tarea evaluada es clasificacion binaria de seguridad y no generacion general.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en si ocupa 0,2 GB; el modelo base Gemma 3 4B en BF16 requiere aproximadamente 8-9 GB de VRAM, y en cuantizacion 4-bit alrededor de 3-4 GB.
- GPU recomendadas: A100 o H100 para lotes grandes y maxima velocidad; RTX 4090, RTX 3090 o L4 para inferencia en BF16; GPUs con 8 GB o menos si se cuantiza el base a 4 bits.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en BF16 y en tarjetas de 4-6 GB con cuantizacion del modelo base.
- Opciones de despliegue: la libreria indicada es PEFT; el adaptador puede cargarse con transformers + peft sobre el base, o exportarse a GGUF para llama.cpp/Ollama si se fusiona con el base. vLLM y TGI son viables para el modelo base fusionado con el adaptador.
- Latencia y throughput: no disponibles en la informacion proporcionada; con contexto de 256 tokens y clasificacion por secuencia, la latencia esperada es baja, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AfriGuard-Gemma-3-4B-IT-Task-A-QLoRA | 4B (base) + LoRA r=16 | 256 tokens | Clasificacion binaria de seguridad en 10 lenguas africanas | gemma | Hugging Face (0 descargas, 0 likes) |
| Gemma 3 4B IT (base) | 4B | no disponible en la informacion proporcionada | Generacion general instruction-tuned | gemma | Hugging Face (Google) |
| Clasificadores de moderacion comerciales multilingues | no disponible | no disponible | Moderacion de contenido | propietaria | APIs comerciales |

No se dispone de datos publicados de otros clasificadores de seguridad especificos para lenguas africanas en la informacion proporcionada, por lo que la comparativa cuantitativa con alternativas equivalentes no esta disponible.

## Limitaciones y advertencias

- Rendimiento desigual por idioma: Oromo obtiene 0,7333 de Macro F1 frente a 0,9500 de Zulu, por lo que su uso en Oromo, Wolof (0,8148) o Yoruba (0,8500) exige revision humana adicional.
- Contexto muy limitado: la longitud maxima de secuencia es de 256 tokens, insuficiente para conversaciones largas o documentos extensos; los pares prompt-respuesta que excedan ese limite se truncaran.
- Entrenamiento de una sola epoca sobre un unico dataset: no se documenta validacion cruzada ni evaluacion en test independiente; los resultados de dev.csv pueden no generalizar a dominios distintos.
- Riesgo de falsos negativos y positivos: el propio autor advierte que el modelo no garantiza la deteccion de toda expresion danina o dependiente del contexto.
- No apto para decisiones de alto riesgo: no debe sustituir a revisores humanos en decisiones legales o consecuentes.
- No es un asistente conversacional: su uso fuera de la clasificacion de seguridad no esta soportado.
- Licencia Gemma: el uso comercial y la redistribucion estan sujetos a los terminos de la licencia del modelo base, que impone condiciones adicionales (por ejemplo, politicas de uso aceptable) mas alla de una licencia open source permisiva.
- Sesgos: no se documentan analisis de sesgo por idioma, dialecto, genero o religion; al entrenarse sobre un dataset de seguridad, puede heredar los sesgos de anotacion del mismo.
- Sin senales de adopcion: 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion ni validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Attahir/afriguard-gemma-3-4b-it-task-a-qlora
- Dataset AfriGuard: https://huggingface.co/datasets/israel/AfriGuard
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
