# loco-ai/Loco1-byte-33M

## Resumen

Loco1-byte-33M es un modelo de lenguaje experimental de tipo chat desarrollado por loco-ai, publicado bajo licencia Apache-2.0. Su interés no reside en su capacidad, muy limitada, sino en su arquitectura: prescinde por completo del tokenizador y de la atención transformer. Opera directamente sobre bytes UTF-8 crudos y mezcla la secuencia mediante capas recurrentes Gated DeltaNet (atención lineal con regla delta), lo que le permite generar con memoria constante independientemente de la longitud de la conversación.

El modelo tiene 8.453.257 parámetros reales según los safetensors publicados (el autor lo comercializa como "33M", cifra que probablemente se refiere al checkpoint fp32 de entrenamiento de 134 MB). El 99,6% de los pesos lineales se almacenan en formato ternario {-1, 0, +1} al estilo BitNet b1.58, empaquetados a 2 bits, lo que reduce el fichero de pesos a 8,9 MB.

Está entrenado desde cero con MLX sobre Apple Silicon y solo ejecuta inferencia en MLX; al ser una arquitectura personalizada, `transformers` no puede cargarlo. Su ámbito es el small talk cotidiano en inglés, y el propio autor lo describe como modelo de investigación, no como asistente. Es relevante ahora como banco de pruebas reproducible de ideas de vanguardia (ternario, byte-level, atención lineal) en un formato extremadamente pequeño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ByteGDN: híbrido recurrente con Gated DeltaNet, sin atención transformer, byte-level |
| Parametros totales | 8.453.257 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (memoria constante, sin ventana fija; entrenado con secuencias de 1-2 KB) |
| Tipos de cuantizacion | Pesos ternarios {-1, 0, +1} empaquetados a 2 bits (99,6% de parámetros); resto en fp32; activaciones int8 por token |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería mlx) |

## Arquitectura y entrenamiento

El modelo se estructura en tres tramos. Primero, una capa de embedding de 256 a 256 sobre bytes crudos seguida de un bloque GDN a tasa de byte. Después, un patch-in que concatena 4 estados de byte y los proyecta con una capa BitLinear de 1024 a 512, tras lo cual se apilan 8 bloques GDN a tasa de parche (d=512, 4 cabezas de 128). Un patch-out con BitLinear de 512 a 4×256, con desplazamiento causal de 3 bytes, devuelve la información al flujo de bytes, que atraviesa 2 bloques GDN adicionales a tasa de byte (d=256, 4 cabezas de 64) y una cabeza de logits de 256 salidas. Cada bloque GDN combina `x += GatedDeltaNet(RMSNorm x)` y `x += SwiGLU(RMSNorm x)`.

La mezcla de secuencia usa Gated DeltaNet: cada cabeza mantiene una memoria matricial actualizada con la regla delta `S_t = α_t (I − β_t k_t k_tᵀ) S_{t−1} + β_t k_t v_tᵀ` y leída como `o_t = S_tᵀ q_t`, con una puerta de olvido α_t aprendida y dependiente de la entrada. Esto permite inferencia con memoria O(1) y una forma chunk-parallel para entrenamiento. Las capas lineales usan pesos ternarios al estilo BitNet b1.58 con `clip(round(W/γ), −1, 1)·γ` y γ = media de |W|, entrenados con estimador straight-through sobre pesos latentes fp32. El entrenamiento se hizo con AdamW y decaimiento coseno en tres etapas: preentrenamiento (TinyStories + FineWeb-edu sample-10BT al 85% e instrucciones al 15%; 12.000 pasos × batch 16 × 1 KB), preentrenamiento continuado (70% texto, 20% SODA, 10% instrucciones; 12.000 × 16 × 1 KB) y ajuste fino de diálogo (60% SODA, 40% instrucciones; 6.000 × 8 × 2 KB, con pérdida solo en bytes del asistente). El volumen total de texto ronda los 0,5 GB.

## Capacidades

- Generación de texto byte a byte sobre UTF-8, sin tokenizador; el vocabulario son los 256 valores de byte.
- Conversación de small talk multi-turno con estado recurrente que se conserva entre turnos sin releer el historial.
- Formato de chat propio con bytes de rol reservados (0xF8 usuario, 0xF9 asistente, 0xFA sistema, 0xFB fin de turno) que no pueden aparecer en UTF-8 válido.
- Respuestas cortas, gramaticales y contextualmente plausibles en inglés cotidiano.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni modo de pensamiento.
- No tiene capacidades de visión, audio ni código.
- No realiza matemáticas ni tareas factuales de forma fiable.
- Multilingüismo: únicamente inglés.

## Casos de uso

