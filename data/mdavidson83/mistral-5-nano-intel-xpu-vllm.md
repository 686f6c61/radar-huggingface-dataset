# mdavidson83/Mistral-5-Nano-Intel-XPU-vLLM

## Resumen
Mistral-5-Nano-Intel-XPU-vLLM es un paquete de despliegue publicado por el usuario mdavidson83 que empaqueta el checkpoint completo del modelo Mistral AI NemoChonk Nano 95B A7B Preview junto con un lanzador y parches de compatibilidad para ejecutarlo en cuatro GPU Intel Arc Pro B60 mediante vLLM con backend XPU. El modelo base es un transformer de mezcla de expertos (MoE) multimodal con 95,2 mil millones de parametros totales y 6,7 mil millones activos por token, entrenado por Mistral AI y distribuido bajo la Mistral 5 Ecosystem Open Weight License.

El repositorio incluye los cuatro shards safetensors originales (63,33 GB en total), `consolidated.safetensors.index.json`, `params.json`, `tekken.json` y la licencia, con pesos identicos byte a byte a la publicacion de Mistral. Los cambios XPU se aplican en tiempo de ejecucion sobre vLLM, de modo que el valor anadido del repositorio es la receta de despliegue: configuracion de tensor parallelism a cuatro vias, perfil de grafo con decodificacion especulativa MTP (multi-token prediction) de tres tokens y contexto servido de 524.288 tokens sobre los 1.048.576 posiciones del checkpoint.

Es relevante ahora porque demuestra que un modelo MoE de casi 100 mil millones de parametros con ventana de contexto de medio millon de tokens y entrada de imagen puede servirse en hardware Intel de 96 GB agregados (4 x 24 GB), alcanzando 57,50 tokens/s de decodificacion en una unica peticion. La actualizacion del 25 de diciembre de 2026 sustituye el all-gather de logits por un argmax local en los borradores MTP, reduciendo el trafico por fila de 262.144 bytes a 8 bytes por GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE); 512 expertos enrutados, top 10 por token; incluye estado recurrente FP32 (kernel Gated DeltaProduct) |
| Parametros totales | 95,2 B |
| Parametros activos | 6,7 B por token |
| Longitud de contexto | 1.048.576 posiciones en el checkpoint; 524.288 tokens por peticion en el perfil servido |
| Tipos de cuantizacion | MXFP4 en expertos enrutados, MXFP8 en proyecciones, computo BF16, estado recurrente FP32, KV cache FP8 dispersa |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open Weight License (`mistral-5-ecosystem-open-weight-license`, etiqueta `license: other`) |
| Formato de pesos | safetensors (4 shards, 63,33 GB) con `consolidated.safetensors.index.json`, `params.json` y `tekken.json` |

## Arquitectura y entrenamiento
El modelo base es un transformer con mezcla de expertos de grano fino: 512 expertos enrutados con activacion top 10 por token, lo que da 6,7 B de parametros activos sobre 95,2 B totales. El perfil de precision combina MXFP4 para los expertos enrutados, MXFP8 para las proyecciones, BF16 para el computo y FP32 para el estado recurrente, lo que apunta a una componente de atencion o capa recurrente hibrida; el repositorio menciona explicitamente un kernel nativo Gated DeltaProduct (GDP) para la decodificacion, asi como una KV cache FP8 dispersa. El checkpoint admite hasta 1.048.576 posiciones, aunque el perfil vLLM documentado limita la peticion a 524.288 tokens.

La model card no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO, por lo que esos datos figuran como no disponibles. La innovacion tecnica destacable del despliegue es la decodificacion especulativa con multi-token prediction de tres tokens: se generan borradores y se verifican contra el modelo objetivo, con una tasa de aceptacion medida de 1.208 sobre 3.285 tokens borrador (36,77%) en el perfil actual. La actualizacion del 25 de diciembre introduce argmax local para los borradores MTP voraces, de modo que cada GPU aporta 8 bytes por fila elegible al all-gather en lugar de 262.144 bytes, lo que redujo las rondas de verificacion en 0,223 ms de media. El prefill sigue ejecutandose en modo eager.

