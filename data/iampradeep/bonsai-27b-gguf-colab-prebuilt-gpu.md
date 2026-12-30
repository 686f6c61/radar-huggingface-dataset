# IamPradeep/Bonsai-27B-GGUF-Colab-Prebuilt-GPU

## Resumen
Bonsai-27B es un modelo de lenguaje denso de 27 000 millones de parametros con capacidades multimodales (vision) y modo de razonamiento opcional, distribuido en formato GGUF por el usuario IamPradeep a traves de un repositorio orientado a ejecutar el modelo en Google Colab (GPU T4 gratuita) en menos de un minuto. El repositorio no solo publica los pesos cuantizados, sino tambien un paquete de binarios precompilados de llama.cpp, un proyector multimodal (mmproj) y un notebook de dos celdas con interfaz de chat interactiva, de modo que el usuario final puede pasar de cero a inferencia sin compilar nada.

La propuesta tecnica clave es una cuantizacion personalizada de 1 bit (`Q1_0`) que reduce el modelo de 53,8 GB en F16 a unos 3,8 GB, manteniendo, segun la model card, razonamiento de contexto largo y soporte de vision en GPUs consumer. El repo incluye ademas la variante `F16` sin comprimir, el proyector de vision en `Q8_0` (~629 MB) y `BF16`, y una ventana de contexto configurable por defecto en 128K (131 072 tokens).

El interes actual radica en que permite evaluar un modelo de casi 27B en hardware muy limitado (15 GB de VRAM de una T4, o incluso menos) con un flujo de trabajo reproducible, sin depender de API remotas. La informacion publicada es escasa en cuanto a procedencia de los pesos, datos de entrenamiento, licencia y benchmark, por lo que esta ficha deja esos campos explicitamente como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con capacidades multimodales y modo de razonamiento alternativo (proyector de vision separado tipo mmproj); detalles internos no disponibles |
| Parametros totales | 26 895 998 464 (~27B) segun metadatos del Hub |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 131 072 tokens (128K) configurable; valor por defecto en el notebook 128K, ejemplo CLI con `-c 8192` |
| Tipos de cuantizacion | GGUF `Q1_0` (~3,8 GB), `F16` (~53,8 GB), proyector de vision `Q8_0` (~629 MB) y `BF16` |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (compatible con llama.cpp); binarios precompilados `llama-cli` incluidos |

## Arquitectura y entrenamiento
La model card no documenta la arquitectura interna del modelo original. El repositorio describe un modelo de lenguaje de 27B parametros, denso, con soporte de razonamiento opcional (interruptor `--reasoning on/off` en `llama-cli` y modo "Think / Instant" en la interfaz) y vision multimodal resuelta mediante un proyector externo (`Bonsai-27B-mmproj-Q8_0.gguf`), lo que es la convencion habitual en modelos tipo LLaVA/MLP projector convertidos a GGUF.

No se indican datos de entrenamiento (numero de tokens, composicion del corpus, uso de RLHF/DPO, corte de conocimiento) ni innovaciones tecnicas del autor original. La contribucion tecnica verificable de este repositorio es la cuantizacion `Q1_0` a 1 bit, que comprime los pesos a 3,8 GB, junto con la infraestructura de arranque en Colab: binarios de llama.cpp precompilados, dependencias CUDA 12 (`nvidia-cuda-runtime-cu12`, `nvidia-cublas-cu12`) y el ajuste de `LD_LIBRARY_PATH` para que `libcudart.so.12` se resuelva sin compilacion.

