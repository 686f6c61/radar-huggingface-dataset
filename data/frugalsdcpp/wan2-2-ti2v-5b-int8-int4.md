# FrugalSDCPP/Wan2.2-TI2V-5B-INT8-INT4

## Resumen

Wan2.2-TI2V-5B-INT8-INT4 es una cuantización no oficial del modelo de difusión de vídeo Wan-AI/Wan2.2-TI2V-5B, publicada por el usuario FrugalSDCPP en formato compatible con stable-diffusion.cpp (layout `comfy_quant` de ComfyUI). Convierte texto o una imagen inicial en vídeos cortos sin audio de hasta 8 segundos a 24 fotogramas por segundo, con un peso principal de 2,64 GB en int4 frente a los 10,00 GB del checkpoint fp16 original.

El modelo está pensado para equipos de consumo: la generación cuantizada a int4 se ha verificado en una GeForce RTX 5060 de 8 GB con un Core i3-12100F y 64 GB de RAM, produciendo un clip de 2 segundos a 864x480 en 46 segundos con el Turbo LoRA. Requiere además el codificador de texto umt5_xxl (6,74 GB) y el VAE wan2.2_vae.safetensors, más un LoRA Turbo opcional para reducir de 30 pasos a 4 pasos de muestreo.

La relevancia actual es de acceso: rebaja sustancialmente la barrera de memoria del modelo original para desarrolladores sin GPU de datacenter. Es un paquete de cuantización de la comunidad, no una publicación de los autores de Wan, y la página se encontraba en proceso de subida de archivos en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión para generación de vídeo (base Wan2.2-TI2V-5B); detalles internos no disponibles en la información proporcionada |
| Parametros totales | 5B (según el nombre del modelo base); número exacto no disponible |
| Parametros activos | No aplica / no disponible |
| Longitud de contexto | No disponible (modelo de difusión, no de lenguaje) |
| Tipos de cuantizacion | INT4 (archivo publicado de 2,64 GB); la model card menciona también int8 y mixto en preparación; cuantización generada desde los pesos fp16 originales |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con layout `comfy_quant` (convrot) de ComfyUI |

## Arquitectura y entrenamiento

El artefacto es una cuantización del modelo de difusión Wan2.2-TI2V-5B, de 5.000 millones de parámetros, orientado a la tarea image-to-video y text-to-video (la etiqueta de pipeline en Hugging Face es `image-to-video`). La cuantización se realizó directamente desde los pesos fp16 completos (`wan2.2_ti2v_5B_fp16.safetensors`, 10,00 GB, reempaquetado por Comfy-Org), no desde copias fp8 ni de otras cuantizaciones previas, según indica el autor.

La información disponible no detalla la composición del dataset de entrenamiento, el número de tokens, ni si hubo etapas de entrenamiento con refuerzo o preferencias. Sí se documenta el esquema de inferencia: 4 pasos, CFG 1 y sampler LCM con el Turbo LoRA de Kijai, o bien 30 pasos, CFG 3.5 y sampler Euler sin el LoRA. La salida es de 24 fotogramas por segundo con una duración máxima de 8 segundos, y el autor recomienda el VAE pequeño `taew2_2` para el ejemplo mostrado. Los checksums de los archivos están en `SHA256SUMS`.

## Capacidades

- Generación de vídeo corto sin audio a partir de texto o de una imagen inicial (text-to-video e image-to-video).
- Salida a 24 fps con duración configurable de hasta 8 segundos.
- Resolución de trabajo de 864x480 en el ejemplo verificado por el autor.
- Modo rápido de 4 pasos mediante el Turbo LoRA (LCM, CFG 1) y modo de mayor calidad de 30 pasos (Euler, CFG 3.5).
- Ejecución en GPUs de consumo de 8 GB mediante el int4 publicado.
- Compatible con stable-diffusion.cpp a través de la aplicación FrugalSDCPP.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni audio.

## Casos de uso

- Prototipado de vídeo generativo en portátil o PC doméstico: con un archivo de 2,64 GB en int4 y una GPU de 8 GB, un desarrollador puede iterar prompts e imágenes semilla sin alquilar instancias en la nube; el autor ha medido clips de 2 segundos en 46 segundos en una RTX 5060.
- Generación de clips para redes sociales: el modo de 4 pasos con Turbo LoRA y 864x480 permite producir piezas cortas de hasta 8 segundos a partir de una imagen de portada, con tiempos de entrega de entre 46 segundos y 3 minutos según la duración.
- Animación de imágenes fijas para catálogos o presentaciones: la modalidad image-to-video toma una fotografía como primer fotograma y añade movimiento, útil para dar vida a capturas de producto o a ilustraciones estáticas.
- Pruebas comparativas de cuantización en pipelines de I+D: al haber sido generado directamente desde los pesos fp16, el int4 sirve como punto de referencia para medir la pérdida de fidelidad y detalle frente al original de 10 GB.
- Integración en herramientas de escritorio con FrugalSDCPP: la aplicación (Windows y Linux, desde la versión 0.3.0) carga los archivos desde las carpetas `models/diffusion_models`, `models/text_encoders`, `models/vae` y `models/loras`, lo que permite montar un flujo de generación local sin servicio externo.
- Evaluación de requisitos de despliegue antes de escalar: los tiempos medidos en hardware de gama baja permiten estimar el coste computacional que implicaría migrar a GPU de datacenter o a los pesos fp16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo de rendimiento es la tabla de tiempos del autor, medida con el archivo int4 en una GeForce RTX 5060 de 8 GB, Core i3-12100F y 64 GB de RAM, con CUDA y a 864x480 desde una imagen con Turbo LoRA:

