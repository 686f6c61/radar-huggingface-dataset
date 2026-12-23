# Luke6allo/Qwen4-35B-A3B-Unbound-EXL3-16GB

## Resumen

Qwen4-35B-A3B-Unbound-EXL3-16GB es una cuantización EXL3 de 16 GB de VRAM del modelo Qwen4-35B-A3B-Unbound v2.0 de nokeep, a su vez derivado del Qwen4-35B-A3B de Alibaba. Se trata de un modelo de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, orientado a tareas de texto e imagen (pipeline image-text-to-text) con soporte de razonamiento extendido y visión.

La relevancia de esta ficha reside en que permite ejecutar un modelo MoE de 35B en una GPU de consumo con 16 GB de VRAM (probado en AMD Radeon RX 9070 XT) mediante cuantización agresiva a 2,99 bpw en el decodificador, manteniendo el head y los mixers a 6 bpw, los expertos compartidos a 7 bpw y los indexadores QSA a 8 bpw, además de conservar la torre de visión y las hyper-connections en BF16/FP16. El modelo incorpora decodificación especulativa MTP y DFlash2, contexto de 256k tokens y soporte para vLLM y ExLlamaV3.

Al ser una variante "abliterated" y "uncensored", el modelo sigue instrucciones que la versión original rechaza, sin capa de seguridad añadida, por lo que requiere moderación propia en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) con capas GDN y QSA, hyper-connections, MTP head, torre de visión |
| Parametros totales | 35B (según nombre del modelo; recuento sin verificar) |
| Parametros activos | ~3B (según nombre del modelo; recuento sin verificar) |
| Longitud de contexto | 256k tokens (Octave KV + HiSparse host KV + prefix caching) |
| Tipos de cuantizacion | EXL3: 2,99 bpw decodificador, 6 bpw head/mixers, 7 bpw expertos compartidos, 8 bpw indexadores QSA, MTP a 3/5/7 bpw; PLE y visión en BF16/FP16 |
| Idiomas soportados | en, zh, multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (EXL3), tokenizer.json, chat_template.jinja, tiktoken.model |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con capas GDN (gated delta network) y QSA (atención dispersa con indexadores), hyper-connections y un MTP head para decodificación especulativa. La variante Unbound v2.0 de nokeep es una reconstrucción "clean-slate" en BF16 con 0 fugas CJK y PLE/visión/MTP bit-exactos respecto al original. No se dispone de datos sobre el número de tokens de entrenamiento ni sobre la composición del dataset.

La cuantización se realizó con ExLlamaV3 v1.7.5 usando codebook `mcg`, `out_scales: auto`, `--scaled_hessian`, `-mae 0.01 -mar 409600` y calibración multidominio de 400 × 2048. La asignación de bits prioriza las capas PLE-adyacentes (L00–L03), las 10 capas QSA, las capas de tap DFlash2 y todas las capas L15–L39 a (3,3,3), dejando solo 9 capas GDN intermedias (L04–L06, L08–L10, L12–L14) a (2,2,3). Los embeddings por capa (PLE) se mantienen en BF16 sin cuantizar (38,15 GiB, mmap desde RAM del host, con sidecar `int8row` opcional de 19,4 GiB).

## Capacidades

- Generación de texto y razonamiento con modo thinking (etiquetas think).
- Comprensión de imagen y texto (pipeline image-text-to-text) con torre de visión en BF16.
- Generación de código y matemáticas (capacidad esperable del modelo base; sin benchmarks publicados en la información disponible).
- Soporte multilingüe: inglés, chino y otros idiomas.
- Contexto largo de hasta 256k tokens con KV en host y prefix caching.
- Decodificación especulativa mediante MTP head integrado y DFlash2 `N=6` o MTP-3.
- Compatibilidad con vLLM (`--tokenizer-mode hf`) y ExLlamaV3.
- Capacidades de agente y multi-step reasoning: no confirmadas explícitamente en la información disponible.
- Tool calling / function calling: no confirmado explícitamente en la información disponible.

## Casos de uso