## Capacidades
- Generacion de texto conversacional multi-turno en ingles (el prompt de sistema de ejemplo esta en ingles).
- Modo de razonamiento explicito (`--reasoning on` / "Think"), con recomendacion de >= 8192 tokens de salida porque el razonamiento puede consumir mas de 3000 tokens; e etiquetas think se emiten internamente durante ese modo.
- Vision multimodal: carga de imagenes mediante el proyector `Q8_0` o `BF16`, con subida de imagen desde el propio notebook.
- Adjuntas archivos de codigo e imagen en la interfaz interactiva, y renderizado de matematicas con KaTeX en las respuestas.
- Contexto largo: 128K tokens declarados, util para documentos extensos y conversaciones largas, aunque en la CLI de ejemplo se usa `-c 8192` por limites de memoria de la T4.
- Control fino de muestreo: temperatura, top-p, top-k, min-p, presence-penalty, repeat-penalty y repeat-last-n, con ajustes distintos recomendados para modo razonamiento y modo instantaneo.
- Sesiones persistidas en JSON con firma y navegacion por la linea temporal del prompt.
- Tool calling / function calling y capacidades de agente: no documentadas en la informacion disponible (el tag `endpoints_compatible` sugiere compatibilidad con endpoints, pero no se especifica soporte de herramientas).
- Idiomas soportados: no disponibles; solo hay evidencia de prompts en ingles.

