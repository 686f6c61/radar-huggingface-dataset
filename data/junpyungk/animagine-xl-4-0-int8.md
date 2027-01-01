# junpyungk/Animagine-XL-4.0-INT8

## Resumen

Animagine-XL-4.0-INT8 es una cuantizacion weight-only en INT8 del UNet de Animagine XL 4.0, un modelo de difusion text-to-image especializado en ilustracion anime desarrollado originalmente por Cagliostro Lab. La cuantizacion, publicada por el usuario junpyungk, reduce el peso del UNet de 5,135 GB en FP16 a 2,954 GB, un ahorro exacto de 2,181 GB (42,5 %) sin necesidad de reentrenamiento.

El resto de componentes del pipeline (los dos text encoders, tokenizadores, scheduler y VAE) se mantienen sin cambios respecto al modelo base, de modo que la unica diferencia numerica esta en las capas convolucionales y de atencion del UNet. El resultado es un checkpoint de aproximadamente 3,0 GB en el repositorio, distribuido en formato safetensors y compatible con el ecosistema Diffusers.

Su relevancia practica reside en el ahorro de memoria: en las pruebas del autor sobre una RTX 4080, el pico de memoria asignada en PyTorch durante carga y generacion pasa de 8,84 GiB con FP16 a 6,81 GiB con INT8 para imagenes de 1024 x 1024, lo que acerca la generacion de anime en alta resolucion a GPU de consumo con 8 GB de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet de difusion (familia SDXL) con text encoders y VAE del modelo base |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica; resolucion de generacion verificada de 1024 x 1024 |
| Tipos de cuantizacion | INT8 weight-only (solo UNet); resto de componentes en el formato original del modelo base |
| Idiomas soportados | no disponible (prompts de ejemplo en ingles, con etiquetas estilo Danbooru) |
| Licencia | openrail++ |
| Formato de pesos | safetensors con formato personalizado (requiere lector compatible; no es un checkpoint Diffusers estandar) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del UNet de SDXL que emplea Animagine XL 4.0: un UNet convolucional con bloques de atencion cruzada y auto-atencion que opera en el espacio latente del VAE, condicionado por dos text encoders. La modificacion introducida es exclusivamente la cuantizacion a 8 bits de los pesos del UNet (weight-only), es decir, los pesos se almacenan en INT8 y se descomprimen a FP16 durante el calculo; el autor indica explicitamente que el proceso no conlleva reentrenamiento ni ajuste fino.

El modelo base Animagine XL 4.0 fue entrenado por Cagliostro Lab como modelo de generacion de ilustracion anime; los detalles de su corpus de entrenamiento, numero de tokens de imagenes, composicion del dataset y si hubo etapas de preferencia o ajuste no estan disponibles en la informacion proporcionada. El autor de la cuantizacion documenta las condiciones de evaluacion: sampler Euler ancestral, 28 pasos, CFG 5,5 y computo en FP16, con semillas reiniciadas en cada render y comparaciones mostradas sin reescalado ni retoque.

## Capacidades

- Generacion de imagenes text-to-image de estilo anime e ilustracion a 1024 x 1024.
- Seguimiento de prompts detallados con etiquetas estilo Danbooru (etiquetas de personaje, vestuario, entorno, iluminacion y calidad como "masterpiece", "high score", "absurdres").
- Uso de prompts negativos para filtrar artefactos y contenido no deseado.
- Generacion de escenas "scenery" y "no humans" (paisajes, interiores, bodegones), no solo retratos de personajes.
- Composicion fiable con control por semilla: los ejemplos del autor muestran preservacion de atributos clave (color de ojos, ropa, encuadre) entre la version FP16 y la INT8.
- No incluye capacidades de generacion de texto, razonamiento, tool calling, agentes ni multimodalidad de entrada; su unica funcion es text-to-image.
- No se documenta soporte de img2img, inpainting ni controlnets en esta cuantizacion, aunque el modelo base podria usarse con esos flujos si el checkpoint se carga correctamente.

## Casos de uso

- Ilustracion para produccion editorial y portadas: generacion a 1024 x 1024 con prompts estructurados por etiquetas, util para lluvias de ideas y cobertura de revistas, libros ligeros o material promocional de tematica anime.
- Creacion de assets para videojuegos indie: personajes y fondos de estilo anime en resolucion nativa, batcheados por semilla para garantizar consistencia de encuadre entre iteraciones.
- Generacion de fondos para streaming y avatares: escenas de paisaje o interiores con el ahorro de memoria del INT8, ideal en equipos con una sola GPU de 8 GB.
- Prototipado de personajes y storyboards: comparacion rapida de variantes cambiando el prompt manteniendo semilla y ajustes de muestreo, con un coste de memoria inferior al checkpoint FP16.
- Pipeline de generacion masiva en servidor modesto: el checkpoint de ~3 GB y un pico de 6,81 GiB permiten despliegue en GPU de gama media con generacion secuencial.
- Demostraciones y aplicaciones web locales: integracion en interfaces tipo Gradio con Diffusers sobre hardware de consumo, gracias a la reduccion del 42,5 % en el peso del UNet.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente aporta una comparativa cualitativa de cinco pares de imagenes (FP16 frente a INT8) con la misma semilla y configuracion de muestreo, y datos de memoria: pico de GPU asignada de 8,84 GiB en FP16 frente a 6,81 GiB en INT8, medido en una RTX 4080 con PyTorch 2.15.0+cu132, Diffusers 0.42.1 y Transformers 5.22.2 sobre Windows, con una imagen generada cada vez.

## Requisitos de hardware

