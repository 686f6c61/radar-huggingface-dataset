# naildirect/Muse-Glimmer-1.5-30B-INT4

## Resumen

Muse-Glimmer-1.5-30B-INT4 es la variante cuantizada a INT4 del modelo multimodal Muse Glimmer 1.5 de Meta Superintelligence Labs, un transformer causal denso de aproximadamente 29,6 mil millones de parámetros con un codificador de percepción dedicado (ViT-G/14 de unos 1,8B de parámetros). El modelo está diseñado para flujos de trabajo agénticos y generación de código, con énfasis en despliegue local eficiente, y admite entradas de texto, imagen y vídeo con salida únicamente de texto.

La versión INT4 se obtiene mediante destilación con conciencia de cuantización (QAD) desde el modelo BF16, con pesos asimétricos INT4 (grupo de 256, escalas y puntos cero en FP16) y activaciones INT8 dinámicas por token. Incluye además un drafter DFlash-2 de unos 2,8B parámetros para decodificación especulativa y un codificador de percepción con cuantización mixta INT4/INT8. Su relevancia actual radica en que ofrece capacidades de contexto de más de 1M de tokens y soporte multimodal en un formato pensado para hardware consumer y aceleradores con operaciones INT8 nativas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepción (ViT-G/14) |
| Parámetros totales | ~29,6B (incluyendo codificador de visión) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M+ tokens |
| Tipos de cuantización | INT4 asimétrico (grupo 256) en pesos, INT8 dinámico por token en activaciones; codificador de percepción con cuantización mixta INT4/INT8; KV cache global INT4 asimétrico (grupo 32) y local BF16/FP16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetado (configuración en `packed_quant_config.json`); existe variante GGUF separada |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Muse Glimmer 1.0: un transformer causal denso de 52 capas con dimensión oculta de 6656, patrón de atención [Local, Local, Local, Global] repetido, ventana deslizante de 2048 tokens, atención con compuertas (gated attention), 32 cabezas de consulta y 2 de clave/valor (GQA 16:1), dimensión de cabeza 128, FFN SwiGLU con dimensión intermedia de 19.968 y RoPE con θ = 500.000 aplicado solo en capas locales. El vocabulario es de 202.048 tokens (200.000 BPE + 2.048 especiales) y el codificador de percepción es un ViT-G/14 de 50 capas, ancho 1536 y patch size 14, con hasta 4.096 tokens visuales por imagen.

La cuantización se realizó mediante destilación con conciencia de cuantización (QAD) desde el modelo BF16, combinada con decodificación especulativa mediante drafters DFlash-2 (unos 2,8B parámetros, 5 capas, QAT W4A16). El modelo base se entrenó con datos multimodales de fuentes públicas, de terceros y de productos de Meta, con fecha de corte de conocimiento 2026-02-28. Meta reporta una pérdida media de precisión del 2,0% para el esquema INT4 frente al modelo en precisión completa (1,3% para NVFP4).

## Capacidades

- Generación de texto y razonamiento con trazas más concisas que la versión 1.0.
- Generación de código y tareas de programación complejas.
- Capacidades agénticas multi-paso y uso de herramientas (tool calling / function calling).
- Comprensión multimodal: entrada de texto, imagen y vídeo; salida solo de texto.
- Manejo de contexto largo de más de 1M de tokens, reforzado con entrenamiento en contexto extendido.
- Decodificación especulativa mediante drafter DFlash-2 para acelerar la inferencia local.
- Soporte de cuantización INT4 con activaciones INT8 para hardware sin aceleración NVFP4.

## Casos de uso