## Casos de uso
- Evaluacion rapida de un modelo 27B en hardware gratuito: con `Q1_0` (~3,8 GB) y los binarios precompilados del repo, un investigador puede medir calidad y latencia en una T4 sin descargar 54 GB ni compilar llama.cpp.
- Asistente conversacional con contexto largo: el notebook configura la ventana en 128K tokens, adecuado para resumir o consultar documentos extensos en una sesion interactiva.
- Analisis de imagenes bajo demanda: el proyector `Q8_0` (~629 MB) permite subir una imagen y pedir descripciones, extraccion de texto o interpretacion de diagramas desde el entorno Colab.
- Demostraciones docentes y prototipos de chat: la interfaz de dos celdas con renderizado KaTeX y adjunta de archivos de codigo sirve para explicar matematicas o revisar fragmentos de codigo en un taller o curso.
- Pruebas de cuantizacion extrema: util para comparar `Q1_0` frente a `F16` sobre las mismas prompts y medir la degradacion real de un modelo de 1 bit por debajo de 4 GB.
- Generacion de respuestas con razonamiento controlado: el modo "Think" con presupuestos de salida de 8192 tokens permite resolver problemas de razonamiento o matematicas en una sesion, activandolo o desactivandolo segun la tarea.
- Integracion como endpoint compatible: el tag `endpoints_compatible` sugiere uso en modo servidor (`llama-server` en la celda 1), util para levantar una API local de chat durante una demostracion o una prueba de integracion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: `Q1_0` ~3,8 GB de pesos mas el proyector de vision `Q8_0` (~629 MB) y la cache KV; con `-c 8192` el consumo cabe con holgura en los 15 GB de una T4. El repo apunta a Colab Free Tier T4-GPU ("T4-GPU" se cita en la model card) como objetivo de referencia.
- GPU recomendadas: segun el diseno del repo, NVIDIA T4 (Colab gratis); cualquier GPU consumer con 6-8 GB o mas deberia poder ejecutar la variante `Q1_0`. Para `F16` (~53,8 GB) se necesita hardware de muy alta gama o multi-GPU, no especificado.
- Cabe en consumer GPU: si, con la variante `Q1_0`; el notebook usa `-ngl 99` (todas las capas en GPU) y `-fa on` (flash attention).
- Opciones de despliegue: llama.cpp (`llama-cli` y servidor de la celda 1 con telemetria de GPU/VRAM), binarios precompilados en `llama_bin.tar.gz`; requiere CUDA 12 runtime (`nvidia-cuda-runtime-cu12`, `nvidia-cublas-cu12`).
- Latencia y throughput: no disponible de forma numerica; la model card afirma que la descarga e instalacion completas ocurren en menos de un minuto en Colab, y que el modelo arranca "en menos de 1 minuto".
- Ajustes de decodificacion recomendados: modo instantaneo `--temp 0.7 --top-p 0.8 --top-k 20 --min-p 0 --presence-penalty 1.5 --repeat-penalty 1.0 --repeat-last-n 64`; modo razonamiento `--temp 1.0 --top-p 0.95 --top-k 20 --min-p 0 --presence-penalty 1.0 --repeat-penalty 1.0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Bonsai-27B `Q1_0` (este repo) | ~27B densos | 128K declarado | GGUF, binarios llama.cpp, notebook Colab | No disponible | Cuantizacion 1 bit a ~3,8 GB; vision via mmproj |
| Bonsai-27B `F16` (mismo repo) | ~27B densos | 128K declarado | GGUF F16 (~53,8 GB) | No disponible | Referencia sin cuantizar, no apta para T4 |
| Alternativas de misma categoria | No disponible | No disponible | No disponible | No disponible | No se proporcionan datos de modelos comparables |

## Limitaciones y advertencias
- Procedencia y licencia no declaradas: no figura quien entrena el modelo base ni bajo que licencia se distribuye; no es posible determinar si el uso comercial esta permitido.
- Cuantizacion a 1 bit: `Q1_0` reduce los pesos de 53,8 GB a 3,8 GB, una compresion de aproximadamente 14x sobre F16, con la degradacion de calidad que implica la cuantizacion extrema; la model card no aporta mediciones de esa perdida.
- Ausencia total de benchmarks: no hay MMLU, HumanEval, GSM8K ni evaluaciones de vision que respalden las afirmaciones de calidad.
- Idiomas no declarados: la documentacion solo muestra prompts en ingles; el rendimiento en castellano u otros idiomas es desconocido.
- Riesgo de alucinacion en un 27B cuantizado a 1 bit no cuantificado por el autor; conviene validar en el dominio de aplicacion.
- Modo razonamiento con presupuesto alto: consumir mas de 3000 tokens de pensamiento por respuesta exige >= 8192 tokens de salida y desaconseja temperatura 0, lo que incrementa coste y latencia.
- Contexto de 128K declarado pero los ejemplos usan 8192 tokens; la memoria de la T4 no permitira aprovechar el contexto maximo sin reducir otras partidas o recurrir a offload.
- Sesgos: no disponibles, aunque no se documenta ninguna auditoria de sesgo o seguridad.
- Dependencias de ejecucion fragiles: el procedimiento depende de rutas concretas de `nvidia/cuda_runtime` y `nvidia/cublas` en `site-packages` y de `LD_LIBRARY_PATH`; cambios en el entorno de Colab pueden romper la carga.
- Repositorio con 356 descargas y 0 likes: bajo respaldo de la comunidad y sin revisiones visibles de terceros.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/IamPradeep/Bonsai-27B-GGUF-Colab-Prebuilt-GPU
- Notebook interactivo (2 celdas): https://colab.research.google.com/#fileId=https://huggingface.co/IamPradeep/Bonsai-27B-GGUF-Colab-Prebuilt-GPU/blob/main/Bonsai-27B-GGUF-Interactive-UI.ipynb
- Pesos cuantizados `Bonsai-27B-Q1_0.gguf`: https://huggingface.co/IamPradeep/Bonsai-27B-GGUF-Colab-Prebuilt-GPU/blob/main/Bonsai-27B-Q1_0.gguf
- Proyector de vision `Bonsai-27B-mmproj-Q8_0.gguf`: https://huggingface.co/IamPradeep/Bonsai-27B-GGUF-Colab-Prebuilt-GPU/blob/main/Bonsai-27B-mmproj-Q8_0.gguf
- Binarios precompilados `llama_bin.tar.gz`: https://huggingface.co/IamPradeep/Bonsai-27B-GGUF-Colab-Prebuilt-GPU/blob/main/llama_bin.tar.gz
- Capturas del notebook: https://huggingface.co/IamPradeep/Bonsai-27B-GGUF-Colab-Prebuilt-GPU/resolve/main/Bonsai-27B-Server-Setup.png y https://huggingface.co/IamPradeep/Bonsai-27B-GGUF-Colab-Prebuilt-GPU/resolve/main/Bonsai-27B-Response-Generation.gif
- Paper, blog del modelo base, repositorio original y demo: no disponibles en la informacion proporcionada.
