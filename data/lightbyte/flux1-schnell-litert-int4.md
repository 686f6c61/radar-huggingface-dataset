# lightbyte/flux1-schnell-litert-int4

## Resumen

`lightbyte/flux1-schnell-litert-int4` es una conversión no oficial de FLUX.1 schnell, el modelo de generación de imágenes de 12.000 millones de parámetros de Black Forest Labs, a formato LiteRT (TFLite) con cuantización de 4 bits mediante GPTQ. El objetivo es ejecutar el modelo completo, incluido el codificador de texto T5-XXL, en el CPU de un teléfono Android con 12 GB de memoria, sin GPU ni PyTorch.

El repositorio empaqueta todos los componentes en unos 7,0 GB de ficheros LiteRT (el repo completo ocupa 13,8 GB) y se distribuye bajo licencia Apache 2.0, la misma que el modelo original. Es relevante porque demuestra que un modelo de difusión de 12B puede funcionar en dispositivo con cuantización agresiva y un esquema de tablas precalculadas para los niveles de ruido.

La versión está recortada en capacidades respecto al original: genera imágenes cuadradas de 320 a 384 píxeles, lee solo los primeros 96 tokens del prompt (unos 70 palabras) y sustituye el codificador CLIP por un resumen promedio almacenado en `table.bin`, por lo que los resultados difieren del modelo de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (FLUX.1 schnell) + codificador de texto T5-XXL + decoder/encoder TAEF1 |
| Parametros totales | 12.000 millones (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 96 tokens de prompt (aprox. 70 palabras) en modo normal; 160 tokens en modo `first` a 224 px |
| Tipos de cuantizacion | INT4 con GPTQ (pesos del transformer); resto de componentes en formatos propios LiteRT |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT / TFLite (ficheros `te0`, `te1`, `words`, `in`, `d0`, `d1`, `s0`, `s1`, `out`, `dec`, `enc`, `table.bin`, `embed_i8.bin`, `embed_scale.bin`) |

## Arquitectura y entrenamiento

El modelo base es FLUX.1 schnell, un transformer de difusión de 12B parámetros de Black Forest Labs, acompañado de un codificador de texto T5-XXL v1.1 y un autoencoder TAEF1 (MIT, de Ollin Boer Bohan) para codificar y decodificar imágenes. Esta conversión no reentrena el modelo: cuantiza los pesos del transformer a 4 bits con GPTQ usando entradas grabadas, porque el redondeo directo a 4 bits degradaba visiblemente las imágenes.

Una innovación destacable de la conversión es que aproximadamente una cuarta parte de los pesos del transformer solo transforma el nivel de ruido en ajustes por bloque. Esos ajustes se calculan de antemano para los niveles 1, 0,75, 0,67, 0,6, 0,5, 0,4, 0,33 y 0,25 y se guardan en `table.bin`, lo que reduce el cómputo en inferencia. El transformer debe ejecutarse en float32 porque los valores entre bloques alcanzan unos 230.000, cifra que float16 no puede representar. El ajuste de la cuantización se hizo principalmente con prompts de ilustración y la calidad se evaluó a ojo, sin benchmark.

## Capacidades

- Generación de imágenes texto-a-imagen cuadradas de 320, 352 y 384 píxeles (y 224 px en modo `first` con 160 tokens de prompt).
- Inferencia en CPU sin GPU ni PyTorch, mediante la librería `ai-edge-litert`.
- Ejecución en dispositivo Android con 12 GB de memoria (validado en Pixel 11 con 4 hilos de CPU).
- Generación en 4 pasos de difusión recomendados; con 2 pasos se degradan manos, caras y objetos pequeños.
- Tokenizador T5 y tabla de palabras incluidos (`pieces.txt`, `embed_i8.bin`, `embed_scale.bin`).
- Decoder y encoder de imagen TAEF1 incluidos para codificar y decodificar latentes.
- No soporta tool calling, agentes, razonamiento multi-paso ni otras modalidades (audio, vídeo).
- Soporte multilingüe limitado al inglés.

## Casos de uso

- Generación de ilustraciones en apps Android sin conexión: el modelo cabe en 7,0 GB y corre en CPU de un teléfono con 12 GB, por lo que una app puede generar imágenes localmente sin enviar prompts a la nube.
- Prototipado de prompts en escritorio: `run.py` permite probar prompts en un PC con CPU (Core i7-14700KF, 8 hilos: unos 40 s por imagen de 4 pasos con carga) antes de portar la app a móvil.
- Generación de miniaturas y avatares de baja resolución: las salidas de 320-384 px son suficientes para iconos, stickers o previews que luego se reescalan con un upscaler.
- Filtrado y aumento de datos sintéticos en pipelines de visión: al ser local y sin coste por llamada, se pueden generar lotes de imágenes de entrenamiento o de prueba en máquinas sin GPU.
- Demostraciones educativas de cuantización GPTQ y despliegue on-device: el repo incluye `run.py` como referencia de ~110 líneas que muestra el orden de las partes, sus entradas y el schedule de ruido.
- Aplicaciones de privacidad: al ejecutarse íntegramente en el dispositivo, los prompts y las imágenes no salen del terminal, útil en entornos con requisitos de confidencialidad.
- Integración en apps de edición creativa offline: combinado con un upscaler local, sirve para bocetos rápidos en movilidad sin conectividad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que la calidad se juzgó a ojo y no con un benchmark. Los únicos datos de rendimiento son de velocidad:

| Dispositivo | Lectura del prompt | Un paso | Notas |
|---|---|---|---|
| Pixel 11, 4 hilos de CPU | 4,3 s | 7,4 s a 352 px | Medido en app Android; el decoder añade ~2 s |
| Core i7-14700KF, 8 hilos | 2 s | 7 s a 384 px | `run.py`; ~40 s por imagen de 4 pasos con carga |

## Requisitos de hardware

- Almacenamiento: 7,0 GB de ficheros LiteRT (el repo completo ocupa 13,8 GB).
- Memoria: 12 GB de RAM en teléfono Android (requisito indicado por el autor para Pixel 11).
- GPU: no requiere GPU; la inferencia validada es en CPU.
- Cabe en consumer: sí, en CPU de móvil de gama alta con 12 GB y en CPUs de escritorio (validado en Core i7-14700KF).
- Despliegue: librería `ai-edge-litert` (Python) y runtime LiteRT en Android; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al ser un modelo de difusión en formato TFLite.
- Latencia: ~40 s por imagen de 4 pasos en Core i7-14700KF con 8 hilos; ~7,4 s por paso a 352 px en Pixel 11 más ~2 s de decoder.
- Precisión: el transformer debe ejecutarse en float32; no es viable en float16 por el rango de valores entre bloques (~230.000).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / prompt | Resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lightbyte/flux1-schnell-litert-int4 | 12B (INT4 GPTQ) | 96 tokens (160 en modo `first`) | 320-384 px | Apache 2.0 | LiteRT/TFLite, on-device |
| black-forest-labs/FLUX.1-schnell | 12B | Prompt completo con T5-XXL + CLIP | Mayor (no especificada aquí) | Apache 2.0 | PyTorch/diffusers, requiere GPU |
| TAEF1 (madebyollin/taef1) | No disponible | No aplica (autoencoder) | No disponible | MIT | Componente incluido en este repo |

La comparativa con otros modelos de difusión on-device (por ejemplo, variantes de Stable Diffusion cuantizadas) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Solo genera imágenes cuadradas de 320 a 384 píxeles; para resoluciones mayores hay que aplicar un upscaler externo.
- El transformer lee solo los primeros 96 tokens del prompt (~70 palabras); prompts más largos se truncan.
- `table.bin` usa un resumen CLIP promedio en lugar del codificador CLIP de texto, por lo que los resultados difieren del FLUX.1 schnell original.
- El transformer debe correr en float32; intentar float16 produce desbordamiento por valores de hasta ~230.000 entre bloques.
- La cuantización se ajustó principalmente con prompts de ilustración y la calidad se evaluó visualmente, sin benchmark; el rendimiento en otros dominios (fotografía realista, texto en imagen) no está validado.
- Con 2 pasos de difusión se degradan manos, caras y objetos pequeños; se recomiendan 4 pasos.
- Soporte de idioma limitado al inglés.
- Es una versión no oficial, modificada, no creada, revisada ni respaldada por Black Forest Labs.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse los avisos de `NOTICE.txt` (T5 v1.1 XXL de Google, TAEF1 de Ollin Boer Bohan bajo MIT).
- Riesgo de alucinación visual y sesgos heredados del modelo base: no se documentan análisis específicos de sesgo en la información disponible.
- El repo tiene 295 descargas y 0 likes en el momento de la consulta; es un proyecto con poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/lightbyte/flux1-schnell-litert-int4
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.1-schnell
- TAEF1: https://huggingface.co/madebyollin/taef1
- Script de referencia: https://huggingface.co/lightbyte/flux1-schnell-litert-int4/resolve/main/run.py
