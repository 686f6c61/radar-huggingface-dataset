# Andikaasaputraa/viwan-27b-q4-k-m

## Resumen

VIWAN 1 - 27B es un modelo de lenguaje y vision de 27.320 millones de parametros (27,32 B) desarrollado por el usuario Andikaasaputraa, publicado en Hugging Face bajo licencia Apache 2.0. Se distribuye en este repositorio unicamente como archivo GGUF cuantizado en Q4_K_M (17 GB), pensado para inferencia local mediante llama.cpp u Ollama, y esta disenado para dar respuestas directas y estructuradas en programacion, analisis tecnico, escritura y conversacion, con soporte declarado de indonesio e ingles.

La arquitectura es un transformer denso hibrido con identificador interno "viwan": 64 capas de texto, de las cuales 16 son de atencion completa y 48 de atencion lineal, con un tamano oculto de 5.120, MLP de 17.408 y un vocabulario de 248.320 tokens. Incorpora una torre de vision de 27 capas y una cabeza MTP (multi-token prediction) de una capa, lo que sugiere decodificacion especulativa. La ventana de contexto declarada es de 262.144 tokens (256K), con un coste de cache KV de solo 64 KiB por token gracias a que unicamente las 16 capas de atencion completa almacenan KV.

El modelo resulta relevante por su combinacion de contexto muy largo, capacidades multimodales (texto e imagenes), tool calling y modo de razonamiento, todo ello en un tamano que puede ejecutarse en una GPU de consumo de 24 GB en cuantizacion Q4_K_M. No obstante, la model card incluye cifras de benchmark excepcionalmente altas (SWE-bench Verified 77,2, GPQA Diamond 87,8, MMMU 82,9) que no van acompanadas de metodologia verificable, por lo que deben tratarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso hibrido (16 capas de atencion completa + 48 de atencion lineal), con torre de vision y cabeza MTP; identificador "viwan" |
| Parametros totales | 27.320.697.856 (27,32 B) |
| Parametros activos | No aplica (modelo denso, todos los parametros activos por token) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | Q4_K_M (17 GB, por defecto), Q8_0 (30 GB), BF16 (56 GB); tag por defecto de Ollama 18-19 GB |
| Idiomas soportados | Indonesio e ingles (segun la model card); no se detallan mas idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors reportado en metadatos del repo, con 27,32 B de parametros) |

## Arquitectura y entrenamiento

La arquitectura combina atencion completa y atencion lineal en una proporcion 16/48 sobre 64 capas de texto, con tamano oculto de 5.120 y MLP de 17.408. Las capas de atencion completa usan 24 cabezas de consulta y 4 de clave/valor (GQA) con dimension de cabeza 256; las lineales usan 16 cabezas de clave y 48 de valor con dimension 128 y kernel de convolucion 4. Esta hibridacion reduce el coste de cache KV a 64 KiB por token, lo que hace viable el contexto de 256K con unos 16 GiB de cache KV en su maxima extension. La cabeza MTP de una capa apunta a decodificacion especulativa para acelerar la generacion.

El modelo integra una torre de vision con tamano oculto 1.152, 27 capas, 16 cabezas y salida de 5.120 dimensiones, alineada con el espacio de embeddings del texto. La model card no proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste por preferencias. Tampoco se detalla el proceso de alineacion ni la procedencia de los datos multimodales, por lo que estos aspectos deben considerarse no disponibles.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 256K tokens.
- Razonamiento paso a paso mediante modo de pensamiento (etiquetas think).
- Programacion: generacion de codigo, resolucion de problemas tecnicos y tareas de ingenieria de software.
- Matematicas: resolucion de problemas aritmeticos y de competicion segun los benchmarks declarados.
- Vision: comprension de imagenes, OCR, analisis de documentos, graficos y video (la model card incluye benchmarks de video como VideoMMMU y MVBench).
- Tool calling / function calling para integracion con herramientas externas.
- Capacidades de agente y razonamiento multi-paso (benchmarks Claw-Eval, AndroidWorld, Terminal-Bench).
- Multilingue limitado a indonesio e ingles segun la model card.
- Modo de honestidad declarado: el modelo indica cuando no sabe algo o cuando una premisa es incorrecta.

## Casos de uso

- Asistencia de programacion en local: con 27 B en Q4_K_M cabe en una RTX 4090 de 24 GB y permite autocompletado, refactorizacion y explicacion de codigo sin enviar datos a la nube, gracias a su soporte de tool calling y su ventana de 256K para proyectos grandes.
- Analisis de repositorios completos: la ventana de 256K tokens permite cargar varios archivos o un repositorio mediano en una sola pasada para tareas de revision, busqueda de bugs y generacion de tests.
- Atencion al cliente automatizada en indonesio e ingles: el modelo gestiona conversaciones multi-turno con contexto largo y puede conectarse a APIs mediante function calling para consultar pedidos o estados de cuenta.
- Procesamiento de documentos escaneados: la torre de vision y las capacidades OCR declaradas (OCRBench 89,4, CC-OCR 81,2) permiten extraer texto estructurado de facturas, formularios e imagenes.
- Agentes autonomos de escritorio o web: los benchmarks AndroidWorld y Terminal-Bench sugieren uso en automatizacion de tareas multi-paso con herramientas, adecuado para pipelines de agentes que requieran razonamiento y ejecucion.
- Analisis de imagenes medicas o tecnicas en entornos con requisitos de privacidad: al ejecutarse localmente con licencia Apache 2.0, puede desplegarse en infraestructura propia sin dependencia de proveedores externos.
- Generacion de codigo en produccion con CI/CD: su soporte de tool calling y su rendimiento declarado en SWE-bench permiten integrarlo en pipelines de revision automatica de pull requests y generacion de parches.

