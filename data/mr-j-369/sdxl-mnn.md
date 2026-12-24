# Mr-J-369/SDXL-MNN

## Resumen

SDXL-MNN es una conversión del modelo de difusión SDXL (Stable Diffusion XL) optimizada con MNN, el motor de inferencia de Alibaba, para ejecutar generación de imágenes texto-a-imagen en dispositivos móviles. Lo publica el usuario Mr-J-369 en Hugging Face y está pensado para su consumo desde la aplicación Fancy AI (Android, Google Play), no como un modelo de pesos estándar para servidores o pipelines de escritorio.

A diferencia de las distribuciones habituales de SDXL en safetensors o GGUF, este repositorio contiene artefactos en formato MNN listos para importar desde la app, con una modificación destacada: soporte de troceado (chunking) del prompt que amplía la ventana efectiva de 75 tokens a 231 tokens. El repositorio ocupa 20,6 GB y se distribuye bajo licencia Apache 2.0.

Su relevancia es acotada pero clara: demuestra que un modelo SDXL completo puede ejecutarse en un teléfono con CPU y GPU OpenCL, sin Vulkan, siempre que se use el runtime MNN y la app asociada. No hay información pública sobre idiomas, benchmarks ni arquitectura interna más allá de ser SDXL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión latente SDXL (UNet + VAE + codificadores de texto), convertida a formato MNN |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 231 tokens de prompt (con chunking; 75 tokens en SDXL estándar) |
| Tipos de cuantizacion | no disponible (el repositorio contiene artefactos MNN precompilados; no se detallan niveles) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MNN (empaquetado en .zip para importar en la app; no se ofrecen safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo es una conversión de SDXL, un modelo de difusión latente compuesto por un UNet con bloques de atención, un VAE para codificar y decodificar imágenes y dos codificadores de texto (CLIP y OpenCLIP). La conversión a MNN implica reescribir las operaciones para el runtime de Alibaba, que ofrece backends CPU y OpenCL en móviles.

La única innovación documentada por el autor es el soporte de chunking del prompt, que eleva la ventana de 75 a 231 tokens. Esto permite prompts más largos de lo que SDXL admite de forma nativa, aunque no se detalla cómo se combinan los embeddings resultantes. No hay información sobre el proceso de conversión, los datos de entrenamiento, ni sobre si se aplicó algún ajuste fino. El modelo original SDXL se entrenó con datos a gran escala y ajuste por preferencias, pero esos detalles no aparecen en la información disponible para esta conversión.

## Capacidades

- Generación de imágenes texto-a-imagen mediante el pipeline text-to-image estándar de SDXL.
- Prompts largos de hasta 231 tokens gracias al chunking implementado.
- Ejecución en dispositivos móviles con CPU y GPU OpenCL; no requiere Vulkan.
- Integración directa con la app Fancy AI mediante importación del archivo .zip (sin descomprimir).
- No se documentan capacidades de imagen-a-imagen, inpainting, control de estilo, tool calling ni razonamiento multi-paso; son capacidades ajenas al tipo de modelo.
- Multilingüe: no disponible (no se especifican idiomas en la model card).

## Casos de uso

- Generación de imágenes offline en el móvil: un usuario puede crear ilustraciones sin conexión a internet ejecutando el modelo con CPU y OpenCL, lo que encaja con el objetivo del autor de llevar SDXL a teléfonos.
- Prototipado de prompts largos: investigadores que quieran evaluar cómo afecta un prompt de hasta 231 tokens a la salida de SDXL pueden usar esta versión para comparar con la ventana estándar de 75 tokens.
- Aplicaciones Android personalizadas: un desarrollador que use Fancy AI o integre el runtime MNN puede importar el .zip y exponer generación de imágenes dentro de su app sin depender de servicios en la nube.
- Pruebas de rendimiento de MNN en móviles: el repositorio sirve como banco de pruebas para medir latencia y consumo en CPU frente a OpenCL GPU en dispositivos concretos.
- Creación de contenido para redes sociales en dispositivo: la app permite generar imágenes y compartirlas sin subir prompts a servidores externos, útil para casos de privacidad.
- Análisis comparativo de formatos de despliegue: permite estudiar las diferencias de tamaño, latencia y calidad frente a distribuciones GGUF del mismo SDXL, aunque no se publique la cuantización exacta.
- Educación y demos: un artículo o taller sobre despliegue de modelo generativo en móvil puede usar este repositorio como ejemplo reproducible, siempre que se documente el requisito de Android y OpenCL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye FID, CLIP score, ni comparativas de latencia o consumo entre CPU y OpenCL.

## Requisitos de hardware

- El modelo está orientado a teléfonos móviles Android con CPU y GPU OpenCL. Vulkan no está soportado.
- El repositorio pesa 20,6 GB, por lo que el almacenamiento del dispositivo debe poder alojar el .zip y los archivos importados.
- No se especifica VRAM necesaria; al ejecutarse en móvil se asume memoria compartida o gestión del runtime MNN.
- No hay indicación de ejecución en GPUs de escritorio (A100, H100, RTX 4090) ni de uso en vLLM, llama.cpp, Ollama o TGI; estos backends no son compatibles con artefactos MNN.
- Opciones de despliegue documentadas: la app Fancy AI (Google Play) mediante importación del .zip, y presumiblemente el runtime MNN directamente.
- No se publican latencias ni throughput estimados en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SDXL-MNN | no disponible | 231 tokens (chunking) | MNN | Apache 2.0 | Hugging Face + app Fancy AI |
| SDXL (Stability AI) | no disponible | 77 tokens | safetensors / GGUF | CreativeML OpenRAIL++-M | Hugging Face |
| SDXL-Turbo | no disponible | 77 tokens | safetensors | Stability AI Community License | Hugging Face |

No se dispone de datos de benchmarks para comparar el rendimiento real con estas alternativas. La comparación es estructural: SDXL-MNN se distingue únicamente por su formato MNN, el chunking de prompts y su integración con la app de Android.

## Limitaciones y advertencias

- La licencia Apache 2.0 cubre la conversión, pero no hay información sobre las condiciones de uso del SDXL original ni sobre posibles restricciones heredadas; conviene revisar la licencia de SDXL antes de un uso comercial.
- No está soportado Vulkan, lo que excluye parte del parque de dispositivos Android.
- El modelo solo se ha documentado en el contexto de una app concreta (Fancy AI); su uso fuera de ella no está verificado.
- La cuantización utilizada no se detalla, por lo que no se conoce la degradación de calidad frente a SDXL a precisión completa.
- No se proporcionan idiomas soportados ni datos de sesgo; los modelos de difusión suelen heredar sesgos de su dataset de entrenamiento y pueden alucinar detalles en las imágenes generadas.
- No hay benchmarks ni estudios de reproducibilidad disponibles.
- El repositorio tiene 0 descargas y 5 likes, por lo que la comunidad de validación es mínima.
- No se ofrecen pesos en safetensors ni GGUF, lo que impide su uso en la mayoría de los flujos de trabajo estándar de servidores.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/Mr-J-369/SDXL-MNN)
- [Fancy AI en Google Play](https://play.google.com/store/apps/details?id=com.fancyai)
- [Apoyo al autor en Ko-fi](https://ko-fi.com/mrj369)
