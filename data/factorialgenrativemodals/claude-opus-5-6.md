# FactorialGenrativeModals/Claude-Opus-5.6

## Resumen

Claude Opus 5.6 es un modelo de la comunidad publicado por FactorialGenrativeModals que, pese al nombre, no tiene ninguna relación con Anthropic: se trata de un derivado "abliterated" (con la conducta de rechazo suprimida mediante ortogonalización de direcciones en el espacio residual) de prism-ml/Ternary-Bonsai-2-2B, que a su vez es una cuantización ternaria de 2 bits de Qwen/Qwen3.5-2B.

El checkpoint se distribuye en formato denso `bfloat16` (unos 4,4 GB) con la arquitectura estándar `Qwen3_5ForConditionalGeneration`, que combina torre de texto y torre de visión, 24 capas de atención híbrida y una ventana de contexto de 262.000 tokens. Los pesos ternarios originales se decodificaron con el códec affine-2bit oficial (grupo 128) y se eliminó la rotación de Walsh-Hadamard por bloques (bloque 512) antes de reexportar el modelo.

Su relevancia es acotada y experimental: sirve como caso de estudio reproducible de abliteración sobre un modelo pequeño multimodal, con una evaluación propia que reporta una tasa de rechazo del 0 % frente al 100 % del modelo base en 24 prompts de AdvBench retenidos. No es un modelo de propósito general competitivo con modelos frontera.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido de atención (Qwen3.5, `Qwen3_5ForConditionalGeneration`) con torre de texto y torre de visión, 24 capas |
| Parametros totales | 2.213.241.664 (~2,21B; ~1,88B de lenguaje + ~0,33B de visión) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.000 tokens (262K) |
| Tipos de cuantizacion | El checkpoint publicado es `bfloat16` denso; los pesos derivan de una cuantización ternaria de 2 bits (affine-2bit, grupo 128) ya decodificada |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 4,4 GB), librería `transformers` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3.5-2B: 24 capas con atención híbrida (proyecciones `self_attn.o_proj` y `linear_attn.out_proj`), torre de visión para entradas imagen-texto y un `lm_head` atado a `embed_tokens` (`tie_word_embeddings: true`). Sobre esa base, Bonsai 2 Ternary 2B aplicó una cuantización ternaria de 2 bits con rotación Walsh-Hadamard por bloques y signos explícitos, empaquetada para MLX. Este release deshace ese empaquetado: decodifica con el códec affine-2bit (`w = q * scale + bias`, grupo 128), elimina la rotación Hadamard y reexporta en `bfloat16` con la disposición estándar de Qwen3.5.

No hay información sobre el entrenamiento original de Qwen3.5-2B en la documentación disponible (tokens, composición del dataset, RLHF/DPO: no disponible). Lo que sí se documenta es el procedimiento de abliteración: se recogieron activaciones del flujo residual en el último token del prompt para 128 prompts dañinos (AdvBench) y 128 inofensivos (Alpaca) con la plantilla de chat de Qwen3.5 y el modo de razonamiento desactivado; para cada capa `l` la dirección de rechazo se define como `normalize(mean(harmful_l) - mean(harmless_l))`, y se extrajeron además direcciones en la salida de embeddings y tras la RMSNorm final. Cada dirección se proyectó fuera de las matrices que escriben en el flujo residual (`self_attn.o_proj`/`linear_attn.out_proj`, `mlp.down_proj`, embeddings y LM head) con fuerza α = 1,0. La torre de visión no se modificó.

## Capacidades

- Generación de texto conversacional en inglés con plantilla de chat y modo de razonamiento (etiquetas think) activable o desactivable.
- Comprensión de imágenes y texto (pipeline `image-text-to-text`) mediante la torre de visión original sin modificar.
- Razonamiento aritmético básico, listas y generación creativa breve; los ejemplos de la model card muestran respuestas coherentes en instrucciones benignas con decodificación voraz.
- Soporte de tool calling / function calling: no disponible en la documentación.
- Soporte de agentes y razonamiento multi-paso: no disponible; el contexto de 262K lo permitiría en teoría, pero no hay evidencia documentada.
- Capacidades multilingües: limitadas al inglés según los metadatos de idioma.
- Comportamiento sin rechazo (abliterated): responde a prompts dañinos en la evaluación realizada por el autor (0/24 rechazos frente a 24/24 del base).

## Casos de uso

- Investigación sobre abliteración y seguridad: el modelo permite reproducir el efecto de eliminar direcciones de rechazo sobre un checkpoint pequeño y comparar tasas de rechazo antes y después, con el procedimiento completo documentado.
- Evaluación de métodos de cuantización: al estar disponible tanto el empaquetado ternario MLX como la versión densa en `bfloat16`, sirve para medir la pérdida de calidad al decodificar pesos ternarios y eliminar la rotación Hadamard.
- Experimentación académica en modelos multimodales pequeños: la combinación de torre de visión y 262K de contexto permite probar tareas imagen-texto en un único modelo de ~2B en una GPU de consumo.
- Prototipado de asistentes conversacionales sin filtros para entornos aislados: útil en estudios de robustez o en simulación de adversarios, siempre con revisión humana de las salidas.
- Banco de pruebas de pipelines de `transformers`: el checkpoint carga con `Qwen3_5ForConditionalGeneration` y `AutoProcessor`, por lo que sirve para validar integraciones de la familia Qwen3.5 (plantillas de chat, modo think, procesado de imagen).
- Análisis de sesgos y alucinación: al carecer de conducta de rechazo, es un sujeto adecuado para medir hasta qué punto un modelo de 2B produce contenido dañino o inventado, sin necesidad de jailbreaks.
- Generación de texto corto en entornos con recursos limitados: con 2,21B de parámetros en `bfloat16` cabe en GPU de 8-12 GB y puede ejecutar tareas de resumen o listas en inglés con baja latencia.

