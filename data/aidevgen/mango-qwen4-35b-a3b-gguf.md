# aidevgen/Mango-Qwen4-35B-A3B-GGUF

## Resumen
Mango-Qwen4-35B-A3B-GGUF es una cuantizacion en formato GGUF publicada por aidevgen sobre el modelo base Qwen/Qwen4-35B-A3B, con arquitectura MoE (el nombre indica 35B parametros totales y A3B, es decir, 3B parametros activos; el autor matiza que el recuento de parametros no esta verificado). El objetivo del proyecto es ofrecer una version optimizada para inferencia local, especialmente en CPU, mediante mezcla de precision (mixed-precision) y perfiles de velocidad/calidad configurables.

Se distribuye como unificacion de pesos GGUF listos para llama.cpp, ik_llama.cpp y el motor propio aidevgen engine (v1.2.7), con soporte para ejecucion hibrida CPU/GPU y seleccion de contexto desde 8k hasta 1m de tokens. El repo ocupa 35.8 GB y acumula unas 7.320 descargas desde su publicacion el 15 de diciembre de 2026.

Su relevancia ahora radica en que es el "default shipped" del autor para inferencia en CPU: un MoE grande de 35B totales con solo 3B activos permite velocidad practica en hardware cotidiano, y los perfiles predefinidos (exact, balanced, fast, turbo) permiten ajustar calidad frente a latencia sin reentrenar ni recuantizar manualmente. La model card recuerda que las cifras publicadas se midieron antes de v1.2.5 y que, desde esa version, la memoria de chat usa 4 bits en la mayoria de perfiles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen/Qwen4-35B-A3B); detalles internos no disponibles en la model card |
| Parametros totales | 35B nominal segun nombre del modelo (recuento no verificado) |
| Parametros activos | 3B nominal (A3B); no verificado |
| Longitud de contexto | Hasta 1M tokens en el launcher (8k, 16k, 32k, 64k, 128k, 1m o auto), sujeto a memoria disponible |
| Tipos de cuantizacion | GGUF con mezcla de precision (mixed-precision); cuantizacion de memoria de chat a 4 bits por defecto en la mayoria de perfiles (16 bits via --chat-bits 16 o -ctk f16 -ctv f16) |
| Idiomas soportados | Ingles |
| Licencia | aidevgen-community-license-1.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo subyacente es Qwen/Qwen4-35B-A3B, una arquitectura Mixture-of-Experts de aproximadamente 35.000 millones de parametros totales con cerca de 3.000 millones activos por token, lo que reduce drasticamente el coste de inferencia frente a un modelo denso del mismo tamano. La model card de este repo no documenta los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, fases de SFT, RLHF o DPO): esa informacion no esta disponible en la fuente consultada.

La aportacion de aidevgen consiste en un proceso propio de cuantizacion GGUF con mezcla de precision, orientado a ejecucion en CPU y en configuraciones hibridas CPU/GPU. Se ofrecen perfiles predefinidos que ajustan la precision de los pesos y de la memoria KV: `exact` (salida del modelo sin cambios), `exact_fast`, `high`, `balanced` (recomendado), `fast`, `faster`, `turbo` y `turbo_plus` (experimentales). Tambien existe un hermano no censurado, Durian-Qwen4-35B-A3B-Uncensored-GGUF, construido con el mismo procedimiento, y el autor menciona un build interno llamado `dense_mixB`.

## Capacidades
- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Razonamiento, codigo, matematicas y tareas de conocimiento general: no documentado en la model card, pero asumible en un modelo base tipo Qwen4 de 35B; no hay evaluaciones publicadas en la informacion disponible.
- Soporte de tool calling / function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado; depende del modelo base y de la plantilla de chat que aplica el motor.
- Capacidades multilingues: limitadas al ingles segun el campo language.
- Capacidad especial: inferencia en CPU con perfiles de velocidad ajustables, ejecucion hibrida CPU/GPU, soporte de ventanas de contexto largas (hasta 1M) y modo de cuantizacion de memoria de chat seleccionable (4 bits por defecto, 16 bits bajo demanda).
- Disponible tambien en variante "censored" (comportamiento de seguridad estandar, esta ficha) y "uncensored" (Durian).

## Casos de uso
- Asistentes conversacionales locales en CPU: el modelo puede ejecutarse sin GPU con perfiles `balanced`, `fast` o `faster`; los 3B parametros activos permiten tasas de generacion practicas mientras el contexto se ajusta con `--context` (de 8k a 1m). Adecuado para estaciones de trabajo sin acelerador.
- Chatbot de atencion al cliente autohospedado: la ventana de contexto configurable permite mantener hilos largos (hasta 128k o mas) sin salir a servicios en la nube, cumpliendo requisitos de confidencialidad.
- Generacion y revision de codigo local: como punto de partida, un 35B-A3B MoE suele cubrir tareas de syntactica y explicacion de codigo; el despliegue via llama-server permite integrarlo con editores o extensiones que hablan protocolo compatible OpenAI.
- Resumen y analisis de documentos extensos: con contexto de hasta 128k o 1m, se pueden procesar informes largos o contratos en una sola pasada, dejando el resto de la memoria al sistema segun la RAM disponible.
- Prototipado rapido de aplicaciones tipo chat: el launcher expone un servidor web en `http://127.0.0.1:8080` (o el siguiente puerto libre hasta 8089), lo que facilita demos internas sin escribir infraestructura.
- Benchmarking de hardware y planificacion de compras: la opcion `aidevgen --model mango --benchmark` mide velocidad real en la maquina del usuario y genera `aidevgen-benchmark.txt`, util para decidir si conviene pasar a un perfil `hybrid` o `gpu`.
- Evaluacion de cuantizaciones mixtas en investigacion: el repo sirve como referencia para comparar el impacto de los perfiles (`exact` frente a `balanced`/`turbo`) sobre calidad y throughput en el mismo MoE.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K ni tasas de generacion concretas; solo advierte de que las cifras mencionadas en el texto se midieron antes de la version v1.2.5 y que los perfiles `fast`/`faster` han pasado pruebas cortas pero no la prueba completa de precision.

