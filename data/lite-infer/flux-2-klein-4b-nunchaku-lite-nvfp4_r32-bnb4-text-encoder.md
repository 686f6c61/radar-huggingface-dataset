# lite-infer/flux.2-klein-4b-nunchaku-lite-nvfp4_r32-bnb4-text-encoder

## Resumen

FLUX.2 Klein 4B Nunchaku Lite NVFP4 r32 es una conversión cuantizada del modelo de generación de imágenes texto-a-imagen `black-forest-labs/FLUX.2-klein-4B`, publicada por el usuario lite-infer. El artefacto empaqueta el transformer de difusión en formato NVFP4 mediante SVDQuant (Nunchaku Lite) y el codificador de texto en 4 bits NF4 con BitsAndBytes, de modo que todo el pipeline se carga con un `from_pretrained` estándar de Diffusers, sin parches de grafo en tiempo de ejecución ni paquetes adicionales.

El interés práctico está en la eficiencia: según la model card, el pipeline completo ocupa un máximo de 10,07 GiB de VRAM y tarda 1,52 s por imagen a 1024x1024 con 4 pasos de inferencia, frente a 19,89 GiB y 2,31 s del modelo denso en bf16. Eso supone 1,52 veces menos latencia y 1,97 veces menos memoria, con una fidelidad visual cercana al original (MAE de píxel 52,94 y RMSE 69,64 frente a la referencia densa).

La contrapartida es la restricción de hardware: NVFP4 requiere una GPU NVIDIA Blackwell o posterior, por lo que Hopper y arquitecturas anteriores quedan fuera y deben usar la variante INT4 del mismo autor. El repositorio ocupa 5,4 GB y acumula 22 descargas en el momento de la consulta, lo que lo sitúa como un artefacto de nicho orientado a despliegues de bajo consumo en GPUs recientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (FLUX.2 Klein) con cuantizacion NVFP4 SVDQ y codificador de texto T5/CLIP en 4 bits NF4 |
| Parametros totales | 2.195.560.036 (2,2 mil millones, segun safetensors del repo) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (transformer, grupo 16, rango 32), W4A16 AWQ en 3 capas lineales, NF4 4 bits con computo bf16 en el text encoder, bf16 en 6 lineales externas |
| Idiomas soportados | no disponible (el prompt se procesa mediante el text encoder del modelo base) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (carga via Diffusers, requiere `kernels` y `DIFFUSERS_TRUST_REMOTE_KERNELS=true`) |

## Arquitectura y entrenamiento

El modelo es una conversión de pesos, no un entrenamiento nuevo. El transformer del FLUX.2 Klein 4B se cuantiza con `diffuse-compressor` aplicando SVDQuant en formato NVFP4: grupo de 16, rango 32, 100 objetivos SVDQ y 3 objetivos AWQ W4A16. Seis capas lineales externas (embedders, `norm_out.linear` y `proj_out`) permanecen en bf16 para preservar la calidad de salida, y las proyecciones QKV no se fusionan, lo que sacrifica algo de velocidad a cambio de cargar con el grafo estándar de Diffusers.

La calibración se realizó sobre 128 prompts con 4 pasos de muestreo a resolución 1024x1024. El codificador de texto se cuantiza de forma independiente con BitsAndBytes en NF4 de 4 bits manteniendo el cómputo en bf16. El resultado es un checkpoint autocontenido que no necesita el paquete de runtime de Nunchaku, solo el quantizer `nunchaku_lite` en una build de Diffusers que lo soporte.

## Capacidades

- Generación de imágenes texto-a-imagen a partir de prompts en lenguaje natural, con resolución configurable (1024x1024 en la configuración de referencia).
- Muestreo en muy pocos pasos: la calibración y el ejemplo de uso emplean 4 pasos de inferencia con `guidance_scale=1.0`.
- Control de semilla mediante `torch.Generator` para reproducibilidad de resultados.
- Compatibilidad con el pipeline `Flux2KleinPipeline` de Diffusers, incluidos schedulers y parámetros estándar del modelo base.
- Carga directa con `from_pretrained` sin parches de grafo ni dependencias de runtime adicionales.
- No se documentan capacidades de edición de imagen, inpainting, control por referencia, tool calling ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Prototipado rápido de generación de imágenes en una estación de trabajo con GPU Blackwell: el pipeline completo cabe en unos 10 GiB de VRAM, por lo que se puede mantener residente junto a otras herramientas sin recurrir a offload.
- Servicios de generación de imágenes de baja latencia: 1,52 s por imagen a 4 pasos y 1024x1024 permite atender peticiones interactivas en una sola GPU, con una latencia predecible (desviación estándar de 0,00 s en la medición del autor).
- Generación de ilustraciones y material gráfico para blogs o documentación técnica: la fidelidad frente al modelo denso (MAE 52,94) es suficiente para contenido no crítico donde prima el coste por imagen.
- Ahorro de memoria en despliegues multiusuario: al reducir el pico de VRAM a la mitad respecto al bf16, se pueden instanciar más workers o combinar el pipeline con otros modelos en la misma GPU.
- Pruebas A/B de pipelines cuantizados: sirve como referencia NVFP4 frente a la variante INT4 del mismo autor para decidir qué formato conviene según la arquitectura de GPU disponible.
- Investigación en cuantización de modelos de difusión: el checkpoint permite reproducir la comparativa de latencia, VRAM y error de píxel publicada, y evaluar el impacto del rango SVDQ y del grupo de cuantización en la calidad final.

