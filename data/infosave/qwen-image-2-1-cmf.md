# infosave/Qwen-Image-2.1-cmf

## Resumen

Qwen-Image-2.1-cmf es un empaquetado en un unico archivo CMF del modelo de generacion de imagenes Qwen-Image-2.1 de Qwen, preparado por el usuario infosave para ejecutarse con `cortiq`, un motor de inferencia escrito en Rust sin dependencias de Python. El paquete integra en un solo contenedor de 12,7 GB el transformer de imagenes de 7B en cuantizacion 4 bits (`q4tp`), el codificador de texto Qwen3-VL-8B con su torre de vision en 8 bits (`q8_2f`) y el VAE RGBA en f16, junto con la receta de generacion (1024x1024, 40 pasos, sin CFG).

El modelo base resuelve generacion de imagenes a partir de texto, generacion con transparencia nativa (canal alfa RGBA) y edicion a partir de imagenes de condicion. Su relevancia practica reside en la portabilidad: al compilar toda la pila en un unico archivo y usar un motor nativo en Rust, se puede desplegar en Apple Silicon via Metal, en GPU NVIDIA via CUDA o Vulkan y con respaldo en CPU, sin entorno Python ni dependencias de diffusers.

El repositorio tiene un uso muy reducido (57 descargas, 1 like) y esta publicado bajo licencia `qwen-research`, lo que condiciona su uso a fines de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (DiT) de imagenes de 7B + codificador de texto Qwen3-VL-8B con torre de vision + VAE RGBA |
| Parametros totales | 7B (transformer de imagenes) + 8B (codificador de texto Qwen3-VL) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Transformer en 4 bits (`q4tp`), codificador de texto y torre de vision en 8 bits (`q8_2f`), VAE en f16 |
| Idiomas soportados | en, ru, zh |
| Licencia | qwen-research (etiqueta `license: other`) |
| Formato de pesos | CMF (archivo unico `qwen-image-2.1.cmf`, 12,7 GB) |

## Arquitectura y entrenamiento

El paquete contiene tres componentes: un transformer de difusion de imagenes de 7B cuantizado a 4 bits, un codificador de texto Qwen3-VL-8B con torre de vision cuantizado a 8 bits y un VAE RGBA en f16. La receta de generacion (1024x1024, 40 pasos, sin CFG) viaja dentro del propio archivo CMF, de modo que no requiere configuracion externa al invocar el motor.

La eleccion de precision por componente esta justificada por medicion: segun la model card, el codificador de texto a 4 bits desplaza su salida un 40 % respecto a la referencia fp32, mientras que a 8 bits el desplazamiento es del 11 %. Con pesos bf16 el motor coincide con la referencia fp32 de diffusers hasta 1e-5. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de imagenes texto-a-imagen en resoluciones de 512x512, 1024x1024 y 2048x2048.
- Generacion con transparencia nativa: produce imagenes RGBA con canal alfa real, conservado en PNG.
- Edicion de imagenes a partir de imagenes de condicion mediante la opcion `--image`, con soporte de multiples imagenes de condicion.
- Soporte multilingue de prompts en ingles, ruso y chino.
- Capacidad de renderizar texto legible dentro de la imagen (ejemplos de la model card con rotulos como "CORTIQ" y "BAIKAL").
- Ejecucion sin Python mediante el motor `cortiq` en Rust, con backend Metal, CUDA, Vulkan y respaldo en CPU.
- No se documentan capacidades de tool calling, agentes, modo de razonamiento ni audio.

## Casos de uso

- Generacion de stickers y assets con fondo transparente: el modelo produce PNG con canal alfa real, apto para integrarse directamente en interfaces, tiendas de stickers o pipelines de diseno sin recorte posterior.
- Edicion de imagenes por instruccion: con `--image` se puede cambiar el fondo o modificar una fotografia manteniendo el sujeto, como en el ejemplo de la model card que sustituye el fondo de un zorro por una playa al atardecer.
- Creacion de carteles y posters con texto legible: la capacidad de renderizar rotulos permite generar material promocional con titulos integrados, como el poster de viaje de "BAIKAL".
- Despliegue en entornos sin Python: al ejecutarse con un binario de Rust, encaja en contenedores minimos, sistemas embebidos o estaciones de trabajo donde no se quiere mantener un stack de Python y diffusers.
- Prototipado en Apple Silicon: el backend Metal permite ejecutar el modelo en Macs con GPU integrada, util para equipos de diseno o investigacion sin GPU NVIDIA.
- Generacion de ilustraciones fotorrealistas y estilizadas: los ejemplos muestran tanto fotografia realista (zorro en la nieve) como ilustracion cartoon, lo que cubre tareas de conceptual art y prototipado visual.
- Investigacion sobre cuantizacion de modelos de difusion: el paquete documenta precisiones por componente y sus efectos medidos, lo que lo hace util como referencia reproducible en estudios de cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, FID, CLIP score, etc.) en la informacion disponible. La model card si incluye mediciones de rendimiento de inferencia:

