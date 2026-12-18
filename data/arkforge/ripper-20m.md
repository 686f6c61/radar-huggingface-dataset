# ArkForge/Ripper-20M

## Resumen

Ripper-20M es un modelo de decision de 20 millones de parametros desarrollado por ArkForge, disenado para ejecutarse en CPU con cuantizacion q4 y f32. Se trata de un encoder afinado a partir de microsoft/MiniLM-L12-H384-uncased, por lo que hereda la arquitectura transformer encoder de 12 capas y dimension oculta 384 del modelo base, pero reorientada a tareas de clasificacion y decision en lugar de generacion de texto libre.

El modelo se distribuye bajo licencia Apache 2.0 con acceso restringido (gated) en Hugging Face, lo que exige aceptar las condiciones del repositorio antes de la descarga. Su propuesta de valor es un modelo extremadamente ligero y de baja latencia para entornos sin GPU, aunque la informacion publica disponible es muy limitada: no consta pipeline declarado, no se especifican idiomas soportados y no hay benchmarks ni model card detallada en los datos proporcionados.

Por su tamano (20M parametros, repositorio de 0,1 GB) y su enfasis en CPU, Ripper-20M encaja en escenarios de inferencia en el borde, filtrado rapido y clasificacion binaria o multiclase de baja complejidad, mas que en tareas generativas o de razonamiento complejo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (derivada de MiniLM-L12-H384-uncased, 12 capas, dimension oculta 384) |
| Parametros totales | 20M (segun el nombre del modelo; no se detalla el desglose) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | q4 y f32 (segun tags del repositorio) |
| Idiomas soportados | No disponibles (tag de idioma: en) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (repositorio de 0,1 GB; no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

Ripper-20M parte de microsoft/MiniLM-L12-H384-uncased, un encoder transformer de 12 capas con dimension oculta 384 y atencion completa, conocido por su destilacion para tareas de comprension del lenguaje. El modelo se presenta como un "decision model" afinado sobre esa base, lo que sugiere un entrenamiento supervisado orientado a clasificacion o toma de decisiones discretas, aunque no se documenta el dataset, el numero de tokens de entrenamiento ni si hubo tecnicas de alineacion como RLHF o DPO.

La innovacion tecnica destacable es su orientacion a inferencia en CPU con cuantizacion q4, lo que reduce el peso del modelo a decenas de megabytes y permite despliegues en dispositivos sin acelerador. No se dispone de informacion sobre tecnicas adicionales como decodificacion especulativa, atencion lineal o arquitecturas hibridas; el tag "custom-architecture" sugiere modificaciones propias de ArkForge, pero no se detallan.

## Capacidades

- Clasificacion y toma de decisiones discretas (segun la denominacion "decision model").
- Inferencia en CPU con cuantizacion q4 y f32.
- Procesamiento de texto en ingles (unico idioma indicado en los tags).
- No se documenta soporte de generacion de texto libre, razonamiento multi-paso, codigo, matematicas ni vision.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes.
- No se documenta modo de razonamiento (thinking) ni capacidades multimodales.

## Casos de uso

- Clasificacion de tickets de soporte en el borde: al ser un encoder de 20M con cuantizacion q4, puede ejecutarse en CPU para etiquetar rapidamente categorias de incidencias sin depender de GPU.
- Filtrado previo en pipelines de datos: su baja huella (repositorio de 0,1 GB) permite usarlo como primera etapa de criba para descartar o priorizar documentos antes de pasar a modelos mayores.
- Moderacion de contenido en dispositivos locales: la inferencia en CPU con f32 o q4 facilita desplegarlo en portatiles o servidores sin acelerador para decisiones binarias de aceptacion o rechazo.
- Enrutamiento de consultas en sistemas RAG: puede actuar como clasificador que decide a que indice o herramienta enviar una consulta, aprovechando su baja latencia.
- Deteccion de intencion en asistentes conversacionales: al ser un encoder afinado, es adecuado para mapear utterances a intenciones predefinidas en tiempo real.
- Clasificacion de sentimiento o toxicidad en entornos con recursos limitados: su tamano permite integrarlo en funciones serverless o contenedores pequenos con arranque rapido.
- Etiquetado automatico en procesos de anotacion: puede preetiquetar grandes volumenes de texto en ingles para revision humana posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica para inferencia en CPU; en GPU, un modelo de 20M en f32 ocupa aproximadamente 80 MB de pesos, y en q4 alrededor de 10-20 MB (estimacion basada en el tamano, no en datos oficiales).
- GPU recomendadas: no se especifican; por su tamano cabe en cualquier GPU consumer, incluida una GTX 1650 o superior, aunque el diseno apunta a CPU.
- Cabe en consumer GPU: si, en practicamente cualquier GPU consumer y tambien en CPU.
- Opciones de despliegue: no se documentan frameworks concretos (vLLM, llama.cpp, Ollama, TGI); el tag "cpu" y la cuantizacion q4 sugieren ejecucion via runtime propio o librerias de inferencia ligeras.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ripper-20M | 20M | No disponible | Apache 2.0 | Gated en Hugging Face | Encoder de decision, CPU, q4/f32 |
| microsoft/MiniLM-L12-H384-uncased | ~33M | 512 tokens (modelo base) | Apache 2.0 | Publico | Modelo base del que deriva |
| DistilBERT-base-uncased | ~66M | 512 tokens | Apache 2.0 | Publico | Encoder similar para clasificacion |
| TinyBERT | ~14,5M | 512 tokens | Apache 2.0 | Publico | Alternativa ultraligera para CPU |

La comparativa se basa en el modelo base declarado y en alternativas conocidas de la misma categoria (encoders ligeros para clasificacion); no hay datos de rendimiento de Ripper-20M para comparar numericamente.

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de la descarga, lo que puede complicar la automatizacion en CI/CD.
- Informacion publica muy escasa: no hay model card detallada, benchmarks ni documentacion de entrenamiento, lo que dificulta evaluar su calidad real.
- Idioma: solo se indica ingles en los tags; no hay garantia de buen rendimiento en castellano u otros idiomas.
- Riesgo de alucinacion: al ser un encoder de decision, no genera texto libre, pero sus clasificaciones pueden ser erroneas en dominios fuera de su distribucion de entrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero el acceso gated puede imponer condiciones adicionales que deben revisarse.
- Contexto: no se especifica la longitud maxima de entrada; el modelo base MiniLM soporta 512 tokens, pero no se confirma para Ripper-20M.
- Caveat para produccion: la falta de benchmarks y de documentacion de cuantizacion q4 (precision real, impacto en accuracy) hace recomendable una evaluacion propia antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/ArkForge/Ripper-20M
- Modelo base: https://huggingface.co/microsoft/MiniLM-L12-H384-uncased
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
