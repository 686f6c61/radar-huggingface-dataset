# larql/openai-gpt

## Resumen

`larql/openai-gpt` es un contenedor VINDEX3 que empaqueta los pesos originales en F32 del modelo GPT-1 de OpenAI (publicado en 2018, 117 millones de parametros) junto con la estructura del modelo como un grafo ejecutable e inspeccionable. Lo desarrolla el usuario `larql` para su runtime LARQL, una herramienta de codigo abierto orientada a la inspeccion y ejecucion de modelos de lenguaje.

El contenedor no modifica los pesos: reproduce el modelo base `openai-community/openai-gpt` tal cual, pero anade soporte para capturas e intervenciones mediante LQL (el lenguaje de consulta de LARQL). Es relevante para investigadores que quieran inspeccionar el comportamiento interno de GPT-1, ejecutar intervenciones sobre el flujo residual o estudiar la arquitectura original de 2018 con un runtime moderno.

Se trata de un modelo base de generacion de texto, sin plantilla de chat, y su uso esta restringido a CPU: no soporta Metal, exportacion a GGUF ni la operacion `INSERT` de compose. Requiere una version de LARQL posterior a v0.6.1, ya que esa arquitectura no esta soportada en las versiones publicadas hasta la fecha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-1, 2018) |
| Parametros totales | 117 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en F32 sin modificar) |
| Idiomas soportados | no disponible (modelo base entrenado principalmente en ingles) |
| Licencia | MIT |
| Formato de pesos | Contenedor VINDEX3 con pesos F32 originales; no soporta exportacion a GGUF |

## Arquitectura y entrenamiento

GPT-1 es un transformer decoder-only de 117 millones de parametros publicado por OpenAI en 2018. Una particularidad destacada en la model card es que normaliza el flujo residual despues de cada escritura de atencion y de la FFN, y carece de normalizacion final. LARQL ejecuta ese bloque tal como esta declarado, sin sustituirlo por el de GPT-2.

El contenedor se genero a partir de la revision `1e0d4f3028acbffb47fe933cea64619c5ec1a002` del modelo base `openai-community/openai-gpt`. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo tecnicas de alineacion como RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales mas alla del propio formato VINDEX3, que expone la estructura del modelo como un grafo ejecutable e inspeccionable.

## Capacidades

- Generacion de texto autoregresiva en modo completado (modelo base, sin plantilla de chat).
- Captura e intervenciones mediante LQL sobre el grafo del modelo.
- Inspeccion de la estructura interna del modelo (atencion, FFN, flujo residual).
- Ejecucion en CPU.
- No soporta Metal, exportacion a GGUF ni la operacion `INSERT` de compose (se rechazan con un motivo explicito).
- No dispone de plantilla de chat ni de modo conversacional.
- Capacidades multilingues, tool calling, agentes y vision: no disponibles.

## Casos de uso

- Investigacion de interpretabilidad: el contenedor expone la estructura de GPT-1 como grafo ejecutable, lo que permite inspeccionar activaciones y pesos intermedios con LQL en un modelo pequeno y bien conocido.
- Intervenciones sobre el flujo residual: LQL permite aplicar ediciones sobre componentes concretos (atencion, FFN) para estudiar como afectan a la generacion, algo util en experimentos de mecanistica interpretativa.
- Docencia y ensenanza de arquitecturas transformer: al ejecutarse en CPU y con pesos F32 sin cuantizar, sirve para demostrar el funcionamiento interno de un transformer decoder-only clasico.
- Reproducibilidad de experimentos: al fijar la revision exacta del modelo base y documentar los digests en `PROVENANCE.md`, facilita la replicacion de resultados en entornos de investigacion.
- Pruebas de runtime LARQL: util como caso de prueba para validar el soporte de arquitecturas antiguas y el comportamiento del grafo en versiones posteriores a v0.6.1.
- Analisis comparativo de normalizacion: permite estudiar empiricamente el efecto de la normalizacion residual por bloque sin normalizacion final propia de GPT-1 frente a variantes posteriores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 0.5 GB y los pesos estan en F32 (117M parametros, aproximadamente 0.47 GB en peso bruto).
- GPU recomendadas: no aplica; la ejecucion soportada es solo en CPU.
- Cabe en consumer GPU: no disponible; el runtime no soporta Metal y no se documenta soporte CUDA.
- Opciones de despliegue: exclusivamente el runtime LARQL (`larql pull larql/openai-gpt` y `larql run larql/openai-gpt "..."`), en version posterior a v0.6.1. No soporta GGUF, por lo que no es compatible con llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|
| larql/openai-gpt (este) | 117M | no disponible | MIT | VINDEX3 / LARQL (CPU) | Pesos F32 sin modificar, grafo inspeccionable, sin GGUF |
| openai-community/openai-gpt | 117M | no disponible | MIT | PyTorch / Transformers | Modelo base original del que deriva este contenedor |
| GPT-2 (117M) | 117M | 1024 tokens | MIT | PyTorch, GGUF, ONNX | Arquitectura posterior con normalizacion final; ampliamente soportado |

La comparativa se limita a los datos disponibles; no se dispone de informacion sobre rendimiento comparado ni sobre otros contenedores VINDEX3 similares.

## Limitaciones y advertencias

- Modelo base sin plantilla de chat: no esta disenado para instrucciones ni conversacion multi-turno.
- Requiere LARQL posterior a v0.6.1; las versiones publicadas hasta v0.6.1 no pueden ejecutar este contenedor.
- Soporte limitado a CPU: no hay Metal, no hay exportacion a GGUF y la operacion `INSERT` de compose no esta soportada.
- Riesgo de alucinacion propio de un modelo de 117M parametros de 2018, sin datos de alineacion documentados.
- Idiomas soportados no documentados; el modelo base se entreno principalmente en ingles.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia MIT heredada del modelo base; no se anaden restricciones adicionales en el contenedor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/larql/openai-gpt
- Modelo base: https://huggingface.co/openai-community/openai-gpt
- Proyecto VINDEX3: https://vindex3.org
- Repositorio LARQL: https://github.com/chrishayuk/larql
- Procedencia y digests: https://huggingface.co/larql/openai-gpt/blob/main/PROVENANCE.md
