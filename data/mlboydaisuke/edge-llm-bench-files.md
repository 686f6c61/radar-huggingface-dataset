# mlboydaisuke/edge-llm-bench-files

## Resumen

`edge-llm-bench-files` es un repositorio de artefactos de inferencia publicado por el usuario mlboydaisuke en Hugging Face, no un modelo entrenado de forma original. Su propósito es servir de banco de pruebas para [edge-llm-bench](https://github.com/john-rocky/edge-llm-bench), una herramienta que compara runtimes de inferencia en el borde midiendo el mismo modelo siempre que cada runtime cargue cada grupo de pesos con el mismo número de bits. Para ello reúne ficheros GGUF (compatibles con llama.cpp) y tres ficheros LiteRT-LM de modelos abiertos de terceros, cuantizados de forma controlada y documentada.

El repositorio agrupa más de una veintena de modelos base de distintos autores y tamaños (Qwen, Gemma, Granite, Nemotron, MiniCPM, LFM, Ministral, G9v3), con un total de 2.988.656.640 parámetros según los metadatos del Hub y un tamaño de repositorio de 94,4 GB. Cada fichero se acompaña de su modelo origen, la revisión exacta, la licencia aplicable y un `HOW_MADE.md` con el recetario de cuantización. La licencia es "other" con nombre `per-file`, de modo que las condiciones dependen del fichero concreto que se use.

Es relevante ahora porque la cuantización heterogénea (cuerpo Q4_0, embeddings y cabezales en Q8_0 o Q4_0, tensores pequeños como normas en F32) es una práctica habitual en despliegue en dispositivo, y este repositorio ofrece referencias reproducibles para validar runtimes edge como llama.cpp y LiteRT-LM antes de adoptarlos en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Coleccion de modelos base de terceros (predominantemente transformers densos); arquitectura concreta no disponible por fichero |
| Parametros totales | 2.988.656.640 (metadatos del Hub para el conjunto); por fichero no disponible salvo los indicados en el nombre del modelo origen |
| Parametros activos | no disponible (no se indica que algun fichero sea MoE, salvo el origen gemma-4-26B-A4B-it, cuyo detalle no se especifica) |
| Longitud de contexto | no disponible (varia por modelo origen) |
| Tipos de cuantizacion | GGUF Q4_0 puro (cuerpo, embeddings y cabeza en Q4_0) y GGUF mixto Q4_0/Q8_0 (cuerpo Q4_0, embedding y cabeza Q8_0), con tensores pequenos en F32; LiteRT-LM int4 con bloque b32 (sufijo `int4_b32_gpuopt`) y un fichero para NPU Qualcomm con `p1024_ekv2048_chatcal` |
| Idiomas soportados | no disponibles |
| Licencia | other / per-file; Apache-2.0 en los ficheros Qwen, Gemma-4-E2B-it y Granite listados, y condiciones segun fichero en el resto |
| Formato de pesos | GGUF (llama.cpp) y `.litertlm` (LiteRT-LM) |

## Arquitectura y entrenamiento

Este repositorio no entrena modelos: redistribuye pesos cuantizados de modelos ya publicados. Los orígenes declarados incluyen ccore/Qwen3.5-4B-3D-Coder, Qwen3-4B, Qwen3.8-27B, Qwen3-1.7B, Qwen3.5-4B, Qwen3.5-9B, Qwen3-0.6B, Qwen3.5-0.8B, ai9stars/G9v3-3B, granite-4.2-3b, granite-4.2-8b, Ministral-3-8B-Instruct-2512, gemma-4-26B-A4B-it, gemma-4-E2B-it, LFM2.5-1.2B-Instruct, LFM2.5-1.2B-Thinking, LFM2.5-2.6B, MiniCPM5-1B, MiniCPM5-2B y NVIDIA-Nemotron-3.5-Bolt-E4B-BF16. La relación declarada con respecto a cada base es `quantized`.

La innovación técnica no está en la arquitectura, sino en la metodología de cuantización y en la comparabilidad de la medida. El autor cuantiza "grupo de pesos a grupo de pesos" con el mismo número de bits por grupo, de forma que la comparación entre runtimes no quede sesgada por diferencias de esquema. Los tensores pequeños, como las normas, permanecen en F32 para no degradar la calidad. Los ficheros Qwen3.5-4B y Qwen3.5-9B se exportan solo con codificador de texto, sin codificador de visión. No se documentan datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF/DPO, ya que corresponden a los modelos origen y no a este repositorio.

## Capacidades

- Despliegue y evaluación de inferencia en el borde con llama.cpp (GGUF) y LiteRT-LM (`.litertlm`).
- Ejecución en CPU x86-64 Linux y en macOS con llama.cpp; ficheros LiteRT-LM ejecutables en CPU con el comando `litert-lm`.
- Benchmark reproducible de runtimes: comparar latencia y resultados con idéntico esquema de bits por grupo de pesos.
- Compatibilidad con `endpoints_compatible` (etiqueta del Hub) para servir desde endpoints.
- Modo conversacional en los modelos origen con etiqueta `instruct` o `it` (por ejemplo, LFM2.5-1.2B-Instruct, gemma-4-E2B-it, Ministral-3-8B-Instruct-2512).
- Razonamiento con modo thinking en los modelos que lo soportan (Qwen3.5-0.8B, LFM2.5-1.2B-Thinking); el autor advierte de que en Qwen3.5-0.8B el thinking debe dejarse desactivado.
- Ejecución en NPU para el fichero `Qwen3-0.6B_qualcomm_npu_p1024_ekv2048_chatcal.litertlm`, orientado al Snapdragon SM8850.
- Codificación de código y modelos densos generalistas en los orígenes Qwen3.5-4B-3D-Coder y Qwen3.8-27B.
- Capacidades de visión descartadas en los ficheros Qwen3.5-4B y Qwen3.5-9B, al no incluir codificador visual.

## Casos de uso

- Comparación de runtimes edge en CI: ejecutar el mismo fichero GGUF con distintas versiones de llama.cpp (el autor cita b12986, b12359, b12590) y con idéntico esquema Q4_0/Q8_0 para medir latencia y throughput sin sesgo de cuantización.
- Validación de LiteRT-LM en CPU: usar `gemma-4-E2B-it_int4_b32_gpuopt.litertlm` o `Qwen3.5-0.8B_int4_b32_gpuopt.litertlm` con `litert-lm run --backend=cpu` para probar el runtime antes de pasar a móvil.
- Despliegue en móvil Qualcomm: compilar y ejecutar el fichero de Qwen3-0.6B para la NPU del Snapdragon SM8850 siguiendo el paso 2 de `HOW_MADE.md`, como prueba de latencia en hardware real.
- Prototipos en CPU sin GPU: usar ficheros Q4_0 de 1,7B a 4B (`Qwen3-1.7B`, `Qwen3-4B`, `G9v3-3B`, `granite-4.2-3b`) con `llama-cli -st -rea off` como paso previo a cualquier integración productiva.
- Estudio de bondad de cuantización: comparar el fichero Q4_0 puro frente al mixto Q4_0/Q8_0 del mismo modelo origen (por ejemplo, `Qwen3.8-27B`) para medir el impacto de mantener embeddings y cabeza en 8 bits.
- Reproducción de experimentos: reconstruir exactamente los pesos usados en un benchmark gracias a que cada fichero registra la revisión del modelo origen y el `HOW_MADE.md`; útil para auditoría técnica de resultados publicados.
- Evaluación de modelos pequeños en producción de bajo coste: usar los ficheros de la familia Qwen3.5 y Qwen3 de 0,6B a 9B como línea base antes de decidir el tamaño definitivo a desplegar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye cifras de precisión (MMLU, HumanEval, GSM8K u otras); únicamente aporta los pesos empleados por `edge-llm-bench`. La model card sí registra observaciones anecdóticas de tiempo de ejecución: `gemma-4-E2B-it-Q4_0-pure.gguf` con llama.cpp b12986 en CPU Linux x86-64 requirió `-t 4` para responder, y sin ese flag no produjo respuesta en 280 segundos en una máquina cargada; el fichero LiteRT-LM de Qwen3.5-0.8B emite líneas `ERROR: ... allow_blockwise was not true.` antes de la respuesta, y con thinking activado puede repetirse y no responder.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Como referencia práctica, un fichero Q4_0 de un modelo de 4B ocupa aproximadamente un cuarto de su tamaño en F32, y el conjunto del repositorio (94,4 GB) reparte pesos entre más de veinte modelos, por lo que se descarga un fichero concreto con `hf download --local-dir`.
- GPU recomendadas: no indicadas por el autor. El repositorio se prueba en CPU x86-64 Linux y macOS; el fichero LiteRT-LM `int4_b32_gpuopt` incorpora optimización GPU, sin hardware específico documentado.
- Cabe en GPU de consumo: no documentado. Los ficheros Q4_0 de modelos de 1,7B a 4B son candidatos razonables para GPU de consumo, pero el autor no aporta mediciones.
- Despliegue: llama.cpp (`llama-cli`, `llama-server`, versiones b12986, b12359 y b12590) y LiteRT-LM (`pip install litert-lm`, Python 3.11 o superior, probado con 0.21.0). El fichero de Qwen3-0.6B requiere compilación previa para la NPU del Snapdragon SM8850.
- Latencia y throughput: no disponibles. La única referencia cuantitativa es que `gemma-4-E2B-it-Q4_0-pure.gguf` sin `-t` no respondió en 280 segundos en CPU Linux cargada.

## Comparativa con modelos similares

No disponible: no hay modelos comparables de la misma categoría (colecciones mixtas de pesos cuantizados para benchmarking) documentados en la información proporcionada. La comparación posible se limita a los esquemas de cuantización dentro del propio repositorio:

| Fichero | Esquema | Licencia | Notas |
|---|---|---|---|
| Qwen3.5-4B-3D-Coder-Q4_0-head-emb-Q8_0.gguf | Cuerpo Q4_0, embedding Q8_0, cabeza atada al embedding, F32 en normas | Apache-2.0 | Orientado a código |
| Qwen3-4B-Q4_0-pure.gguf | Cuerpo, embedding y cabeza Q4_0, F32 en normas | Apache-2.0 | Cuantización pura |
| Qwen3.8-27B-Q4_0-pure.gguf | Cuerpo, embedding y cabeza Q4_0, F32 en normas | Apache-2.0 | El mayor de la familia |
| Qwen3.8-27B-Q4_0-head-emb-Q8_0.gguf | Cuerpo Q4_0, embedding y cabeza Q8_0, F32 en normas | Apache-2.0 | Variante de mayor fidelidad en embedding y cabeza |
| Qwen3.5-0.8B_int4_b32_gpuopt.litertlm | int4, bloque b32, optimizado GPU | No indicada en la tabla parcial | Thinking recomendado desactivado |

## Limitaciones y advertencias

- El repositorio no es un modelo: no debe evaluarse como tal; las capacidades y sesgos dependen del modelo origen que corresponda al fichero usado.
- Licencia `other` con nombre `per-file`: las condiciones cambian por fichero y el enlace de licencia apunta al ancla `#files` del propio README; es obligatorio revisar la licencia concreta antes de uso comercial.
- Idiomas soportados no disponibles en los metadatos; no asumir cobertura multilingüe del conjunto.
- Riesgo de alucinación: no medido ni documentado; aplica el del modelo origen.
- Advertencia explícita del autor: en `Qwen3.5-0.8B_int4_b32_gpuopt.litertlm` mantener el thinking desactivado, porque con thinking activo el modelo puede repetirse en sus pensamientos y no dar respuesta.
- Errores de LiteRT-LM esperados: el fichero de Qwen3.5-0.8B imprime múltiples líneas `ERROR: ... allow_blockwise was not true.` antes de la respuesta; no deben interpretarse como fallo total.
- Rendimiento muy sensible al número de hilos en CPU: `gemma-4-E2B-it-Q4_0-pure.gguf` no respondió en 280 s sin `-t`, y el autor recomienda `-t 4`.
- `Qwen3-0.6B_qualcomm_npu_p1024_ekv2048_chatcal.litertlm` no es ejecutable sin compilación previa para la NPU del Snapdragon SM8850.
- Los ficheros Qwen3.5-4B y Qwen3.5-9B son solo texto: no incluyen codificador de visión, por lo que no deben usarse en tareas multimodales.
- El repositorio ocupa 94,4 GB; descargar el conjunto completo no es viable en entornos con espacio o ancho de banda limitados.
- Las observaciones de ejecución proceden de builds concretos de llama.cpp (b12986, b12359, b12590) y de LiteRT-LM 0.21.0; versiones distintas pueden comportarse de otra manera.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mlboydaisuke/edge-llm-bench-files
- Licencia (ancla a la tabla de ficheros): https://huggingface.co/mlboydaisuke/edge-llm-bench-files#files
- Proyecto edge-llm-bench: https://github.com/john-rocky/edge-llm-bench
- Modelo base ccore/Qwen3.5-4B-3D-Coder: https://huggingface.co/ccore/Qwen3.5-4B-3D-Coder
- Modelo base Qwen/Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Modelo base Qwen/Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Modelo base Qwen/Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Modelo base Qwen/Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo base Qwen/Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo base ai9stars/G9v3-3B: https://huggingface.co/ai9stars/G9v3-3B
- Modelo base ibm-granite/granite-4.2-3b: https://huggingface.co/ibm-granite/granite-4.2-3b
- Modelo base mistralai/Ministral-3-8B-Instruct-2512: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512
- Modelo base google/gemma-4-26B-A4B-it: https://huggingface.co/google/gemma-4-26B-A4B-it
- Modelo base LiquidAI/LFM2.5-1.2B-Instruct: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Modelo base LiquidAI/LFM2.5-1.2B-Thinking: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Thinking
- Modelo base LiquidAI/LFM2.5-2.6B: https://huggingface.co/LiquidAI/LFM2.5-2.6B
- Modelo base openbmb/MiniCPM5-1B: https://huggingface.co/openbmb/MiniCPM5-1B
- Modelo base openbmb/MiniCPM5-2B: https://huggingface.co/openbmb/MiniCPM5-2B
- Modelo base ibm-granite/granite-4.2-8b: https://huggingface.co/ibm-granite/granite-4.2-8b
- Modelo base nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- Modelo base google/gemma-4-E2B-it: https://huggingface.co/google/gemma-4-E2B-it
- Modelo base Qwen/Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Modelo base Qwen/Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Instrucciones de compilacion para la NPU Qualcomm de Qwen3-0.6B: https://huggingface.co/mlboydaisuke/edge-llm-bench-files/blob/main/Qwen3-0.6B/HOW_MADE.md