## Benchmarks y rendimiento

Los siguientes resultados los declara el autor en la model card, medidos sobre los pesos completos (no sobre la cuantizacion Q4_K_M). No se aporta metodologia, version de evaluacion ni comparacion con modelos de referencia, por lo que deben interpretarse con cautela.

| Benchmark | Puntuacion |
|---|---|
| SWE-bench Verified | 77,2 |
| SWE-bench Pro | 53,5 |
| SWE-bench Multilingual | 71,3 |
| Terminal-Bench 2.0 | 59,3 |
| MMLU-Pro | 86,2 |
| MMLU-Redux | 93,5 |
| SuperGPQA | 66,0 |
| C-Eval | 91,4 |
| GPQA Diamond | 87,8 |
| HLE | 24,0 |
| LiveCodeBench v6 | 83,9 |
| AIME26 | 94,1 |
| HMMT Feb 25 | 93,8 |
| MMMU | 82,9 |
| MMMU-Pro | 75,8 |
| MathVista mini | 87,4 |
| OCRBench | 89,4 |
| VideoMMMU | 84,4 |
| AndroidWorld | 70,3 |
| WebBench (Elo) | 1487 |

Las suites propias del autor (identidad, multilingue, GSM8K, MATH, AIME, velocidad) figuran como "coming soon" y no estan disponibles.

## Requisitos de hardware

- VRAM minima para contexto corto (~4K tokens): aproximadamente 20 GB, lo que en la practica exige una GPU de 24 GB.
- VRAM para contexto completo de 256K: aproximadamente 35 GB, hasta 37 GB con el archivo de tag por defecto de 18-19 GB.
- RAM en modo solo CPU para contexto corto: aproximadamente 21 GB.
- Cache KV: 64 KiB por token; 256 MiB a 4K, 2 GiB a 32K y 16 GiB a 256K.
- GPU de consumo: cabe en RTX 4090 (24 GB) y RTX 3090 (24 GB) en Q4_K_M con contexto corto; para contexto largo se requiere A100 40/80 GB, H100 o similar.
- Opciones de despliegue: Ollama (tag `NJIR/viwan:latest`), llama.cpp y cualquier runtime compatible con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput: no disponibles; la model card indica que las mediciones de velocidad estan pendientes.

## Comparativa con modelos similares

No se dispone de datos verificables de modelos comparables en la informacion proporcionada, ya que la model card no incluye comparaciones directas ni se especifican modelos de referencia. Por categoria (modelo denso de ~27 B con vision y contexto largo), podrian considerarse alternativas como Gemma 3 27B o Qwen2.5-VL 32B, pero no se dispone de resultados medidos de VIWAN 1 - 27B frente a ellos en condiciones equivalentes.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| VIWAN 1 - 27B | 27,32 B (denso) | 256K | Apache 2.0 | GGUF en Hugging Face, Ollama |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Las cifras de benchmark declaradas son excepcionalmente altas y no van acompanadas de metodologia, scripts de evaluacion ni comparaciones verificables; deben tratarse como no confirmadas hasta su replicacion independiente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que impide validar el comportamiento real del modelo por parte de la comunidad.
- La model card no documenta datos de entrenamiento, proceso de alineacion (RLHF/DPO) ni evaluaciones de sesgo, por lo que se desconocen los sesgos conocidos.
- Riesgo de alucinacion no cuantificado; el modo de honestidad declarado no sustituye a una validacion externa.
- Soporte multilingue limitado a indonesio e ingles segun la model card; el rendimiento en castellano no esta documentado.
- Aunque la licencia es Apache 2.0, la procedencia de los datos de entrenamiento y de los pesos no esta documentada, lo que puede plantear riesgos de cumplimiento en produccion.
- El contexto de 256K exige aproximadamente 35-37 GB de VRAM, fuera del alcance de GPUs de consumo.
- El modelo se distribuye unicamente en GGUF Q4_K_M en este repositorio; las cuantizaciones Q8_0 y BF16 se mencionan pero no se confirma su presencia en el repo.
- No hay informacion sobre latencia, throughput ni estabilidad en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Andikaasaputraa/viwan-27b-q4-k-m
- Tag de Ollama: `NJIR/viwan:latest` (referenciado en la model card)
- Paper, blog, repositorio de codigo o demo: no disponibles en la informacion proporcionada.
