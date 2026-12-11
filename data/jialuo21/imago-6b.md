# Jialuo21/Imago-6B

## Resumen

Imago-6B es un transformer DiT (Diffusion Transformer) para generación de imágenes a partir de texto, obtenido mediante un post-entrenamiento de refuerzo (RL) sobre el modelo base Tongyi-MAI/Z-Image. Lo publica el usuario Jialuo21 en Hugging Face, con pesos en formato safetensors y configuración compatible con la librería diffusers. El modelo resuelve el problema de la generación visual composicional: mantener coherencia entre múltiples objetos, atributos y relaciones espaciales en la imagen generada, un punto donde los modelos text-to-image suelen fallar.

La propuesta técnica se apoya en un pipeline de RL de dos etapas con recompensa zero-shot proporcionada por Qwen3.5-9B ProbScore, currículum secuencial (Imago-Short y luego Imago-Long) y el algoritmo DiffusionNFT con Tree Sampling, DAVE y NormReg, sin CFG ni penalización KL. El resultado es un modelo de 6.154.908.736 parámetros (aproximadamente 6,15 mil millones) que conserva la arquitectura del base y se carga sobre el pipeline ZImagePipeline.

Es relevante ahora porque demuestra que el ajuste fino por RL a parámetros completos sobre un DiT abierto puede mejorar métricas de composicionalidad sin cambiar la arquitectura ni el tokenizador, y porque su receta de entrenamiento es reproducible a partir de la model card. La información disponible no detalla la longitud de contexto del codificador de texto, los idiomas soportados ni la licencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT), base Tongyi-MAI/Z-Image |
| Parámetros totales | 6.154.908.736 (aproximadamente 6,15 mil millones) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (diffusion_pytorch_model.safetensors) + config.json |
| Pipeline | text-to-image (diffusers) |
| Modelo base | Tongyi-MAI/Z-Image |
| Tamaño del repositorio | 25,9 GB |
| Descargas | 151 |
| Fecha de creación | 2026-09-22 |
| Última actualización | 2026-12-10 |

## Arquitectura y entrenamiento

El modelo es un DiT de parámetros completos inicializado desde Tongyi-MAI/Z-Image; no se modifica la arquitectura, solo se ajustan los pesos del transformer. Se carga como ZImageTransformer2DModel dentro de ZImagePipeline, con dtype bfloat16 y muestreo de 50 pasos con guidance_scale 4.0 en el ejemplo de uso. El repositorio contiene únicamente los pesos del transformer y su configuración, no el pipeline completo.

El entrenamiento es un RL post-training de dos etapas: 500 pasos sobre Imago-Short y 500 pasos sobre Imago-Long, con tasa de aprendizaje 8e-6. La recompensa es zero-shot mediante Qwen3.5-9B ProbScore. El algoritmo es DiffusionNFT con Tree Sampling (t en [0.5, 1.0]), DAVE (block 24/30) y NormReg (beta=0.10), sin classifier-free guidance ni penalización KL. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas previas de SFT o RLHF adicionales.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image) en un rango amplio de relaciones de aspecto, desde 21:9 hasta 9:21 según la comparativa cualitativa.
- Generación composicional: coherencia de múltiples objetos, atributos y relaciones espaciales, objetivo central del post-entrenamiento RL.
- Fidelidad a prompts largos y complejos, evaluada en LongBench-T2I y T2I-CoReBench.
- Generación en estilos artísticos diversos, según la comparativa cualitativa frente a Z-Image.
- Control de resolución y relación de aspecto mediante los parámetros height y width del pipeline.
- Reproducibilidad con semilla fija (generator manual_seed).
- No se documenta soporte de tool calling, agentes, visión, audio ni modo thinking; es un modelo exclusivamente de generación de imágenes.

## Casos de uso

- Ilustración editorial y conceptual: el modelo puede generar escenas con varios elementos relacionados (por ejemplo, un telescopio, un trípode y un atlas en un balcón) manteniendo la coherencia composicional, gracias al entrenamiento RL orientado a relaciones espaciales.
- Generación de arte con formatos panorámicos y verticales: al soportar relaciones de aspecto de 21:9 a 9:21, es adecuado para banners web, portadas de revista y stories de redes sociales sin recortes.
- Prototipado rápido de storyboards: con 50 pasos de inferencia y semilla fija, permite iterar variaciones controladas de una misma composición para previsualización de secuencias.
- Creación de material para marketing de producto: prompts descriptivos con atributos de material, iluminación y entorno se traducen en imágenes coherentes, útil para mockups y moodboards.
- Evaluación comparativa de modelos text-to-image: al publicar una receta reproducible y benchmarks frente a Z-Image, sirve como referencia para estudiar el efecto del RL en composicionalidad.
- Investigación en RL para difusión: la configuración DiffusionNFT con Tree Sampling, DAVE y NormReg es un punto de partida documentado para experimentos de post-entrenamiento sobre DiT abiertos.
- Generación de fondos y assets para videojuegos: la variedad de estilos y relaciones de aspecto permite producir material base que luego se retoca en un pipeline de arte.

