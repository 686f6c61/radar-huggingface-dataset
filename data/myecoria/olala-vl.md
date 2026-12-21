# MyEcoria/olala-VL

## Resumen

Olala-VL v3 es un modelo vision-language multimodal de código abierto desarrollado por MyEcoria, obtenido mediante fine-tuning del modelo de lenguaje Olala-v1.0-mini-7A1B (propiedad de OVHaiLLM) combinado con el codificador visual SigLIP2-so400m-patch16-naflex de Google. Con aproximadamente 7.380 millones de parámetros totales y alrededor de 1.000 millones activos (arquitectura MoE), el modelo procesa entradas de imagen y texto para generar respuestas conversacionales, razonamiento visual y descripción de documentos.

Su relevancia técnica radica en dos aspectos: por un lado, el entrenamiento completo se realizó sobre una única GPU de consumo AMD Radeon RX 9070 con 16 GB de VRAM usando kernels Triton personalizados para ROCm RDNA 4, lo que demuestra la viabilidad del fine-tuning multimodal en hardware asequible. Por otro, introduce un modo de "razonamiento visual" calibrado en cuatro niveles de esfuerzo (disabled, low, medium, high) mediante Dr.GRPO y una fusión de pesos (model soup) que preserva la precisión de percepción mientras mejora el razonamiento.