## Benchmarks y rendimiento

Datos publicados en la model card. Medición en NVIDIA RTX PRO 4000 Blackwell, con un calentamiento y tres ejecuciones medidas, todo residente en GPU sin offload; la latencia cubre la llamada completa al pipeline y la VRAM es el pico de uso del dispositivo.

| Checkpoint | Latencia | VRAM maxima |
|---|---:|---:|
| Este repo (Nunchaku Lite NVFP4 r32 + BNB4 text encoder) | 1,52 s (desv. 0,00 s) | 10,07 GiB |
| Nunchaku Lite INT4 r32 + BNB4 text encoder | 4,93 s (desv. 0,02 s) | 9,96 GiB |
| FLUX.2 Klein 4B denso en bf16 | 2,31 s (desv. 0,01 s) | 19,89 GiB |

| Metrica de fidelidad frente al denso | Este build | Build INT4 |
|---|---:|---:|
| MAE de pixel | 52,94 | 55,52 |
| RMSE de pixel | 69,64 | 72,18 |

No se han publicado resultados de benchmarks estándar de calidad de imagen (FID, CLIPScore, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 10,07 GiB de pico con el pipeline completo residente en GPU (transformer NVFP4 + text encoder NF4 + VAE).
- GPU recomendadas: NVIDIA Blackwell o posterior para NVFP4; el autor cita una RTX PRO 4000 Blackwell como plataforma de medida. Hopper no está soportado para NVFP4.
- GPUs Turing, Ampere y Ada: deben usar la variante INT4 del mismo autor en lugar de este checkpoint.
- Cabe en GPUs de consumo Blackwell con 12 GB o más de VRAM; no es viable en GPUs de 8 GB sin offload.
- Opciones de despliegue: Diffusers con `Flux2KleinPipeline`, el paquete `kernels` de Hugging Face y `DIFFUSERS_TRUST_REMOTE_KERNELS=true`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un pipeline de difusión de este tipo).
- Latencia y throughput: 1,52 s por imagen a 1024x1024 y 4 pasos en RTX PRO 4000 Blackwell, equivalente a aproximadamente 0,66 imágenes por segundo en una sola GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / requisito | Latencia y VRAM (1024x1024, 4 pasos) |
|---|---|---|---|---|---|
| Este repo (FLUX.2 Klein 4B NVFP4 r32) | 2,2 mil millones | no disponible | apache-2.0 | safetensors NVFP4, GPU Blackwell | 1,52 s / 10,07 GiB |
| FLUX.2 Klein 4B Nunchaku Lite INT4 r32 (mismo autor) | 2,2 mil millones | no disponible | apache-2.0 | safetensors INT4, Turing a Ada y posteriores | 4,93 s / 9,96 GiB |
| FLUX.2 Klein 4B denso bf16 (modelo base) | 2,2 mil millones | no disponible | apache-2.0 | safetensors bf16, cualquier GPU moderna con VRAM suficiente | 2,31 s / 19,89 GiB |

## Limitaciones y advertencias

- Restricción de hardware estricta: NVFP4 solo funciona en NVIDIA Blackwell o posterior; en Hopper no está soportado y en arquitecturas anteriores hay que recurrir a INT4.
- Requiere una build de Diffusers con el quantizer `nunchaku_lite` y el paquete `kernels` con kernels remotos de confianza habilitados, lo que añade requisitos de entorno y de cadena de suministro.
- Las proyecciones QKV no están fusionadas, lo que reduce la velocidad máxima alcanzable frente a otras implementaciones de Nunchaku.
- Pérdida de fidelidad respecto al modelo denso: MAE 52,94 y RMSE 69,64 en la comparación de píxel publicada, con posibles diferencias en detalles finos, texto renderizado y estructuras repetitivas.
- Calibrado con solo 128 prompts a 4 pasos y 1024x1024; el comportamiento fuera de esa configuración (otros pasos, resoluciones o schedulers) no está validado en la información disponible.
- No se documentan sesgos, composición del dataset de entrenamiento ni evaluación multilingüe del modelo base en la información proporcionada.
- Riesgo de alucinación visual inherente a los modelos de difusión: el modelo puede generar elementos plausibles pero incorrectos en escenas con texto, anatomía o geometría precisa.
- El repositorio tiene un uso muy bajo (22 descargas, 0 likes), por lo que no hay validación comunitaria extensa del artefacto.
- La licencia apache-2.0 del checkpoint no exime de revisar las condiciones del modelo base y de los componentes del pipeline para uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lite-infer/flux.2-klein-4b-nunchaku-lite-nvfp4_r32-bnb4-text-encoder
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Herramienta de cuantizacion diffuse-compressor: https://github.com/rootonchair/diffuse-compressor
- Documentacion de Diffusers: https://huggingface.co/docs/diffusers
- Paquete kernels de Hugging Face: https://huggingface.co/docs/kernels
