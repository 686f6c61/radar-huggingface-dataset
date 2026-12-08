# abdulaziz-almalki/Qwen4-35B-A3B-INT4-W4A16-AutoRound

## Resumen

Qwen4-35B-A3B-INT4-W4A16-AutoRound es una cuantizacion INT4 calibrada del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario abdulaziz-almalki. Se trata de un build de pesos de 4 bits con activaciones en 16 bits (W4A16) generado con AutoRound, orientado a servir el modelo en vLLM sobre hardware NVIDIA Ampere o superior con un presupuesto de VRAM reducido: aproximadamente 25 GB de pesos, lo que permite ejecutarlo en una sola GPU de 48 GB o en dos de 24 GB.

El modelo base es un Mixture-of-Experts multimodal (pipeline image-text-to-text) con atencion hibrida que combina mecanismos Gated DeltaNet y QSA, ademas de un modulo MTP (multi-token prediction) para decodificacion especulativa. La innovacion principal de este build es que solo cuantiza los expertos enrutados (40 capas x 256 expertos), manteniendo atencion, routers, expertos compartidos, normas, embeddings, lm_head, torre de vision y pesos no-expertos de MTP en BF16. La tabla n-gram (PLE/Engram) de 20.5B parametros se conserva en FP8 E4M3 leyendose desde disco en tiempo de ejecucion.

Es relevante porque demuestra que una cuantizacion calibrada con AutoRound, manteniendo el mismo layout que un build RTN publicado, mejora la fidelidad respecto al modelo FP8 oficial en metricas de distribucion de tokens (acuerdo top-1 del 89,14% frente al 88,70%, KL de 0,2006 frente a 0,2085) sin coste adicional de velocidad. El contexto nativo es de 1M tokens, verificado a 262K en dos RTX 3090.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con atencion hibrida (Gated DeltaNet + QSA), MTP y tabla n-gram PLE/Engram |
| Parametros totales | 8.305.149.843 (pesos safetensors del checkpoint); el modelo base se denomina 35B-A3B |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, sin confirmar en la informacion) |
| Longitud de contexto | 1M nativo; verificado a 262K con KV en BF16 en 2x24 GB; ~491K practico con KV en FP8 |
| Tipos de cuantizacion | INT4 W4A16, grupo 32, simetrico, AutoRound SignRound (200 iteraciones) en expertos enrutados; FP8 E4M3 en tabla n-gram; BF16 en el resto |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), compatible con vLLM |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un Mixture-of-Experts multimodal con 40 capas y 256 expertos enrutados por capa, complementado con expertos compartidos y routers. La arquitectura incorpora atencion hibrida: capas con Gated DeltaNet (atencion lineal) combinadas con un indexador QSA, ademas de hyper-connections y un modulo MTP (multi-token prediction) que actua como cabecera de decodificacion especulativa. Dispone de torre de vision para entrada image-text-to-text y de una tabla n-gram (PLE/Engram) de 20.5B parametros que funciona como lookup y no como multiplicacion matricial.

El proceso de cuantizacion de este build aplica AutoRound SignRound con 200 iteraciones sobre 128 muestras de calibracion de 2048 tokens de texto real, en lugar del redondeo round-to-nearest (RTN). Solo se cuantizan los expertos enrutados; los expertos MTP draft reutilizan los pesos INT4 de un build Apache-2.0 publicado del mismo modelo. El resto de componentes (atencion, Gated DeltaNet, indexador QSA, experto compartido, routers, hyper-connections, normas, embeddings, lm_head, torre de vision y pesos no-expertos de MTP) permanece en BF16. La tabla n-gram conserva los bytes FP8 E4M3 del release oficial FP8 de Qwen, leidos desde NVMe en cada paso. No se detalla en la informacion el volumen de tokens de entrenamiento del modelo base ni si hubo RLHF/DPO.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno, con modo thinking (parser de razonamiento qwen4 en vLLM).
- Comprension de imagenes (image-text-to-text): verificada con descripcion de formas y numeros en imagenes sinteticas.
- Tool calling / function calling: verificado con llamada a get_weather con argumentos correctos; soporta `--enable-auto-tool-choice`.
- Decodificacion especulativa MTP funcional, con longitud media de aceptacion 2.00 a k=1.
- Recuperacion en contexto largo (needle recall): 3/3 a 64K tokens y 3/3 a 250K tokens.
- Capacidades multilingues limitadas a ingles y chino segun la model card.
- Soporte de video declarado en la configuracion de vLLM pero desactivado en el ejemplo (`"video":0`).

## Casos de uso

- Asistente conversacional de contexto largo: con 262K tokens verificados y hasta ~491K con KV en FP8, permite mantener historiales extensos o documentos completos en memoria sin truncar, adecuado para atencion al cliente con trazabilidad de conversaciones largas.
- Procesamiento de documentos con imagenes: la torre de vision y el pipeline image-text-to-text permiten extraer informacion de capturas, diagramas o formularios escaneados en flujos de digitalizacion.
- Agentes con tool calling: la integracion con `--enable-auto-tool-choice` y el parser qwen4 permiten construir agentes que invocan APIs externas (clima, busqueda, calculo) en pipelines de automatizacion.
- Analisis de repositorios o bases de codigo extensas: el contexto de 262K verificado permite cargar multiples ficheros y razonar sobre ellos en tareas de revision o generacion asistida.
- Despliegue en hardware de gama media: con ~25 GB de pesos cabe en dos RTX 3090 o una unica GPU de 48 GB, lo que habilita prototipado e inferencia en estaciones de trabajo sin clusters dedicados.
- Servicio de inferencia de alto throughput: con 435 tok/s agregados en 4 streams sobre 2x3090 PCIe y TTFT de 0,63 s con prompts de 2.3K tokens, es viable para backends de chat con concurrencia moderada.
- Recuperacion aumentada (RAG) sobre corpus largos: el needle recall verificado a 250K tokens lo hace apto para inyectar grandes volumentes de contexto recuperado sin perder informacion relevante.

