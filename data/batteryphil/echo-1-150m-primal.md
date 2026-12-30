# batteryphil/Echo-1-150M-PRIMAL

## Resumen

Echo-1-150M-PRIMAL es un modelo de lenguaje de 148,71 millones de parámetros desarrollado por batteryphil y publicado en Hugging Face bajo licencia Apache-2.0. Se trata de un checkpoint de investigación entrenado desde cero con una arquitectura híbrida denominada BioBrain-Hybrid, que combina un 75 % de capas recurrentes de atención lineal con memoria plástica de corto plazo (STP) de coste O(1) y un 25 % de capas de atención GQA (4 de 16 capas físicas). El modelo funciona con un tronco recurrente de dos pasadas, lo que convierte 16 capas físicas en 24 capas efectivas.

El aspecto más relevante es de tipo sistémico: se entrenó sin pesos maestros en FP32 mediante un optimizador de enteros de 8 bits propietario (PRIMAL V3_Q8_0), primero en una GPU de consumo AMD Radeon RX 9060 XT de 16 GB (0 a 3,00B tokens) y después en un APU AMD BC-250 (silicio de PlayStation 5) con un motor de cómputo Vulkan propio de 37 shaders. Con solo 3,55B tokens de entrenamiento (unos 24 tokens por parámetro), el autor lo presenta explícitamente como una prueba de concepto arquitectónica y de sistemas, no como un asistente listo para producción.

