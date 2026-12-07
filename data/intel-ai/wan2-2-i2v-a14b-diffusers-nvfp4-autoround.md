# intel-ai/Wan2.2-I2V-A14B-Diffusers-NVFP4-AutoRound

## Resumen

Wan2.2-I2V-A14B-Diffusers-NVFP4-AutoRound es una versión cuantizada a NVFP4 (W4A4) del modelo de generación de vídeo a partir de imagen Wan2.2-I2V-A14B de Alibaba (Wan-AI), publicada por Intel AI como parte de su línea de checkpoints optimizados con AutoRound. El modelo original es un sistema de difusión de dos expertos (transformer y transformer_2) que convierte una imagen de entrada en una secuencia de vídeo, y esta variante reduce el coste computacional cuantizando ambos expertos a 4 bits en pesos y activaciones manteniendo el codificador de texto UMT5, el VAE y determinadas capas del transformer en precisión original.

La relevancia de esta ficha radica en que demuestra que la cuantización agresiva a 4 bits (NVFP4, formato de coma flotante de 4 bits de NVIDIA) puede aplicarse a modelos de difusión de vídeo de gran tamaño con una degradación de calidad muy contenida: según la model card, la caída media absoluta en el conjunto de métricas VBench I2V evaluado es de 0,994 puntos porcentuales frente a BF16. Está pensada para despliegues en hardware Blackwell (B200 en la evaluación oficial) con vLLM-Omni y FlashInfer, y es relevante ahora porque permite servir generación de vídeo de alta calidad con menor huella de memoria y mayor throughput en infraestructura de nueva generación.

El checkpoint tiene 8.141.625.184 parámetros almacenados en safetensors (suma de los dos expertos y componentes auxiliares), un repositorio de 28,5 GB y licencia Apache 2.0, heredada del modelo base. La información disponible no detalla la longitud de contexto ni los idiomas soportados, por lo que se indican como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Difusión transformer con dos expertos (transformer y transformer_2), pipeline WanImageToVideoPipeline de Diffusers |
| Parámetros totales | 8.141.625.184 (safetensors) |
| Parámetros activos | no disponible (no es MoE en el sentido de LLM; son dos expertos de difusión) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | NVFP4 W4A4, group size 16, RTN, escalas globales estáticas calibradas (nv_fp4_with_static_gs); exportado como auto_round:llm_compressor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Diffusers), 8-bit según tag de Hugging Face |

## Arquitectura y entrenamiento

El modelo base Wan2.2-I2V-A14B emplea una arquitectura de difusión con dos expertos transformer que se reparten el proceso de denoising (el pipeline usa boundary_ratio 0.9 para decidir el reparto entre expertos). Esta variante no reentrena el modelo: aplica cuantización post-entrenamiento con Intel AutoRound en modo round-to-nearest (RTN), con 0 iteraciones de tuning y sin RTN optimizado. Aun siendo RTN, la model card aclara explícitamente que no es libre de calibración: se usaron 32 muestras de calibración OpenS2V para fijar las escalas de activación estáticas globales. Se cuantizan ambos expertos de difusión; quedan en precisión original el codificador de texto UMT5, el VAE, el tokenizer, el scheduler y las capas del transformer excluidas del proceso.

La innovación técnica principal es el uso de NVFP4 (formato de 4 bits con mantisa FP4 y escalas por grupo de 16) tanto en pesos como en activaciones, con atención TRTLLM_ATTN y el backend FlashInfer NVFP4 (FlashInferCuteDslNvFp4LinearKernel) en el entorno evaluado. El entorno de referencia es NVIDIA B200, Python 3.12.3, PyTorch 2.14.0, vLLM 0.33.0, Diffusers 0.40.0, FlashInfer 0.7.2.post1, CUTLASS DSL 4.8.0 y CUDA 12.8.93, sobre el commit 7465c0f52 de vLLM-Omni. No se documentan datos de entrenamiento adicionales ni procesos de RLHF/DPO, ya que se trata de una cuantización del modelo base.

## Capacidades

