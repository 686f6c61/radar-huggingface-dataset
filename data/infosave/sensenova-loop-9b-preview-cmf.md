# infosave/SenseNova-Loop-9B-Preview-cmf

## Resumen

SenseNova-Loop-9B-Preview-cmf es una cuantizacion en formato CMF del modelo multimodal SenseNova-Loop-9B-Preview de SenseNova, publicada por el usuario infosave. El modelo original es un transformer multimodal de 9.000 millones de parametros con un decoder "looped": un bloque de 24 capas se ejecuta dos veces con pesos compartidos, lo que da lugar a 56 ejecuciones de capa a partir de 32 capas fisicas. Incluye dos flujos residuales con hiperconexiones restringidas a variedades (mHC) dentro del bucle, atencion hibrida lineal/completa y un codificador de vision que procesa imagenes a resolucion nativa.

La relevancia de esta publicacion es practica: empaqueta el modelo en ficheros CMF unicos que se ejecutan con `cortiq`, un motor de inferencia escrito en Rust sin Python ni frameworks de ML, con soporte para CUDA, Vulkan, DX12, Metal y CPU. Se ofrecen dos variantes cuantizadas, `q4tp` (lenguaje en 4 bits, vision en 16 bits, 5,62 GB) y `q8_2f` (lenguaje en 8 bits, 9,92 GB), lo que permite ejecutar un modelo multimodal de 9B en GPUs de 8-12 GB de VRAM.

El modelo esta orientado a tareas image-text-to-text en ingles, chino y ruso, con licencia Apache-2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con decoder en bucle (looped transformer), atencion hibrida lineal/completa, mHC (manifold-constrained hyper-connections) y codificador de vision |
| Parametros totales | 9B (segun el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4tp (lenguaje 4 bits, vision 16 bits) y q8_2f (lenguaje 8 bits, vision 16 bits) |
| Idiomas soportados | en, zh, ru |
| Licencia | Apache-2.0 |
| Formato de pesos | CMF (ficheros unicos `sensenova-loop-9b-q4tp.cmf` de 5,62 GB y `sensenova-loop-9b-q8_2f.cmf` de 9,92 GB) |

## Arquitectura y entrenamiento

El decoder del modelo base ejecuta un bloque de 24 capas dos veces con pesos compartidos, de modo que cada token atraviesa 56 ejecuciones de capa a partir de 32 capas fisicas. Dentro del bucle se emplean dos flujos residuales con hiperconexiones restringidas a variedades (mHC), cuyos routers se conservan en float32 tal como se distribuyen en la release. La atencion es hibrida, combinando atencion lineal y atencion completa. El plan del bucle (capas 4-27 dos veces, cada pasada con su propia cache), los routers mHC y el procesador de imagenes viajan dentro del fichero CMF.

El codificador de vision procesa imagenes a resolucion nativa mediante parches de 16x16 con fusion 2x2 en un token, hasta 16,7 millones de pixeles. Se mantiene en 16 bits y se ejecuta en float32. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion se realiza con la herramienta `cortiq convert`, que genera ambas variantes a partir del modelo original.

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text).
- Comprension de imagenes a resolucion nativa, con soporte para multiples imagenes en una misma consulta (`--image` repetible).
- Modo de razonamiento previo a la respuesta ("thinking"), activable o desactivable con `--no-think`; los tokens de razonamiento cuentan dentro de `--max-tokens`.
- Capacidades multilingues en ingles, chino y ruso.
- Generacion de codigo (el ejemplo de la model card incluye una funcion Python para fusionar listas ordenadas).
- Lectura de graficos y comparacion de imagenes (ejemplos de la model card: leer valores de un grafico, detectar cambios entre dos imagenes).
- Servidor compatible con la API de OpenAI mediante `cortiq serve`, con partes `image_url`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede gestionar conversaciones con imagenes adjuntas (capturas, fotos de producto) gracias al pipeline image-text-to-text y al servidor compatible con OpenAI, que facilita la integracion en backends existentes.
- Analisis de documentos y capturas de pantalla: el codificador de vision admite hasta 16,7 millones de pixeles y procesa una captura de 2206x1048 (9108 parches, 2277 tokens de lenguaje) en 5,9 s en una A40, lo que lo hace adecuado para extraer datos de interfaces o graficos.
- Generacion de codigo asistida: el modelo produce funciones en Python (ejemplo oficial de fusion de listas ordenadas) y puede desplegarse en local con `cortiq run` sin dependencias de Python ni frameworks de ML.
- Comparacion de imagenes en control de calidad: la CLI acepta varias imagenes en una misma consulta (`--image a.png --image b.png`) para responder preguntas del tipo "que ha cambiado entre estas dos imagenes", util en inspeccion visual o diffs de interfaz.
- Despliegue en estaciones de trabajo sin GPU NVIDIA: al soportar Vulkan/DX12 y Metal, el modelo `q4tp` (unos 8 GB de VRAM) puede ejecutarse en GPUs AMD, Intel o Apple silicon con 16 GB de memoria unificada, cubriendo entornos de desarrollo no estandar.
- Procesamiento por lotes en CPU: con `CMF_GPU=0` el modelo puede ejecutarse solo en CPU, adecuado para tareas offline de baja concurrencia donde no hay GPU disponible.
- Asistente multilingue en ingles, chino y ruso: el soporte de los tres idiomas permite atender consultas en esos mercados con un unico modelo y un unico binario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card incluye metricas de perplexity y de rendimiento de inferencia:

