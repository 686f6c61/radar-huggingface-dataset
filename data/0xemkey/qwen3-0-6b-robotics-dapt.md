# 0xemkey/qwen3-0.6b-robotics-dapt

## Resumen

Qwen3-0.6B Robotics DAPT es un checkpoint de preentrenamiento adaptado al dominio (Domain-Adaptive Pretraining, DAPT) construido por el desarrollador independiente 0xemkey a partir del modelo base Qwen/Qwen3-0.6B de Alibaba. El modelo parte de una arquitectura transformer densa de aproximadamente 596 millones de parametros y ha sido sometido a un preentrenamiento continuado sobre datos del dominio de robotica, sin un posterior ajuste de instrucciones verificado por ejecucion. Su relevancia es fundamentalmente metodologica: se publica como un resultado negativo documentado, util para investigadores que estudian el efecto del DAPT aislado sobre modelos pequenos.

El autor preserva explicitamente el hallazgo negativo: el modelo obtiene un 0,0 % de Pass@1 en el benchmark ART v1 frente al 4,2 % del modelo base, lo que ilustra que el preentrenamiento de dominio sin ajuste de instrucciones puede degradar la capacidad de seguir instrucciones. El checkpoint conserva la licencia Apache 2.0 del modelo original y se distribuye en formato safetensors para la libreria transformers.

Se trata, por tanto, de un artefacto de investigacion mas que de un modelo listo para produccion, con solo 27 descargas y sin likes en el momento de la consulta. Su interes reside en servir como punto de comparacion controlado en estudios sobre adaptacion de dominio en el ambito de la robotica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-0.6B) |
| Parametros totales | 596.049.920 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion posible via herramientas externas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa del Qwen3-0.6B original. Sobre esa base se aplico un preentrenamiento continuado (DAPT) con datos del dominio de robotica, segun indica el autor en la model card. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion metodologica del artefacto es precisamente la ausencia de ajuste de instrucciones posterior al DAPT. El autor documenta que el preentrenamiento de dominio sin un afinado verificado por ejecucion degrada el seguimiento de instrucciones, lo que se refleja en el benchmark ART v1. No se dispone de detalles sobre hiperparametros, regimen de entrenamiento ni infraestructura empleada.

## Capacidades

- Generacion de texto como capacidad heredada del modelo base Qwen3-0.6B.
- Adaptacion al vocabulario y patrones del dominio de robotica tras el preentrenamiento continuado.
- Seguimiento de instrucciones degradado: el propio autor documenta una caida en Pass@1 en el benchmark ART v1.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el resultado negativo en ART v1 sugiere capacidad limitada.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, modo thinking): no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre adaptacion de dominio: el checkpoint sirve como referencia controlada para estudiar como el DAPT aislado afecta al seguimiento de instrucciones, comparando directamente con el modelo base Qwen3-0.6B.
- Analisis de resultados negativos en publicaciones: util para documentar en articulos academicos el impacto de omitir el ajuste de instrucciones verificado por ejecucion tras un preentrenamiento de dominio.
- Punto de partida para ajuste de instrucciones posterior: el checkpoint puede emplearse como inicializacion para un SFT o RLHF que recupere y mejore la capacidad de seguir instrucciones en el dominio de robotica.
- Experimentos de destilacion o evaluacion de tecnicas de alineacion: al ser un modelo pequeno (596 M parametros), permite iterar rapidamente en entornos con recursos limitados.
- Generacion de texto en el dominio de robotica en tareas exploratorias: util para prototipar la adaptacion lexica al dominio, siempre que no se requiera seguimiento estricto de instrucciones.
- Reproducibilidad de pipelines de DAPT: sirve como ejemplo de configuracion y publicacion de checkpoints intermedios en proyectos de investigacion abiertos.

## Benchmarks y rendimiento

El autor publica resultados del benchmark ART v1 (Protocolo A, ART v1 original):

| Modelo | ART v1 Pass@1 | Sintaxis valida |
|---|---:|---:|
| Qwen/Qwen3-0.6B (base) | 4,2 % (1/24) | 87,5 % (21/24) |
| 0xemkey/qwen3-0.6b-robotics-dapt | 0,0 % (0/24) | 83,3 % (20/24) |

El autor preserva el resultado como hallazgo negativo: el DAPT sin ajuste de instrucciones verificado por ejecucion degrada el seguimiento de instrucciones y produce 0/24 en ART v1. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1,2 GB solo para pesos; con overhead de activaciones y cache KV, en torno a 2-3 GB.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 0,6-0,8 GB para pesos.
- VRAM estimada en cuantizacion de 4 bits: aproximadamente 0,3-0,4 GB para pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien cabe en GPU de gama baja y en CPU.
- Cabe en GPU consumer: si, con amplio margen, incluso en tarjetas con 4-6 GB de VRAM.
- Opciones de despliegue: transformers, text-generation-inference (el repo declara endpoints_compatible), llama.cpp y Ollama previa conversion a GGUF, y vLLM.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ART v1 Pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 0xemkey/qwen3-0.6b-robotics-dapt | 596 M | no disponible | 0,0 % (0/24) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-0.6B | 596 M | no disponible en esta ficha | 4,2 % (1/24) | Apache 2.0 | Hugging Face |
| Alternativas de robotica de 0,5-1 B parametros | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa disponible se limita al modelo base del que deriva. No se dispone de datos de otros modelos comparables de robotica en la misma franja de parametros en la informacion proporcionada.

## Limitaciones y advertencias

- Resultado negativo documentado: 0,0 % de Pass@1 en ART v1, lo que indica una degradacion severa del seguimiento de instrucciones respecto al modelo base.
- No apto para produccion sin un ajuste de instrucciones posterior verificado por ejecucion.
- Sesgos conocidos: no disponibles en la informacion proporcionada; hereda los del modelo base Qwen3-0.6B.
- Riesgo de alucinacion: elevado por tratarse de un checkpoint de preentrenamiento sin alineacion adicional; no cuantificado en la informacion disponible.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el estado del modelo desaconseja su uso en produccion sin afinado adicional.
- Modelo de muy baja difusion (27 descargas, 0 likes) y sin validacion externa conocida.
- Fecha de creacion y actualizacion del repositorio posteriores a la fecha actual de referencia; conviene verificar la vigencia del artefacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/0xemkey/qwen3-0.6b-robotics-dapt
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Repositorio del autor (portfolio de tuning): https://github.com/0xemkey/robotics-llm-tuning-harness
