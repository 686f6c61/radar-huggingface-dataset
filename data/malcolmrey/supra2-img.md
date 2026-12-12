# malcolmrey/Supra2-IMG

## Resumen

Supra2-IMG es un modelo de generacion de imagenes a partir de texto (text-to-image) desarrollado por SupraLabs. Se trata de un Diffusion Transformer (DiT) de tan solo 104,1 millones de parametros que genera imagenes de 256x256 pixeles. El modelo fue entrenado desde cero durante 10 epocas sobre el dataset LucasFang/FLUX-Reason-6M, lo que lo convierte en una alternativa extremadamente ligera frente a los grandes modelos de difusion actuales.

La relevancia de este modelo radica en su tamano reducido: con poco mas de 100 millones de parametros en el DiT, es viable ejecutarlo en hardware muy modesto, incluyendo CPU o GPUs de consumo con poca VRAM. Utiliza un encoder de texto congelado (Flan-T5-Base) y un VAE tambien congelado (SD-VAE-FT-MSE), de modo que el entrenamiento se concentra unicamente en el modulo de difusion.

El repositorio malcolmrey/Supra2-IMG no es el modelo original, sino una conversion del checkpoint original (`model_final_ema.pt`) a formato FP32 safetensors, acompanada de un script de inferencia autonomo y los pesos de los componentes auxiliares. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) con encoder de texto Flan-T5-Base y VAE SD-VAE-FT-MSE |
| Parametros totales | 104,1 M (DiT); el total del sistema incluye ademas Flan-T5-Base y el VAE |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens de texto (`ctx_len=128`) |
| Tipos de cuantizacion | no disponible (el repositorio distribuye pesos en FP32) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (FP32); el checkpoint original era PyTorch `.pt` |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de Diffusion Transformer (DiT) con parches de tamano 2 (`patch=2`), segun los metadatos almacenados en el safetensors. El texto se codifica con Flan-T5-Base congelado, con una longitud de contexto de 128 tokens, y las imagenes se codifican y decodifican mediante el VAE SD-VAE-FT-MSE, tambien congelado. El entrenamiento se realizo desde cero sobre el dataset LucasFang/FLUX-Reason-6M durante 10 epocas, generando imagenes de 256x256 pixeles. No se dispone de informacion sobre el numero total de tokens o imagenes vistas, la composicion exacta del dataset, ni sobre si se aplicaron tecnicas de RLHF o preferencia (poco habituales en modelos de difusion).

El repositorio incluye el embedding de texto incondicional y la mascara utilizados para classifier-free guidance, lo que permite la inferencia autonoma sin dependencias externas. El script de inferencia carga el DiT, el encoder de texto, el tokenizer y el VAE desde el propio repositorio. Los ajustes recomendados por la model card original son semilla 0, CFG 3.0 y 50 pasos de muestreo.

## Capacidades

- Generacion de imagenes a partir de descripciones textuales en ingles, a resolucion fija de 256x256.
- Condicionamiento por texto mediante Flan-T5-Base, con prompts de hasta 128 tokens.
- Classifier-free guidance configurable (valor recomendado 3.0).
- Control de semilla para reproducibilidad.
- Generacion con un numero de pasos de difusion ajustable (50 recomendados).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es exclusivamente un modelo de generacion de imagenes.
- Capacidad multilingue limitada al ingles, segun la model card.

## Casos de uso

