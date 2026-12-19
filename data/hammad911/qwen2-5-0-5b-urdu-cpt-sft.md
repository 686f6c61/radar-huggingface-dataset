# hammad911/qwen2.5-0.5b-urdu-cpt-sft

## Resumen

qwen2.5-0.5b-urdu-cpt-sft es un ajuste del modelo base Qwen2.5-0.5B (494 millones de parametros) desarrollado por el usuario hammad911 como proyecto de curso universitario (CS 417). El modelo aplica un entrenamiento continuado (continued pretraining) sobre un corpus bilingue compuesto al 50 % por urdu y al 50 % por ingles, seguido de un ajuste supervisado (SFT) sobre 15.864 ejemplos conversacionales en formato ChatML. Su objetivo es mejorar la competencia en urdu de un modelo originalmente orientado al ingles y al chino, manteniendo a la vez un rendimiento razonable en ingles.

Es relevante porque demuestra un flujo de trabajo completo y reproducible de adaptacion linguistica de un modelo pequeno (0,5B) con recursos limitados: el autor publica metricas de verosimilitud en datos no vistos que muestran una mejora sustancial en urdu (de 1,285 a 0,923 bits/byte, perplejidad 5,68) a costa de una ligera degradacion en ingles (de 0,831 a 0,888 bits/byte). No obstante, se trata de un modelo de investigacion con un unico seed, sin datos de benchmarks estandar publicados y con advertencias explicitas sobre alucinaciones y mezcla de idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, segun tag `qwen2`) |
| Parametros totales | 494.032.768 (~494 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Urdu (ur) e ingles (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen2.5-0.5B |
| Tamano del repositorio | 1,0 GB |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 de Qwen2.5-0.5B: un transformer decoder-only con atencion causal estandar y aproximadamente 494 millones de parametros. Sobre esa base se realizo un entrenamiento continuado (CPT) con 10 millones de tokens de texto en una mezcla 50/50 de urdu e ingles. Las fuentes de texto de preentrenamiento fueron Express News, Wikipedia en urdu, CC-100 Urdu y FineWeb-Edu. El corpus no se redistribuye.

Tras el CPT se aplico un ajuste supervisado (SFT) sobre 15.864 ejemplos bilingues en formato ChatML. Los datos de instruccion proceden de large-traversaal/urdu-instruct (CC-BY-SA-4.0), Aya, XL-Sum Urdu (split de entrenamiento, CC-BY-NC-SA-4.0), SmolTalk y 300 ejemplos redactados por un LLM (Claude). La mayor parte de los datos de instruccion en urdu es sintetica. No se menciona el uso de RLHF ni DPO, ni innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional bilingue (urdu e ingles) mediante plantilla ChatML.
- Razonamiento basico y respuesta a preguntas en urdu, con mejora medida frente al modelo base en datos no vistos.
- Comprension y generacion en ingles, aunque con ligera perdida de calidad respecto a Qwen2.5-0.5B original.
- Soporte de conversaciones multi-turno mediante el formato de chat estandar de Qwen2.5.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido (etiquetas think).
- Capacidad multilingue limitada a los dos idiomas declarados (ur, en).

## Casos de uso

- Asistente conversacional en urdu para prototipos academicos: el modelo puede mantener dialogos multi-turno en urdu usando la plantilla ChatML, adecuado para demostraciones y proyectos de investigacion con presupuesto de computo minimo.
- Generacion de texto en urdu en entornos educativos: util para ejercicios de NLP y para evaluar tecnicas de adaptacion linguistica de modelos pequenos.
- Clasificacion y etiquetado asistido de texto en urdu: al ser un modelo de 0,5B, puede ejecutarse en CPU o GPU de gama baja para tareas de generacion corta en pipelines de preprocesamiento.
- Traduccion informal urdu-ingles en prototipos: el entrenamiento bilingue permite generar respuestas en ambos idiomas, aunque sin garantias de fidelidad para uso profesional.
- Experimentacion con cuantizacion y despliegue ligero: su tamano permite probar tecnicas de cuantizacion y servir el modelo con transformers o TGI en hardware consumer.
- Investigacion sobre datos sinteticos de instruccion: el modelo sirve como caso de estudio de SFT con datos mayoritariamente sinteticos en un idioma de bajos recursos.
- Base para futuros ajustes: puede actuar como punto de partida para fine-tuning adicional en dominios especificos en urdu, dado su coste reducido de entrenamiento.

## Benchmarks y rendimiento

El autor publica unicamente metricas de verosimilitud en datos retenidos (held-out), no benchmarks estandar como MMLU o HumanEval:

| Conjunto de evaluacion | Bits/byte (base) | Bits/byte (este modelo) | Perplejidad (este modelo) |
|---|---|---|---|
| Urdu (noticias de 2026 no vistas) | 1,285 | 0,923 | 5,68 |
| Ingles (FineWeb-Edu) | 0,831 | 0,888 | 16,16 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en FP16/BF16 para los 494 M de parametros, mas el espacio de la cache KV segun la longitud de contexto.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona sin problemas en RTX 3060, RTX 4090, A100 o H100, aunque estas ultimas estan sobredimensionadas para el modelo.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna e incluso en CPU para generacion lenta.
- Opciones de despliegue: transformers (metodo documentado por el autor), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y potencialmente llama.cpp u Ollama si se convierte a GGUF (no se distribuyen pesos GGUF oficiales).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| qwen2.5-0.5b-urdu-cpt-sft | ~494 M | No disponible | ur, en | No disponible | Ajuste comunitario con CPT + SFT en urdu |
| Qwen/Qwen2.5-0.5B | ~494 M | 32.768 tokens (segun documentacion publica de Qwen2.5) | Multiples (incluye en, zh) | Apache 2.0 (segun documentacion publica de Qwen2.5) | Modelo base; peor en urdu, mejor en ingles |
| Modelos de ~0,5B para urdu de la comunidad | Variable | No disponible | ur, en | Variable | No se dispone de comparativas publicadas en la informacion proporcionada |

La comparativa con alternativas especificas de urdu no esta disponible en la informacion proporcionada; el unico punto de referencia directo es el modelo base Qwen2.5-0.5B, frente al cual este ajuste mejora en urdu (0,923 vs 1,285 bits/byte) y empeora ligeramente en ingles (0,888 vs 0,831 bits/byte).

## Limitaciones y advertencias

- Modelo de investigacion de 0,5B entrenado con un unico seed; la variabilidad entre ejecuciones no esta caracterizada.
- El autor advierte que afirma hechos incorrectos con confianza y que puede mezclar idiomas o no detener la generacion.
- No debe usarse para cuestiones medicas, legales, religiosas ni otras de importancia.
- El entrenamiento continuado redujo ligeramente la calidad en ingles respecto al modelo base.
- La mayor parte de los datos de instruccion en urdu es sintetica, lo que puede introducir sesgos y artefactos.
- La licencia no esta disponible, lo que impide determinar si se permite uso comercial.
- No hay datos publicados sobre longitud de contexto efectiva, sesgos especificos ni evaluaciones de seguridad.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, sin validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/hammad911/qwen2.5-0.5b-urdu-cpt-sft
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Dataset de instruccion: https://huggingface.co/datasets/large-traversaal/urdu-instruct
- Dataset XL-Sum: https://huggingface.co/datasets/csebuetnlp/xlsum
- Dataset SmolTalk: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