## Benchmarks y rendimiento

Calidad frente al release FP8 oficial (mismo motor vLLM, mismas GPUs, corpus wikitext-2 de 8192 tokens, ventana 1024, stride 512, 15 ventanas, 15.345 posiciones evaluadas; PPL propia del FP8: 1,9553):

| Build | PPL | Delta vs FP8 | Acuerdo top-1 | Delta logprob medio abs | KL media (top-20 truncada) |
|---|---|---|---|---|---|
| RTN g32 experts-only (baseline publicado) | 2,1058 | +7,70% | 88,70% | 0,1629 | 0,2085 |
| AutoRound g32 experts-only (este build) | 2,1059 | +7,70% | 89,14% | 0,1614 | 0,2006 |

NLL sobre harness fijo de 6 textos / 885 tokens (temperatura 0, thinking off):

| Checkpoint | NLL media |
|---|---|
| Este build (2x3090, MTP=1) | 0,9816 |
| RTN g32 experts-only (publicado, mismo harness) | 0,979 |
| Qwen FP8 oficial (publicado, servido con SGLang, motor distinto) | 0,987 |

Velocidad medida en 2x RTX 3090 (PCIe, sin NVLink, MTP=1, KV BF16, contexto 262K):

| Metrica | Valor |
|---|---|
| Decode, 1 stream (3 ejecuciones) | 185,6 / 170,2 / 157,2 tok/s |
| Decode, 4 streams agregado | 435 tok/s (120 tok/s por stream) |
| TTFT, prompt de 2.3K tokens | 0,63 s |
| TTFT, prompt de 9.1K tokens | 2,57 s |
| Pesos por GPU | ~12 GiB (21,4 GiB totales bajo carga con util 0,94) |

Pruebas funcionales: chat (capital de Australia + 17x23 = "Canberra ... 391") pasa; imagen sintetica (circulo rojo, cuadrado azul, numero 43) pasa; tool call (get_weather, Tokio, celsius) pasa; needle recall 3/3 a 64K (18,5 s) y 3/3 a 250K (74,6 s).

## Requisitos de hardware

- VRAM estimada para pesos: ~25 GB totales; ~12 GiB por GPU en configuracion tensor-parallel de 2.
- GPU recomendadas: cualquier NVIDIA Ampere o superior; verificado en 2x RTX 3090; una unica GPU de 48 GB (A6000, L40S, A100 80 GB, H100) tambien es valida.
- Cabe en consumer GPU: si, en dos RTX 3090 (24 GB cada una); no en una unica consumer de 24 GB.
- Almacenamiento: el checkpoint debe residir en NVMe, ya que la tabla n-gram FP8 se lee desde disco en cada paso.
- RAM de host: ~31 GB suficientes; la tabla se offloadea a disco, no se fija en RAM.
- Opciones de despliegue: vLLM con la imagen day-0 `vllm/vllm-openai:qwen4` (el soporte Qwen4 no esta en un release numerado de vLLM); no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT 0,63 s (2.3K) y 2,57 s (9.1K); decode 157-186 tok/s en un stream; 435 tok/s agregados con 4 streams en 2x3090 PCIe.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Este build (Qwen4-35B-A3B INT4 AutoRound) | 8,3B en safetensors | 1M nativo, 262K verificado | INT4 W4A16 g32 + FP8 tabla n-gram | apache-2.0 | Acuerdo top-1 89,14% vs FP8, KL 0,2006 |
| Qwen4-35B-A3B RTN g32 experts-only | mismo base | 1M nativo | INT4 W4A16 g32 (RTN) | apache-2.0 (segun build) | Acuerdo top-1 88,70%, KL 0,2085 |
| Qwen4-35B-A3B-FP8 oficial | mismo base | 1M nativo | FP8 | apache-2.0 | Referencia de calidad; PPL 1,9553 en el mismo corpus |
| Qwen4-35B-A3B BF16 original | mismo base | 1M nativo | BF16 | apache-2.0 | Precision completa; requiere mas VRAM (no cuantificado en la informacion) |

## Limitaciones y advertencias

- La cuantizacion INT4 introduce una perdida de calidad medible: +7,70% de perplejidad frente al FP8 oficial en el corpus evaluado; AutoRound no elimina esa perdida, solo mejora la fidelidad distribucional.
- El enrutamiento MoE no es determinista entre ejecuciones, por lo que las metricas de NLL a corto plazo tienen ruido de run-to-run.
- Idiomas soportados limitados a ingles y chino; no se garantiza calidad en castellano.
- Requiere la imagen day-0 `vllm/vllm-openai:qwen4`; el soporte Qwen4 no esta en un release numerado de vLLM, lo que complica la reproducibilidad y el mantenimiento.
- Dependencia de NVMe para la tabla n-gram FP8: un disco lento degrada la latencia de forma directa.
- El contexto maximo practico depende del hardware: 262K verificado en 2x24 GB con KV BF16; acercarse al 1M nativo exige GPUs de mayor capacidad.
- Licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B y de los pesos INT4 reutilizados para el MTP draft.
- Riesgo de alucinacion inherente a modelos generativos; no se documentan evaluaciones de sesgo en la informacion disponible.
- El checkpoint tiene solo 64 descargas y 0 likes en el momento de la consulta; es un build de terceros, no oficial de Qwen.

## Enlaces

- Hugging Face: https://huggingface.co/abdulaziz-almalki/Qwen4-35B-A3B-INT4-W4A16-AutoRound
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Release FP8 oficial (referencia de calidad): https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
