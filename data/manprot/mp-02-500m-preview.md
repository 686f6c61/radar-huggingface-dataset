# Manprot/MP-02-500M-Preview

## Resumen

MP-02-500M-Preview es un modelo de lenguaje base de tipo decoder-only desarrollado por el equipo Manprot, entrenado desde cero con una arquitectura propia denominada Looped Menro (`menro-loop`). Cuenta con 490.794.496 parámetros únicos y una peculiaridad estructural relevante: solo tiene 16 bloques únicos de transformer, pero los 12 bloques centrales se ejecutan dos veces, lo que da como resultado 28 capas efectivas. Esta recurrencia de profundidad reduce el número de parámetros manteniendo una profundidad computacional mayor.

Se trata de un checkpoint de vista previa (preview) detenido deliberadamente en el paso 8.290, antes del inicio de la fase de decaimiento de la tasa de aprendizaje (WSD, `decay_start=8.392`), con el objetivo de poder continuar el preentrenamiento sobre un corpus ampliado en enero de 2027. Ha sido entrenado con 4.340 millones de tokens y una ventana de contexto de 4.096 tokens, con soporte declarado para inglés, polaco y francés, además de código.

Es relevante ahora como ejemplo de arquitectura recurrente en profundidad aplicada a modelos pequeños multilingües, y como base pura (no instruida) para experimentación. No es un modelo de chat ni sigue instrucciones: completa texto y código de forma cruda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped Menro (`menro-loop`), decoder-only con recurrencia de profundidad (2 prelude + 12 bloques core compartidos × 2 loops + 2 coda = 28 capas efectivas) |
| Parametros totales | 490.794.496 (100,7M de embeddings + 390,1M de cuerpo, embeddings atados) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (tabla RoPE con theta=500000) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | inglés (en), polaco (pl), francés (fr); tokenizador con soporte de código |
| Licencia | to-be-decided (etiquetada como `other`) |
| Formato de pesos | safetensors (bf16); repositorio de 1,0 GB |

## Arquitectura y entrenamiento

La arquitectura Looped Menro aplica recurrencia de profundidad: dos bloques de preludio procesan la entrada, seguidos de 12 bloques core compartidos que se ejecutan dos veces con embeddings de paso por loop aprendidos (`loop_emb`) y residuales de anclaje de entrada con compuerta (`loop_gate`), y finalmente dos bloques de coda. La atención es Grouped-Query Attention con 12 cabezas de consulta y 2 de clave/valor (`head_dim=128`), con QK-RMSNorm y RoPE de theta 500000. El MLP usa pre-norm RMSNorm y SwiGLU con `ffn_dim=4096` sin sesgos, y los embeddings de tokens están atados con un vocabulario de 65.536 entradas (tokenizador `menro-tok v0`, BPE, con tokens especiales para ChatML, think, tool y vision).

El entrenamiento usó 4.341.104.640 tokens (4.412.603.929 tokens empaquetados de entrenamiento, con 12.343.386 de validación reservados) a `seq_len=2048`, batch global de 524.288 tokens, precisión mixta bf16 y `z_loss=1e-4`. El optimizador combina Muon para matrices 2D del cuerpo y AdamW para embeddings y normas, con un schedule WSD (`lr=2e-3`, 500 pasos de warmup) y sin pasos saltados ni descartes de Muon en los 8.290 pasos. El corpus se descontaminó con n-gramas de 13 contra el conjunto de evaluación y se compone de fineweb-edu (27,6%), código de OpenCoder (22,8%), Gutenberg (9,8%), FineWeb2-HQ polaco (9,6%) y francés (8,7%), FineWeb (7,4%), finemath (6,3%), Wikipedia inglesa (3,7%), writingprompts (3,6%) y opus-100 en-pl (0,5%).

## Capacidades

- Generación de texto por continuación de prompt, sin alineación instruccional.
- Generación de código en C, Python y otros lenguajes web, gracias al 22,8% del corpus dedicado a código.
- Modelado de matemáticas básicas (corpus finemath al 6,3%), con errores aritméticos frecuentes.
- Capacidad multilingüe limitada a inglés, polaco y francés, con peor rendimiento en polaco (BPB 1,0493) que en inglés (BPB 0,9333 en Wikipedia).
- Tokenizador preparado para tokens especiales de ChatML, etiquetas think, tool y vision, aunque el modelo no ha sido entrenado para usarlos de forma funcional.
- No soporta tool calling ni function calling de forma efectiva en este checkpoint.
- No soporta razonamiento multi-paso orientado a agentes ni modo thinking operativo.
- No dispone de capacidades de visión ni audio pese a los tokens reservados en el tokenizador.

## Casos de uso