- Atención al cliente automatizada: el contexto de 256k tokens permite gestionar conversaciones multi-turno con historial extenso y documentos adjuntos, siempre que se añada una capa de moderación propia por el carácter uncensored del modelo.
- Análisis de documentos e imágenes: el pipeline image-text-to-text permite extraer información de capturas, diagramas o documentos escaneados junto con texto, con la torre de visión en BF16 para preservar calidad.
- Generación de código en producción: el modelo puede integrarse en pipelines de CI/CD para revisión y generación de código, aunque el soporte de tool calling no está confirmado explícitamente y debe validarse.
- Asistente de razonamiento local en estación de trabajo: con 16 GB de VRAM en una GPU de consumo (RX 9070 XT) se puede servir el modelo con decodificación especulativa para tareas de análisis y resumen de documentos largos.
- Procesamiento de contexto largo: resumen y extracción sobre documentos de hasta 256k tokens usando KV en host y prefix caching, útil para contratos, informes o bases de código extensas.
- Investigación sobre modelos abliterated: el modelo sirve para estudiar el comportamiento de modelos sin capa de seguridad y comparar con la versión stock, en entornos controlados y con moderación externa.
- Despliegue en hardware AMD RDNA4: el repositorio incluye scripts y kernels `exl3rocm` para gfx1201, lo que permite servir el modelo en GPUs AMD de 16 GB con vLLM o ExLlamaV3.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 16 GB (diseñado para caber en una GPU de 16 GB).
- GPU recomendadas: AMD Radeon RX 9070 XT 16 GB (probado); otras GPU de 16 GB o más con soporte EXL3/ROCm; GPU NVIDIA con soporte ExLlamaV3 o vLLM (no confirmado en la información disponible).
- Cabe en GPU de consumo: sí, en modelos de 16 GB como la RX 9070 XT.
- Opciones de despliegue: ExLlamaV3, vLLM (`--tokenizer-mode hf`), script `serve-qwen4.sh` de Luke458/qwen4-35b-exl3-rdna4.
- RAM del host: los PLE en BF16 (38,15 GiB) se mapean desde RAM del host, por lo que se requiere al menos ~40 GiB de RAM libre (o el sidecar `int8row` de 19,4 GiB).
- Almacenamiento: tamaño del repo 73,1 GB; en btrfs se recomienda desactivar compresión transparente (`chattr +m`) para evitar descompresión zstd en lecturas aleatorias de 4 KiB.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Luke6allo/Qwen4-35B-A3B-Unbound-EXL3-16GB | 35B totales / ~3B activos | 256k | Apache-2.0 | Hugging Face, 129 descargas |
| nokeepai/Qwen4-35B-A3B-Unbound | 35B totales / ~3B activos | no disponible | Apache-2.0 | Hugging Face (modelo base) |
| Qwen/Qwen4-35B-A3B | 35B totales / ~3B activos | no disponible | Apache-2.0 | Hugging Face (modelo original) |

La diferencia principal frente al modelo base y a la variante Unbound sin cuantizar es el tamaño en disco y VRAM: la versión EXL3 reduce el decodificador a 2,99 bpw para caber en 16 GB, a costa de una posible pérdida de precisión no medida en benchmarks publicados.

## Limitaciones y advertencias

- Modelo abliterated y uncensored: sigue instrucciones que la versión stock rechaza, sin capa de seguridad añadida; no debe exponerse directamente a usuarios finales sin moderación propia.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni benchmarks en la información disponible.
- La cuantización a 2,99 bpw en el decodificador puede degradar la calidad frente al BF16 original; no hay datos de evaluación que lo cuantifiquen.
- Los PLE se mantienen en BF16 (38,15 GiB) y se mapean desde RAM del host, lo que exige RAM suficiente y almacenamiento rápido; en btrfs con compresión transparente activa el rendimiento se degrada.
- Idiomas: la model card declara en, zh y multilingüe, pero no se detalla la cobertura ni la calidad por idioma.
- El recuento de parámetros (35B totales, ~3B activos) procede del nombre del modelo y está marcado como no verificado.
- Soporte de tool calling y de agentes no confirmado explícitamente.
- Compatibilidad con vLLM y ExLlamaV3 declarada, pero probada específicamente en AMD RDNA4 (gfx1201); el rendimiento en otras plataformas no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/Luke6allo/Qwen4-35B-A3B-Unbound-EXL3-16GB
- Modelo base (Unbound v2.0): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Sitio de nokeep: https://nokeep.ai
- Repositorio de despliegue RDNA4: https://github.com/Luke458/qwen4-35b-exl3-rdna4
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
