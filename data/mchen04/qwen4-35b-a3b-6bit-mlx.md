# mchen04/Qwen4-35B-A3B-6bit-MLX

## Resumen

Qwen4-35B-A3B-6bit-MLX es una cuantizacion de 6 bits en formato MLX del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario mchen04. Se trata de una conversión no podada (los 256 expertos de las 40 capas MoE se conservan íntegros, con `num_experts_per_tok=8`) pensada para ejecutarse en Apple Silicon mediante la librería MLX. El repositorio incluye un cargador de expertos de memoria acotada (`run_bounded.py`) que permite la inferencia en máquinas con 24 GiB de memoria unificada, como un Mac mini M4.

El modelo base es un transformer de mezcla de expertos (MoE) multimodal con aproximadamente 35.480 millones de parámetros residentes y 55.960 millones totales contando los embeddings por capa (PLE). El pipeline declarado es image-text-to-text, por lo que acepta entradas de imagen y texto. La licencia es Apache-2.0, heredada del modelo original.

Su relevancia radica en que demuestra una ruta práctica para servir un MoE multimodal de 35B en hardware de consumo Apple mediante cuantización agresiva (6,617 bits por parámetro efectivos) y un esquema de carga de expertos bajo demanda con caché LRU respaldada por mmap. No obstante, el rendimiento medido es muy bajo (en torno a 2 tok/s de decodificación en un M4 de 24 GiB) y el repositorio no tiene descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe), 40 capas MoE, 256 expertos por capa, top-8 |
| Parametros totales | 35.484.178.323 residentes; 55.960 millones incluyendo PLE |
| Parametros activos | No disponible (top_k=8 expertos por token, cifra exacta de activos no publicada) |
| Longitud de contexto | No disponible (se han medido pruebas a 128, 1024 y 4096 tokens de contexto, pero no se declara el máximo) |
| Tipos de cuantizacion | 6 bits afín (group_size=64) en proyecciones lineales y switch_mlp; 8 bits afín (group_size=64) en router gates; 6 bits afín (group_size=32) en PLE; bfloat16 sin cuantizar en torre de visión, normas, sesgos, conv1d, patch_embed y embeddings rotatorios/posicionales |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), con PLE almacenado aparte en `ple-store.json` (mmap) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 40 capas MoE y 256 expertos por capa, de los cuales se activan 8 por token (`num_experts_per_tok=8`). Incorpora además un componente de embeddings por capa (Per-Layer Embedding, PLE) que suma 20.480 millones de parámetros adicionales, así como una torre de visión para el procesamiento de imágenes. La cuantización de mchen04 conserva la totalidad de los expertos sin poda, aplicando 6 bits afín a las proyecciones lineales y `switch_mlp`, 8 bits a las compuertas del router (`mlp.gate`, `shared_expert_gate`) y 6 bits al PLE con `group_size=32`, almacenado de forma externa mediante mmap.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original, ya que la model card del repositorio cuantizado no los detalla. La innovación técnica destacable de esta publicación es el cargador de expertos de memoria acotada: mantiene residentes los pesos no MoE y sirve los expertos activos desde safetensors mapeados en memoria mediante una caché LRU con presupuesto de bytes y cero copias sobre Metal. La model card reporta paridad de conversión: 1.435 de 1.435 tensores de inferencia con paridad de ida y vuelta, 31 de 31 tensores especulativos `mtp.*` verificados bit a bit, tokenizador 6/6 exacto, plantilla de chat 31/31 tokens exactos y una torre de visión con similitud coseno de 0,9993 frente a la implementación PyTorch en bf16.

## Capacidades

- Generación de texto y razonamiento general, con resultados de 9/10 en un conjunto de evaluación de QA de texto retenido.
- Comprensión de imágenes y respuesta a preguntas visuales (pipeline image-text-to-text), con 3/4 en el conjunto de QA visual retenido.
- Razonamiento multi-paso y modo de pensamiento: la model card menciona tensores especulativos `mtp.*` (multi-token prediction) en el modelo base, aunque `mlx-vlm` los descarta en inferencia mediante `Qwen4Moe.sanitize()`.
- Procesamiento multimodal combinado de imagen y texto mediante el flag `--image` del cargador incluido.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Ejecución en Apple Silicon con memoria unificada limitada gracias al cargador de expertos bajo demanda.

## Casos de uso

- Inferencia local en Mac de memoria limitada: un desarrollador puede ejecutar un MoE multimodal de 35B en un Mac mini M4 de 24 GiB usando `run_bounded.py` con una caché de 8 GiB, manteniendo los pesos no MoE residentes y sirviendo los expertos activos desde disco.
- Prototipado de asistentes multimodales en estación de trabajo Apple: el modelo acepta imagen y texto, lo que permite construir demos de descripción de imágenes o QA visual sin depender de GPU dedicada.
- Evaluación de estrategias de cuantización: sirve como referencia para comparar precisión (PPL de 3,38 en 6 bits frente a 3,89 en 4 bits) y velocidad entre ediciones del mismo modelo dentro de la familia de mchen04.
- Investigación sobre carga de expertos bajo demanda: el cargador con caché LRU (tasa de acierto del 54,1% sobre 611.133 peticiones de expertos) es un banco de pruebas para estudiar el equilibrio entre memoria, latencia y tasa de acierto en MoE.
- Procesamiento por lotes de baja prioridad en hardware de consumo: dado el throughput de aproximadamente 2 tok/s, encaja en tareas asíncronas donde la latencia no es crítica, como resúmenes o clasificación de documentos con imágenes.
- Validación de paridad de conversión: los ficheros de evidencia incluidos permiten a un ingeniero verificar la fidelidad de la cuantización frente al modelo original antes de desplegarlo en producción.