- Generación de vídeo a partir de imagen (image-to-video): produce secuencias de vídeo condicionadas por una imagen de entrada y un prompt textual.
- Control de generación mediante prompt positivo y prompt negativo, con parámetros de guidance scale, guidance scale high y boundary ratio.
- Configuración de longitud y ritmo del vídeo: número de frames (por ejemplo 81), fps (16 en el ejemplo oficial) y número de pasos de inferencia (40 en el ejemplo).
- Control de resolución y relación de aspecto: el ejemplo oficial usa max_area 480*832 con dimensiones redondeadas a múltiplos de 16; la evaluación fija 832 × 480.
- Soporte de flow shift y seed para reproducibilidad del muestreo.
- Integración con Diffusers mediante WanImageToVideoPipeline.
- Inferencia acelerada en vLLM-Omni con backend FlashInfer NVFP4 y atención TRTLLM_ATTN.
- No se documentan capacidades de tool calling, agentes, audio ni razonamiento multi-paso; no aplica a este tipo de modelo.

## Casos de uso

- Generación de vídeo publicitario a partir de una imagen de producto: se introduce una foto del producto y un prompt descriptivo, y el modelo genera un clip de 81 frames a 16 fps que puede usarse como base para anuncios en redes sociales, aprovechando el control fino de guidance y negative prompt para mantener la estética de marca.
- Previsualización de storyboards en producción audiovisual: dado un frame clave de una escena, el modelo anima la imagen para que el equipo de dirección evalúe movimiento, iluminación y composición antes de rodar, con la ventaja de que la versión NVFP4 reduce el coste por iteración frente a BF16.
- Creación de contenido para e-commerce: animar imágenes de catálogo (por ejemplo, un producto sobre fondo neutro) con prompts controlados para generar vídeos cortos de ficha de producto, usando el prompt negativo para evitar artefactos como texto superpuesto o desenfoque.
- Prototipado rápido en estudios de animación: generar borradores animados de personajes o entornos a partir de ilustraciones, ajustando seed y flow shift para explorar variantes, y sirviendo la versión cuantizada en hardware Blackwell para iterar con menor latencia y memoria.
- Demostraciones interactivas y aplicaciones de ocio: integrar el pipeline en una app que convierta una foto del usuario en un vídeo animado breve, donde el menor footprint de NVFP4 permite desplegar en GPUs de nueva generación con más concurrencia.
- Investigación en cuantización de modelos de difusión: usar este checkpoint como referencia reproducible para estudiar el impacto de NVFP4 W4A4 en calidad de vídeo, comparando con la variante MXFP8 del mismo autor y con BF16 sobre el mismo conjunto de pares prompt/imagen.
- Evaluación comparativa de backends de inferencia: servir el modelo con vLLM-Omni y FlashInfer para medir throughput y calidad frente a otras configuraciones, ya que la model card documenta el entorno exacto y los parámetros de evaluación.

## Benchmarks y rendimiento

La model card reporta una evaluación con VBench 0.1.5 sobre 355 pares únicos prompt/imagen (unión de los subconjuntos oficiales i2v_subject con 246 pares e i2v_background con 109 pares), con imágenes de referencia 16:9 recortadas oficialmente y resolución fija de 832 × 480, un vídeo generado por par y modelo. El resultado agregado es una caída media absoluta de 0,994 puntos porcentuales frente a BF16 en las cinco métricas evaluadas, calculada con puntuaciones sin redondear y peso igual por métrica, sobre una escala de 0 a 100. La información proporcionada no incluye la tabla desglosada por métrica, por lo que no se presentan valores individuales.

| Comparación | Métrica | Resultado |
|---|---|---|
| NVFP4 vs BF16 | Caída media absoluta en 5 métricas VBench I2V | 0,994 puntos porcentuales |
| Conjunto de evaluación | VBench 0.1.5, i2v_subject + i2v_background | 355 pares prompt/imagen |
| Resolución de evaluación | Fija | 832 × 480 |

