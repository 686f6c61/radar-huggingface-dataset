# mlboydaisuke/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-LiteRT-LM

## Resumen

NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-LiteRT-LM es una conversión de terceros del modelo multimodal NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16 de NVIDIA a un único archivo en formato LiteRT-LM, pensada para ejecutar inferencia sobre texto e imágenes en CPU en máquinas Linux x86-64. El modelo original es un transformer multimodal de 120.000 millones de parámetros totales con 12.000 millones activos (arquitectura MoE), orientado a tareas image-text-to-text.

La conversión la publica el usuario mlboydaisuke y empaqueta en un solo fichero de 71,45 GB el tokenizador, la plantilla de chat, el codificador visual y los pesos cuantizados en q4, eliminando la necesidad de gestionar múltiples artefactos. La relevancia actual radica en que permite ejecutar un modelo multimodal de este tamaño sin GPU, empleando XNNPACK como backend, con un pico de memoria medido de 73,6 GB en un escenario con 11 imágenes troceadas.

No obstante, la model card advierte de que la ejecución con el fichero publicado en este repositorio tiene un problema conocido: el modelo vuelca toda la respuesta dentro del bloque de razonamiento previo salvo que este se desactive; el autor recomienda descargar el fichero corregido desde el repositorio litert-community.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (MoE, según el identificador A12B del modelo base) |
| Parámetros totales | 120.000 millones |
| Parámetros activos | 12.000 millones |
| Longitud de contexto | No disponible |
| Tipos de cuantización | q4 |
| Idiomas soportados | No disponible |
| Licencia | openmdw-1.1 (etiquetada como "other" en metadatos) |
| Formato de pesos | litertlm (LiteRT-LM, empaquetado en un único archivo) |

## Arquitectura y entrenamiento

El modelo base es NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16, un transformer multimodal con mezcla de expertos de 120.000 millones de parámetros totales y 12.000 millones activos, que combina un codificador visual con el modelo de lenguaje para tareas de imagen-a-texto. La conversión empaqueta en un solo archivo el tokenizador, la plantilla de chat, el codificador visual y los pesos cuantizados en q4, con backend XNNPACK para CPU en Linux x86-64. No se han publicado en la información disponible detalles sobre el dataset de entrenamiento, el número de tokens, ni si el modelo original empleó RLHF o DPO.

La verificación reportada se realizó en dos Intel Xeon E5-2620 v3 (AVX2, 12 núcleos y 24 hilos en total) con 188 GiB de RAM bajo Ubuntu 24.04, con un pico de memoria de 73,6 GB en una prueba con una figura dividida en 11 imágenes. El script de ejemplo permite dividir figuras grandes en mosaicos de 512x512 (hasta 10) más una miniatura, lo que facilita la lectura de texto pequeño en documentos. LiteRT-LM genera además una caché de pesos de 7,7 GB para la parte de texto y 3,3 GB para la imagen (82,4 GB en disco en total con el archivo del modelo). La model card señala que con este fichero el modelo vuelca la respuesta completa dentro del bloque de razonamiento inicial salvo que este se desactive; el autor recomienda usar el fichero corregido `NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-q4_thinking_fix.litertlm` publicado por litert-community.

## Capacidades

- Generación de texto y descripción de imágenes (image-text-to-text) en CPU.
- Lectura de texto visible en imágenes, incluyendo figuras con texto pequeño mediante la estrategia de mosaicos de 512x512.
- Modo de razonamiento previo configurable mediante las etiquetas think del modelo, desactivable con `ThinkingConfig(enable_thinking=False)`.
- Procesamiento multimodal con hasta 10 mosaicos más una miniatura por petición en el script de ejemplo.
- Ejecución en CPU mediante LiteRT-LM (versión 0.19.2) en Linux x86-64.
- No se documenta en la información disponible soporte de tool calling, agentes, ni capacidades de audio.

## Casos de uso