## Benchmarks y rendimiento

Resultados medidos por el autor en un Mac mini M4 con 24 GiB de RAM unificada, con `run_bounded.py` y caché de 8 GiB, 64 tokens generados y 0 errores:

| Contexto | Prompt tok/s (mediana) | Decodificación tok/s (mediana) | Memoria Metal pico | Errores |
|---|---|---|---|---|
| 128 | 3,55 | 2,40 | 7,55 GiB | 0 |
| 1024 | 15,04 | 1,88 | 8,17 GiB | 0 |
| 4096 | 28,84 | 2,05 | 8,96 GiB | 0 |

Métricas de calidad reportadas por el autor:

| Métrica | Valor |
|---|---|
| Perplejidad retenida (543 tokens) | 3,3809 (mean_nll = 1,2181) |
| QA de texto retenido | 9/10 (90%) |
| QA visual retenido | 3/4 (75%) |
| Tasa de acierto de caché LRU de expertos | 54,1% (611.133 peticiones) |
| Bits efectivos por parámetro | 6,617 (residente) / 6,757 (total con PLE) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 27,34 GiB residentes para la inferencia completa; el cargador acotado reduce el uso a un pico de 7,55–8,96 GiB de memoria Metal con caché de 8 GiB. Tamaño total en disco: 44,07 GiB (repositorio de 47,3 GB).
- GPU recomendadas: Apple Silicon con memoria unificada. Verificado en Mac mini M4 de 24 GiB. En equipos con 48 GiB o más se puede usar `mlx_vlm.load` estándar sin el cargador acotado.
- GPU de consumo: no aplica a GPUs NVIDIA/AMD, ya que el formato es MLX y requiere Apple Silicon.
- Opciones de despliegue: MLX con `mlx-vlm` (commit fijado f7fcdbe), Python 3.12+, `transformers==5.26.0`, `huggingface_hub==2.5.0`, `mlx==0.32.5`. El repositorio incluye `run_bounded.py` y `reproduce.py`.
- Latencia y throughput: decodificación de 1,88–2,40 tok/s y prompt processing de 3,55–28,84 tok/s según contexto, medidos en M4 de 24 GiB.

## Comparativa con modelos similares

Comparación con las ediciones hermanas del mismo autor sobre el mismo modelo base:

| Edición | Expertos | Precisión | Memoria residente / disco | PPL retenida | QA texto | QA visión | Decodificación M4 tok/s (128/1024/4096) |
|---|---|---|---|---|---|---|---|
| 6bit-MLX (esta) | 256 (100%) | 6 bits | 27,34 / 44,07 GiB | 3,38 | 9/10 | 3/4 | 2,40 / 1,88 / 2,05 |
| 4bit-MLX | 256 (100%) | 4 bits | 19,19 / 31,15 GiB | 3,89 | 9/10 | 4/4 | 3,75 / 3,07 / 3,48 |
| REAP192-4bit-MLX | 192 (75%) | 4 bits | 14,96 / 26,88 GiB | 3,69 | 9/10 | 4/4 | 38,7 / 38,6 / 34,8 |
| REAP128-4bit-MLX | 128 (50%) | 4 bits | 10,74 / 22,66 GiB | 4,11 | 10/10 | 3/4 | 39,4 / 38,8 / 34,8 |
| REAP128-6bit-MLX | 128 (50%) | 6 bits | 15,14 / 32,06 GiB | 3,77 | 10/10 | 3/4 | 27,3 / 27,0 / 25,5 |

Las ediciones REAP, al podar expertos, caben residentes en memoria y logran un throughput entre 15 y 20 veces superior en el mismo hardware, a costa de mayor perplejidad y pérdida de cobertura de expertos. Comparación con modelos de otras familias: no disponible en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento muy bajo: la decodificación de aproximadamente 2 tok/s en un M4 de 24 GiB hace inviable el uso interactivo en tiempo real.
- La cuantización a 6 bits introduce degradación medible: PPL de 3,38 frente a valores del modelo original no publicados en esta ficha; la QA visual cae a 3/4.
- El cargador acotado depende de una caché LRU con tasa de acierto del 54,1%; los fallos de caché implican accesos a disco y latencias variables.
- Requiere versiones fijadas de dependencias (`mlx==0.32.5`, `transformers==5.26.0`, commit concreto de `mlx-vlm`); actualizaciones no verificadas pueden romper la paridad.
- Exclusivo de Apple Silicon: no es desplegable en CUDA, ROCm ni CPU convencional en este formato.
- Los tensores especulativos `mtp.*` se descartan en inferencia, por lo que la decodificación especulativa del modelo base no está aprovechada.
- Idiomas soportados no declarados; no se puede garantizar cobertura multilingüe sin validación propia.
- Repositorio sin descargas ni likes en el momento de la consulta: no hay validación independiente de los resultados del autor.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre la fidelidad de la cuantización en dominios distintos a los evaluados.
- Riesgo de alucinación y sesgos del modelo base no documentados en esta información.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mchen04/Qwen4-35B-A3B-6bit-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Edición 4 bits sin podar: https://huggingface.co/mchen04/Qwen4-35B-A3B-4bit-MLX
- Edición REAP192 4 bits: https://huggingface.co/mchen04/Qwen4-35B-A3B-REAP192-4bit-MLX
- Edición REAP128 4 bits: https://huggingface.co/mchen04/Qwen4-35B-A3B-REAP128-4bit-MLX
- Edición REAP128 6 bits: https://huggingface.co/mchen04/Qwen4-35B-A3B-REAP128-6bit-MLX
- Repositorio mlx-vlm (commit fijado): https://github.com/Blaizzy/mlx-vlm/tree/f7fcdbe30c6258aee2c4cc0455f61ecfa0bd3c0d