No se han publicado en la información disponible resultados de benchmarks de tipo MMLU, HumanEval o GSM8K, que no aplican a un modelo de generación de vídeo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 28,5 GB en safetensors, por lo que se requiere al menos esa cantidad de memoria para cargar los pesos, más el VAE, el codificador UMT5 y los buffers de activación en precisión original.
- GPU recomendadas: NVIDIA B200, el hardware usado en la evaluación oficial; el formato NVFP4 requiere soporte de hardware Blackwell para aprovechar sus kernels nativos.
- ¿Cabe en GPU consumer? No confirmado. La model card no valida otras combinaciones de hardware y software distintas del entorno B200 documentado.
- Opciones de despliegue: vLLM-Omni (commit 7465c0f52) con Diffusers 0.40.0; el ejemplo oficial usa el script offline_inference/image_to_video/image_to_video.py con --enforce-eager. No se documentan opciones con llama.cpp, Ollama ni TGI.
- Backends de cómputo: atención TRTLLM_ATTN y FlashInfer NVFP4 (FlashInferCuteDslNvFp4LinearKernel); CUTLASS DSL 4.8.0 y CUDA 12.8.93 en el entorno evaluado.
- Latencia y throughput: no disponibles; la model card no publica cifras de rendimiento temporal.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wan2.2-I2V-A14B-Diffusers-NVFP4-AutoRound (este) | 8.141.625.184 | no disponible | NVFP4 W4A4 | Apache 2.0 | Hugging Face (intel-ai) |
| Wan2.2-I2V-A14B-Diffusers-MXFP8-AutoRound | no disponible en la información | no disponible | MXFP8 | Apache 2.0 | Hugging Face (intel-ai) |
| Wan-AI/Wan2.2-I2V-A14B-Diffusers (base) | no disponible en la información | no disponible | BF16 (referencia) | Apache 2.0 | Hugging Face (Wan-AI) |

La comparativa se limita a las variantes mencionadas en la información disponible; no se dispone de datos de otros modelos de image-to-video para contrastar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- La cuantización NVFP4 introduce una degradación medible: 0,994 puntos porcentuales de caída media absoluta frente a BF16 en las cinco métricas VBench I2V evaluadas; el impacto por métrica individual no se detalla en la información disponible.
- El entorno validado es muy específico (B200, vLLM-Omni commit 7465c0f52, FlashInfer 0.7.2.post1, CUDA 12.8.93); otras combinaciones de hardware y software no han sido validadas por los resultados publicados.
- Se debe mantener sin cambios la metadata de cuantización exportada; alterarla puede romper la inferencia con los kernels NVFP4.
- El codificador de texto UMT5, el VAE y las capas excluidas del transformer permanecen en precisión original, por lo que el ahorro de memoria no es total.
- Aunque el proceso es RTN, requiere calibración con 32 muestras OpenS2V para las escalas de activación; no es una cuantización libre de calibración.
- Riesgo de artefactos visuales propios de la generación de vídeo (parpadeo, incoherencias temporales, anatomías deformadas), mitigables en parte con el prompt negativo del ejemplo oficial.
- Sesgos conocidos: no documentados en la información disponible; al derivar del modelo base Wan2.2, hereda los sesgos de sus datos de entrenamiento, no especificados aquí.
- Idiomas soportados: no disponibles; el ejemplo oficial usa prompts en inglés y un prompt negativo en chino.
- Licencia Apache 2.0, que permite uso comercial, pero se recomienda revisar la licencia y condiciones del modelo base Wan-AI/Wan2.2-I2V-A14B-Diffusers, ya que la model card indica seguir la licencia del modelo original.
- Sin datos publicados de latencia, throughput ni consumo de VRAM real en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/intel-ai/Wan2.2-I2V-A14B-Diffusers-NVFP4-AutoRound
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B-Diffusers
- Variante MXFP8 del mismo autor: https://huggingface.co/intel-ai/Wan2.2-I2V-A14B-Diffusers-MXFP8-AutoRound
- Repositorio Intel AutoRound: https://github.com/intel/auto-round
- vLLM-Omni (commit evaluado): https://github.com/vllm-project/vllm-omni/tree/7465c0f52bcb46a55f62c1b8613846cda30d0083
- Imagen de entrada del ejemplo: https://huggingface.co/datasets/YiYiXu/testing-images/resolve/main/wan_i2v_input.JPG
- Vídeo de referencia BF16: https://huggingface.co/intel-ai/Wan2.2-I2V-A14B-Diffusers-NVFP4-AutoRound/resolve/main/assets/bf16.mp4
- Vídeo NVFP4 generado: https://huggingface.co/intel-ai/Wan2.2-I2V-A14B-Diffusers-NVFP4-AutoRound/resolve/main/assets/nvfp4.mp4
- Paper de referencia AutoRound (arXiv:2309.05516): https://arxiv.org/abs/2309.05516
