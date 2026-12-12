# aiguancez/Qwen4-35B-A3B-UD-Q6_K_XL-1M

## Resumen

Qwen4-35B-A3B-UD-Q6_K_XL-1M es una cuantizacion comunitaria del modelo Qwen4-35B-A3B de Qwen (equipo de Alibaba), publicada por el usuario aiguancez. Se trata de una version "uncensored" (sin los filtros de seguridad del modelo original) empaquetada en formato Basalt, un motor de inferencia alternativo que combina cuantizacion NVFP4 para las capas de expertos con Q8_0 para las capas densas, embeddings y PLE. El paquete resultante ocupa 42,56 GiB y conserva tanto la torre de vision Qwen3-VL como la capa borrador MTP para decodificacion especulativa.

La caracteristica mas destacada es su ventana de contexto de 1.048.576 tokens (1M), con un presupuesto de razonamiento de hasta 131.072 tokens y una salida maxima de 262.144 tokens. El modelo base es un MoE de 35B parametros totales con 3B activos (segun la nomenclatura A3B), lo que lo situa en la categoria de modelos eficientes en inferencia pese a su tamano total. La cuantizacion agresiva de los expertos a NVFP4 reduce drasticamente el peso en disco y VRAM frente al original en BF16 (105,8 GiB).

