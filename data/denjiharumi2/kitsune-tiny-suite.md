# denjiharumi2/kitsune-tiny-suite

## Resumen

Kitsune Tiny Suite es una colección de 151 modelos neuronales desarrollados por denjiharumi2, entrenados desde cero con Apple Accelerate (C) y empaquetados en formato binario propietario con cuantización int8, diseñados para inferencia local en navegador sin dependencias externas, sin WebGPU, sin entorno de ejecución de Python y sin API en la nube.

La suite agrupa tres familias: modelos de lenguaje (desde `kitsune-1k.bin` hasta `kitsune-100m.bin`), 28 modelos de imagen, animación y especialistas basados en flow matching condicional (`KIM0` v1, de 32 a 256 píxeles y hasta 102,06M de parámetros en 8 bloques) y 14 modelos de audio generativo (`KAM0` v1, de 8 a 16 kHz, con duraciones de 0,5 a 6,0 s y hasta 50,68M de parámetros en 10 bloques). También incluye cabezales ligeros de clasificación y enrutado (estado de ánimo, tópicos, paletas, selección de efectos de sonido, visión, escalado).

Su relevancia radica en el enfoque de "cero dependencias en navegador": los pesos se almacenan en archivos binarios con cabecera propia y cuantización int8 por fila, lo que permite ejecutar generación de imagen y audio directamente en el cliente con un tamaño reducido (el repositorio completo ocupa 1,6 GB). Es un proyecto de nicho, con 0 descargas y 1 like en el momento de la consulta, por lo que debe considerarse experimental y sin validación externa publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos familias: `KIM0` v1 (imagen/animación, flow matching condicional) y `KAM0` v1 (audio generativo, flow matching condicional); modelos de lenguaje con arquitectura no detallada |
| Parametros totales | Rango de 2,01M a 102,06M en imagen; de 2,49M a 50,68M en audio; modelos de lenguaje hasta 100M (`kitsune-100m.bin`); rango completo no disponible por archivo |
| Parametros activos | No aplica: no se indica que la arquitectura sea MoE |
| Longitud de contexto | No disponible (no se especifica para los modelos de lenguaje) |
| Tipos de cuantizacion | Int8 con cuantización por fila; normas y sesgos en float32 |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | Binario propietario: cabecera `KIM0` v1 (imagen) y `KAM0` v1 (audio) con `magic[4]`, `version`, `n_params`, `img_size`/`n_samples`, `sample_rate`, `cond_dim`, `t_dim`, `hidden`, `n_blocks`, seguida de pesos int8 por fila y float32 para normas y sesgos |

## Arquitectura y entrenamiento

Los modelos de imagen y animación usan `KIM0` v1, un esquema de flow matching condicional con bloques residuales identificados en la cabecera del archivo mediante los campos `n_blocks`, `hidden` y `cond_dim`. El rango es amplio: desde `kitsune-image.bin` (32×32, 2,01M de parámetros, 3 bloques, 128 de dimensión de condición, 256 de ocultas) hasta `kitsune-image-apex.bin` (256×256, 102,06M, 8 bloques, 512 de condición, 256 de ocultas). Hay variantes orientadas a dominios concretos como anime, manga, tilesets, storyboard, cinematic, chinchilla y animate, con archivos que van de 1,96 MB a 98,68 MB.

Los modelos de audio usan `KAM0` v1, el mismo esquema de flow matching condicional aplicado a audio, con formato de 0,5 s a 6,0 s y frecuencias de muestreo de 8 kHz o 16 kHz. La variante más grande, `kitsune-audio-symphony.bin`, tiene 50,68M de parámetros, 10 bloques, 384 de dimensión de condición y 256 de ocultas, y pesa 49,02 MB. El entrenamiento se realizó desde cero con Apple Accelerate (C); la cardinalidad del dataset, el número de tokens o ejemplos y el uso de técnicas de alineación (RLHF, DPO) no se detallan en la información disponible.

## Capacidades

- Generación de imagen condicional en resoluciones de 32×32, 64×64, 96×96, 128×128, 192×192 y 256×256 según el archivo.
- Generación de animación y secuencias de storyboard con las variantes `animate`, `storyboard` y `tileset`.
- Generación de audio de 0,5 s a 6,0 s a 8 kHz o 16 kHz con las variantes `audio`, `symphony`, `spectra`, `titan`, `omega`, `colossus`, `nova`, `pro`, `ultra` y `chinchilla`.
- Modelos de lenguaje de la familia `kitsune-1k.bin` a `kitsune-100m.bin` (capacidades concretas, contexto e idioma no especificados).
- Cabezales ligeros de clasificación y enrutado: estado de ánimo, tópicos, paletas, selección de efectos de sonido, visión y escalado.
- Inferencia local en navegador sin WebGPU, sin entorno de Python y sin API en la nube.
- Soporte de tool calling, agentes, razonamiento multiturno o modo think: no disponible en la información proporcionada.

