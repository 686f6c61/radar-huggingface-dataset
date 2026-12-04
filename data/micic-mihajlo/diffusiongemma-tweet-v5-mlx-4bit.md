# micic-mihajlo/diffusiongemma-tweet-v5-mlx-4bit

## Resumen

diffusiongemma-tweet-v5-mlx-4bit es una compilacion cuantizada en formato MLX de 4 bits (mixta, con partes en 8 bits) del modelo google/diffusiongemma-26B-A4B-it, un transformer de difusion por bloques de tipo Mixture of Experts con 25.823.781.228 parametros totales y aproximadamente 4.000 millones de parametros activos por token (la designacion A4B del nombre base). La publica el usuario independiente micic-mihajlo como artefacto derivado de su propio LoRA de ajuste fino micic-mihajlo/diffusiongemma-tweet-v5-lora, orientado especificamente a la redaccion de publicaciones para X/Twitter con un estilo que el autor denomina "anti-slop", es decir, texto que suene a persona real y no a asistente o a marketing.

El modelo resuelve un problema muy concreto: generar posts cortos y naturales a partir de una idea breve ("spark") manteniendo fidelidad factual y evitando muletillas de IA. Para ello el autor aplico un pipeline de tres etapas de Block-Diffusion LoRA mas Adversarial ReST sobre el modelo base de Google, y despues realizo una cuantizacion mixta en MLX que mantiene en 8 bits las proyecciones de atencion, el MLP denso compartido, los embeddings y los routers MoE (236 capas), mientras que los 128 expertos dispersos MoE (cerca del 90 por ciento de los parametros) quedan en 4 bits con group_size 64. El resultado ocupa 16,55 GB repartidos en cuatro shards, lo que permite ejecutarlo en un Mac con Apple Silicon y memoria unificada de 17 GB o mas.