El modelo está orientado a generación de texto en inglés, tiene una longitud de contexto máxima de 2048 tokens y emplea el tokenizador de SmolLM2-135M con un vocabulario de 49.152 entradas. El repositorio incluye tres checkpoints: la sopa de pesos base por defecto, una exportación bruta del entrenamiento en Vulkan y una variante ajustada con instrucciones mediante Replay-SFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida BioBrain-Hybrid: transformer recurrente con 12 capas Bio-Recurrent (STP O(1) + scan exponencial dual + SwiGLU fusionado) y 4 capas de atención GQA CA3 con RoPE; tronco de 2 pasadas (16 capas físicas, 24 efectivas) |
| Parametros totales | 148.708.621 (110,96M de cuerpo + 37,75M en embeddings atados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (max_seq_len) |
| Tipos de cuantizacion | Entrenamiento nativo en int8 sin sombra (PRIMAL V3_Q8_0); checkpoints distribuidos en BF16; cuantizaciones GGUF/otros no disponibles |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (.pt); exportación de variantes también en .pt BF16 |

## Arquitectura y entrenamiento

El tronco BioBrain-Hybrid reparte 16 capas físicas en una proporción 3:1: 12 capas Bio-Recurrent con memoria sináptica de corto plazo de coste O(1) por paso (16 cabezas con d_k=32), un scan exponencial causal de dos escalas temporales y SwiGLU fusionado, que no requieren caché KV; y 4 capas de atención GQA en las posiciones [3, 7, 11, 15] con 12 cabezas de consulta y 4 de clave-valor, RoPE y una caché KV de 6,0 KB por token en BF16. Las capas 4 a 11 se ejecutan dos veces (tronco de dos pasadas), conectadas por un puente de recurrencia FastKAN de rango 192 y rejilla 8, junto con residuales de atención por bloques de tamaño 4. La dimensión del modelo es d_model=768, la FFN es de 2304 y se aplica un logit_softcap de 30,0.

El entrenamiento usó el optimizador PRIMAL V3_Q8_0, que entrena los 110,25M de pesos lineales del cuerpo directamente en int8 con escalas por grupo y acumuladores de voto con histéresis en int8, sin pesos maestros en FP32 ni estados de Adam m/v. El estado del cuerpo ocupa 2,062 bytes por parámetro (216,9 MB) y el conjunto optimizador más pesos, 657 MB. La primera fase (0 a 3,00B tokens, 122.070 pasos) se ejecutó en una Radeon RX 9060 XT (RDNA4, ROCm 7.2) con kernels Triton propios y un auxiliar VICReg JEPA con λ=0,025. La segunda (3,00B a 3,539B tokens, pasos 122.070 a 144.000) se continuó en un APU AMD BC-250 con 8 GB de VRAM y un motor compute Vulkan 1.4.318 en C++17 con 37 shaders sin bloqueo (3,62 GB de VRAM, 7,23 TFLOPS en GEMM con acumulación FP32, unas 2.490 tok/s sostenidos). Finalmente se aplicó un cooldown coseno de 600 pasos (3,539B a 3,554B tokens, val_p2_ppl=47,98), una sopa de pesos 50/50 en BF16 y un Replay-SFT de 400 pasos (75 % SFT y 25 % FineWeb-Edu/FineMath como memoria contra el olvido). Los datos de preentrenamiento provienen de FineWeb-Edu (pool de 2,70B), FineMath-4plus (458M), Cosmopedia-v2 (220M), Reasoning-CoT (120M) y un pool abierto de código (93,6M). El autor reporta como hallazgo que eliminar por lesión la memoria STP provoca un colapso de perplejidad de 55,4×, y que la segunda pasada del tronco logra una mejora de 9,21× de perplejidad respecto a la primera.

## Capacidades

- Generación de texto autoregresiva en inglés con contexto de hasta 2048 tokens.
- Completado de texto (checkpoint base) y formato conversacional con instrucciones en la variante SFT (formato "User:\n...\n\nAssistant:\n").
- Razonamiento de un solo paso y tareas de sentido común evaluadas en BoolQ, PIQA, ARC-Easy, SciQ y LAMBADA (rendimiento limitado; ver la sección de benchmarks).
- Respuestas de formato corto y puntuación de tareas de elección múltiple.
- Capacidades multilingües: no disponibles (solo inglés).
- Tool calling / function calling: no disponible.
- Soporte para agentes y razonamiento multi-paso: no disponible (el propio autor advierte de fallos en aritmética multi-paso).
- Visión, audio y modo de razonamiento explicito: no disponibles.

## Casos de uso

- Investigación sobre cuantización int8 y optimizadores sin maestros: el checkpoint es una referencia reproducible para estudiar PRIMAL V3_Q8_0 frente a Adam en BF16/FP32, con el código y los kernels en el repositorio de GitHub.
- Investigación sobre arquitecturas híbridas recurrentes: permite medir el efecto de la memoria plástica STP (ablación reportada de 55,4× en perplejidad) y del tronco de dos pasadas en modelos de menos de 200M de parámetros.
- Experimentos de eficiencia de memoria: con una caché KV de 6,0 KB/token solo en 4 de 16 capas, sirve para prototipar despliegues en entornos muy limitados de VRAM donde un transformer denso equivalente no cabría.
- Evaluación de kernels Vulkan y ROCm: el repositorio incluye `infer.py` y `biobrain_hybrid/` autónomos, por lo que puede ejecutarse como banco de pruebas de renderizado compute en GPUs AMD.
- Base para ajuste fino ligero: la variante base y la SFT permiten experimentar con adaptaciones de dominio en inglés con presupuesto de GPU de consumo.
- Docencia y demostraciones de entrenamiento en hardware de consumo: documenta un pipeline completo (entrenamiento, cooldown, sopa de pesos y SFT con replay) sobre una GPU de 16 GB.
- No se recomienda para atención al cliente, generación de código en producción, tutela aritmética ni aplicaciones con requisitos de precisión factual, dado el volumen de entrenamiento y las advertencias del autor.

## Benchmarks y rendimiento

Los resultados publicados por el autor, medidos en el 100 % de cada split oficial, con cadena completa, BF16, max_len=1024 y loop_passes=2, son los siguientes:

| Métrica | Base Weight Soup (3.55B) | BC-250 Raw (3.539B) | Replay-SFT Instruct (3.55B) |
|---|---|---|---|
| WikiText-2 (PPL) | 75,73 | no disponible | 80,18 |
| LAMBADA (exactitud) | no disponible | 15,91 % (PPL 319,21) | no disponible |
| BoolQ (exactitud) | no disponible | 56,97 % | no disponible |
| PIQA (exactitud) | no disponible | no disponible | 59,68 % |
| ARC-Easy (exactitud) | no disponible | no disponible | 42,05 % |
| SciQ (exactitud) | no disponible | no disponible | 62,40 % (63,90 % normalizado) |

El autor no publica comparaciones numéricas frente a modelos similares en la información disponible; sí indica que el modelo se entrenó con 85×–560× menos tokens que Pythia-160M o SmolLM2-135M.

## Requisitos de hardware

- VRAM aproximada: los checkpoints BF16 de 148,7M de parámetros ocupan alrededor de 300 MB de pesos; el tamaño total del repositorio es de 0,9 GB por los tres checkpoints. La caché KV añade 6,0 KB por token en BF16, es decir, unos 12 MB con 2048 tokens.
- GPU recomendadas: GPU de consumo con 8 GB o más, como la AMD Radeon RX 9060 XT (16 GB) o la AMD BC-250 (8 GB) usadas durante el entrenamiento. Una GPU de 4 GB o menos es suficiente para inferencia en BF16.
- GPU de consumo: cabe con holgura en cualquier GPU de consumo actual con 4 GB o más de VRAM.
- Opciones de despliegue: el paquete autónomo `biobrain_hybrid/` con `infer.py` incluido en el repositorio (PyTorch); disponibilidad de vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: no se reportan cifras de inferencia. El motor Vulkan de entrenamiento alcanzó 7,23 TFLOPS en GEMM con acumulación FP32 y unas 2.490 tok/s sostenidos durante el entrenamiento, que no deben tomarse como cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Echo-1-150M-PRIMAL | 148,7M | 2048 | Apache-2.0 | Híbrido recurrente 3:1 con tronco de 2 pasadas; 3,55B tokens; solo inglés |
| SmolLM2-135M | 135M | 8192 (según su model card) | Apache-2.0 | Transformer denso entrenado con 2T tokens; referencia de la que toma el tokenizador |
| Pythia-160M | 160M | 2048 | Apache-2.0 | Transformer denso entrenado con 300B tokens |
| BioBrain-Hybrid-50M-3B | ~50M | 2048 | Apache-2.0 | Versión anterior del autor con 3B tokens |

Los benchmarks comparativos directos frente a SmolLM2-135M o Pythia-160M no están disponibles en la información proporcionada. Los datos publicados de Pythia-160M (300B tokens) y SmolLM2-135M (2T tokens) solo se citan en la model card para contextualizar la escala de entrenamiento, no como comparativa de rendimiento.

## Limitaciones y advertencias

- El autor declara explícitamente que el modelo no es un asistente de producción y que sigue alucinando hechos y fallando en aritmética multi-paso.
- Entrenamiento limitado a 3,55B tokens (aproximadamente 24 tokens por parámetro), entre 85× y 560× menos que los modelos de referencia de su tallo.
- Solo soporta inglés; no hay capacidades multilingües.
- Longitud de contexto máxima de 2048 tokens, inferior a la de modelos contemporáneos de tamaño similar.
- No se han publicado análisis de sesgos; el corpus base (FineWeb-Edu, FineMath, Cosmopedia, código abierto) puede introducir sesgos propios de los datos web filtrados.
- La variante SFT tiene una perplejidad en WikiText-2 ligeramente peor (80,18 frente a 75,73 del checkpoint base) por efecto del ajuste, aunque el autor reporta un olvido bajo.
- La licencia Apache-2.0 permite uso comercial, pero el estado experimental del checkpoint y la ausencia de evaluaciones de seguridad desaconsejan su despliegue en producción sin validación adicional.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; el soporte de la comunidad y el mantenimiento son desconocidos.
- No hay soporte documentado de tool calling, agentes ni modo de razonamiento explícito.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/batteryphil/Echo-1-150M-PRIMAL
- Repositorio de arquitectura y kernels: https://github.com/batteryphil/biobrain-hybrid
- Versión anterior de 50M: https://huggingface.co/batteryphil/BioBrain-Hybrid-50M-3B
- Tokenizador de referencia: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- Datasets citados: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu, https://huggingface.co/datasets/HuggingFaceTB/finemath, https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Evaluaciones incluidas en el repositorio: carpeta `evals/*.json` del propio repositorio del modelo
- Paper, blog o demo adicionales: no disponibles
