# arrochi112/OpenGrad-Qwen3.5-2B-M0-SFT-CanonicalV2-Final

## Resumen

OpenGrad-Qwen3.5-2B-M0-SFT-CanonicalV2-Final es un ajuste fino supervisado de parametros completos sobre el checkpoint base Qwen/Qwen3.5-2B, desarrollado por el usuario arrochi112 dentro del proyecto OpenGrad. El modelo no se presenta como un asistente general, sino como un artefacto de investigacion orientado a estudiar las fronteras de decision en tool calling: decidir cuando invocar una herramienta, cuando pedir un dato que falta y cuando rechazar la peticion. Resuelve, por tanto, un problema de enrutamiento de politicas de llamada, no de generacion general de texto.

La relevancia del checkpoint es metodologica: el autor ejecuto la misma receta de entrenamiento (mismo checkpoint base, learning rate, schedule, geometria de batch, longitud de secuencia, semilla y horizonte de 2.400 pasos) sobre dos corpus distintos, y publica las diferencias observadas. El modelo tiene 1.881.825.088 parametros reales segun safetensors (etiquetado comercialmente como 2B) y un repositorio de 3,8 GB.

El autor advierte explicitamente de una regresion de capacidades generales asociada al post-entrenamiento con datos derivados de When2Call, y senala que por su propia politica de promocion todos los checkpoints de esta ejecucion, incluido el publicado, resultan REJECT. Es, en consecuencia, un modelo para lectura e investigacion, no para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, tag qwen3_5_text) |
| Parametros totales | 1.881.825.088 (1,88 B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan GGUF ni otras) |
| Idiomas soportados | no disponible |
| Licencia | other, license_name composite-per-source, enlazada a la licencia de Qwen3.5-2B |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-2B |
| Dataset de entrenamiento | arrochi112/OpenGrad-ToolPolicy-Canonical-v2 |
| Pasos de entrenamiento | 2.400 pasos, checkpoint publicado en el paso 1.800 |
| Tamano del repositorio | 3,8 GB |
| Libreria | transformers |
| Pipeline | text-generation |
| Descargas / likes | 14 / 0 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer decoder-only de la familia Qwen3.5, y aplica sobre el un ajuste fino supervisado de parametros completos (full-parameter SFT), no un adaptador. La receta es fija y replicada: mismo checkpoint base, mismo learning rate, mismo schedule, misma geometria de batch, misma longitud de secuencia, misma semilla y un horizonte de 2.400 pasos. El checkpoint publicado corresponde al paso 1.800.

El corpus es la unica variable del experimento y cambio en tres dimensiones simultaneamente: se anadio una fuente nueva (xLAM/APIGen), se corrigio un defecto de validacion que elevo ToolACE de 697 a 11.051 registros aceptados, y se corrigio una materializacion interrumpida que llevo When2Call de 4.000 a 6.505 registros. El dataset final contiene 173.237 registros, de los cuales 18.114 estan etiquetados como ANSWER pero tienen forma de rechazo, segun documenta el autor del corpus. No se documentan en la informacion disponible detalles sobre RLHF, DPO ni innovaciones de decodificacion; el modelo es exclusivamente el resultado de SFT.

## Capacidades

- Enrutamiento de tool calling: decide si procede invocar una herramienta, pedir un dato faltante (clarification) o rechazar la peticion (unsupported).
- Generacion de texto conversacional en formato chat, con soporte de plantilla de transformers.
- Soporte de function calling y tool calling segun los tags del repositorio.
- Capacidad de clarificacion: precision de 0,7682 en el benchmark interno de clarificacion.
- Capacidad de rechazo de peticiones no soportadas: precision de 0,5430 en el benchmark interno.
- Capacidades multilingues: no disponible.
- Razonamiento general, matematicas, codigo, vision o audio: no documentadas como capacidades objetivo; de hecho, el propio autor reporta regresion en razonamiento general.

## Casos de uso

- Investigacion sobre politicas de tool calling: el modelo sirve como punto de comparacion reproducible para estudiar como el corpus de entrenamiento altera la tasa de sobre-llamada y el recall en la decision de invocar herramientas.
- Enrutador de intenciones en pipelines de agentes: puede colocarse como clasificador previo que decide si una peticion requiere herramienta, aclaracion o rechazo, aprovechando su call_f1 de 0,7470 en la particion de evaluacion del autor.
- Estudio de regresion por post-entrenamiento: util para analizar como el SFT sobre datos derivados de When2Call degrada GSM8K 0-shot (de 67,4% a 0,0% con rechazos en 1.319 de 1.319 casos) e IFEval (de 67,8% a 45,1%).
- Reproduccion de experimentos de ablacion: el autor publica brazos sin xLAM (fixed-compute y matched-exposure), lo que permite usar este checkpoint como referencia en estudios de atribucion de fuentes de datos.
- Evaluacion de gates de promocion: sirve como caso practico de politica de promocion que rechaza todos los checkpoints de una campana por incumplir simultaneamente los limites de sobre-llamada y de caida de recall.
- Docencia sobre evaluacion de modelos: el contraste entre el baseline no entrenado (que llama a herramienta en el 62% de peticiones que no lo requieren) y este modelo ilustra por que la precision y el recall deben leerse conjuntamente.

## Benchmarks y rendimiento

Resultados de la particion de evaluacion de tool policy, comparados con el baseline no entrenado (B0) y con la ejecucion anterior (partial-v2, checkpoint 1200):