## Casos de uso

- Generación de sprites y tilesets para videojuegos 2D: usar `kitsune-tileset.bin` o `kitsune-tileset-pro.bin` (128×128, 19,28M y 26,09M de parámetros) directamente en el cliente para producir piezas coherentes sin servidor, integrables en editores basados en navegador.
- Prototipado de animación en el navegador: con `kitsune-animate-ultra.bin` (128×128, 26,35M, 8 bloques) se pueden generar fotogramas de animación a partir de una condición sin WebGPU, útil en herramientas de storyboard o previsualización rápida.
- Efectos de sonido para interfaces web: `kitsune-audio-nova.bin` (0,75 s a 16 kHz, 6,80M, 6,58 MB) o `kitsune-audio.bin` (0,5 s a 8 kHz, 2,49M, 2,42 MB) permiten sintetizar SFX en el cliente con carga de red mínima.
- Generación musical breve o ambientes: `kitsune-audio-symphony.bin` (6,0 s a 16 kHz, 50,68M, 10 bloques) y `kitsune-audio-apex.bin` (50,42M) sirven para bucles cortos o ambientes generados localmente sin backend.
- Clasificación y enrutado ligero en el cliente: los cabezales de estado de ánimo, tópicos, paletas o selección de SFX pueden filtrar contenido o elegir el modelo adecuado antes de invocar a uno mayor, reduciendo el coste computacional.
- Experimentación educativa en modelos generativos: la suite permite estudiar flow matching condicional con archivos de pocos megabytes y una cabecera binaria sencilla (`KIM0`/`KAM0`), adecuada para laboratorios de enseñanza.
- Generación de imágenes de alta resolución relativa (256×256) en dispositivo: `kitsune-image-apex.bin` (102,06M, 98,68 MB) y `kitsune-image-omega.bin` (101,80M) son las opciones para salida de mayor tamaño dentro de la suite.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; por el tamaño de los archivos, los modelos oscilan entre aproximadamente 2 MB y 99 MB en disco, por lo que la huella en memoria es reducida incluso con int8.
- GPU recomendadas: no se indica ninguna; el diseño apunta a ejecución en CPU/navegador sin WebGPU.
- Compatibilidad con GPU de consumo: previsiblemente sí en cualquier equipo moderno dado el tamaño de los modelos, aunque no se proporcionan cifras de consumo de memoria.
- Opciones de despliegue: el autor indica ejecución en navegador sin dependencias; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y los formatos propietarios (`KIM0`/`KAM0`) no son compatibles con esos runners.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kitsune Tiny Suite (imagen, `kitsune-image-apex.bin`) | 102,06M | No aplica | Sin benchmarks publicados | Apache-2.0 | Hugging Face, formato binario propietario |
| Kitsune Tiny Suite (audio, `kitsune-audio-symphony.bin`) | 50,68M | No aplica | Sin benchmarks publicados | Apache-2.0 | Hugging Face, formato binario propietario |
| Modelos comparables de difusión/flow matching en navegador | No disponible | No aplica | No disponible | No disponible | No disponible |

No se han identificado en la información proporcionada modelos de referencia directamente comparables en la misma categoría (flow matching condicional int8 para navegador con formatos `KIM0`/`KAM0`), por lo que la comparativa cuantitativa queda como no disponible.

## Limitaciones y advertencias

- Proyecto con 0 descargas y 1 like: no existe validación comunitaria ni evidencia pública de calidad de salida.
- Sin benchmarks publicados: no es posible comparar objetivamente su calidad frente a alternativas.
- Resoluciones bajas en imagen (máximo 256×256) y duraciones cortas en audio (máximo 6,0 s), lo que limita su uso en producción realista.
- Formatos binarios propietarios (`KIM0`/`KAM0`): no son compatibles con ecosistemas estándar como GGUF, safetensors, ONNX o Diffusers, lo que dificulta la portabilidad y la integración en pipelines existentes.
- Idiomas soportados no especificados: no se puede asumir calidad multilingüe en los modelos de lenguaje.
- Longitud de contexto no especificada para los modelos de lenguaje: riesgo alto de comportamiento inconsistente en tareas de conversación o razonamiento largo.
- Licencia Apache-2.0 permite uso comercial, pero sin documentación de entrenamiento (datos, procedencia) no se pueden evaluar riesgos de sesgo o de derechos sobre el material de entrenamiento.
- Riesgo de alucinación y artefactos: no disponible por falta de evaluaciones; en un modelo de 2M a 102M de parámetros entrenado desde cero, cabe esperar calidad limitada.
- Cualquier uso en producción debería ir precedido de una evaluación propia de calidad y de consumo de recursos en el navegador objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/denjiharumi2/kitsune-tiny-suite
- Paper, blog, repositorio de código y demos: no disponibles en la información proporcionada.