## Benchmarks y rendimiento

Resultados publicados en la model card, con Kimi-K2.6 como juez:

| Modelo | Mean | T2I-CompBench | TIIF-Bench | SpatialGenEval | T2I-CoReBench | LPD-Bench | Arena-T2I-Hard | LongBench-T2I | DrawBench PickScore |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Imago-6B | 85,3 | 4,14 | 88,8 | 83,0 | 94,5 | 93,6 | 82,4 | 3,61 | 23,0 |
| Z-Image (Base) | 81,2 | 3,98 | 85,7 | 77,9 | 90,8 | 91,1 | 78,0 | 3,26 | 22,4 |

La mejora media es de 4,1 puntos sobre el base, con incrementos en todas las métricas reportadas; los mayores avances se dan en SpatialGenEval (+5,1) y T2I-CoReBench (+3,7). No se aportan datos de latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 6,15 mil millones de parámetros en bfloat16, los pesos ocupan aproximadamente 12,3 GB, a lo que hay que sumar el codificador de texto y los buffers del pipeline.
- GPU recomendadas: no especificadas por el autor; por tamaño, una GPU con 24 GB o más (RTX 4090, A100 40 GB, H100) es el rango razonable para bfloat16 a 1024x1024.
- GPU de consumo: probablemente viable en RTX 4090 (24 GB) en bfloat16; en GPUs de 16 GB requeriría cuantización o descarga de componentes, no documentada.
- Opciones de despliegue: diffusers con ZImagePipeline y ZImageTransformer2DModel; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a LLM, no a difusión).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Imago-6B | 6,15 mil millones | no disponible | Mean 85,3 (Kimi-K2.6) | no disponible | Hugging Face, diffusers |
| Z-Image (Base) | no disponible | no disponible | Mean 81,2 (Kimi-K2.6) | no disponible | Hugging Face, diffusers |
| Otros text-to-image de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación con datos en la información proporcionada es frente a su modelo base Z-Image, sobre el que mejora en las nueve métricas reportadas. No se dispone de datos de otros modelos comparables de la misma categoría.

## Limitaciones y advertencias

- La licencia no está indicada en la información disponible; antes de un uso comercial es imprescindible verificar los términos del repositorio y los del modelo base Tongyi-MAI/Z-Image.
- No se documentan los idiomas soportados por el codificador de texto; la calidad en prompts en castellano no está garantizada.
- Los benchmarks están evaluados con un juez automático (Kimi-K2.6); los resultados pueden no correlacionar perfectamente con la preferencia humana.
- Riesgo de alucinación visual: como todo modelo generativo, puede producir objetos inexistentes, texto ilegible o anatomías incorrectas, especialmente en escenas muy densas.
- El repositorio contiene solo los pesos del transformer; es necesario descargar el pipeline base Z-Image, lo que añade dependencia y tamaño.
- No se especifican sesgos conocidos ni la composición del dataset de entrenamiento, lo que dificulta auditar sesgos demográficos o culturales.
- El número de descargas (151) y de likes (0) es bajo, por lo que no hay evidencia de uso en producción a gran escala.
- No se documentan límites de resolución máximos ni comportamiento fuera de las relaciones de aspecto evaluadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jialuo21/Imago-6B
- Modelo base Z-Image: https://huggingface.co/Tongyi-MAI/Z-Image
- Repositorio referenciado en el código de uso (Imago-6B): https://huggingface.co/shi-labs/Imago-6B
- Currículum Imago-Short: https://huggingface.co/shi-labs/Imago-Short (referenciado en la receta)
- Currículum Imago-Long: https://huggingface.co/shi-labs/Imago-Long (referenciado en la receta)
- Paper citado en la model card: "Unlocking Compositional Visual Generation via Reinforcement Learning" (sin URL disponible en la información proporcionada)