- Investigación en arquitecturas sin atención: sirve como implementación de referencia reproducible de Gated DeltaNet con pesos ternarios en un tamaño que cabe en un portátil, útil para estudiar estabilidad de entrenamiento y calidad de la recurrencia.
- Estudio de modelos byte-level sin tokenizador: permite experimentar con vocabulario de 256 bytes y comparar con enfoques BPE sobre corpus pequeños, midiendo bits por byte en lugar de perplejidad por token.
- Validación de cuantización ternaria BitNet b1.58: el repo publica pesos ternarios exactos junto al checkpoint fp32 de entrenamiento, lo que facilita reproducir el pipeline de cuantización y verificar equivalencia de logits.
- Prototipado de chat de memoria constante: demuestra que una conversación de longitud arbitraria puede mantenerse con huella de memoria fija, útil para estudiar límites de la recurrencia en diálogo.
- Docencia sobre entrenamiento desde cero: el modelo card documenta las tres etapas, hiperparámetros y datasets, lo que lo convierte en material didáctico para cursos de ML con Apple Silicon.
- Pruebas de formato de chat basado en bytes: el esquema de marcadores de rol con bytes inválidos en UTF-8 es un patrón reutilizable para otros modelos byte-level.
- Benchmark de inferencia en Apple Silicon: con unos 200 bytes/s en un M5, sirve para medir latencia de implementaciones MLX personalizadas.

## Benchmarks y rendimiento

| Medida | Resultado |
|---|---|
| Bits por byte del asistente en SODA retenido | 0,929 |
| Bits por byte del asistente en diálogos de instrucción retenidos | 1,118 |
| Respuestas que terminan con fin de turno (100 prompts SODA, ≤ 600 bytes) | 100% |
| Palabras generadas que son palabras inglesas reales | 97,7% |
| Ratio de trigramas distintos entre respuestas | 0,99 |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor indica explícitamente que el modelo falla en tareas factuales, código y matemáticas.

## Requisitos de hardware

- VRAM estimada: inferior a 50 MB para los pesos (8,9 MB) más overhead de runtime MLX; no aplica VRAM de GPU dedicada porque la inferencia es solo MLX sobre Apple Silicon.
- GPU recomendadas: ninguna GPU NVIDIA o AMD soportada oficialmente; requiere Apple Silicon (M1 en adelante; el autor reporta unos 200 bytes/s en un M5).
- Cabe holgadamente en cualquier Mac con Apple Silicon, incluidos modelos con 8 GB de memoria unificada.
- Opciones de despliegue: exclusivamente MLX (`pip install mlx`); no hay soporte para vLLM, llama.cpp, Ollama ni TGI, y `transformers` no puede cargar la arquitectura.
- Latencia y throughput: aproximadamente 200 bytes/s de generación en un M5 según el autor; memoria constante durante la generación por la naturaleza recurrente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Loco1-byte-33M | 8,45 M reales | no disponible (memoria constante) | Gated DeltaNet byte-level ternario | Apache-2.0 | Hugging Face, solo MLX |
| BitNet b1.58 (Microsoft, referencia) | 700 M a 3,9 B | hasta 4K en variantes publicadas | Transformer ternario | MIT (código) / varias | Repos de investigación, no conversacional |
| TinyLlama-1.1B | 1,1 B | 2K | Transformer Llama | Apache-2.0 | Amplia, transformers/GGUF |
| SmolLM-135M | 135 M | 2K | Transformer Llama | Apache-2.0 | Amplia, transformers/GGUF |

La comparación es asimétrica: Loco1 es dos órdenes de magnitud menor que cualquiera de las alternativas y no compite en calidad. Su valor diferencial es la combinación de byte-level, atención lineal y pesos ternarios en un paquete reproducible. No se dispone de benchmarks comunes que permitan una comparación cuantitativa directa.

## Limitaciones y advertencias

- No puede realizar tareas reales: hechos, código, matemáticas, reescritura e instrucciones producen texto fluido pero sin sentido, según el propio autor.
- Solo inglés; no hay soporte multilingüe.
- Sin ajuste de seguridad: no se ha aplicado RLHF ni filtrado de contenido; no debe desplegarse de cara al público.
- Tiende a responder con preguntas en lugar de contenido y a inventar o intercambiar nombres.
- Sesgos conocidos: no documentados explícitamente, pero hereda los de TinyStories, FineWeb-edu, SODA y los datasets de conversación usados.
- Riesgo de alucinación muy alto por su tamaño y por la ausencia de conocimiento factual.
- El contexto efectivo está acotado por el entrenamiento con secuencias de 1-2 KB, aunque la recurrencia permita teóricamente entradas ilimitadas.
- La licencia Apache-2.0 permite uso comercial, pero el modelo no es apto para producción por su calidad.
- La inferencia está atada a MLX y Apple Silicon; no hay ruta de despliegue en servidores Linux con GPU.
- El tamaño "33M" del nombre no coincide con los 8,45 M de parámetros reales de los safetensors; conviene usar la cifra verificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loco-ai/Loco1-byte-33M
- MLX (framework de inferencia): https://github.com/ml-explore/mlx
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset FineWeb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset smol-smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Dataset everyday-conversations-llama3.1-2k: https://huggingface.co/datasets/HuggingFaceTB/everyday-conversations-llama3.1-2k
- Dataset SODA: https://huggingface.co/datasets/allenai/soda