| Metrica | q4tp | q8_2f |
|---|---:|---:|
| Perplexity wikitext-2 (primeros 2048 tokens) | 13,20 | 13,44 |
| Decodificacion en RTX A5000 (CUDA), tok/s | 52,4 | no disponible |
| Prompt de 4096 tokens en RTX A5000, tok/s | 1818 (primer token 2,25 s) | no disponible |
| Decodificacion tras prompt de 4096 en RTX A5000, tok/s | 50,8 | no disponible |
| Decodificacion en A40 (Vulkan), tok/s | 29,1 | 21,3 |
| Prompt de 2k tokens en A40, tok/s | 338 | 293 |
| Decodificacion tras 2k en A40, tok/s | 27,8 | 20,8 |
| Decodificacion en Apple M4 (Metal), tok/s | 11,1 | no disponible |
| Prompt de 512 tokens en Apple M4, tok/s | 80 | no disponible |

Otras mediciones: el codificador de vision tarda 5,9 s en una captura de 2206x1048 en A40, 1,2 s en una imagen de 512x512 en Apple M4, y un `cortiq serve` responde a una imagen de 512x512 en 1,9 s hasta el primer token. La model card indica que `q4tp` no reproduce exactamente la decodificacion greedy del original (mismo contenido, otras palabras) mientras que `q8_2f` coincide en las tres pruebas realizadas (una descripcion de imagen y dos prompts de texto, 48 tokens greedy cada uno, frente a Transformers float32).

## Requisitos de hardware

- VRAM estimada: unos 8 GB de GPU para `q4tp` y unos 12 GB para `q8_2f` en Vulkan/DX12; 16 GB de memoria unificada para `q4tp` en Apple silicon.
- GPU recomendadas: RTX A5000 (24 GB) con CUDA para maximo rendimiento (52,4 tok/s en decodificacion); A40 (48 GB) con Vulkan como referencia alternativa.
- Cabe en GPU de consumo: si, `q4tp` con 8 GB de VRAM es compatible con GPUs de gama media; no se detallan modelos concretos de consumo en la informacion disponible.
- Opciones de despliegue: `cortiq` (CLI `cortiq run` y servidor `cortiq serve` compatible con OpenAI), con backends CUDA, Vulkan, DX12, Metal y CPU (`CMF_GPU=0`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: 52,4 tok/s de decodificacion y 1818 tok/s de lectura de prompt de 4096 tokens en RTX A5000 con CUDA; 29,1 tok/s en A40 con Vulkan; 11,1 tok/s en Apple M4 con Metal.
- Requisitos adicionales: en Linux headless con Vulkan hay que instalar `libvulkan1 libglvnd0 libegl1 libgl1 libglx0` y definir `XDG_RUNTIME_DIR=/tmp`; para CUDA se necesita el driver de NVIDIA y las librerias CUDA 12.x.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base ni de alternativas comparables en la informacion proporcionada. La unica comparacion interna posible es entre las dos variantes publicadas:

| Variante | Cuantizacion | Tamano | Perplexity wikitext-2 | VRAM estimada | Paridad greedy con original |
|---|---|---:|---:|---:|---|
| `q4tp` | Lenguaje 4 bits, vision 16 bits | 5,62 GB | 13,20 | ~8 GB | No (mismo contenido, otras palabras) |
| `q8_2f` | Lenguaje 8 bits, vision 16 bits | 9,92 GB | 13,44 | ~12 GB | Si, en las tres pruebas |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta; como modelo generativo multimodal, la verificacion de salidas en tareas de lectura de graficos o documentos es recomendable.
- Limitaciones de contexto o idioma: solo se declaran ingles, chino y ruso; la longitud de contexto no esta especificada. El modo "thinking" consume tokens dentro de `--max-tokens`, lo que puede truncar respuestas si no se ajusta el limite.
- Restricciones de licencia: Apache-2.0, sin restricciones conocidas para uso comercial; se hereda del modelo base.
- Caveats para produccion: el formato CMF solo es ejecutable con `cortiq` (motor en Rust, version 0.8.51 o superior), por lo que no es compatible con ecosistemas como Transformers, vLLM o llama.cpp sin conversion. La variante `q4tp` no reproduce exactamente la decodificacion greedy del original. El codificador de vision se ejecuta en float32 y puede ser el cuello de botella en imagenes de alta resolucion (5,9 s para 2206x1048 en A40). El modelo es una "Preview" del modelo base, con la madurez que ello implica. El repositorio tiene un tamano de 15,5 GB, superior a la suma de los dos ficheros CMF, por lo que conviene descargar solo el fichero deseado. Se recomienda verificar la integridad con los SHA-256 publicados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/infosave/SenseNova-Loop-9B-Preview-cmf
- Modelo base: https://huggingface.co/sensenova/SenseNova-Loop-9B-Preview
- Repositorio CMF (GitHub): https://github.com/infosave2007/cmf
- Scripts de paridad y referencia: https://github.com/infosave2007/cmf/tree/master/scripts/four
- Releases de cortiq: https://github.com/infosave2007/cmf/releases
- Crate cortiq-core: https://crates.io/crates/cortiq-core
- Perfil del autor: https://huggingface.co/infosave
