# EuMauricio80/pdfanimado-z-image-turbo-litert-int4

## Resumen

`pdfanimado-z-image-turbo-litert-int4` es una cuantizacion no oficial en 4 bits del modelo de generacion de imagenes Z-Image Turbo (Alibaba Tongyi Lab), empaquetada en formato LiteRT/TFLite para ejecucion on-device en Android y CPU. El repositorio incluye el transformador de imagenes, el codificador de texto Qwen3 4B y el decodificador TAEF1 en un total de 5,4 GB, lo que permite generar imagenes de 320x320 px en un telefono sin GPU ni PyTorch.

La relevancia de esta ficha radica en que demuestra una via practica de despliegue de difusion de texto a imagen en dispositivos de consumo: cuantizacion GPTQ a 4 bits, inferencia en 4 pasos y un pipeline de aproximadamente 110 lineas de referencia. El autor es EuMauricio80 (perfil de Hugging Face), y el modelo base es `Tongyi-MAI/Z-Image-Turbo`, con licencia Apache 2.0 heredada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion texto-a-imagen (transformador de imagenes) con codificador de texto Qwen3 4B y decodificador TAEF1 |
| Parametros totales | No disponible (repo de 5,4 GB en pesos INT4; parametros exactos del base no indicados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 160 tokens en el codificador de texto; prompts recomendados de hasta ~150 tokens (~110 palabras) |
| Tipos de cuantizacion | INT4 con GPTQ (calibrado con entradas grabadas); el repo tambien incluye `embed_i8.bin` en 8 bits |
| Idiomas soportados | Ingles (`en`); prompts en chino no probados |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT / TFLite (archivos `.bin` y `.tflite`); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es una version cuantizada de Z-Image Turbo, un modelo de difusion texto-a-imagen. El pipeline se compone de tres bloques: un codificador de texto basado en Qwen3 4B (archivos `te0` a `te3`, `words`, `text2`), un transformador de imagenes (`cond`, `x0`, `s0` a `s5`, `final`) que opera a 320 px, y un decodificador/encoder TAEF1 (`dec`, `enc`). La inferencia se realiza en 3 o 4 pasos de difusion.

La cuantizacion se aplico con GPTQ contra entradas grabadas: segun el autor, el redondeo directo a 4 bits producia imagenes con bandas y artefactos, mientras que con GPTQ las imagenes a 3 o 4 pasos se aproximaban a la version de 8 bits con la mitad del tamano. No se detallan el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO del modelo base. La evaluacion de calidad fue visual, no mediante benchmarks.

## Capacidades

- Generacion de imagenes de texto a imagen a 320x320 px en 3 o 4 pasos de difusion.
- Ejecucion on-device en CPU de Android y en CPU de escritorio (sin GPU ni PyTorch).
- Codificacion de prompts en ingles de hasta ~150 tokens (~110 palabras).
- Pipeline reproducible mediante `run.py` (referencia de ~110 lineas con orden de partes, entradas y esquema de ruido).
- Salida en formato de imagen estandar (PNG/JPEG via Pillow en el script de referencia).
- No incluye tool calling, agentes, vision de entrada, audio ni modo de razonamiento.

## Casos de uso

- Generacion de ilustraciones en apps Android: el modelo corre en CPU con 4 hilos (6,6 s por paso a 320 px en un Pixel 11), adecuado para funciones de creacion de avatares o ilustraciones sin conexion.
- Prototipado rapido en escritorio: `run.py` permite generar una imagen de 4 pasos en ~20 s en un Core i7-14700KF con 8 hilos, util para pruebas de prompts y validacion de pipelines.
- Generacion de miniaturas y assets de baja resolucion: imagenes de 320 px reescalables con un upscaler para thumbnails, iconos o fondos.
- Educacion y demos de difusion on-device: el codigo de referencia de ~110 lineas sirve para ensenar el orden de las partes del pipeline (tokenizer, encoder, transformador, decoder).
- Aplicaciones de privacidad: al ejecutarse localmente en el telefono, los prompts no salen del dispositivo, util en entornos con requisitos de confidencialidad.
- Integracion en apps moviles sin GPU: el formato LiteRT/TFLite es compatible con el runtime de Android, lo que facilita el despliegue en dispositivos de gama media.
- Generacion de bocetos para iteracion creativa: prompts de ilustracion en ingles (anime, oleo, acuarela, fotografia) con resultados rapidos para explorar ideas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que la calidad se juzgo visualmente y no con un benchmark.

Datos de velocidad proporcionados por el autor:

| Dispositivo | Lectura del prompt | Un paso a 320 px | Notas |
|---|---|---|---|
| Pixel 11, 4 hilos de CPU | 2,7 s | 6,6 s | Medido en app Android; el decoder anade ~1,5 s |
| Core i7-14700KF, 8 hilos | 3 s | 3 s | `run.py`; ~20 s para una imagen de 4 pasos con carga |

## Requisitos de hardware

- Almacenamiento: 5,4 GB de archivos LiteRT; la primera ejecucion descarga 5,4 GB.
- VRAM: no aplica; la inferencia es en CPU (no requiere GPU ni PyTorch).
- GPU recomendadas: no aplica para este paquete; el modelo base Z-Image Turbo podria requerir GPU, pero no se especifica en la informacion disponible.
- Cabe en hardware de consumo: si, en telefonos Android (Pixel 11 con 4 hilos) y en CPU de escritorio (Core i7-14700KF con 8 hilos).
- Opciones de despliegue: LiteRT/TFLite (runtime `ai-edge-litert`), script `run.py` como referencia; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo de difusion en este formato).
- Latencia y throughput: ~6,6 s por paso en Pixel 11 (4 hilos) y ~3 s por paso en Core i7-14700KF (8 hilos); ~20 s por imagen de 4 pasos con carga en escritorio.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparativas con otros modelos de difusion on-device ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Resolucion fija de 320x320 px en cuadrado; requiere upscaler para resoluciones mayores.
- Prompts limitados a ~150 tokens (~110 palabras); el codificador de texto usa 160 tokens.
- Calibracion de la cuantizacion orientada principalmente a prompts de ilustracion en ingles; prompts en chino no probados.
- Calidad evaluada solo visualmente, sin benchmarks objetivos.
- Es una version no oficial y modificada; no esta hecha, revisada ni respaldada por Alibaba Tongyi Lab, Alibaba Cloud ni el autor de TAEF1.
- Licencia Apache 2.0 heredada del modelo base; el archivo `NOTICE.txt` recoge creditos (Z-Image Turbo de Alibaba Tongyi Lab, Qwen3 4B de Alibaba Cloud, TAEF1 de Ollin Boer Bohan bajo MIT).
- Modelo de generacion de imagenes: no soporta tool calling, agentes, razonamiento multi-paso ni entrada multimodal.
- Riesgo de alucinacion visual y artefactos propios de la cuantizacion a 4 bits, aunque el autor reporta que GPTQ reduce las bandas respecto al redondeo directo.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/EuMauricio80/pdfanimado-z-image-turbo-litert-int4
- Modelo base Z-Image Turbo: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Organizacion Tongyi-MAI: https://huggingface.co/Tongyi-MAI
- TAEF1 (decodificador): https://huggingface.co/madebyollin/taef1
- Script de referencia (mencionado en la model card): https://huggingface.co/lightbyte/z-image-turbo-litert-int4/resolve/main/run.py