- Asistente de programación en local: el modelo puede integrarse en entornos de desarrollo para autocompletar, refactorizar y revisar código con contexto de más de 1M de tokens, lo que permite cargar repositorios completos en la ventana de contexto y mantener conversaciones largas sin perder referencias.
- Agentes autónomos de múltiples pasos: gracias a su soporte de tool calling y razonamiento conciso, puede orquestar llamadas a APIs, ejecutar planes de varios pasos y reducir el número de tokens de razonamiento, lo que abarata el coste computacional por tarea.
- Atención al cliente multimodal: puede procesar capturas de pantalla, imágenes de productos o vídeos enviados por el usuario junto con texto, manteniendo conversaciones multi-turno con contexto extenso.
- Análisis de documentos e imágenes técnicas: con hasta 4.096 tokens visuales por imagen, es adecuado para extraer información de planos, gráficos o capturas de interfaz y responder preguntas sobre ellos.
- Despliegue en hardware consumer: la versión INT4 con activaciones INT8 está pensada para GPUs pre-Blackwell, Apple M5+ con Neural Accelerators, GPUs AMD/Intel y CPUs, lo que permite ejecutar un modelo de 30B en equipos locales sin GPU de datacenter.
- Pipelines de CI/CD con revisión automática: puede analizar diffs, ejecutar comprobaciones de código y generar informes en un flujo automatizado, aprovechando su capacidad de contexto largo para revisar cambios extensos.
- Prototipado de agentes de visión: para tareas como descripción de vídeo, moderación de contenido visual o asistencia en entornos con cámara, el codificador de percepción integrado evita depender de un modelo externo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Meta solo reporta la pérdida media de precisión de la cuantización: 2,0% para INT4 frente al modelo BF16 (1,3% para NVFP4).

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 16,0 GB en safetensors empaquetados; con overhead de activaciones, KV cache y drafter DFlash-2 (~2,8B), se estima un consumo de inferencia en torno a 18-22 GB según longitud de contexto y lote.
- GPU recomendadas: NVIDIA Blackwell (con Tensor Cores NVFP4 nativos, aunque esta variante es INT4), GPUs NVIDIA pre-Blackwell con operaciones INT8, AMD/Intel GPUs y Apple M5+ con Neural Accelerators.
- Cabe en GPU consumer: sí, en tarjetas con 24 GB o más (por ejemplo RTX 4090) en modo W4A16 con activaciones BF16/FP16; en configuraciones con activaciones INT8 el consumo es similar.
- Opciones de despliegue: el motor `muse-inference` (PyTorch, ExecuTorch, Helion) publicado por Meta; para llama.cpp existe la variante GGUF `Muse-Glimmer-1.5-30B-GGUF`. Hasta que los motores upstream incorporen soporte nativo, se recomienda seguir la guía de inicio de Muse Glimmer 1.5.
- Latencia y throughput: no disponibles en la información proporcionada; Meta menciona aceleración mediante decodificación especulativa con DFlash-2, pero sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-INT4 | ~29,6B | 1M+ | Sí (texto, imagen, vídeo) | Apache 2.0 | Hugging Face (este repo) |
| Muse-Glimmer-1.5-30B (BF16) | ~29,6B | 1M+ | Sí | Apache 2.0 | Hugging Face (modelo base) |
| Muse-Glimmer-1.5-30B-GGUF | ~29,6B | 1M+ | Sí | Apache 2.0 | Hugging Face (variante GGUF) |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La cuantización INT4 introduce una pérdida media de precisión del 2,0% frente al modelo BF16; en tareas sensibles a precisión numérica o de código puede ser necesario validar con el modelo completo.
- El modelo solo genera salida de texto; no produce imágenes ni vídeo.
- Los idiomas soportados no están documentados en la información disponible, por lo que no se puede garantizar un rendimiento multilingüe uniforme.
- Riesgo de alucinación inherente a los modelos de lenguaje; en tareas agénticas con tool calling conviene validar las llamadas y resultados.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base proviene de Meta y los datos de entrenamiento incluyen contenido de terceros y de productos de Meta, con las obligaciones de atribución correspondientes.
- El soporte nativo en motores upstream (vLLM, TGI, llama.cpp) aún no está disponible; hasta entonces es necesario usar `muse-inference` o la variante GGUF con la guía de inicio.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir el tamaño de los pesos ni la VRAM necesaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/naildirect/Muse-Glimmer-1.5-30B-INT4
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante GGUF: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Colección Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guía de inicio: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Paper del codificador de percepción: https://arxiv.org/abs/2504.13181
- Paper de cuantización KV cache: https://arxiv.org/abs/2609.19969
- Blog sobre QAD: https://developer.nvidia.com/blog/how-quantization-aware-training-enables-low-precision-accuracy-recovery/
- Blog sobre DFlash-2: https://inco.ai/blog/dflash2/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
