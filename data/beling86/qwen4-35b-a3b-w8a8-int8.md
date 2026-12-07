# Beling86/Qwen4-35B-A3B-W8A8-INT8

## Resumen

Qwen4-35B-A3B-W8A8-INT8 es una cuantización mixta de precisión en formato W8A8 INT8 del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario Beling86 bajo licencia Apache 2.0. El objetivo declarado es preservar la fidelidad del modelo original mejor que la cuantización oficial FP8, manteniendo intactos en BF16 todos los pesos densos, de atención, de hyper-conexiones, MTP y PLE, y cuantizando únicamente las capas de expertos del MoE. Está pensada específicamente para GPUs Ampere (sm_80/sm_86, como la A100 o la CMP 170HX de 64 GB) y para servir con vLLM.

El checkpoint deriva de un modelo de arquitectura MoE con 40 capas (30 GDN y 10 QSA), 256 expertos con top-8, hyper-conexiones de 4 flujos, una tabla PLE de 20,48B y una capa MTP QSA. Los pesos safetensors reales suman 56.376.690.595 parámetros totales, aunque el nombre comercial "35B-A3B" sugiere del orden de 35B totales y unos 3B activos por token. El repositorio ocupa 83,9 GB en disco.

La relevancia de esta ficha es doble: por un lado documenta una técnica de cuantización concreta (protección de capas calientes en BF16, calibración de 524.288 tokens, SmoothQuant frente a MSE-clipping) y, por otro, ofrece métricas de divergencia KL frente al modelo profesor en BF16 y frente a la versión FP8 oficial, lo que permite evaluar el coste real de comprimir a INT8 un MoE de este tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (Qwen4MoeForConditionalGeneration): 40 capas, 30 GDN + 10 QSA, 256 expertos top-8, hyper-conexiones de 4 flujos, tabla PLE de 20,48B, 1 capa MTP QSA |
| Parametros totales | 56.376.690.595 (dato real de safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | Aproximadamente 3B por token segun la nomenclatura A3B (no confirmado en la informacion disponible) |
| Longitud de contexto | No disponible como cifra explicita; la model card reporta 295.393 tokens de KV QSA FP8 en una GPU de 64 GB, lo que sugiere ventanas de contexto muy largas |
| Tipos de cuantizacion | W8A8 INT8 (compressed-tensors, pesos simetricos per-channel con escalas FP32, activaciones INT8 dinamicas per-token); 4 capas MoE calientes y todos los tensores no-expertos en BF16; modo alternativo W8A16 via backend humming |
| Idiomas soportados | Ingles, chino y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), 20 shards, 56.357 tensores |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 40 capas que combina 30 capas GDN (gated delta network) con 10 capas QSA, 256 expertos con enrutamiento top-8, hyper-conexiones de 4 flujos, una tabla PLE (parameter lookup embedding) de 20,48B y una capa MTP (multi-token prediction) basada en QSA. Esta ficha no describe el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO), ya que esa información no aparece en la documentación disponible; solo se documenta el proceso de cuantización.

La cuantización se construyó con una calibración de 524.288 tokens en seis dominios (chat, código agéntico, código, matemáticas/razonamiento, contexto largo y prosa general), usando el tokenizador tiktoken nativo de Qwen4 con preservación de tokens de protocolo. Se detectaron picos extremos en la proyección intermedia SwiGLU de capas concretas (L22 con pico 9.920, L33 con 716, L39 con 632, L37 con 576) y el mayor error de activación en L0, L6 y L7. La estrategia final protege esas cuatro capas calientes (L0, L6, L7, L22) en BF16 y cuantiza las 36 capas MoE restantes con INT8 simétrico per-channel con clipping MSE. Se comparó SmoothQuant exacto (potencias de 2) frente a clipping MSE; la protección de capas calientes redujo la KL media de 0,03889 a 0,03487 y la KL de contexto largo de 0,07624 a 0,06499. El checkpoint admite dos backends en vLLM sobre SM80: triton para W8A8 INT8 real y humming para W8A16 sin error de activación.

## Capacidades

- Generación de texto y razonamiento multi-turno, heredadas del modelo base Qwen4-35B-A3B.
- Procesamiento de código y matemáticas (el calibrado incluye dominios específicos de código agéntico y razonamiento matemático).
- Capacidades de agente y razonamiento multi-paso, con soporte de tokens de protocolo de chat (`<|im_start|>`, `<|im_end|>`) y etiquetas think.
- Multi-token prediction (MTP) disponible en BF16, útil para decodificación especulativa.
- Soporte multilingüe (inglés, chino y otros idiomas).
- Capacidad de contexto largo gracias a las capas QSA y a la ventana de KV reportada.
- Tool calling / function calling: no confirmado explícitamente en la información disponible.
- Visión: la torre visual fue eliminada (`language_model_only: true`), por lo que este checkpoint es solo texto.