El modelo se publica bajo licencia Apache 2.0, con pesos en safetensors en BF16 y cuantizaciones GGUF disponibles en un repositorio separado, y soporta inglés y francés. Está diseñado para tareas de image-text-to-text en entornos de investigación y producción con requisitos moderados de hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: backbone de lenguaje MoE con 29 capas Mamba-3 MIMO + 7 capas de atención Diff-TPA, 36 capas MoE, más codificador visual SigLIP2 y proyector visual |
| Parametros totales | 7.380.323.312 (~7,38B) |
| Parametros activos | ~1B (aproximadamente 1.000 millones) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (pesos principales); GGUF en 23 formatos desde 1-bit hasta BF16, con mmproj en BF16, F16 y Q8_0 |
| Idiomas soportados | Inglés (en) y francés (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El backbone de lenguaje es Olala-v1.0-mini-7A1B, una arquitectura híbrida que combina 29 capas Mamba-3 MIMO con 7 capas de atención Diff-TPA y 36 capas MoE con 256 expertos enrutados de tipo ReLU². Los expertos de texto enrutados permanecen congelados de forma bit-exacta (max_abs_diff = 0.0 verificado en las capas 0, 12 y 35), de modo que el conteo de ~1B parámetros activos se preserva cuando no se envía imagen. La parte visual la aporta el codificador SigLIP2-so400m-patch16-naflex (427,0M parámetros, perfiles de calidad NaFlex con relación de aspecto nativa) junto con un proyector visual de 9,4M parámetros (Pixel-Unshuffle 2×2, RMSNorm, MLP SwiGLU y token image_newline aprendido). Se añaden 36 bloques VisionFFN densos (169,9M parámetros) que solo se activan en tokens de imagen, evitando interferir con la ruta de texto.

El entrenamiento consta de varias fases: SFT multimodal Stage 5C con 128.000 muestras descontaminadas en 2.000 pasos (VQA real, razonamiento espacial 2D/3D, documentos de alta resolución en perfil ultra y retención de texto/matemáticas); SFT de chain-of-thought visual multi-esfuerzo con 31.966 muestras de entrenamiento y 512 de validación en 500 pasos; y 300 pasos de Dr.GRPO con G=8 y 19.200 rollouts, con una recompensa relativa explícita Think > Direct y un 15% de anclas Direct/Text. Finalmente se aplica un model soup que preserva normas (0,35 × Stage 5C + 0,65 × Phase 4.2), con una distancia L2 relativa del 0,72% entre ambos, recuperando precisión de percepción y mejorando el razonamiento. Todo el cómputo de la v3 supuso unas 45 horas en una única AMD Radeon RX 9070 (16 GB, gfx1201/RDNA 4) con 15 GiB de RAM host, usando kernels Triton propios (Flash-Mamba3 SSD Wave32, decodificación Mamba-3 Triton con 11,6× de mejora en un solo lanzamiento, FlashAttention-2 Wave32 con softcap=150, AdamW híbrido CPU/FP32 Split-16 y CE/GRPO con LM-head congelada por chunks).

## Capacidades

- Generación de texto conversacional en inglés y francés.
- Comprensión de imágenes y respuesta a preguntas visuales (VQA) sobre escenas naturales.
- Razonamiento espacial 2D y 3D, incluyendo conteo de objetos y relaciones espaciales.
- Procesamiento de documentos de alta resolución, gráficos, diagramas e infografías (perfil NaFlex ultra).
- Razonamiento visual con modo de pensamiento calibrado en cuatro niveles de esfuerzo (disabled, low, medium, high), con presupuestos de tokens estrictamente monótonos.
- Retención de capacidades de texto y matemáticas cuando no se envía imagen.
- Formato de canales Harmony con una tasa de cumplimiento reportada del 99,3%.
- No se documenta soporte explícito de tool calling, function calling ni uso como agente multi-paso en la información disponible.

## Casos de uso

- Atención al cliente con soporte visual: el modelo puede recibir capturas de pantalla o fotos de productos enviadas por el usuario y responder en inglés o francés, aprovechando su modo conversacional y su capacidad de VQA para resolver dudas sobre pedidos, defectos o instrucciones.
- Procesamiento de documentos y facturas: con el perfil NaFlex ultra y el entrenamiento en DocVQA, ChartQA e InfographicVQA, el modelo puede extraer información estructurada de documentos escaneados, gráficos y tablas en flujos de digitalización.
- Accesibilidad y descripción de imágenes: generación de descripciones detalladas de escenas para usuarios con discapacidad visual, usando el modo de razonamiento visual para resolver ambigüedades espaciales.
- Análisis de imágenes científicas y educativas: el entrenamiento en ScienceQA, AI2D, IconQA y Geometry3K permite responder preguntas sobre diagramas científicos y problemas geométricos en contextos educativos.
- Verificación visual en control de calidad industrial: el modelo puede inspeccionar imágenes de productos y reportar anomalías o conteos, aprovechando su capacidad de counting y razonamiento espacial.
- Moderación de contenido multimodal: clasificación y descripción de imágenes enviadas por usuarios en plataformas sociales, con la ventaja de que el modelo puede ejecutarse en una GPU de consumo de 16 GB.
- Asistente de razonamiento visual en investigación: el modo de pensamiento con cuatro niveles de esfuerzo permite ajustar el coste computacional según la dificultad de la tarea, útil en pipelines de evaluación o generación de trazas de razonamiento.

## Benchmarks y rendimiento

La model card reporta mejoras relativas respecto a la versión v2, pero no publica una tabla completa de resultados por benchmark individual en la información disponible. Los datos cuantitativos disponibles son:

| Metrica | Valor |
|---|---|
| Mejora Direct sobre v2 (15 benchmarks de visión no vistos) | +2,31 puntos |
| Mejora Think sobre v2 (15 benchmarks de visión no vistos) | +2,35 puntos |
| Posición en 7 benchmarks modernos de matemáticas, programación y razonamiento (modo Think) | #1 con 62,67% |
| Paridad HF BF16 vs llama.cpp GGUF (n=50 imágenes) | 61,8% vs 52,0% |
| Acuerdo de puntuación HF vs GGUF | 76,0% |
| Acuerdo exacto de respuesta HF vs GGUF | 56,0% |
| Cumplimiento de formato Harmony | 99,3% |

No se han publicado resultados individuales de MMLU, HumanEval, GSM8K u otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 14-15 GB para los 7,38B parámetros, más overhead del codificador visual y del contexto; el modelo fue entrenado en una GPU de 16 GB, por lo que la inferencia en BF16 requiere al menos 16 GB.
- Con cuantizaciones GGUF (disponibles desde 1-bit hasta BF16), el modelo puede ejecutarse en GPUs de consumo con 8-12 GB de VRAM según el nivel de cuantización elegido.
- GPU recomendadas: AMD Radeon RX 9070 (16 GB) es el hardware de referencia del autor; también cabe en NVIDIA RTX 4090 (24 GB) en BF16 y en GPUs de 16 GB como RTX 4080 o RX 7900 XT.
- Cabe en GPU de consumo: sí, en GPUs de 16 GB o superiores en BF16, y en GPUs de 8-12 GB con cuantización GGUF.
- Opciones de despliegue: transformers (librería nativa, con custom_code), llama.cpp (con parche de visión y mmproj), y presumiblemente vLLM u Ollama si soportan la arquitectura híbrida Mamba-3 + MoE, aunque no se documenta explícitamente.
- Latencia y throughput: no disponible. El autor reporta una mejora de 11,6× en decodificación Mamba-3 con un kernel Triton de un solo lanzamiento, pero no cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Olala-VL v3 | ~7,38B | ~1B | No disponible | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| Olala-v1.0-mini-7A1B (base) | ~7B | ~1B | No disponible | No disponible | Hugging Face |
| Alternativas VLM de ~7B (p. ej. Qwen2-VL-7B, LLaVA-1.6-7B) | ~7-8B | Densa (7-8B) | 32K-128K (según modelo) | Apache 2.0 / otras | Hugging Face |

La comparativa con alternativas concretas no está documentada en la información proporcionada; los modelos citados se incluyen como referencia de categoría. La ventaja diferencial de Olala-VL v3 es su arquitectura MoE con ~1B parámetros activos, que reduce el coste de inferencia frente a modelos densos de tamaño similar, junto con el modo de razonamiento visual calibrado y el soporte GGUF completo.

## Limitaciones y advertencias

- Idiomas limitados a inglés y francés; no se documenta soporte de español ni de otros idiomas.
- La longitud de contexto no está especificada, lo que dificulta planificar despliegues con conversaciones largas o documentos extensos.
- Existe una brecha de rendimiento verificada entre la inferencia en PyTorch BF16 (61,8%) y en llama.cpp GGUF (52,0%), con solo un 56% de acuerdo exacto en respuestas; en producción con GGUF hay que asumir pérdida de precisión.
- El modelo se basa en una arquitectura híbrida Mamba-3 + MoE con código personalizado (custom_code), lo que puede limitar la compatibilidad con frameworks de despliegue estándar como vLLM o TGI.
- El entrenamiento se realizó en hardware AMD con kernels Triton propios; la reproducibilidad en entornos NVIDIA no está documentada.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se reportan evaluaciones de calibración o tasas de alucinación.
- Los datasets de entrenamiento se declaran descontaminados y con licencias permisivas, pero no se detalla el impacto de sesgos visuales o culturales en los datos de VQA.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Olala-v1.0-mini-7A1B no tiene licencia explícita en la información disponible, lo que conviene verificar antes de un despliegue comercial.
- El número de descargas (102) y likes (2) indica una adopción muy temprana; no hay evidencia de uso en producción a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MyEcoria/olala-VL
- Cuantizaciones GGUF: https://huggingface.co/MyEcoria/olala-VL-GGUF
- Modelo base de lenguaje: https://huggingface.co/OVHaiLLM/Olala-v1.0-mini-7A1B
- Codificador visual: https://huggingface.co/google/siglip2-so400m-patch16-naflex