- Investigación en arquitecturas recurrentes de profundidad: sirve para estudiar el efecto del loop de bloques core sobre la pérdida de validación y comparar con transformers densos de tamaño similar.
- Generación de texto de dominio general en inglés: continuación de artículos, resúmenes de Wikipedia o textos educativos con contexto de hasta 4.096 tokens.
- Completado de código en entornos de desarrollo internos: puede autocompletar fragmentos en C y Python, útil como banco de pruebas para pipelines de asistencia de código antes de escalar a modelos mayores.
- Experimentos de preentrenamiento multilingüe en, pl, fr: base para estudiar transferencia entre lenguas y calibrar corpus mixtos en modelos pequeños.
- Fine-tuning supervisado para tareas concretas: al ser un base puro, es un punto de partida razonable para ajuste con datos propios en clasificación o generación acotada.
- Evaluación de tokenizadores y descontaminación: el tokenizador `menro-tok v0` y el pipeline de decontaminación por 13-gramas pueden reutilizarse como referencia metodológica.
- Benchmarking de infraestructura de inferencia: con 490M de parámetros en bf16, sirve para medir latencia y throughput en GPUs de consumo antes de desplegar modelos mayores.

## Benchmarks y rendimiento

Resultados zero-shot con `n=500` y evaluación por log-likelihood, medidos en el paso 8.000 (pre-cooldown):

| Tarea | Metrica | Puntuacion |
|---|---|---:|
| ARC-Challenge | acc_norm | 27,8 |
| ARC-Easy | acc | 47,2 |
| HellaSwag | acc_norm | 34,6 |
| OpenBookQA | acc_norm | 28,0 |
| PIQA | acc_norm | 62,6 |
| SciQ | acc_norm (acc) | 69,6 (77,6) |
| WinoGrande | acc | 50,6 |
| Media 7 tareas | — | 45,77 |

Pérdida de validación y BPB por dominio en el paso 8.000:

| Dominio | Val loss | BPB |
|---|---:|---:|
| wikipedia_en | 2,6315 | 0,9333 |
| web_hq | 3,0887 | 0,9366 |
| fineweb_edu | 2,9715 | 0,9384 |
| french_web | 2,9496 | 0,9629 |
| math_web | 2,2862 | 0,9665 |
| code_c_py_web | 2,9487 | 0,9675 |
| stories_books | 2,8246 | 0,9828 |
| parallel_en_pl | 2,7326 | 1,0399 |
| polish_web | 3,1789 | 1,0493 |
| stories_wp | 3,0796 | 1,0882 |

No se han publicado comparaciones directas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 1 GB para los pesos (490,8M × 2 bytes), más overhead de activaciones y caché KV; con contexto de 4.096 tokens y GQA de 2 cabezas KV, la caché es reducida.
- Cabe holgadamente en cualquier GPU de consumo: RTX 3060 12 GB, RTX 4060 Ti, RTX 4070, RTX 4090, así como en GPUs de datacenter (A100, H100) sin necesidad de sharding.
- Despliegue: el repositorio incluye `menro/model.py` y un script `run.py`; requiere `torch`, `safetensors`, `tokenizers` y `huggingface_hub`. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI, dado que la arquitectura es personalizada.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| MP-02-500M-Preview | 490,8M (28 capas efectivas) | 4.096 | to-be-decided | Base puro, multilingüe en/pl/fr, arquitectura recurrente propia |
| Qwen2.5-0.5B | 494M | 32.768 | Apache 2.0 | Base e instruct, ampliamente soportado en vLLM y llama.cpp |
| SmolLM2-360M | 362M | 8.192 | Apache 2.0 | Base e instruct, entrenado con ~4B tokens, ecosistema consolidado |
| Pythia-410M | 410M | 2.048 | Apache 2.0 | Base de investigación, sin instrucción |

La comparación de rendimiento con estos modelos no está disponible en la información proporcionada; los datos de MP-02 corresponden a un checkpoint pre-cooldown y no son directamente equiparables a modelos con annealing completo.

## Limitaciones y advertencias

- Checkpoint de vista previa: entrenado con tasa de aprendizaje constante y sin cooldown ni annealing de contexto a 4k; el rendimiento final será distinto tras la continuación del preentrenamiento.
- Modelo base puro: no sigue instrucciones, no usa herramientas y no rechaza peticiones inseguras; no debe desplegarse como asistente conversacional.
- Alto riesgo de alucinación factual y errores aritméticos a 490,8M de parámetros y 4.340 millones de tokens; el autor desaconseja explícitamente su uso en producción o entornos de alto riesgo.
- Cobertura multilingüe limitada a inglés, polaco y francés; el rendimiento en polaco es notablemente peor (BPB 1,0493 frente a 0,9333 en inglés).
- Licencia sin decidir (`to-be-decided`): no hay garantías para uso comercial hasta que se publique una licencia definitiva.
- Arquitectura personalizada: requiere código propio (`menro/model.py`) y no es compatible de forma nativa con herramientas estándar de inferencia; el soporte de cuantización no está documentado.
- Los tokens especiales de tool, vision y etiquetas think existen en el tokenizador pero el modelo no ha sido entrenado para utilizarlos de forma funcional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Manprot/MP-02-500M-Preview
- Organización Manprot: https://huggingface.co/Manprot
- Dataset fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset OpenCoder code corpus: https://huggingface.co/datasets/OpenCoder-LLM/opc-fineweb-code-corpus
- Dataset FineWeb2-HQ: https://huggingface.co/datasets/epfml/FineWeb2-HQ
- Dataset finemath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset opus-100: https://huggingface.co/datasets/Helsinki-NLP/opus-100