La relevancia actual de esta ficha radica en que ejemplifica el ecosistema de cuantizaciones comunitarias de alta compresion para contextos extremos, con requisitos de motor muy especificos (Basalt main branch, PR #1242 o posterior) y una licencia de investigacion que limita el uso comercial. Es una pieza tecnica interesante para investigadores que necesiten probar modelos de contexto largo en hardware de consumo, pero con caveats importantes de licencia y de soporte de herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (base Qwen4-35B-A3B) con torre de vision Qwen3-VL y capa borrador MTP |
| Parametros totales | 35B (modelo base) |
| Parametros activos | 3B (modelo base, nomenclatura A3B) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | Expertos NVFP4 (type 40, escala FP32 por experto) + capas densas/embeddings/PLE en Q8_0 |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | qwen-research (licencia de investigacion, no comercial) |
| Formato de pesos | Basalt single-file (.basalt), 16 secciones, 42,56 GiB |
| Tamano del repositorio | 45,7 GB |
| Presupuesto de razonamiento | Hasta 131.072 tokens |
| Salida maxima | 262.144 tokens |
| Motor requerido | Basalt main branch (posterior a PR #1242), compilado con `-DBASALT_MODELS=qwen4exp` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura Mixture-of-Experts (MoE) de 35B parametros totales y 3B activos por token, lo que permite un throughput alto con un coste computacional por token relativamente bajo. La version aqui descrita anade dos componentes: una torre de vision basada en Qwen3-VL (activable mediante la configuracion `vision`) y una capa borrador MTP (Multi-Token Prediction) que actua como modelo draft para decodificacion especulativa, activable con la opcion `spec` del motor Basalt. El paquete conserva la estructura "hc8" del original.

El proceso de cuantizacion parte de los pesos BF16 del modelo uncensored de OpenUncensored (105,8 GiB, 33 shards safetensors), sin pasar por GGUF ni FP8 intermedios. Se aplica el conversor oficial de Basalt con los flags `--nvfp4 --dense-q8-0 --stream-shards --workers 8`, generando un unico fichero `.basalt` de 42,56 GiB. No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre si hubo RLHF o DPO en su construccion; la model card solo documenta el proceso de cuantizacion y empaquetado, no el entrenamiento original. La innovacion tecnica principal es la combinacion de NVFP4 para expertos (con escala FP32 por experto) y Q8_0 para capas densas, que permite reducir el peso a menos de la mitad del BF16 manteniendo la torre de vision y el MTP.

## Capacidades

- Generacion de texto y razonamiento de contexto largo: ventana de 1M tokens con presupuesto de razonamiento configurable de hasta 131.072 tokens.
- Capacidades multimodales: torre de vision Qwen3-VL integrada, activable mediante configuracion.
- Decodificacion especulativa: capa MTP incluida en el paquete para acelerar la generacion.
- Soporte multilingue limitado a chino e ingles (segun los tags del modelo).
- Modo "uncensored": el modelo ha sido sometido a un proceso de eliminacion de filtros de seguridad, lo que implica que no rechaza peticiones que el modelo original si bloquearia.
- No se dispone de informacion sobre soporte de tool calling o function calling en la model card proporcionada.
- No se dispone de informacion sobre capacidades de agente o razonamiento multi-paso mas alla del modo de razonamiento extendido.
- Capacidad de procesar prompts de casi 1M tokens (verificado con una prueba de 977.091 tokens con 16/16 aciertos en una tarea de aguja en pajar).

## Casos de uso

- Analisis de documentos extensos: el modelo puede procesar prompts de casi 1M tokens, lo que permite introducir libros completos, expedientes o bases de codigo extensas en una sola llamada sin fragmentacion. Adecuado para investigacion documental y sintesis de corpus largos.
- Investigacion sobre seguridad y alineacion: al ser una version uncensored, sirve para estudiar el comportamiento de modelos sin filtros, comparar respuestas con el modelo original y analizar sesgos y riesgos. Uso exclusivamente en entornos de investigacion controlados.
- Procesamiento de vision combinado con texto largo: la torre Qwen3-VL permite analizar imagenes junto con contexto textual extenso, util para revision de documentos escaneados con mucho texto asociado.
- Pruebas de rendimiento de motores de inferencia: el paquete Basalt con NVFP4 y Q8_0 es un banco de pruebas para evaluar throughput y latencia de cuantizaciones agresivas en contextos de 512K a 1M tokens.
- Generacion de codigo y analisis de repositorios: con 1M de contexto se puede cargar un repositorio mediano y pedir analisis, refactorizaciones o explicaciones, siempre que el caso de uso respete la licencia de investigacion.
- Experimentacion con decodificacion especulativa: la capa MTP integrada permite medir el impacto de la decodificacion especulativa en latencia y throughput en hardware de consumo.
- Traduccion chino-ingles de documentos largos: el modelo soporta ambos idiomas y contexto extendido, adecuado para traduccion de corpus tecnicos o legales de gran tamano.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Sin embargo, si documenta mediciones de rendimiento de inferencia en hardware concreto (RTX 5090 D 24G + RTX 5060 Ti 16G en modo peer, `kv=int8`, `expert-cache=auto`, `--no-prompt-split`):

| Contexto | Lectura (tok/s) | Decodificacion en profundidad (tok/s) | Decodificacion en texto corto (tok/s) | Tiempo de carga (s) |
|---|---|---|---|---|
| 512K | 14.098 | 103,2 | 272,0 | 28,7 |
| 768K | 11.757 | 73,9 | 272,8 | 28,7 |
| 1M | 9.829 | 99,9 | 184,2 | 48,7 |

Prueba de aguja en pajar a 1M: 16/16 aciertos con un prompt de 977.091 tokens, lectura de 10.051 tok/s y decodificacion de 98,4 tok/s.

No se han publicado resultados de benchmarks de calidad (razonamiento, codigo, matematicas) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el paquete pesa 42,56 GiB, por lo que en modo single-GPU requiere al menos 48 GB de VRAM para cargar los pesos, mas el espacio para KV cache (que con `kv=int8` y contexto de 1M es considerable). En modo multi-GPU peer se reparte entre las GPUs disponibles.
- Configuracion probada por el autor: RTX 5090 D 24G + RTX 5060 Ti 16G en modo peer (40 GB combinados), con `kv=int8`, `expert-cache=auto` y `--no-prompt-split`. Funciona, pero con limitaciones de contexto si se reduce la VRAM.
- GPU recomendadas: para contexto completo de 1M se recomienda un minimo de 48 GB de VRAM (A6000, A100 80GB, H100, o combinaciones multi-GPU de consumo). Para contextos reducidos (por ejemplo, 128K-256K) podria caber en una RTX 5090 de 32 GB o similar, aunque no se documenta oficialmente.
- Cabe en GPU de consumo: si, en configuracion multi-GPU (el autor lo demuestra con dos tarjetas de consumo). En single-GPU de consumo de 24 GB no cabe el paquete completo.
- Opciones de despliegue: exclusivamente Basalt main branch (posterior a PR #1242) compilado con `-DBASALT_MODELS=qwen4exp`. No es compatible con vLLM, llama.cpp, Ollama ni TGI en el momento de la publicacion.
- Latencia y throughput: segun las mediciones del autor, 272 tok/s en decodificacion de texto corto a 512K-768K, y 184 tok/s a 1M. La lectura de prompts largos ronda los 10.000-14.000 tok/s.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de calidad para comparar directamente. A continuacion se comparan caracteristicas estructurales con alternativas de la misma categoria (MoE de ~30-40B con contexto largo y cuantizacion comunitaria):

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-UD-Q6_K_XL-1M (este) | 35B totales / 3B activos | 1M | NVFP4 + Q8_0 | qwen-research | Basalt |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | BF16 | qwen-research | safetensors |
| Qwen4-35B-A3B-Uncensored (OpenUncensored) | 35B totales / 3B activos | no disponible | BF16 | no disponible | safetensors |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la informacion proporcionada; los datos de rendimiento de calidad no estan publicados.

## Limitaciones y advertencias

- Licencia qwen-research: restringe el uso a investigacion y excluye el uso comercial. Cualquier despliegue en produccion requiere revisar los terminos de la licencia de Qwen.
- Modelo uncensored: se han eliminado los filtros de seguridad, por lo que puede generar contenido danino, ilegal o sesgado. No apto para aplicaciones de cara al publico sin moderacion adicional.
- Idiomas limitados a chino e ingles: no se garantiza un rendimiento adecuado en castellano ni en otros idiomas.
- Requiere un motor muy especifico (Basalt main branch con flag de compilacion concreto): no funciona en las herramientas estandar del ecosistema (vLLM, llama.cpp, Ollama, TGI), lo que limita su integracion y soporte.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni de tasas de alucinacion; en contextos de 1M tokens el riesgo de perder informacion intermedia es real pese a la prueba de aguja superada.
- Cuantizacion agresiva: NVFP4 en expertos puede degradar la calidad frente al BF16 original; no se documenta la perdida de calidad respecto al modelo base.
- Hardware exigente: 42,56 GiB de pesos mas KV cache hacen que el contexto completo de 1M sea inviable en GPUs de consumo individuales.
- Sin soporte documentado de tool calling ni de agentes: no se recomienda para pipelines que dependan de function calling sin validacion previa.
- Comunidad: 242 descargas y 0 likes en el momento de la consulta; soporte y mantenimiento no garantizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aiguancez/Qwen4-35B-A3B-UD-Q6_K_XL-1M
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version uncensored BF16 de OpenUncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Repositorio del motor Basalt: https://github.com/jesdga95/basalt
- No se dispone de enlaces a papers, blogs o demos adicionales en la informacion proporcionada.