| Metrica | Este modelo | B0 (sin entrenar) | Ejecucion anterior |
|---|---:|---:|---:|
| call_f1 | 0,7470 | 0,6264 | 0,6278 |
| Precision de llamada | 0,7350 | 0,4618 | 0,7610 |
| Recall de llamada | 0,7594 | 0,9735 | 0,5342 |
| Tasa de sobre-llamada | 0,1505 | 0,6238 | 0,0922 |
| Precision de clarificacion | 0,7682 | 0,1186 | 0,7951 |
| Precision en no soportado | 0,5430 | 0,0177 | 0,6225 |

Regresion de capacidades generales, comparada con Qwen3.5-2B base:

| Benchmark | Qwen3.5-2B base | Este modelo (paso 1800) |
|---|---:|---:|
| GSM8K 0-shot (accuracy) | 67,4% | 0,0% |
| GSM8K 0-shot (rechazos) | 0 de 1.319 | 1.319 de 1.319 |
| GSM8K 8-shot (accuracy) | 70,4% | 56,3% |
| IFEval prompt-level strict | 67,8% | 45,1% |
| MMLU-Pro | 49,0% | 37,0% |

Ablaciones sin xLAM sobre la particion confirmatoria: recall de 0,4879 (fixed-compute, paso 1200) y 0,4238 (matched-exposure, paso 1060), frente a 0,7594 de este modelo; call_f1 de 0,6030 y 0,5557 respectivamente. El autor advierte que el brazo matched-exposure registro 6.743.788 tokens supervisados frente a 5.678.531 de esta ejecucion (1,19x), por lo que la exposicion no queda descartada.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 3,8 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 5 y 6 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 2 GB de pesos; en 4 bits, alrededor de 1 GB. No se publican artefactos GGUF ni cuantizaciones oficiales, por lo que habria que generarlas.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090) es suficiente para inferencia en bf16; para entrenamiento o evaluacion por lotes conviene A100 o H100.
- Cabe en GPU consumer: si, con holgura en tarjetas de 8 GB o superiores.
- Opciones de despliegue: transformers (libreria declarada), vLLM y TGI para servicio; llama.cpp y Ollama requeririan conversion previa a GGUF, no publicada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenGrad-Qwen3.5-2B-M0-SFT-CanonicalV2-Final | 1,88 B | no disponible | SFT para tool policy | composite-per-source | Hugging Face |
| OpenGrad-Qwen3.5-2B-M0-SFT-CorpusV2 | no disponible | no disponible | SFT, ejecucion anterior | no disponible | Hugging Face |
| OpenGrad-Qwen3.5-2B-M1-DPO | no disponible | no disponible | DPO directo sobre el base | no disponible | Hugging Face |
| Qwen/Qwen3.5-2B (base) | no disponible | no disponible | Modelo general | licencia Qwen3.5-2B | Hugging Face |

Frente a la ejecucion anterior (CorpusV2), este modelo gana 0,119 de call_f1 y 0,225 de recall, y cede 0,026 de precision, 0,058 de sobre-llamada, 0,027 de precision de clarificacion y 0,080 de precision en no soportado. Frente al base, mejora el enrutamiento pero degrada gravemente el razonamiento general. No se dispone de datos de benchmarks de terceros comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No debe usarse como asistente general: el autor lo califica explicitamente como artefacto de investigacion, no como modelo de produccion.
- Regresion severa en GSM8K 0-shot: 0,0% de acierto y rechazo en el 100% de las 1.319 preguntas sin ejemplos; con 8 ejemplos recupera hasta el 56,3%.
- Caida en IFEval (de 67,8% a 45,1%) y en MMLU-Pro (de 49,0% a 37,0%) respecto al base.
- El corpus de entrenamiento contiene 18.114 de 173.237 registros etiquetados como ANSWER con forma de rechazo, lo que puede inducir rechazos indebidos.
- La mejora no es atribuible a una unica fuente de datos: el corpus cambio en tres dimensiones a la vez y las ablaciones no separan el contenido de xLAM del tipo de supervision.
- Todos los checkpoints de la campana, incluido este, incumplen la politica de promocion del repositorio (limite de sobre-llamada de 0,20 y caida maxima de recall de 0,10 frente a B0).
- La licencia es compuesta y remite a la licencia de Qwen3.5-2B; deben revisarse las condiciones de uso comercial del modelo base antes de cualquier despliegue.
- No hay datos publicados sobre idiomas soportados, sesgos conocidos ni comportamiento fuera del dominio de tool policy.
- El checkpoint publicado es el paso 1.800 de 2.400; no se documenta el rendimiento del paso final.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arrochi112/OpenGrad-Qwen3.5-2B-M0-SFT-CanonicalV2-Final
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-2B/blob/15852e8c16360a2fea060d615a32b45270f8a8fc/LICENSE
- Repositorio OpenGrad: https://github.com/arjhinety/OpenGrad
- Dataset de entrenamiento: https://huggingface.co/datasets/arrochi112/OpenGrad-ToolPolicy-Canonical-v2
- Informe de resultados (findings.html): https://huggingface.co/arrochi112/OpenGrad-Qwen3.5-2B-M0-SFT-CanonicalV2-Final/blob/main/findings.html
- Ejecucion anterior: https://huggingface.co/arrochi112/OpenGrad-Qwen3.5-2B-M0-SFT-CorpusV2
- Modelo DPO sobre el base: https://huggingface.co/arrochi112/OpenGrad-Qwen3.5-2B-M1-DPO
- Ablacion sin xLAM (fixed-compute): https://huggingface.co/arrochi112/OpenGrad-Qwen3.5-2B-M0-ABL-MinusXLAM-FixedCompute
- Ablacion sin xLAM (matched-exposure): https://huggingface.co/arrochi112/OpenGrad-Qwen3.5-2B-M0-ABL-MinusXLAM-MatchedExposure