## Casos de uso

- Servicio de inferencia en GPUs Ampere de 64 GB: el checkpoint cabe en una sola GPU con 39,97 GiB de backbone más MTP en BF16 y permite servir con vLLM usando el backend triton o humming, lo que lo hace adecuado para despliegues en A100 o CMP 170HX sin necesidad de clústeres multi-GPU.
- Atención al cliente y asistentes conversacionales de contexto largo: los 295.393 tokens de KV QSA FP8 permiten gestionar conversaciones multi-turno con historiales extensos y documentos adjuntos en una única GPU.
- Generación de código en pipelines de CI/CD: el modelo conserva capacidades de código y puede integrarse en herramientas de revisión automática o generación de parches, aunque el soporte de tool calling no está confirmado.
- Razonamiento matemático y análisis técnico: útil para asistentes de resolución de problemas y explicación de cálculos, con la ventaja de que la cuantización mantiene una divergencia KL baja frente al profesor.
- Despliegue con offload de la tabla PLE: los 38,15 GiB de PLE en BF16 pueden descargarse a disco o CPU con `--engram-config`, lo que libera VRAM para aumentar el tamaño de lote o la longitud de contexto.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir el impacto de INT8 frente a FP8 en modelos MoE, gracias a sus métricas de KLD publicadas.
- Investigación en eficiencia de modelos: el checkpoint documenta una metodología replicable de calibración y protección de capas, útil para estudiar técnicas de compresión.

## Benchmarks y rendimiento

| Modelo / modo | KL media (48×512) | KL mediana | KL P99.9 | ΔNLL | Top-1 |
|---|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B-W8A8-INT8, triton W8A8 | 0,03487 | 0,00696 | 2,416 | -0,00070 | 93,77% |
| Qwen4-35B-A3B-W8A8-INT8, humming W8A16 | 0,03447 | 0,00658 | no disponible | -0,00422 | 93,83% |
| Qwen4-35B-A3B-FP8 oficial (W8A8 Hopper 1×128 E4M3) | 0,044428 | 0,008866 | no disponible | no disponible | no disponible |

En contexto largo (4×4096), la KL media es de 0,06499 con triton W8A8 y de 0,05669 con humming W8A16, frente a la referencia FP8 oficial. La model card indica que la perturbación mínima en BF16 (sin cuantización) ya produce KL de 0,0338 y 93,05% de top-1, por lo que el margen de mejora es limitado. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 39,97 GiB para el backbone más MTP en BF16; 38,57 GiB en VRAM viva sin MTP; la tabla PLE añade 38,15 GiB que pueden descargarse a CPU o disco.
- GPU recomendadas: Ampere sm_80/sm_86 (A100, CMP 170HX de 64 GB) y Ada/Hopper para servir con vLLM.
- Cabe en GPU de consumo: no de forma completa; requiere al menos 40 GiB para el backbone, por lo que no cabe en RTX 4090 (24 GB) sin offload agresivo.
- Opciones de despliegue: vLLM con backend triton (W8A8 INT8) o humming (W8A16); compatible con `--engram-config` para offload de PLE a disco o CPU.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-W8A8-INT8 (este) | 56,38B totales, ~3B activos | No disponible (KV de 295.393 tokens) | W8A8 INT8 mixta | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-FP8 oficial | 35B-A3B | No disponible | FP8 E4M3 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (base BF16) | 35B-A3B | No disponible | BF16 | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base, ya que no se dispone de datos de otros modelos de la misma categoría en la información proporcionada. El checkpoint INT8 logra una KL media entre un 16% y un 22% inferior a la FP8 oficial, con un coste de 3,0 GiB adicionales de VRAM y 22,1 GiB más de disco por la PLE en BF16.

## Limitaciones y advertencias

- La torre visual fue eliminada: el modelo es solo texto y no procesa imágenes.
- La cuantización INT8 introduce una divergencia mínima pero no nula (KL media de 0,03487 en el mejor caso), con un top-1 del 93,77% frente al profesor BF16.
- El rendimiento en tareas de razonamiento o código no está validado con benchmarks estándar en la información disponible; las métricas publicadas son de divergencia KL, no de calidad de tarea.
- El soporte de tool calling y function calling no está confirmado explícitamente.
- El tamaño del repositorio (83,9 GB) y la tabla PLE de 38,15 GiB complican el despliegue en entornos con poca VRAM o disco.
- Requiere `trust_remote_code=True` por el tokenizador tiktoken personalizado.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; se heredan del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base.
- La model card advierte de que parte de las métricas se midieron con semillas de calibración concretas; no se reportan evaluaciones independientes.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/Beling86/Qwen4-35B-A3B-W8A8-INT8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización FP8 oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
