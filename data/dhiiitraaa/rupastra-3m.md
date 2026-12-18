# dhiiitraaa/rupastra-3M

## Resumen

RUPASTRA Text-to-Image 3M es un modelo autoregresivo de generacion de texto a imagen desarrollado por el usuario dhiiitraaa y publicado en Hugging Face. Con solo 3.273.488 parametros unicos (aproximadamente 3,27 millones), genera imagenes RGB de 64x64 pixeles en estilo pixel-art a partir de descripciones textuales, con la opcion de reescalarlas a 512x512 mediante interpolacion por vecino mas cercano.

El modelo se entrenó desde cero sobre el dataset `m1guelpf/nouns` (49.859 muestras) y emplea una arquitectura Transformer personalizada denominada `RupastraFastForConditionalGeneration`, con Grouped Query Dual-Attention (GQDA), RoPE-2D, embeddings factorizados de bajo rango (r=64), KV-cache estatico y muestreo Gumbel-Max fusionado. El decodificador de imagen es un VQ-VAE tomado de `CompVis/ldm-super-resolution-4x-openimages`.

Su relevancia radica en explorar la generacion de imagenes con un presupuesto de parametros extremadamente bajo (3,27M), lo que permite inferencia en hardware muy modesto y sirve como banco de pruebas para arquitecturas autoregresivas compactas de text-to-image.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer GQDA personalizado (`RupastraFastForConditionalGeneration`) |
| Parametros totales | 3.273.488 (~3,27M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 96 tokens combinados (32 de texto + 64 parches de imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, requiere `trust_remote_code=True`) |

Otros datos tecnicos relevantes: 6 capas Transformer, `d_model = 192`, 6 cabezas de query y 2 cabezas key-value, `ffn_dim = 512` con activacion SwiGLU, rango de embedding factorizado r=64 con weight tying, rejilla latente 16x16 (256 posiciones), parches espaciales 2x2 (rejilla 8x8, 64 parches), tokenizador BPE personalizado con longitud maxima de 32 tokens, resolucion de salida 64x64 RGB y decodificador VQ-VAE (`CompVis/ldm-super-resolution-4x-openimages`, subcarpeta `vqvae`).

## Arquitectura y entrenamiento

El modelo es un Transformer autoregresivo de 6 capas con atencion GQDA (6 cabezas de query, 2 de key-value), disenado para procesar una secuencia multimodal de 96 tokens: hasta 32 tokens de texto y 64 parches de imagen. La representacion de imagen parte de una rejilla latente de 16x16 posiciones agrupadas en parches no solapados de 2x2, lo que reduce la secuencia de generacion a 64 pasos autoregresivos. La informacion posicional se aporta mediante RoPE-2D multimodal, que codifica posiciones espaciales para los tokens de imagen. Los embeddings son factorizados de rango r=64 y estan atados a la cabeza de salida, lo que reduce el numero de parametros unicos.

Durante la inferencia se emplea un KV-cache estatico para reutilizar estados clave-valor ya calculados y un muestreo Gumbel-Max fusionado para la seleccion de tokens. Los tokens de imagen generados se decodifican a RGB mediante el VQ-VAE de `CompVis/ldm-super-resolution-4x-openimages`. El entrenamiento se realizo desde cero sobre el dataset `m1guelpf/nouns` (49.859 muestras); no se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto a imagen en estilo pixel-art a 64x64 RGB, con reescalado opcional a 512x512 por interpolacion `NEAREST`.
- Generacion autoregresiva de tokens de imagen mediante `generate_image_tokens()`.
- Procesamiento de prompts en ingles de hasta 32 tokens con tokenizador BPE propio.
- Inferencia eficiente gracias a KV-cache estatico y muestreo Gumbel-Max fusionado.
- No se ha documentado soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision de entrada, audio ni modo de razonamiento con etiquetas think.
- Capacidad multilingue limitada al ingles segun los metadatos del modelo.

## Casos de uso

- Generacion de sprites pixel-art para prototipos de videojuegos: el modelo produce personajes de 64x64 a partir de descripciones cortas en ingles, utiles como assets preliminares o placeholders en proyectos indie.
- Creacion de avatares y iconos retro: con prompts de una o dos palabras (por ejemplo, "cat red body" o "robot blue body") se obtienen imagenes de bajo coste computacional para perfiles, foros o interfaces con estetica pixelada.
- Experimentacion academica en generacion de imagenes de bajo parametraje: su tamano de 3,27M lo convierte en un banco de pruebas reproducible para estudiar arquitecturas autoregresivas compactas con GQDA, RoPE-2D y embeddings factorizados.
- Generacion de datasets sinteticos de pixel-art: puede producir variaciones masivas de personajes a partir de plantillas de prompts para aumentar datasets de clasificacion o segmentacion en dominios retro.
- Educacion y divulgacion tecnica: el modelo permite explicar de forma practica el pipeline completo texto-a-imagen (tokenizacion, generacion autoregresiva de tokens latentes y decodificacion VQ-VAE) en un entorno de recursos minimos.
- Despliegue en entornos con hardware muy limitado: al requerir una huella de memoria pequena, puede ejecutarse en CPU o GPUs de gama baja para demostraciones interactivas o aplicaciones offline de generacion de sprites.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente menciona una velocidad de generacion aproximada por hardware, pero la tabla correspondiente aparece truncada en la informacion proporcionada, por lo que no se incluyen cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 3,27M de parametros en precision completa (fp32) los pesos ocupan aproximadamente 13 MB, y en fp16 unos 6,5 MB, a lo que hay que sumar el VQ-VAE decodificador y el KV-cache.
- GPU recomendadas: no disponible; por el tamano del modelo, cualquier GPU consumer moderna (e incluso integrada) es suficiente en teoria.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU consumer con suficiente memoria para el decodificador VQ-VAE; no se especifican modelos concretos.
- Opciones de despliegue: carga mediante `transformers` con `AutoModel.from_pretrained(..., trust_remote_code=True)`, seguida de `model.tie_weights()` y `model.rebuild_buffers()`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible (la tabla de rendimiento de la model card esta truncada).

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones publicadas en la informacion proporcionada. La siguiente tabla recoge unicamente los datos disponibles del modelo frente a alternativas conocidas de generacion de imagenes, marcando como no disponible lo que no se ha documentado.

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| RUPASTRA 3M | 3,27M | 96 tokens (32 texto + 64 imagen) | Apache 2.0 | Autoregresivo pixel-art 64x64 |
| Stable Diffusion 1.5 | ~860M (UNet) | no disponible | CreativeML OpenRAIL-M | Difusion latente |
| DALL-E mini / Craiyon | ~400M | no disponible | no disponible | Autoregresivo (VQGAN + Transformer) |

La comparativa de rendimiento cualitativo o cuantitativo con estos modelos no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; el entrenamiento con el dataset `m1guelpf/nouns` puede heredar los sesgos de dicho dataset.
- Riesgo de alucinacion: al ser un modelo generativo de imagenes, puede producir resultados que no correspondan fielmente al prompt; la model card indica que las muestras no representan una evaluacion estandarizada de calidad.
- Limitaciones de contexto e idioma: solo admite prompts en ingles y con un maximo de 32 tokens, lo que restringe descripciones complejas.
- Resolucion fija de 64x64 RGB; el reescalado a 512x512 es solo interpolacion por vecino mas cercano y no anade detalle.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el decodificador VQ-VAE procede de `CompVis/ldm-super-resolution-4x-openimages`, cuyos terminos deben verificarse por separado.
- Requiere `trust_remote_code=True` y llamadas de inicializacion manuales (`tie_weights()`, `rebuild_buffers()`), lo que implica ejecutar codigo personalizado del repositorio.
- No se han publicado benchmarks ni evaluaciones cuantitativas de calidad.
- El repositorio tiene 79 descargas y 0 likes, y el tamano del repo figura como 0.0 GB, lo que sugiere un proyecto experimental con soporte limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dhiiitraaa/rupastra-3M
- Dataset de entrenamiento: https://huggingface.co/datasets/m1guelpf/nouns
- Decodificador VQ-VAE: https://huggingface.co/CompVis/ldm-super-resolution-4x-openimages
