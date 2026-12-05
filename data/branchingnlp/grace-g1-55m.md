# BranchingNLP/Grace-G1-55M

## Resumen

Grace-G1-55M es un modelo de lenguaje base (no instruction-tuned) bilingüe italiano/inglés desarrollado desde cero por BranchingNLP (Michelangelo Di Nicola). Forma parte de la familia Grace (55M a 1B), orientada a modelos generalistas pequeños y eficientes bajo licencia Apache-2.0. Su interés radica en ser un ejemplo de arquitectura híbrida moderna a escala muy reducida: combina capas de Gated DeltaNet (atención lineal) con atención completa gated en una proporción 3:1, un esquema que reproduce el enfoque de modelos recientes como Qwen3-Next pero con solo 55 millones de parámetros.

El modelo fue entrenado con 10.000 millones de tokens (unas 182 veces el número de parámetros, régimen de over-training) sobre una mezcla bilingüe de web, Wikipedia, libros, código, matemáticas y pares de pregunta-respuesta. Emplea el optimizador Muon para matrices 2D y AdamW para embeddings y normalizaciones, y fue entrenado íntegramente en una única GPU RTX 3070 de 8 GB, lo que lo convierte en un caso interesante de entrenamiento de bajo presupuesto.

Al ser un modelo base, su función es completar texto, no seguir instrucciones. La versión conversacional es Grace-G1-55M-Instruct. Su contexto es de 2048 tokens y su vocabulario BPE de 32768 entradas. Es relevante ahora como referencia práctica para quienes investigan arquitecturas lineales híbridas o quieren desplegar modelos pequeños en entornos con recursos muy limitados.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido lineal/atención: Gated DeltaNet (flash-linear-attention) en proporción 3:1 con atención completa gated |
| Parametros totales | 55.007.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible (repo en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | italiano, inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

Detalles adicionales de arquitectura: d_model 512, 12 capas, 8 cabezas de consulta y 2 de clave/valor (GQA), 4 cabezas GDN con head_dim 64, FFN SwiGLU con d_ff 1408, RMSNorm pre-norm, RoPE, QK-norm y output gate sigmoide estilo Qwen3-Next. Vocabulario BPE de 32768 entradas.

## Arquitectura y entrenamiento

El modelo es un transformer híbrido que intercala capas de Gated DeltaNet (un mecanismo de atención lineal con decaimiento, implementado mediante kernels Triton de flash-linear-attention) con capas de atención completa gated en una proporción de 3 a 1. Las capas de atención completa incorporan GQA, QK-norm, RoPE y un output gate sigmoide inspirado en Qwen3-Next. La alimentación hacia delante usa SwiGLU con dimensión 1408 y la normalización es RMSNorm en configuración pre-norm.

El entrenamiento se realizó desde cero con 10.000 millones de tokens en una mezcla bilingüe italiano/inglés que incluye FineWeb-Edu, FineWeb2-it, Nemotron-CC, Wikipedia, libros, código, matemáticas y pares de pregunta-respuesta. Se empleó un schedule WSD (warmup-stable-decay) con decaimiento en el último 20 % del entrenamiento, y el optimizador Muon para matrices 2D combinado con AdamW para embeddings y normas. La pérdida de validación final reportada es 2,5733. Todo el entrenamiento se llevó a cabo en una sola RTX 3070 de 8 GB. No se menciona RLHF ni DPO; la versión Instruct es un modelo separado con SFT.

## Capacidades

- Generación y completado de texto en italiano e inglés (modelo base, no sigue instrucciones).
- Razonamiento y matemáticas básicas: presentes pero débiles en la versión base, según el autor.
- Generación de código: el corpus de entrenamiento incluye código, aunque a esta escala la capacidad es limitada.
- Capacidad bilingüe italiano/inglés con vocabulario compartido de 32768 tokens.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni razonamiento multi-paso.
- No dispone de modo thinking, visión ni audio.
- Contexto máximo de 2048 tokens, adecuado solo para ventanas cortas.

## Casos de uso

- Investigación en arquitecturas híbridas lineales: sirve como banco de pruebas a pequeña escala para comparar Gated DeltaNet frente a atención completa, con un coste de entrenamiento e inferencia muy bajo.
- Completado de texto asistido en italiano: puede usarse para autocompletar correos, descripciones o borradores cortos donde no se requiera seguir instrucciones complejas.
- Generación de texto sintético para aumento de datos: al ser bilingüe y ligero, permite producir grandes volúmenes de texto de relleno o ejemplos para pipelines de preprocesamiento.
- Experimentos de destilación o inicialización: sus 55M de parámetros y su licencia Apache-2.0 lo hacen útil como modelo inicial para ajuste fino o para destilar modelos mayores.
- Prototipado educativo: permite demostrar en un aula o laboratorio el funcionamiento de un transformer moderno entrenado en una sola GPU consumer.
- Despliegue en entornos con restricciones severas de memoria: al ocupar 0,2 GB en safetensors, puede ejecutarse en GPUs de gama baja siempre que se disponga de los kernels Triton de flash-linear-attention.
- Evaluación de tokenizadores bilingües: su vocabulario BPE de 32768 entradas sobre italiano e inglés permite estudiar eficiencia de tokenización en corpus paralelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento reportado por el autor es la pérdida de validación final de 2,5733 tras 10.000 millones de tokens.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de 55M de parámetros, los pesos en bfloat16 ocupan aproximadamente 110 MB; en float32, unos 220 MB. El consumo real depende de la implementación de los kernels Gated DeltaNet.
- Requiere GPU con CUDA: los layer de Gated DeltaNet no funcionan en CPU según el autor, por lo que es imprescindible una GPU y la librería `fla` con kernels Triton.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA y al menos 2 GB de VRAM; el propio autor entrenó el modelo en una RTX 3070 de 8 GB.
- Cabe en GPU consumer: sí, en RTX 3060, 3070, 4060, 4090 y similares, siempre que se instalen `torch`, `fla-core`, `transformers` y `safetensors`.
- Opciones de despliegue: el repo proporciona un script de inferencia con `proxy_arch` y `safetensors`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, y la dependencia de kernels Triton personalizados dificulta su uso en motores estándar.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Idiomas |
|---|---|---|---|---|---|
| Grace-G1-55M | 55M | 2048 | Híbrido Gated DeltaNet + atención gated | Apache-2.0 | it, en |
| SmolLM2-135M | 135M | 8192 | Transformer denso | Apache-2.0 | en (multilingüe parcial) |
| Qwen2.5-0.5B | 494M | 32768 | Transformer denso con GQA | Apache-2.0 | multilingüe |
| TinyLlama-1.1B | 1,1B | 2048 | Transformer denso | Apache-2.0 | en |

La comparación con SmolLM2-135M, Qwen2.5-0.5B y TinyLlama-1.1B es orientativa por categoría (modelos pequeños open source); no se dispone de resultados de benchmarks del modelo para comparar rendimiento de forma directa. Grace-G1-55M destaca por su tamaño mucho menor y su arquitectura híbrida, pero su contexto de 2048 tokens es inferior al de las alternativas citadas y su soporte de despliegue es más restringido por la dependencia de kernels Triton.

## Limitaciones y advertencias

- Conocimiento factual muy limitado: con 55M de parámetros inventa fechas, nombres y lugares; el propio autor lo advierte explícitamente.
- Matemáticas y razonamiento débiles en la versión base; solo mejoran parcialmente en la versión Instruct tras SFT.
- Es un modelo base: no sigue instrucciones ni mantiene diálogos; para conversación hay que usar Grace-G1-55M-Instruct.
- Contexto máximo de 2048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Solo italiano e inglés; no hay soporte de otros idiomas.
- Requiere GPU CUDA y la librería `fla`; no funciona en CPU, lo que limita su despliegue en servidores sin GPU.
- Riesgo de alucinación alto por el tamaño reducido y el régimen de over-training.
- Sesgos: no se documentan evaluaciones de sesgo; al entrenarse sobre web (FineWeb, Nemotron-CC) es probable que herede sesgos de esos corpus.
- Licencia Apache-2.0 para pesos y código, pero los datasets de entrenamiento conservan sus licencias originales, lo que conviene revisar para usos comerciales derivados.
- No se documentan integraciones con motores de inferencia estándar (vLLM, llama.cpp, TGI), lo que complica su uso en producción a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BranchingNLP/Grace-G1-55M
- Organización BranchingNLP: https://huggingface.co/BranchingNLP
- Repositorio flash-linear-attention: https://github.com/fla-org/flash-linear-attention
- Versión Instruct (referenciada en la model card): Grace-G1-55M-Instruct, en la misma organización de Hugging Face
- Paper o blog del modelo: no disponible en la información proporcionada