| Tarea | Resolucion | Tiempo total | Pasos DiT | Codificacion de prompt | VAE (carga + decodificacion) | Hardware |
|---|---|---:|---:|---:|---:|---|
| Texto-a-imagen | 512x512 | 15 s | 9,6 s (0,24 s/paso) | 2,4 s | 1,4 s | RTX PRO 4000 Blackwell, Vulkan |
| Texto-a-imagen | 1024x1024 | 48 s | 41,6 s (1,04 s/paso) | 2,2 s | 1,8 s | RTX PRO 4000 Blackwell, Vulkan |
| Texto-a-imagen | 2048x2048 | 246 s | 238 s (6,0 s/paso) | 2,0 s | 3,2 s | RTX PRO 4000 Blackwell, Vulkan |
| Edicion con 1 imagen de condicion | 1024x1024 | 122 s | 47 s (1,18 s/paso) | 60 s | 1,7 s | RTX PRO 4000 Blackwell, Vulkan |
| Texto-a-imagen | 512x512 | 15,3 s | 10,3 s (0,24 s/paso) | 1,6 s | 1,4 s | RTX A5000, CUDA |
| Texto-a-imagen | 1024x1024 | 53,0 s | 46,8 s (1,15 s/paso) | 1,5 s | 2,8 s | RTX A5000, CUDA |

## Requisitos de hardware

- VRAM pico de 17,5 GB a 1024x1024 en RTX PRO 4000 Blackwell (24 GB) con Vulkan.
- VRAM pico de 12 GB a 1024x1024 en RTX A5000 (24 GB) con CUDA.
- El archivo completo ocupa 12,7 GB en disco, por lo que se recomienda al menos 16 GB de VRAM para 1024x1024 y tarjetas de 24 GB para trabajar con margen.
- No cabe en GPU de consumo de gama media; las tarjetas de 24 GB (RTX 3090, RTX 4090, RTX A5000, RTX PRO 4000) son el minimo practico documentado.
- Despliegue mediante el motor `cortiq` (crate `cortiq-cli`, version 0.8.2 o superior) con backends Metal, CUDA, Vulkan y CPU. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- En sistemas con varias GPU, el motor elige la que tiene tensor cores y mas memoria; se puede fijar otra con `CMF_GPU_ADAPTER=<n>`.
- El backend CUDA es una feature de compilacion y no esta incluido en los binarios precompilados de la release.
- En Linux sin entorno grafico conviene definir `XDG_RUNTIME_DIR=/tmp`.
- Throughput de referencia: 0,24 s por paso DiT a 512x512 y 1,04-1,15 s por paso a 1024x1024 segun GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen-Image-2.1-cmf | 7B (DiT) + 8B (texto) | No disponible | qwen-research | CMF (4/8 bits + f16) | Empaquetado para `cortiq`, sin Python, RGBA nativo |
| Qwen-Image-2.1 (base) | 7B (DiT) + 8B (texto) | No disponible | qwen-research | Pesos originales de Qwen | Modelo de referencia sin cuantizar; requiere stack Python/diffusers |
| Alternativas de difusion texto-a-imagen de tamano similar | No disponible | No disponible | No disponible | No disponible | No se dispone de datos en la informacion proporcionada |

No se dispone de informacion sobre modelos comparables concretos en la documentacion facilitada, por lo que la comparativa se limita al modelo base del que deriva este paquete.

## Limitaciones y advertencias

- Licencia `qwen-research`: restringe el uso, presumiblemente a fines de investigacion; conviene revisar el archivo LICENSE antes de cualquier uso comercial.
- El modelo solo declara soporte de prompts en ingles, ruso y chino; el rendimiento con otros idiomas, incluido el castellano, no esta documentado.
- La cuantizacion introduce desviaciones medibles: el codificador de texto a 8 bits desplaza su salida un 11 % respecto a fp32, y a 4 bits un 40 %. La calidad final puede diferir del modelo base sin cuantizar.
- Riesgo de alucinacion en texto renderizado dentro de la imagen y en detalles finos, comun en modelos de difusion; no hay evaluaciones publicadas que lo cuantifiquen.
- El backend CUDA no viene en los binarios precompilados, lo que anade friccion al despliegue en NVIDIA.
- El ecosistema `cortiq` es joven (version 0.8.x) y el repositorio tiene muy poca traccion (57 descargas), por lo que el soporte comunitario y la documentacion de terceros son limitados.
- El proceso de edicion con imagen de condicion es notablemente mas lento: 122 s frente a 48 s en texto-a-imagen a 1024x1024, con 60 s dedicados solo a codificar el prompt.
- No hay datos publicados sobre sesgos del modelo ni sobre su comportamiento en dominios sensibles.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/infosave/Qwen-Image-2.1-cmf
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Repositorio del formato CMF y motor: https://github.com/infosave2007/cmf
- Releases de binarios precompilados: https://github.com/infosave2007/cmf/releases
- Crate `cortiq-core` en crates.io: https://crates.io/crates/cortiq-core
- Perfil del autor: https://huggingface.co/infosave