## Capacidades
- Generacion de texto multimodal: entrada de texto y hasta una imagen por peticion, salida de texto o llamadas a herramientas.
- Razonamiento de cadena larga con tokens de razonamiento incluidos en el presupuesto de contexto.
- Soporte de tool calling y function calling a traves de API compatible con OpenAI.
- Salida estructurada (structured output) para integracion con esquemas JSON.
- Capacidades de agente y razonamiento multi-paso encadenando herramientas.
- Streaming de tokens.
- Contexto de hasta 524.288 tokens por peticion en el perfil servido, con prefix caching activado.
- Decodificacion especulativa MTP de tres tokens configurable en vLLM.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso
- Analisis de documentos extensos: con 524.288 tokens de contexto en el perfil servido, el modelo puede ingerir manuales tecnicos, expedientes completos o repositorios de codigo enteros en una sola peticion y responder con citas precisas.
- Asistente de codigo con contexto de repositorio: la combinacion de MoE de 6,7 B activos con soporte de tool calling permite generar parches sobre ficheros largos y ejecutar herramientas de compilacion o test dentro de un bucle de agente.
- Procesamiento de imagenes y texto conjunto: capturas de pantalla de errores, diagramas de arquitectura o tablas escaneadas pueden enviarse como imagen junto a la consulta, hasta una imagen por peticion, para diagnosticar y proponer soluciones.
- Atencion al cliente automatizada: dos slots de peticion y prefix caching permiten mantener conversaciones multi-turno con prompts de sistema muy largos sin recalcular el prefijo.
- Razonamiento largo con salida estructurada: para tareas de extraccion sobre corpus grandes, el modo de structured output evita post-procesado de texto libre y el presupuesto de contexto incluye los tokens de razonamiento.
- Evaluacion de politicas de datos privados en infraestructura propia: el perfil no requiere GPU NVIDIA y permite desplegar el modelo en servidores Linux con cuatro aceleradores Intel Arc Pro B60 y 96 GB nominales de VRAM agregada, util para entornos con requisitos de confidencialidad.
- Investigacion sobre decodificacion especulativa MTP: el repositorio publica scripts de verificación y CSV de benchmarks, lo que permite replicar la medicion de tasa de aceptacion de borradores y latencia por ronda en hardware Intel XPU.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor si publica mediciones de throughput de decodificacion en un despliegue de cuatro Intel Arc Pro B60 (96 GB agregados), con tensor parallelism a cuatro vias, MTP de tres tokens, contexto de 524.288 tokens y peticiones sin aciertos de prefix cache:

| Tokens de entrada | Eager (tok/s) | Grafo original (tok/s) | 24 dic (tok/s) | Actual (tok/s) | TTFT mediano actual |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 512 | 14,58 | 52,17 | 54,60 | 55,95 | 0,373 s |
| 8.192 | 13,73 | 53,51 | 60,39 | 60,37 | 4,813 s |
| 32.768 | 13,35 | 53,93 | 57,03 | 56,39 | 20,935 s |
| Todas (nueve) | 13,87 | 53,19 | 57,24 | 57,50 | 4,813 s |

En el perfil actual la decodificacion consume 36,45 ms por ronda y se aceptan 1.208 de 3.285 tokens borrador (36,77%). La medicion agrupada de tres ejecuciones previas del mismo perfil fue de 57,20 tokens/s. Los experimentos controlados de ablacion reportan: kernel nativo GDP, +6,60% de throughput agrupado (de 50,90 a 54,26 tokens/s); activacion fusionada de expertos MXFP4 junto a GDP nativo, TTFT mediano de 5,045 a 4,814 s con 8.192 tokens de entrada y de 21,880 a 20,930 s con 32.768; argmax local, verificacion de 36,665 a 36,442 ms por ronda y throughput de 56,44 a 57,20 tokens/s (+1,34%, dentro de la variacion historica de 4,73%).

