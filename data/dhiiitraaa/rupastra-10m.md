# dhiiitraaa/rupastra-10M

## Resumen

RUPASTRA Text-to-Image 10M es un modelo compacto de generacion de imagen a partir de texto, desarrollado por el usuario dhiiitraaa, que genera personajes de pixel-art a resolucion 128×128 RGB con un estilo inspirado en los personajes Nouns. El modelo tiene 10.234.624 parametros (aproximadamente 10,23 millones) y se entreno desde cero sobre el dataset `m1guelpf/nouns`. Su interes radica en que explora la generacion de imagen autoregresiva con un presupuesto de parametros muy reducido, lo que permite experimentar con arquitecturas personalizadas sin necesidad de grandes recursos de computo.

La arquitectura es un transformer GQDA (Grouped Query Dual-Attention) de 8 capas con `d_model = 288`, 8 cabezas de query y 2 cabezas key-value, activacion SwiGLU en la FFN (`ffn_dim = 768`) y embeddings posicionales rotatorios 2D multimodales (RoPE-2D). La generacion de imagen se realiza mediante decodificacion de parches espaciales 2×2 en 256 pasos autoregresivos sobre una rejilla latente de 16×16, que se expande a una secuencia de 1.024 tokens de imagen y se decodifica con un VQ-VAE de 8.192 entradas de codebook. El modelo esta orientado a investigacion y experimentacion, no a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer GQDA personalizada (`GQDATextToImageForConditionalGeneration`) |
| Parametros totales | 10.234.624 (~10,23 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 64 tokens de texto; secuencia de imagen expandida de 1.024 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, ~40 MB) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer personalizada denominada GQDA (Grouped Query Dual-Attention), con 8 capas, dimension oculta de 288, 8 cabezas de query y 2 cabezas key-value, y una capa feed-forward de dimension 768 con activacion SwiGLU. Incorpora RoPE-2D (embeddings posicionales rotatorios 2D multimodales) para representar informacion posicional tanto del texto como de la secuencia espacial de tokens de imagen, y utiliza weight tying de embeddings para compartir parametros y reducir el conteo total. La generacion de imagen es autoregresiva mediante decodificacion de parches espaciales 2×2: opera sobre una rejilla latente de 16×16 con 256 pasos autoregresivos, que se expande a una secuencia de 32×32 (1.024 tokens) y se decodifica a 128×128 RGB mediante un VQ-VAE con codebook de 8.192 entradas, cargado desde `CompVis/ldm-super-resolution-4x-openimages` (subcarpeta `vqvae`). El tokenizador de texto es un BPE personalizado con vocabulario de 828 tokens y longitud maxima de 64 tokens.

El entrenamiento se realizo desde cero sobre el dataset `m1guelpf/nouns` durante 12 epocas, con 9.348 pasos totales, dropout de classifier-free guidance de 0,1, y perdidas finales de 1,1018 (entrenamiento) y 0,9337 (evaluacion). No se especifica el numero total de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO; el autor indica que las perdidas reportadas no deben interpretarse como medidas directas de calidad de imagen, alineacion con el prompt o diversidad de generacion.

## Capacidades

- Generacion de imagen a partir de texto (text-to-image) en resolucion 128×128 RGB.
- Generacion de personajes de pixel-art con estilo inspirado en Nouns.
- Condicionamiento por prompts descriptivos que combinan forma de cabeza, color de cuerpo y caracteristicas del fondo.
- Generacion autoregresiva de imagenes mediante tokens espaciales.
- Soporte de classifier-free guidance (CFG) durante la inferencia (dropout de 0,1 en entrenamiento).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades de vision o audio.
- Capacidad multilingue limitada al ingles (unico idioma declarado).

## Casos de uso

