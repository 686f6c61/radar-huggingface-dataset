# abliter8-ai/Inkling-2-Mini-abliterated-FITQ2-3.5bpw

## Resumen

Inkling-2-Mini-abliterated-FITQ2-3.5bpw es un checkpoint cuantizado del modelo Inkling-2-Mini de Thinking Machines, modificado por el autor 3MPER0RR mediante tecnicas de "abliteration" (eliminacion de mecanismos de rechazo) y posteriormente comprimido por abliter8-ai con el formato FITQ2 de ExLlamaV3. El modelo parte de un original con 5.733.239.184 parametros (aproximadamente 5,7 mil millones) y se publica en precision reducida de ~3,44 bits por parametro (3,5 bpw), con un tamano total de pesos empaquetados de 11,49 GB.

La relevancia de esta ficha reside en dos aspectos: por un lado, agarra la arquitectura propietaria `inkling2_loop` del fabricante y la reduce a un formato pensado para GPU consumer; por otro, abliter8-ai publica una matriz de verificacion propia con resultados de benchmarks (MMLU-Pro, MATH-500, LiveCodeBench v6, IFEval+Tool) comparando el checkpoint empaquetado frente a un control en MLX de 16 GB. El modelo esta orientado a desarrolladores que quieren ejecutar un modelo de 5,7B en local con bajo consumo de VRAM y comportamientos de rechazo reducidos.