## Requisitos de hardware
- Espacio en disco: aproximadamente 34-35,8 GB (el launcher descarga unos 34 GB en el primer arranque).
- VRAM: no disponible en la model card. Depende del perfil y de la precision de pesos y memoria KV; el texto indica que el modelo no necesita caber completamente en memoria (el tamano de memoria determina la velocidad, no la posibilidad de ejecucion).
- GPU: el motor usa NVIDIA via CUDA y otras tarjetas con memoria propia via Vulkan de forma automatica cuando resulta beneficioso. Desde v1.2.7 admite tambien AMD ROCm, Intel SYCL, Intel OpenVINO, OpenCL y Apple Metal, aunque el autor advierte que ninguna de estas ultimas combinaciones se ha probado en hardware real.
- En tarjeta grafica "consumer": no hay datos especificos de RTX 4090 u otras; en `--where hybrid` la GPU actua como memoria rapida delante de la RAM del sistema.
- Opciones de despliegue: aidevgen engine v1.2.7 (Windows x64, Linux x64; paquetes PREVIEW para Windows ARM, Linux ARM, macOS y Android), llama.cpp (`llama-server` con `-ctk f16 -ctv f16` para precision de 16 bits en la memoria de chat) e ik_llama.cpp.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El autor remite a medir en la propia maquina con `aidevgen --model mango --benchmark`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Mango-Qwen4-35B-A3B-GGUF (este) | 35B totales / 3B activos (nominal, no verificado) | hasta 1M (configurable) | aidevgen-community-license-1.0 | GGUF | Perfiles CPU/mixto; default del autor; ingle |
| Durian-Qwen4-35B-A3B-Uncensored-GGUF | 35B / 3B (nominal) | no disponible | no disponible | GGUF | Variante no censurada del mismo proceso |
| Qwen/Qwen4-35B-A3B | 35B / 3B (nominal) | no disponible | no disponible en esta fuente | pesos originales | Modelo base |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | No hay datos en la informacion proporcionada |

## Limitaciones y advertencias
- El recuento de parametros esta marcado como "sin verificar" por la propia plataforma; no se deben inferir tamanos de pesos ni VRAM a partir del nombre.
- Solo se declara soporte para ingles; el rendimiento en castellano u otros idiomas no esta documentado y puede degradarse.
- No hay resultados de benchmarks publicados: cualquier afirmacion sobre calidad relativa frente a otros modelos carece de respaldo en esta fuente.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- La licencia aidevgen-community-license-1.0 es una licencia propia ("other"), con condiciones que no se detallan en la model card; antes de uso comercial hay que revisar el archivo LICENSE.
- La cuantizacion de la memoria de chat a 4 bits por defecto puede alterar la formulacion de las respuestas; para salidas deterministas o de precision se recomienda `--chat-bits 16` o `-ctk f16 -ctv f16`.
- Los perfiles `turbo` y `turbo_plus` son experimentales y los perfiles `fast`/`faster` no han pasado la prueba completa de precision.
- Las bibliotecas ROCm, SYCL, OpenVINO, OpenCL y Metal aparecen como "untested card type": no se han probado en dispositivo real, y el fallo al iniciar en tarjeta cae de vuelta a CPU.
- Existe una variante "uncensored" (Durian) con comportamiento de seguridad modificado; no debe confundirse con este modelo.
- Las cifras de rendimiento citadas en la model card se midieron antes de v1.2.5 y pueden no reflejar el comportamiento actual.

## Enlaces
- Hugging Face: https://huggingface.co/aidevgen/Mango-Qwen4-35B-A3B-GGUF
- Repo del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante no censurada (Durian): https://huggingface.co/aidevgen/Durian-Qwen4-35B-A3B-Uncensored-GGUF
- Releases del motor: https://github.com/aiddevgen-dev/aidevgen-engine/releases/latest
- Documentacion de uso (perfiles y tipos de tarjeta): https://github.com/aiddevgen-dev/aidevgen-engine/blob/main/docs/usage.md
- Seleccion de perfil: https://github.com/aiddevgen-dev/aidevgen-engine/blob/main/docs/usage.md#pick-a-profile
- Otras tarjetas (v1.2.7): https://github.com/aiddevgen-dev/aidevgen-engine/blob/main/docs/usage.md#other-card-types-v127
- Sitio del autor: https://aidevgen.org