| Tarea | Tiempo |
|---|---|
| Clip de 2 segundos | 46 s |
| Clip de 5 segundos | 1 min 52 s |
| Clip de 8 segundos | 3 min 10 s |

## Requisitos de hardware

- VRAM estimada: no indicada de forma explícita; el archivo int4 ocupa 2,64 GB en disco y el autor lo ejecuta en una GPU de 8 GB junto con el codificador de texto y el VAE, por lo que el total en memoria supera los 2,64 GB del archivo de difusión.
- GPU verificada: GeForce RTX 5060 de 8 GB, con Core i3-12100F y 64 GB de RAM.
- Cabe en GPU de consumo: sí, el autor lo demuestra en una GPU de 8 GB.
- Componentes adicionales necesarios: `umt5_xxl_fp8_e4m3fn_scaled.safetensors` (6,74 GB) en `models/text_encoders`, `wan2.2_vae.safetensors` en `models/vae` y, opcionalmente, el Turbo LoRA de Kijai en `models/loras`.
- Opciones de despliegue: únicamente FrugalSDCPP (versión 0.3.0 o superior, Windows y Linux), que usa stable-diffusion.cpp. El autor indica que los archivos se han comprobado solo en FrugalSDCPP; no hay datos de compatibilidad con vLLM, llama.cpp, Ollama ni TGI (ninguna de estas herramientas aplica a un modelo de difusión de vídeo).
- Latencia y throughput: de 46 segundos por clip de 2 segundos a 3 minutos 10 segundos por clip de 8 segundos a 864x480 en el hardware citado, con Turbo LoRA y 4 pasos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / salida | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wan2.2-TI2V-5B-INT8-INT4 (este) | 5B | Vídeo sin audio hasta 8 s, 24 fps | Clip de 2 s en 46 s en RTX 5060 8 GB (int4, Turbo LoRA) | Apache 2.0 | Hugging Face, repo en subida |
| Wan-AI/Wan2.2-TI2V-5B (fp16 original) | 5B | Vídeo sin audio; misma tarea | No disponible | Apache 2.0 | Pesos fp16 de 10,00 GB reempaquetados por Comfy-Org |
| LTX-2.3-Distilled-INT8-INT4 (FrugalSDCPP) | No disponible | Vídeo; el autor indica que la imagen es más compleja que la de Wan 2.2 TI2V 5B | No disponible | No disponible en la información proporcionada | Hugging Face |

Según el autor, la calidad de imagen de este modelo es inferior a la de LTX-2.3, pero su consumo de memoria es notablemente menor. No se dispone de comparativas cuantitativas de benchmarks entre estos modelos.

## Limitaciones y advertencias

- Cuantización no oficial: no es una publicación de los autores de Wan y no cuenta con su respaldo.
- Fidelidad reducida: el autor advierte de que en int4 la escena se mantiene pero los detalles pequeños pueden diferir del modelo original.
- Comprobación limitada: los archivos solo se han verificado en FrugalSDCPP; su funcionamiento en otras herramientas que lean el layout `comfy_quant` no está contrastado.
- Estado de publicación incompleto: en el momento de la consulta la model card indica que los archivos se estaban subiendo y que el int8 y el int4 aparecerían progresivamente; el tamaño del repositorio figura como 0.0 GB.
- Dependencias externas obligatorias: el codificador de texto umt5_xxl (6,74 GB) y el VAE no se distribuyen en este repositorio; el autor no publica su propia copia del codificador de texto.
- Sin audio: el modelo genera vídeo mudo.
- Duración limitada: máximo de 8 segundos por generación.
- Idiomas no especificados: la información disponible no documenta qué idiomas comprenden los prompts.
- Riesgo de artefactos y alucinación visual: como todo modelo de difusión, puede producir contenido incoherente o no fiel; no se han publicado tasas de error para esta cuantización.
- Sesgos: no hay información proporcionada sobre sesgos del modelo original ni de la cuantización.
- Licencia: Apache 2.0 permite uso comercial, pero los archivos se ofrecen "tal cual", sin garantías, con las limitaciones de responsabilidad de la licencia aplicables también en favor de los autores originales.

## Enlaces

- Repositorio de este modelo en Hugging Face: https://huggingface.co/FrugalSDCPP/Wan2.2-TI2V-5B-INT8-INT4
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Pesos fp16 reempaquetados por Comfy-Org: https://huggingface.co/Comfy-Org/Wan_2.2_ComfyUI_Repackaged/tree/main/split_files/diffusion_models
- Codificador de texto umt5_xxl (fp8): https://huggingface.co/Comfy-Org/Wan_2.1_ComfyUI_repackaged/tree/main/split_files/text_encoders
- VAE de Wan 2.2: https://huggingface.co/Comfy-Org/Wan_2.2_ComfyUI_Repackaged/tree/main/split_files/vae
- Turbo LoRA de Kijai: https://huggingface.co/Kijai/WanVideo_comfy/tree/main/LoRAs/Wan22-Turbo
- Aplicación FrugalSDCPP (GitHub): https://github.com/Rogala/FrugalSDCPP
- Modelo comparable mencionado por el autor (LTX-2.3-Distilled-INT8-INT4): https://huggingface.co/FrugalSDCPP/LTX-2.3-Distilled-INT8-INT4