- Generacion de avatares pixel-art para comunidades: el modelo puede producir personajes de 128×128 con forma de cabeza y color de cuerpo controlados por prompt, adecuado para avatares de perfil o iconos en foros y aplicaciones.
- Prototipado de assets para videojuegos indie: util para generar sprites o retratos de personajes con un coste computacional minimo (10M de parametros), integrable en pipelines de generacion de assets.
- Investigacion en modelos generativos compactos: sirve como banco de pruebas para estudiar arquitecturas GQDA, RoPE-2D y decodificacion de parches espaciales con un presupuesto de parametros muy reducido.
- Experimentacion con generacion autoregresiva de imagen: permite comparar enfoques autoregresivos frente a difusion en un entorno de bajo coste.
- Educacion y docencia: su tamano (~40 MB de pesos) y su arquitectura personalizada lo hacen adecuado para explicar conceptos de transformers multimodales y VQ-VAE en cursos o talleres.
- Generacion de iconos y elementos decorativos para demos y aplicaciones web: la resolucion 128×128 y el estilo pixel-art encajan en interfaces retro o de bajo ancho de banda.
- Exploracion de tecnicas de weight tying y embeddings posicionales 2D: util para investigadores que quieran reproducir o modificar componentes concretos de la arquitectura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta perdidas de entrenamiento (1,1018) y evaluacion (0,9337), que no constituyen benchmarks estandarizados de calidad de imagen ni de alineacion con el prompt.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 40 MB para los pesos en safetensors (precision completa). Con overhead de activaciones y del VQ-VAE decodificador, el consumo real sera mayor, aunque sigue siendo muy bajo en comparacion con modelos de difusion.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en GPUs como RTX 3060, RTX 4090, o incluso en CPU para inferencia.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM disponible.
- Opciones de despliegue: al requerir una implementacion personalizada de GQDA (`custom_code`), no es compatible directamente con vLLM, llama.cpp, Ollama o TGI sin adaptaciones. El despliegue natural es mediante la libreria `transformers` con `trust_remote_code=True`.
- Latencia y throughput estimados: no disponibles. La generacion requiere 256 pasos autoregresivos mas la decodificacion VQ-VAE, lo que puede implicar cierta latencia secuencial pese al reducido tamano del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RUPASTRA 10M | 10,23 M | 64 tokens texto / 1.024 tokens imagen | 128×128 | Apache 2.0 | Hugging Face |
| Stable Diffusion 1.5 | ~860 M (UNet) | 77 tokens texto | 512×512 | CreativeML OpenRAIL-M | Hugging Face |
| DALL-E mini / Craiyon | ~400 M | No disponible | 256×256 | No disponible | Hugging Face |
| Parti / otros autoregresivos | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos publicados para RUPASTRA, por lo que la comparacion se limita a parametros, resolucion y licencia. Los modelos de difusion como Stable Diffusion ofrecen mayor resolucion y calidad, pero con ordenes de magnitud mas parametros y requisitos de computo superiores.

## Limitaciones y advertencias

- Modelo experimental y orientado a investigacion; no esta establecido como sistema de generacion de imagen listo para produccion.
- Dominio muy restringido: entrenado unicamente sobre `m1guelpf/nouns`, por lo que los resultados reflejan la distribucion visual y de sujetos de ese dataset.
- Resolucion de salida baja (128×128 RGB), insuficiente para aplicaciones que requieran detalle fino.
- Sensibilidad al prompt: la calidad y la adherencia al prompt pueden variar segun la redaccion y complejidad de la descripcion de entrada.
- Evaluacion limitada: solo se reportan perdidas de entrenamiento y evaluacion, sin benchmarks estandarizados de calidad de imagen ni de alineacion.
- Arquitectura personalizada: requiere su implementacion GQDA (`custom_code`), lo que limita la compatibilidad con herramientas de despliegue estandar.
- Sesgos: al derivarse de un dataset especifico de personajes Nouns, puede heredar sesgos de representacion de dicho dataset.
- Riesgo de alucinacion visual: al ser un modelo generativo autoregresivo de baja capacidad, puede producir imagenes incoherentes o que no correspondan al prompt.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo se distribuye tal cual y sin garantias; conviene revisar la licencia del VQ-VAE decodificador (`CompVis/ldm-super-resolution-4x-openimages`), que puede tener condiciones propias.
- Idiomas: solo ingles; los prompts en otros idiomas pueden degradar la calidad.

## Enlaces

- Hugging Face: https://huggingface.co/dhiiitraaa/rupastra-10M
- Dataset de entrenamiento: https://huggingface.co/datasets/m1guelpf/nouns
- Checkpoint del decodificador VQ-VAE: https://huggingface.co/CompVis/ldm-super-resolution-4x-openimages