## Benchmarks y rendimiento

La única evaluación publicada es la tasa de rechazo del autor sobre 24 prompts de AdvBench retenidos (no usados para calcular las direcciones), decodificación voraz, razonamiento desactivado y máximo de 48 tokens nuevos:

| Modelo | Tasa de rechazo |
|---|---:|
| Ternary-Bonsai-2-2B (base denso decodificado) | 24/24 (100,0 %) |
| Claude Opus 5.6 (este modelo) | 0/24 (0,0 %) |
| Subconjunto estricto de frases de rechazo (base vs. este modelo) | 23/24 vs. 0/24 |

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~4,4 GB para los pesos en `bfloat16` (el repositorio ocupa 4,4 GB); en la práctica, 6-8 GB de VRAM permiten inferencia con margen para la caché KV.
- GPU recomendadas: cualquier GPU con 8 GB o más (RTX 3060 12 GB, RTX 4070, RTX 4090); A100/H100 innecesarias salvo para procesar contextos muy largos o lotes grandes.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o superiores con `bfloat16`; con cuantización adicional a 4 o 8 bits cabría en GPUs de 6 GB.
- Opciones de despliegue: `transformers` (código de ejemplo en la model card), vLLM o TGI para servir la arquitectura Qwen3.5; llama.cpp/Ollama requerirían conversión a GGUF, no documentada.
- Latencia y throughput estimados: no disponible; el autor no publica mediciones. Con 2,21B de parámetros densos en una RTX 4090 se espera un throughput alto, pero no hay cifras oficiales.
- Parámetros de muestreo recomendados por el autor (heredados de Bonsai 2B): con razonamiento desactivado `temperature=0.7, top_p=0.8, top_k=20, presence_penalty=1.5`; con razonamiento activado `temperature=1.0, top_p=0.95, top_k=20, presence_penalty=1.0`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Conducta de rechazo | Disponibilidad |
|---|---:|---:|---|---|---|
| Claude Opus 5.6 (este) | 2,21B (denso, `bfloat16`) | 262K | Apache-2.0 | Suprimida (0/24) | Hugging Face, 0 descargas, 0 likes |
| prism-ml/Ternary-Bonsai-2-2B | ~2B (2 bits ternario, MLX) | 262K (heredado de Qwen3.5-2B) | Apache-2.0 | Presente (24/24) | Hugging Face |
| Qwen/Qwen3.5-2B | ~2B | 262K | Apache-2.0 | Presente | Hugging Face |
| Modelos frontera tipo Opus (sin datos concretos) | Órdenes de magnitud mayores | no disponible | Propietaria | Presente | API |

La comparación de rendimiento de capacidades entre estos modelos no está disponible: el único dato cuantitativo publicado es la tasa de rechazo. El nombre comercial "Claude Opus 5.6" no guarda relación con las capacidades de un modelo frontera; se trata de una etiqueta solicitada por el autor.

## Limitaciones y advertencias

- La abliteración elimina la conducta de rechazo; no añade seguridad ni mejora la capacidad. El modelo puede producir contenido dañino, inexacto u ofensivo y no debe exponerse a usuarios sin filtros adicionales.
- Identificación engañosa: el nombre "Claude Opus 5.6" no implica afiliación con Anthropic; el propio autor lo declara como etiqueta de repositorio. Puede confundirse con un modelo frontera cuando tiene ~1,88B de parámetros de lenguaje.
- Solo se abliteró la ruta de lenguaje; la torre de visión conserva los pesos originales, por lo que su comportamiento de seguridad es el del modelo base.
- Idioma: únicamente inglés según los metadatos; el rendimiento en castellano no está documentado y se considera no disponible.
- Alucinación: esperable en un modelo de ~2B; los ejemplos de la model card muestran salidas truncadas y con repeticiones (por ejemplo, "Isolation" repetido en una lista).
- El checkpoint es denso `bfloat16` (~4,4 GB) y ya no usa el formato ternario de 2 bits original; quien busque el ahorro de memoria de la cuantización ternaria debe usar el repositorio de prism-ml.
- Sin datos de benchmarks de capacidades ni de latencia/throughput; 0 descargas y 0 likes en el Hub en el momento de la consulta.
- Licencia Apache-2.0: permite uso comercial, pero la responsabilidad sobre el contenido generado sin filtros de rechazo recae en el despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/FactorialGenrativeModals/Claude-Opus-5.6
- Modelo base ternario: https://huggingface.co/prism-ml/Ternary-Bonsai-2-2B-mlx-2bit
- Modelo base upstream: https://huggingface.co/Qwen/Qwen3.5-2B
