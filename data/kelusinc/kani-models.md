# KelusInc/kani-models

## Resumen

Kani models es una coleccion de modelos de lenguaje, codigo, imagen, video y 3D publicada por Kelus Corp. en el repositorio `KelusInc/kani-models` de Hugging Face. Se presentan como modelos entrenados "from scratch" (desde pesos aleatorios), sin partir de pesos preentrenados de terceros, pensados para ejecutarse en el propio dispositivo del usuario: navegador, app web y aplicacion de escritorio del sitio Kani (https://kani.kelus.org).

El repositorio agrupa mas de veinte artefactos de distinto tamano: desde el modelo base `kani-2b-preview` de 2,02 B de parametros en `safetensors` (bfloat16, 4,0 GB) hasta modelos de chat y codigo de ~206-308 MB como Otter 4.13 (306 M de parametros, 24 capas), Cide 5.1 y Multilingual 8, junto con modelos pequenos de imagen (Pixels v4, 64 px), escalado (Pixels Upscalers 1, hasta 1920x1080), video de 2 segundos y generacion de mallas 3D (.glb). El repositorio completo ocupa 7,9 GB.

Su relevancia actual radica en la combinacion de entrenamiento propio, licencia Apache-2.0, despliegue en navegador via WebGPU/ONNX y un flujo de "continua y mejora" documentado con notebooks publicos para GPUs y TPUs gratuitas de Kaggle. Los modelos de texto se distribuyen en un formato propio (`b1.json` con tokenizador y checksum, y `b1.bin` con los pesos), mientras que los de imagen y video usan ONNX.

## Especificaciones tecnicas

La ficha describe el repositorio en su conjunto; los valores concretos corresponden al modelo base de mayor tamano, `kani-2b-preview`, salvo que se indique otra cosa.

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible de forma detallada. Se indica que son modelos "from-scratch"; Otter 4.13 tiene 24 capas. No se especifica si es transformer denso, MoE u otra. |
| Parametros totales | 2,02 B (`kani-2b-preview`); 306 M (Otter 4.13); el resto de variantes de texto entre ~35 MB y 308 MB de peso |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible. Los modelos de texto se publican como `b1.bin`; `kani-2b-preview` en bfloat16; los de imagen/video en ONNX |
| Idiomas soportados | No disponible. Existe una variante especifica "Kani Multilingual 8" con chat en 8 idiomas, pero los idiomas no se enumeran |
| Licencia | Apache-2.0 (`LICENSE`); creditos de terceros en `NOTICE`; `multilingual-8-v1` con `NOTICE` y `LICENSING.md` propios |
| Formato de pesos | `safetensors` (bfloat16, solo `kani-2b-preview`); `b1.bin` + `b1.json` (texto y codigo); ONNX (imagen y video); `.glb` como salida (3D) |

## Arquitectura y entrenamiento

Kelus Corp. declara haber entrenado todos los modelos del repositorio desde pesos aleatorios. Algunos modelos posteriores continuan desde un modelo Kani anterior (por ejemplo, Cide 5.1 continua el modelo base de Otter 4.13 sobre codigo, Multilingual 8 continua Otter 4.12 y Video Bora 2 se cultiva a partir de Kani Pixels v4), pero ninguno parte de pesos preentrenados de otra compania. La generacion de imagenes y video utiliza un modelo de lenguaje congelado (Otter 4.13) para leer los prompts junto con las cabezas ONNX correspondientes.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF, DPO o similares. Si se mencionan los datasets de terceros en el archivo `NOTICE` y la existencia de codigo de entrenamiento, notebooks de Kaggle y pruebas (`kelus/standard_eval.py` y otros) en el repositorio de GitHub `KelusIDE/KelusModelB1`.

## Capacidades

- Generacion de texto y chat conversacional (familia Otter y Seal).
- Generacion de codigo (familia Cide, construida sobre el modelo base de Otter 4.13).
- Chat multilingue en 8 idiomas (variante piloto Kani Multilingual 8).
- Generacion de imagenes de 64 px a partir de texto (Kani Pixels v4, ONNX).
- Escalado de imagen en dos etapas hasta 1920x1080 (Kani Pixels Upscalers 1, ONNX).
- Generacion de clips de video de 2 segundos, 16 fotogramas a 64 px (Kani Video Bora 2, ONNX).
- Generacion de modelos 3D en formato `.glb` (Kani Shape 1 y Shape 2).
- Ejecucion en navegador mediante WebGPU y ONNX.
- Entrenamiento continuado y publicacion por terceros: el flujo permite anadir datos, entrenar con los notebooks publicos y volver a publicar en Hugging Face bajo Apache-2.0 manteniendo los creditos de `NOTICE`.
- No se mencionan tool calling, function calling, modo razonamiento, vision ni audio.

## Casos de uso

- Asistente de chat en la aplicacion web y de escritorio de Kani: Otter 4.13 (306 M, 24 capas, 308 MB) es el modelo por defecto del sitio y se ejecuta localmente en el dispositivo, sin enviar datos a un servidor.
- Autocompletado y ayuda de codigo en IDE: Cide 5.1 se usa como modelo de codigo por defecto del sitio y existe una variante de Otter (4.11) empleada por el Kelus IDE; al pesar 308 MB puede mantenerse cargado en la maquina del desarrollador.
- Despliegue en navegador con WebGPU/ONNX: los modelos de imagen y video (Pixels v4, Pixels Upscalers 1, Bora 2) se ejecutan en cliente mediante ONNX, adecuado para demos o utilidades que requieren privacidad y no quieren depender de GPU de servidor.
- Generacion rapida de miniaturas e imagenes pequenas: Pixels v4 produce imagenes de 64 px leyendo el prompt con Otter 4.13 congelado; util para bosquejos o placeholders.
- Escalado de imagenes a resolucion de video: Pixels Upscalers 1 lleva imagenes a 1920x1080 en dos etapas, aplicable en pipelines ligeros de postproduccion o previsualizacion.
- Creacion de clips cortos: Video Bora 2 genera clips de 2 segundos (16 fotogramas, 64 px) a partir de texto, util para pruebas de concepto o storyboards animados.
- Prototipado 3D: Shape 1 y Shape 2 generan archivos `.glb` de 20 MB por modelo, adecuados para iterar assets sencillos sin un pipeline 3D completo.
- Ajuste por comunidades educativas o linguisticas: el flujo documentado permite continuar un modelo Kani con datos propios usando las horas gratuitas de GPU y TPU de Kaggle, pensado para escuelas, clubes o comunidades de idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Como referencia de pesos: `kani-2b-preview` en bfloat16 ocupa 4,0 GB (mas KV-cache y overhead, no cuantificado en la informacion); Otter 4.13 y Cide 5.1 ocupan 308 MB en su formato `b1.bin`; Multilingual 8, 206 MB; Seal 3, 35 MB; modelos de imagen/video ONNX entre 56 MB y 206 MB; Shape, 20 MB.
- GPU recomendadas: no se enumeran modelos concretos. Los modelos de imagen/video se ejecutan en navegador con WebGPU; `kani-2b-preview` se indica como demasiado grande para el navegador y se distribuye para PyTorch.
- Encaje en GPU de consumo: no disponible de forma explicita; por tamano de pesos, los modelos de 35-308 MB son ligeros y `kani-2b-preview` (4 GB en bfloat16) requiere GPU con al menos ese margen de memoria.
- Opciones de despliegue: navegador con WebGPU y ONNX; PyTorch para `kani-2b-preview`; el formato propio `b1.bin`/`b1.json` con tokenizador y checksum integrados. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye modelos comparables ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Los propios autores describen estos modelos como "small experimental models" que cometen errores; recomiendan verificar cualquier resultado importante.
- No deben usarse para ayuda medica, legal o de crisis.
- El codigo generado puede ser incorrecto o inseguro; debe revisarse antes de ejecutarlo.
- No se documentan sesgos conocidos, longitud de contexto, idiomas exactos (salvo la mencion a 8 idiomas en la variante multilingue) ni riesgos de alucinacion mas alla del aviso general.
- El modelo de mayor tamano (`kani-2b-preview`) esta en vista previa y "aun en entrenamiento", por lo que su calidad puede cambiar.
- Licencia Apache-2.0 permite uso comercial, pero exige conservar los creditos de `NOTICE`; los datasets de terceros mantienen sus propios terminos y `multilingual-8-v1` tiene `NOTICE` y `LICENSING.md` adicionales que deben revisarse.
- El formato propietario `b1.bin`/`b1.json` limita la interoperabilidad con herramientas estandar de inferencia fuera del ecosistema Kani.
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta, sin pipeline declarada en Hugging Face: el soporte de la comunidad y la documentacion por modelo son limitados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/KelusInc/kani-models
- Sitio y demo: https://kani.kelus.org
- Codigo de entrenamiento, notebooks y tests: https://github.com/KelusIDE/KelusModelB1