- Prototipado rapido de conceptos visuales: con 104,1 M de parametros y 256x256 de salida, permite iterar sobre ideas de diseno en segundos en hardware modesto, sin necesidad de GPUs de datacenter.
- Generacion de miniaturas y avatares de baja resolucion: la salida de 256x256 es adecuada para iconos, avatares o thumbnails que luego pueden reescalarse con un modelo de superresolucion.
- Pruebas de pipelines de difusion: al ser un DiT pequeno con componentes estandar (Flan-T5, SD-VAE), sirve como banco de pruebas para experimentar con schedulers, CFG y tecnicas de muestreo antes de escalar a modelos mayores.
- Educacion e investigacion: su tamano reducido y su licencia Apache-2.0 lo hacen idoneo para estudiar el funcionamiento interno de un DiT y reproducir experimentos en entornos academicos con recursos limitados.
- Generacion de datasets sinteticos de baja resolucion: puede producir imagenes de 256x256 para tareas de aumento de datos o preentrenamiento de clasificadores, con control de semilla para reproducibilidad.
- Despliegue en entornos con restricciones de VRAM: al caber en GPUs de consumo e incluso en CPU, permite integrar generacion de imagenes en aplicaciones locales o dispositivos sin acelerador dedicado.
- Generacion batch automatizada: los lanzadores `generate.bat` y `generate.sh` aceptan prompt y nombre de fichero, lo que facilita la generacion por lotes desde scripts.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el DiT en FP32 ocupa aproximadamente 0,42 GB (104,1 M de parametros x 4 bytes); sumando Flan-T5-Base y el VAE, el sistema completo requiere del orden de 1-2 GB en FP32, aunque no se dispone de mediciones oficiales.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM deberia ser suficiente; no se dispone de datos especificos para A100, H100 o RTX 4090.
- Cabe en GPU de consumo: si, por el reducido tamano del modelo, aunque no se han publicado cifras oficiales de VRAM pico.
- Opciones de despliegue: el repositorio proporciona `inference.py` con la libreria transformers; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI (herramientas orientadas a modelos de lenguaje, no a difusion).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | Contexto texto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Supra2-IMG | 104,1 M (DiT) | 256x256 | 128 tokens | Apache-2.0 | Hugging Face |
| Stable Diffusion 1.5 | ~860 M (UNet) | 512x512 | 77 tokens | CreativeML OpenRAIL-M | Hugging Face |
| SDXL-Turbo | ~2,6 B (UNet) | 512x512 | 77 tokens | Stability AI Community | Hugging Face |

Supra2-IMG es aproximadamente 8 veces mas pequeno que la UNet de SD 1.5 y unas 25 veces mas pequeno que SDXL-Turbo, a costa de una resolucion de salida menor (256x256 frente a 512x512) y de una calidad que no se ha cuantificado en la informacion disponible. Su licencia Apache-2.0 es mas permisiva que las licencias con restricciones de uso de los modelos de Stability AI. No se dispone de comparaciones de rendimiento cualitativo ni de benchmarks entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Resolucion de salida fija y baja (256x256), insuficiente para muchos casos de produccion sin postprocesado.
- Solo soporta ingles como idioma de prompt; no hay soporte multilingue declarado.
- Ventana de texto limitada a 128 tokens, lo que restringe la complejidad de las descripciones.
- Modelo entrenado desde cero con solo 10 epocas sobre un unico dataset; es previsible una calidad y diversidad inferiores a modelos de difusion de mayor escala, aunque no se han publicado evaluaciones.
- Riesgo de sesgos heredados del dataset LucasFang/FLUX-Reason-6M, cuya composicion no se detalla.
- Posible degradacion de la fidelidad prompt-imagen en escenas complejas o con multiples objetos, dado el reducido tamano del DiT.
- La licencia Apache-2.0 permite uso comercial, pero el usuario debe verificar las licencias de los componentes incluidos (Flan-T5-Base y SD-VAE-FT-MSE) para su caso concreto.
- Este repositorio es una conversion no oficial del checkpoint original; para la version de referencia debe consultarse SupraLabs/Supra2-IMG.
- No se han publicado benchmarks ni evaluaciones cuantitativas que permitan estimar la calidad en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/malcolmrey/Supra2-IMG
- Modelo original: https://huggingface.co/SupraLabs/Supra2-IMG
- Anuncio en r/StableDiffusion: https://www.reddit.com/r/StableDiffusion/comments/1wmg1pb/massive_release_supra2img_a_tiny_100m_texttoimage/
- Dataset de entrenamiento: https://huggingface.co/datasets/LucasFang/FLUX-Reason-6M
- Encoder de texto: https://huggingface.co/google/flan-t5-base
- VAE: https://huggingface.co/stabilityai/sd-vae-ft-mse