- VRAM estimada: pico de 6,81 GiB con INT8 frente a 8,84 GiB con FP16 en las pruebas del autor (memoria de tensores en PyTorch, sin margen para overhead del driver); se recomienda prever al menos 8 GB de VRAM para trabajar con holgura a 1024 x 1024.
- GPU recomendadas: cualquier GPU con 8 GB o mas; el autor verifico el funcionamiento en una RTX 4080. GPU de datacenter como A100, H100 o L40S pueden usarse pero no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB (RTX 3060 Ti, 3070, 4060, 4070, 4080) y superiores; en tarjetas de 6 GB el margen sera muy ajustado y puede requerir reducir resolucion o usar offload a CPU.
- Opciones de despliegue: Diffusers con el lector adecuado para el formato personalizado de pesos; el modelo base puede servirse con Automatic1111, ComfyUI o Forge si se convierte al formato esperado. No se documenta compatibilidad directa con vLLM, llama.cpp, Ollama ni TGI, que no estan orientados a difusion SDXL.
- Latencia y throughput: no disponibles de forma numerica; el autor indica 28 pasos con Euler ancestral y CFG 5,5 pero no publica tiempos por imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Animagine-XL-4.0-INT8 (este) | no disponible; UNet 2,954 GB | 1024 x 1024 | Cualitativo; 6,81 GiB pico | openrail++ | Hugging Face, 0 descargas, 1 like |
| Animagine XL 4.0 (base, FP16) | no disponible; UNet 5,135 GB | 1024 x 1024 | Referencia de calidad; 8,84 GiB pico | openrail++ | Hugging Face (Cagliostro Lab) |
| Otras cuantizaciones SDXL (FP8, GGUF) | no disponible | 1024 x 1024 | No disponible en esta informacion | variable segun autor | Hugging Face / ComfyUI |

No se dispone de datos cuantitativos de modelos comparables en la informacion proporcionada, por lo que la comparacion se limita a tamano, licencia y disponibilidad.

## Limitaciones y advertencias

- La cuantizacion INT8 introduce diferencias visuales respecto al FP16: el propio autor senala variaciones en detalles finos como mechones de pelo o la posicion de la cabeza del gato en una de las comparaciones.
- Al ser una cuantizacion weight-only sin reentrenamiento, no hay garantia de que el degradado perceptual sea uniforme en todos los prompts; las cinco comparaciones publicadas no constituyen una evaluacion exhaustiva.
- Los resultados pueden variar entre hardware y versiones de software, segun advierte el autor.
- Los pesos usan un formato personalizado: no se pueden cargar directamente con `from_pretrained` de Diffusers sin un lector compatible, lo que anade friccion de integracion.
- Licencia openrail++, con restricciones de uso comercial y de redistribucion; conviene revisar los terminos completos antes de desplegar en produccion.
- El modelo esta especializado en estetica anime con etiquetas Danbooru; fuera de ese dominio la calidad puede degradarse notablemente.
- Riesgo de sesgos y contenido no deseado propio de modelos de difusion entrenados con datos web; el prompt negativo de los ejemplos incluye filtros de calidad y "nsfw", lo que sugiere que el modelo base puede generar contenido sensible sin filtrado.
- No se documentan idiomas soportados ni comportamiento con prompts en castellano.
- El repositorio tiene 0 descargas y 1 like, por lo que no existe validacion de la comunidad sobre la calidad de la cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/junpyungk/Animagine-XL-4.0-INT8
- Modelo base: https://huggingface.co/cagliostrolab/animagine-xl-4.0
- Archivos originales: https://huggingface.co/cagliostrolab/animagine-xl-4.0/tree/2b7c1b397761bf5bd3cc42e5b39ec99314a75a96
- Archivos cuantizados: https://huggingface.co/junpyungk/Animagine-XL-4.0-INT8/tree/02dc9506184a300268bff52cbcfddcf131b6e1a2
- Comparativa "Sea breeze" FP16: https://huggingface.co/junpyungk/Animagine-XL-4.0-INT8/resolve/main/comparisons/coast-fp16.png
- Comparativa "Sea breeze" INT8: https://huggingface.co/junpyungk/Animagine-XL-4.0-INT8/resolve/main/comparisons/coast-int8.png
- Comparativa "Last light at the station" FP16: https://huggingface.co/junpyungk/Animagine-XL-4.0-INT8/resolve/main/comparisons/station-fp16.png
- Comparativa "Last light at the station" INT8: https://huggingface.co/junpyungk/Animagine-XL-4.0-INT8/resolve/main/comparisons/station-int8.png
- Comparativa "Autumn in the mountains" FP16: https://huggingface.co/junpyungk/Animagine-XL-4.0-INT8/resolve/main/comparisons/traveler-fp16.png
- Comparativa "Autumn in the mountains" INT8: https://huggingface.co/junpyungk/Animagine-XL-4.0-INT8/resolve/main/comparisons/traveler-int8.png
- Comparativa "Cat by a rainy window" FP16: https://huggingface.co/junpyungk/Animagine-XL-4.0-INT8/resolve/main/comparisons/cat-fp16.png
- Comparativa "Cat by a rainy window" INT8: https://huggingface.co/junpyungk/Animagine-XL-4.0-INT8/resolve/main/comparisons/cat-int8.png
- Comparativa "Ramen at the counter" FP16: https://huggingface.co/junpyungk/Animagine-XL-4.0-INT8/resolve/main/comparisons/ramen-fp16.png
- Comparativa "Ramen at the counter" INT8: https://huggingface.co/junpyungk/Animagine-XL-4.0-INT8/resolve/main/comparisons/ramen-int8.png
- Licencia openrail++: https://huggingface.co/junpyungk/Animagine-XL-4.0-INT8 (referencia enlazada en la model card; el enlace completo a los terminos no esta disponible)