- Descripción y OCR de documentos en entornos sin GPU: el modelo puede analizar figuras grandes dividiéndolas en mosaicos de 512x512 y extraer el texto visible, algo verificado en el ejemplo del cartel con "OPEN", "9 AM - 5 PM" y "Room 204".
- Procesamiento por lotes de imágenes en servidores CPU: con 188 GiB de RAM y un pico de 73,6 GB, se puede desplegar en hardware Xeon existente sin adquirir GPUs.
- Accesibilidad y digitalización de señalética: el modelo describe y transcribe carteles, etiquetas y documentos escaneados, tal como demuestra el ejemplo verificado.
- Edición y revisión de diagramas técnicos: la estrategia de mosaicos permite leer anotaciones pequeñas en planos y figuras complejas.
- Prototipado e investigación multimodal en local: permite experimentar con un modelo de 120B/A12B en una máquina de escritorio con suficiente RAM.
- Análisis de capturas y documentación de producto: descripción automática de interfaz, tablas o infografías mediante prompts configurables y plantilla de chat incluida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El único dato de rendimiento disponible es operativo: pico de memoria de 73,6 GB en dos Intel Xeon E5-2620 v3 (12 núcleos, 24 hilos) con 188 GiB de RAM bajo Ubuntu 24.04, modelo q4 de 71,45 GB, con una figura dividida en 11 imágenes y `top_k=1` como configuración de muestreo.

## Requisitos de hardware

- VRAM: no aplicable en el modo documentado (ejecución en CPU); se requiere RAM. Pico medido de 73,6 GB de RSS con 11 imágenes.
- RAM recomendada: 188 GiB reportados en la máquina de pruebas; la model card indica que hay una sección "Less memory" sobre cómo reducir el consumo, sin detallar cifras en la información disponible.
- GPU: no documentada; el backend verificado es CPU XNNPACK sobre Linux x86-64 con AVX2.
- CPU de referencia: dos Intel Xeon E5-2620 v3 (12 núcleos, 24 hilos totales); el script usa `THREADS = 4` por defecto.
- Almacenamiento: 71,45 GB para el archivo del modelo más la caché `litert-cache` de 7,7 GB (texto) y 3,3 GB (imagen), 82,4 GB en total.
- Despliegue: `litert-lm` 0.19.2 con Python 3.12 (probado con 3.12.3), `pillow` y `huggingface_hub`.
- Mac: la model card menciona comandos para Mac con 128 GB en el repositorio de litert-community, pero no se detallan resultados en esta información.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Observaciones |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-LiteRT-LM (esta conversión) | 120B totales / 12B activos | No disponible | openmdw-1.1 | Hugging Face (mlboydaisuke) | Conversión de terceros en q4, un solo archivo, backend CPU |
| NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16 (original) | 120B totales / 12B activos | No disponible | No disponible en esta información | Hugging Face (nvidia) | Pesos en BF16, modelo base oficial de NVIDIA |
| litert-community/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-LiteRT-LM | 120B totales / 12B activos | No disponible | No disponible en esta información | Hugging Face (litert-community) | Incluye el fichero corregido `q4_thinking_fix.litertlm` e instrucciones para Linux y Mac con 128 GB |

## Limitaciones y advertencias

- Es una conversión de terceros, no una publicación oficial de NVIDIA.
- Con el fichero de este repositorio, LiteRT-LM coloca toda la respuesta dentro del bloque de razonamiento previo salvo que este se desactive; el autor recomienda descargar el fichero corregido de litert-community.
- El ejemplo solo se ha probado en Linux x86-64 con CPU AVX2 y con el razonamiento desactivado, según la propia model card.
- El pico de memoria de 73,6 GB y los 82,4 GB en disco lo hacen inviable en equipos de escritorio convencionales.
- No se han publicado resultados de benchmarks ni detalles de sesgo o alucinación en la información disponible.
- Los idiomas soportados no están documentados.
- La licencia openmdw-1.1 no se detalla en la información proporcionada; debe consultarse el archivo LICENSE antes de uso comercial.
- El tamaño de contexto del modelo no está especificado.
- El repositorio tiene muy poca tracción en el momento de la consulta (30 descargas, 0 likes), lo que implica poca validación comunitaria.

## Enlaces

- Repositorio Hugging Face de la conversión: https://huggingface.co/mlboydaisuke/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-LiteRT-LM
- Fichero corregido recomendado: https://huggingface.co/litert-community/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-LiteRT-LM
- Modelo base oficial: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16
- Repositorio LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