## Requisitos de hardware
- VRAM: el checkpoint pesa 63,33 GB; el despliegue de referencia usa 4 x 24 GB Intel Arc Pro B60 (96 GB nominales agregados) con tensor parallelism a cuatro vias. vLLM informa 556.441 tokens de KV compartida en modo grafo con dos slots de peticion; dos peticiones simultaneas de 524.288 tokens exceden esa capacidad.
- GPU recomendadas: el unico perfil probado y documentado son 4 x Intel Arc Pro B60 sobre un unico host Linux x86-64 con driver `xe` y dispositivos `/dev/dri` visibles. Otros modelos XPU, otros recuentos de GPU y otras combinaciones de driver no estan probados.
- GPU de consumo: no disponible; no hay datos de despliegue en GPU consumer NVIDIA o AMD.
- Despliegue: contenedor vLLM XPU con imagen fijada, launcher `run.sh` y parches de compatibilidad incluidos en el repositorio; el argumento `inference: false` indica que no hay soporte de inferencia automatica en Hugging Face. Se expone una API compatible con OpenAI.
- Almacenamiento: al menos 100 GB libres entre los sistemas de ficheros relevantes (63,33 GB del checkpoint, 22,99 GB de la imagen de contenedor y capas de Docker, checkout de codigo y caches de compilacion).
- Software: Linux x86-64, Bash, Docker Engine y Python 3.10+ para los scripts cliente; el contenedor aporta la pila de inferencia.
- Latencia y throughput: TTFT mediano de 0,373 s con 512 tokens de entrada, 4,813 s con 8.192 y 20,935 s con 32.768; decodificacion de 57,50 tokens/s en el perfil actual con una peticion en vuelo.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-5-Nano-Intel-XPU-vLLM (este repo) | 95,2 B | 6,7 B | 524.288 servidos (1.048.576 en checkpoint) | Mistral 5 Ecosystem Open Weight | Hugging Face, pesos safetensors MXFP4/MXFP8 |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2 B | 6,7 B (segun nombre del modelo) | no disponible | no disponible en la fuente | Hugging Face, modelo base original |
| Otras alternativas MoE de tamano comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es frente al checkpoint base de Mistral: los pesos son identicos byte a byte y la diferencia estriba en el empaquetado y en los parches de inferencia XPU.

## Limitaciones y advertencias
- El repositorio es una receta de despliegue de terceros: funciona exclusivamente con el contenedor vLLM XPU fijado y los parches incluidos, no con vLLM estandar.
- Solo esta probado con cuatro Intel Arc Pro B60 y driver `xe`; cualquier otra combinacion de hardware o driver carece de validacion.
- La licencia Mistral 5 Ecosystem Open Weight no es una licencia permisiva de tipo Apache o MIT: revisar `LICENSE.md` antes de cualquier uso comercial o redistribucion.
- Dos peticiones simultaneas cerca del limite de 524.288 tokens no caben en la KV cache medida de 556.441 tokens compartidos; el presupuesto de contexto incluye prompt, razonamiento y respuesta.
- El prefill se ejecuta en modo eager, por lo que la latencia de entrada es alta: 20,935 s para 32.768 tokens.
- Riesgo de alucinacion no cuantificado: no hay evaluaciones de fidelidad, sesgo ni toxicidad publicadas.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingue mas alla del ingles sin validacion propia.
- El perfil de cuantizacion MXFP4/MXFP8 degrada la precision numerica frente a BF16 en los pesos; los resultados pueden diferir de los del checkpoint original sin cuantizar.
- Los datos de rendimiento provienen de una unica peticion en vuelo y sin aciertos de prefix cache, por lo que no representan rendimiento agregado bajo carga concurrente.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/mdavidson83/Mistral-5-Nano-Intel-XPU-vLLM
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: https://huggingface.co/mdavidson83/Mistral-5-Nano-Intel-XPU-vLLM/blob/main/LICENSE.md
- Mediciones actuales (argmax local): https://huggingface.co/mdavidson83/Mistral-5-Nano-Intel-XPU-vLLM/blob/main/benchmark_argmax.csv
- Mediciones del 24 de diciembre: https://huggingface.co/mdavidson83/Mistral-5-Nano-Intel-XPU-vLLM/blob/main/benchmark_optimized.csv
- Mediciones del perfil original: https://huggingface.co/mdavidson83/Mistral-5-Nano-Intel-XPU-vLLM/blob/main/benchmark_results.csv
- Guia de driver cliente Intel: https://dgpu-docs.intel.com/driver/client/overview.html
- Documentacion de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/en/guides/cli