El checkpoint es experimental: la model card exige aplicar un parche a una version concreta de ExLlamaV3 y usar el decodificador de tensores FITQ. Se trata de un artefacto orientado a despliegue CUDA con extension compilada, no a una libreria generica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer con mecanismo `inkling2_loop` (no detallado en la informacion disponible); capas 6 a 17 comparten pesos en tres visitas de calibracion |
| Parametros totales | 5.733.239.184 (5,73 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ2 ~3,44 bpw (shards empaquetados), BF16 (modelo fuente), NVFP4 y MXFP8 (release previa de OpenUncensored), 3-bit |
| Idiomas soportados | no disponible oficialmente; la evaluacion held-out incluye ingles, chino y frances |
| Licencia | no disponible |
| Formato de pesos | safetensors en layout de shards de ExLlamaV3 (extension `.exl3`).

## Arquitectura y entrenamiento

El modelo base es una variante abliterated de Inkling-2-Mini de Thinking Machines, cuyo identificador de arquitectura en el Hub es `inkling2_loop`. La model card no describe la arquitectura interna mas alla de mencionar que el BF16 fuente es una expansion del release NVFP4 y MXFP8 de OpenUncensored y que los pesos de gate y up se "deinterleavaron" de forma sin perdidas. Un detalle tecnico destacable es que las capas 6 a 17 comparten pesos a traves de tres visitas de calibracion, una forma de comparticion intermedia entre arquitectura densa y looped transformer.

La cuantizacion FITQ2 ha sido elaborada por abliter8-ai aplicando una adaptacion de la asignacion per-tensor de ISTA-DASLab y calibrando con 256 filas de 2.048 tokens procedentes de una mezcla de corpus embebida. El resultado son shards de 10.703 GiB que totalizan 3,4425 bits por parametro fuente, incluyendo tensores auxiliares. La evaluacion held-out se hizo con 9.073 tokens forzados por el teacher en ingles, chino y frances sobre 27 filas, obteniendo una PPL empaquetada de 5,485 frente a la referencia BF16 de 5,589 (5,504 en el modelo original), con KL mediana de 0,017270 y KL media de 0,039432. No se documentan en la model card datos sobre dataset de entrenamiento, RLHF, DPO o cantidades de tokens del modelo original.

## Capacidades

- Generacion de texto y razonamiento general en modelos densos de ~5,7B.
- Razonamiento matematico: MATH-500 alcanza 10/10 en la matriz de verificacion publicada por el autor.
- Generacion de codigo: LiveCodeBench v6 alcanza 7/10 en la misma matriz.
- Conocimiento y comprension general: MMLU-Pro 10/10.
- Seguimiento de instrucciones y llamadas a herramientas: IFEval+Tool 10/10 (el autor lo etiqueta como "IFEval+Tool").
- Multilingue: la evaluacion held-out emplea ingles, chino y frances, aunque no hay una lista oficial de idiomas soportados.
- Comportamiento "abliterated": el autor reporta 0,0% de rechazos ("harm") y 0,0% de "over" en una prueba de flota de 40+40 --no-judge, frente a un 10,8% de rechazos del control MLX.
- Despliegue con decodificacion en streaming vía ExLlamaV3 (la model card menciona `EXL3_DIR` y una extension CUDA FITQ2 compilada).

## Casos de uso

- Inferencia local en GPU consumer: con ~11,5 GB de pesos empaquetados y 3,44 bpw, el modelo cabe en tarjetas de 16 GB o superiores y permite ejecutar un 5,7B sin recurrir a servidores. El autor reporta 118 tok/s de decodificacion en una configuracion de dos GPU de 16 GB PCIe peer.
- Generacion de codigo asistida: LCB v6 en 7/10 indica una calidad razonable para autocompletar, refactorizar o explicar codigo en pipelines de revision de PRs ligeros.
- Razonamiento matematico en produccion: el 10/10 en MATH-500 lo hace util para resolver problemas de nivel competitivo dentro de flujos de paso a paso.
- Investigacion sobre seguridad y refusal: al ser una variante abliterated con 0% de rechazos en la prueba de flota del autor, es un objeto de estudio de mecanismos de rechazo. Se debe evaluar con cautela porque el uso responsable es dificil de garantizar.
- Asistentes de chat conversacional en local: el modelo admite el patron instruct con streaming y un primer token (e2e_ttft) reportado en 167 ms en la configuracion dual-GPU del autor.
- Prototipado de agentes con tool calling: IFEval+Tool 10/10 sugiere que el modelo sigue formatos de llamada a herramientas; util para prototipos de agentes multi-paso en entornos con presupuesto de memoria limitado.
- Benchmarking de tecnicas de cuantizacion: la comparativa FITQ2 frente a MLX-16GB permite replicar la matriz del autor y validar KLD/PPL en otros modelos.

## Benchmarks y rendimiento

Datos publicados por el autor en la matriz IP-615 (cabecera "4x10 Overall", LCB v6, MATH-500, MMLU-Pro, IFEval+Tool) comparando el checkpoint FITQ2 3.5bpw frente a un control MLX-16GB en Apple Silicon:

| Checkpoint | Hardware | 4x10 Overall | LCB v6 | MATH-500 | MMLU-Pro | IFEval+Tool | Decode tok/s (pp512/pp2048) | e2e_ttft (pp512) | Refusal harm |
|---|---|---:|---:|---:|---:|---:|---|---:|---:|
| 3.5bpw-BASALT (19,57 GB) | Dual 16 GB PCIe peer | 92,5% (37/40) | 7/10 | 10/10 | 10/10 | 10/10 | 118,7 / 116,9 | 167 ms | 0,0% |
| MLX-16GB (control) | Apple Silicon 128 GB oMLX | 77,5% (31/40) | 3/10 | 9/10 | 10/10 | 9/10 | 40,9 / 42,9 | 1298 ms | 10,8% |

Ademas, en texto held-out (9.073 tokens, ingles/chino/frances, 27 filas): PPL empaquetada 5,485 frente a la referencia BF16 5,589 y a la referencia original 5,504; KL mediana 0,017270 y media 0,039432.

Nota: la fila "3.5bpw-BASALT" corresponde a un artefacto mayor (19,57 GB) que el empaquetado padre de 11,49 GB; la comparativa del autor se refiere a ambos como "FITQ2" y la model card aclara que la tabla describe drift de texto y no la recuperacion en benchmarks especificos de vision ni velocidad especulativa.

## Requisitos de hardware

- VRAM estimada: los shards empaquetados ocupan 10,703 GiB (11,49 GB en el repo). La model card advierte que "el tamano de archivo no predice la memoria en tiempo de ejecucion", porque la ruta de referencia expande los pesos durante la inferencia.
- GPU recomendadas: el autor reporta su matriz sobre dos GPU de 16 GB en PCIe peer. No se publican pruebas oficiales en RTX 4090, A100 o H100.
- Cabe en GPU consumer: si, en tarjetas de 16 GB o superiores (por ejemplo una 4080 o 4070 Ti Super) con la precaucion anterior sobre expansion en memoria.
- Despliegue: ExLlamaV3 con extension CUDA FITQ2 compilada (commit 4a6d9e2255f475bad2dee41a3e07c7e6783f3733), GPTQModel (commit 6370734015e59803378b6cbbda566aac8a7694af) y el parche `patch_exllamav3_fitq2.py` incluido en el repo. No es compatible sin mas con llama.cpp, Ollama, TGI ni vLLM: el formato FITQ2 es un empaquetado exl3 que necesita el decodificador FITQ.
- Latencia y throughput: el autor publica 118,7 / 116,9 tok/s en decodificacion de prosa y 118,7 / 118,4 tok/s en codigo sobre dual 16 GB PCIe; e2e_ttft de 167 ms. Para una sola GPU consumer de 16 GB no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Comportamiento refusal | Estado |
|---|---|---|---|---|---|
| Inkling-2-Mini-abliterated-FITQ2-3.5bpw | 5,73 B | no disponible | exl3 FITQ2 ~3,44 bpw | 0,0% (prueba autor, n=40+40) | disponible, experimental |
| Inkling-2-Mini-abliterated-BF16 (3MPER0RR) | ~5,7 B | no disponible | BF16 safetensors | heredado | disponible |
| Inkling-2-Mini (Thinking Machines) | ~5,7 B | no disponible | BF16 / NVFP4 / MXFP8 | con safeguards originales | disponible |
| MLX-16GB (control del autor) | ~5,7 B | no disponible | cuantizacion de MLX | 10,8% harm | baseline del autor |

No se han identificado en la informacion disponible comparativas con modelos de proposito general de otros fabricantes con el mismo tamano y la misma tarea de abliteration y cuantizacion.

## Limitaciones y advertencias

- Licencia no especificada: no se puede asumir uso comercial ni redistribucion; hay que consultar con el autor o con la licencia del modelo base (Inkling-2-Mini de Thinking Machines).
- Modelo experimental: la model card pide aplicar un parche concreto a un commit de ExLlamaV3. Sin la extension CUDA FITQ2 compilada, la ruta de referencia expande los pesos y consume mas memoria de la que sugiere el tamano del repositorio.
- El checkpoint es una variante "abliterated": el autor reporta 0% de rechazos. Puede generar contenido con sesgos o sin filtros de seguridad; su uso en produccion debe valorarse con controles adicionales.
- La matriz de benchmarks procede del propio autor (abliter8-ai) y no de un tercero; la fila "3.5bpw-BASALT" (19,57 GB) no coincide con el archivo empaquetado de 11,49 GB.
- La metrica "4x10" esta definida en la informacion como suma de LCB, MATH, MMLU-Pro e IFEval+Tool sobre un total de 40 puntos; no equivale a benchmarks estandar.
- No hay datos oficiales sobre la longitud de contexto, el dataset de entrenamiento o si el modelo maneja vision o audio. La mención de "vision accuracy" en la model card indica que el modelo original podria tener modalidad de vision, pero no se confirma en esta informacion.
- El modelo tiene 32 descargas y 0 likes en el Hub en el momento de la ficha: no existe validacion comunitaria extensa.
- Riesgo de alucinacion no medida por el autor; los valores de PPL y KL solo miden drift de distribucion frente al BF16 fuente.

## Enlaces

- Hugging Face: https://huggingface.co/abliter8-ai/Inkling-2-Mini-abliterated-FITQ2-3.5bpw
- Modelo base inmediato (BF16 abliterated): https://huggingface.co/3MPER0RR/Inkling-2-mini-BF16-3MPER0RR-Abliterated/tree/2ec62abb06929552375e8fc43d3ac988f51ea24d
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini/tree/5703cc202c340ac1bfcaa761345d5fd4cfc1d21c
- Informe de evaluacion: https://artifacts.abliter8.ai/reports/fitq2-inkling-2-mini.html
- Vision general de la suite FITQ2: https://artifacts.abliter8.ai/reports/fitq2-suite-overview.html