Es relevante ahora porque demuestra dos cosas: que los modelos de difusion por bloques con MoE pueden cuantizarse de forma agresiva sin perder calidad perceptible en tareas de generacion corta, y que el ecosistema MLX permite llevar un modelo de 26B a un portatil de consumo. La licencia declarada es apache-2.0, aunque el enlace de licencia apunta al acuerdo Gemma 4 de Google, lo que conviene verificar antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion por bloques (block-diffusion) con Mixture of Experts; base diffusion_gemma |
| Parametros totales | 25.823.781.228 (25,8B) |
| Parametros activos | Aproximadamente 4B (designacion A4B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX mixta: 8 bits (group_size 64) en atencion, MLP denso compartido, embeddings y routers MoE; 4 bits (group_size 64) en los 128 expertos MoE |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (con license_link al acuerdo Gemma 4 de Google) |
| Formato de pesos | safetensors en formato MLX, 4 shards, 16,55 GB |
| Libreria | mlx (mlx-vlm >= 0.6.3) |
| Pipeline | image-text-to-text |
| Modelo base | google/diffusiongemma-26B-A4B-it |
| Modelo intermedio | micic-mihajlo/diffusiongemma-tweet-v5-lora |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de google/diffusiongemma-26B-A4B-it: un transformer de difusion por bloques con capa MoE, en el que la generacion no es autorregresiva token a token sino que se realiza denoising por bloques (el ejemplo de la model card usa max-denoising-steps 48). La capa MoE contiene 128 expertos dispersos que concentran cerca del 90 por ciento de los parametros, mas un MLP denso compartido y routers que seleccionan expertos por token. El ajuste fino del autor se aplico como LoRA en tres etapas combinadas con Adversarial ReST, orientado a un estilo de escritura concreto y no a conocimiento general.

La innovacion tecnica mas destacable de esta publicacion es la estrategia de cuantizacion y el merge de pesos atados. El autor aplica un quant_predicate de mlx-vlm que asigna 8 bits a las proyecciones de atencion, al MLP denso, a los embeddings y a los routers MoE (236 capas), preservando casi sin perdida las proyecciones adaptadas por LoRA, y reserva los 4 bits para los 128 expertos. Ademas, como los deltas LoRA del encoder y del decoder resultaron casi ortogonales (coseno aproximado de +0,0024), el autor comparo tres estrategias de merge de pesos atados (decoder_only, sum y weighted_half_enc) mediante una ablacion sobre 71 prompts estrictamente no vistos de eval_clean.jsonl, y selecciono la suma por obtener el mejor equilibrio entre p_human medio (0,3525) y porcentaje de salidas limpias con p_human >= 0,55 (18,3 por ciento).

No se dispone de informacion sobre el volumen de tokens de entrenamiento del modelo base ni sobre la composicion exacta del dataset de ajuste fino mas alla de su proposito declarado.

## Capacidades

- Generacion de texto conversacional y de formato corto, especializada en posts para X/Twitter a partir de una idea breve.
- Entrada image-text-to-text segun el pipeline declarado, aunque la model card no documenta casos de uso con imagen.
- Generacion por difusion por bloques con control del numero de pasos de denoising (max-denoising-steps).
- Escritura con restricciones de estilo: la model card reporta 100 por ciento en las metricas antithesis-free, taboo-free y fact-grounded sobre su conjunto de evaluacion de 71 prompts.
- Soporte de plantilla de chat (apply_chat_template) con mensajes de sistema y usuario.
- Capacidad de ejecucion local en Apple Silicon mediante mlx-vlm.
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso y uso como agente: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio especial: no disponible.

## Casos de uso

- Redaccion de posts para X/Twitter a partir de una idea cruda: el modelo recibe un "spark" y devuelve un texto de longitud corta (media de 74,4 caracteres en la ablacion) con tono humano y sin muletillas de IA, que es exactamente la tarea para la que fue ajustado.
- Generacion de contenido para cuentas tecnicas o de producto: se le pasa un hecho concreto (por ejemplo, un lanzamiento o una cifra) y produce un post fiel a ese hecho, gracias a la metrica fact-grounded del 100 por ciento en su evaluacion.
- Prellenado de borradores en herramientas de social media: integrado en un editor, el modelo sugiere variantes de un post que el humano revisa y publica, aprovechando su baja latencia en hardware Apple Silicon.
- Prototipado de estilos de marca: al aceptar un mensaje de sistema con instrucciones de tono, se puede reutilizar para otras voces (mas informal, mas tecnica) sin reentrenar, aunque el ajuste fino esta sesgado al estilo "anti-slop".
- Experimentacion con modelos de difusion por bloques en local: sirve como banco de pruebas para investigadores que quieran estudiar decodificacion por denoising, cuantizacion mixta MoE o merges de pesos atados en un Mac de consumo.
- Generacion de descripciones cortas para imagenes: el pipeline declarado es image-text-to-text, por lo que puede emplearse para producir pies de foto o descripciones breves a partir de una imagen, aunque esta capacidad no esta documentada ni evaluada en la model card.
- Evaluacion de tecnicas de cuantizacion: el modelo y su ablation de merge son un caso reproducible para comparar estrategias de cuantizacion mixta en modelos MoE.

## Benchmarks y rendimiento

La model card no publica benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Lo que si incluye es una ablacion propia sobre 71 prompts de eval_clean.jsonl para elegir la estrategia de merge de pesos atados:

| Variante | p_human medio | Gate v6 clean | Clean y p_human >= 0,55 | Antithesis-free | Taboo-free | Fact-grounded | Caracteres medios |
|---|---:|---:|---:|---:|---:|---:|---:|
| LoRA PEFT sin merge (ref) | 0,3457 | 87,3% | 14,1% | 100,0% | 100,0% | 100,0% | 77,5 |
| decoder_only | 0,2590 | 95,8% | 11,3% | 100,0% | 100,0% | 100,0% | 104,0 |
| sum (seleccionado) | 0,3525 | 94,4% | 18,3% | 100,0% | 100,0% | 100,0% | 74,4 |
| weighted_half_enc | 0,3398 | 90,1% | 16,9% | 100,0% | 100,0% | 100,0% | 72,6 |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- Memoria unificada estimada: 16,55 GB de pesos mas overhead de inferencia; el autor indica que cabe en 17 GB de memoria unificada en un M4 Pro.
- GPU recomendadas: Apple Silicon de la familia M (M4 Pro o superior con al menos 24 GB de memoria unificada recomendable para margen). No hay soporte documentado para CUDA en esta publicacion concreta.
- Cabe en GPU de consumo: si, en Macs con Apple Silicon; en GPUs NVIDIA de consumo no esta documentado para este artefacto MLX.
- Opciones de despliegue: mlx-vlm >= 0.6.3 (CLI y API Python). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La generacion requiere multiples pasos de denoising (48 en el ejemplo de la model card), lo que implica un coste computacional superior al de una decodificacion autorregresiva equivalente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| diffusiongemma-tweet-v5-mlx-4bit | 25,8B totales, ~4B activos | no disponible | apache-2.0 | MLX 4/8 bits, mlx-vlm | Ajuste fino para posts de X, solo Apple Silicon |
| google/diffusiongemma-26B-A4B-it | 26B totales, ~4B activos | no disponible | segun acuerdo Gemma 4 | safetensors original | Modelo base generalista, sin ajuste de estilo |
| micic-mihajlo/diffusiongemma-tweet-v5-lora | 26B totales, ~4B activos | no disponible | apache-2.0 | PEFT LoRA | Version sin cuantizar del mismo ajuste, requiere el base |

No se dispone de datos de rendimiento comparables entre estas variantes mas alla de la ablacion de merge recogida arriba.

## Limitaciones y advertencias

- El ajuste fino esta especializado en un unico dominio (posts de X/Twitter); su rendimiento en otras tareas de texto no esta evaluado y probablemente sea inferior al del modelo base.
- La evaluacion se realizo sobre 71 prompts propios (eval_clean.jsonl), un conjunto pequeno y no independiente, por lo que las metricas de la model card no deben interpretarse como benchmarks generales.
- Riesgo de alucinacion: aunque la metrica fact-grounded alcanza el 100 por ciento en su evaluacion, el modelo puede inventar cifras, URLs o handles si el "spark" no los contiene; la model card recomienda instruirlo explicitamente para no inventarlos.
- Idiomas soportados no documentados; el ajuste fino parece orientado a ingles.
- La licencia declarada es apache-2.0, pero el license_link apunta al acuerdo Gemma 4 de Google; conviene verificar las condiciones reales de uso comercial antes de desplegarlo en produccion.
- Solo soportado en Apple Silicon mediante MLX; no hay artefactos GGUF ni soporte CUDA documentado para esta version.
- La generacion por difusion con multiples pasos de denoising puede ser mas lenta que la decodificacion autorregresiva en el mismo hardware.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.
- No se documentan sesgos especificos, pero al ser un ajuste de estilo sobre un modelo base generalista hereda los sesgos de este.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/micic-mihajlo/diffusiongemma-tweet-v5-mlx-4bit
- Modelo base: https://huggingface.co/google/diffusiongemma-26B-A4B-it
- LoRA de ajuste fino: https://huggingface.co/micic-mihajlo/diffusiongemma-tweet-v5-lora
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Libreria mlx-vlm: https://github.com/Blaizzy/mlx-vlm
