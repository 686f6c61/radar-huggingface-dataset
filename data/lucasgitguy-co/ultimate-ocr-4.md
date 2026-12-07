# Lucasgitguy-co/Ultimate-OCR-4

## Resumen

Ultimate-OCR-4 es un modelo especializado en reconocimiento optico de caracteres (OCR) y reconocimiento de escritura manuscrita (HTR, por sus siglas en ingles) desarrollado por Lucasgitguy-co. Se trata de un ajuste fino del modelo Ultimate-OCR-v3, que a su vez parte de la familia Qwen3.5, y esta orientado a la transcripcion literal de texto manuscrito y de campos de formularios impresos. El modelo resuelve el problema de leer escritura humana con fidelidad, incluyendo errores ortograficos del autor original, en lugar de normalizarlos o corregirlos.

El modelo tiene 852.985.920 parametros (aproximadamente 853 millones) y se distribuye bajo licencia Apache 2.0. Se entreno mediante un LoRA de rango 16 sobre las capas de lenguaje, fusionado posteriormente en los pesos, sobre un conjunto de 16.130 ejemplos que combina lineas manuscritas en ingles de IAM y GNHK con campos de formulario de FUNSD. El resultado es una mejora sustancial en la tasa de error de caracteres (CER) frente a su predecesor y frente a alternativas como TrOCR-large-handwritten o GLM-OCR.

Es relevante ahora porque demuestra que un modelo de menos de mil millones de parametros, ajustado de forma eficiente sobre un A10G, puede superar a baselines especializados en HTR en ingles, manteniendo la capacidad de lectura de formularios impresos. Ademas, se publican variantes en GGUF, MLX y OpenVINO, lo que facilita su despliegue en entornos muy diversos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), basado en Qwen3.5 con ajuste LoRA fusionado |
| Parametros totales | 852.985.920 (aproximadamente 853 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (incluye cuantizaciones dinamicas calibradas), MLX, OpenVINO |
| Idiomas soportados | no disponible (los datos de entrenamiento son en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (original), GGUF, MLX, OpenVINO |

## Arquitectura y entrenamiento

Ultimate-OCR-4 es un modelo image-text-to-text construido sobre la arquitectura de la familia Qwen3.5, con un pipeline de vision-lenguaje que procesa imagenes de lineas o campos y genera la transcripcion correspondiente. El ajuste se realizo mediante un LoRA de rango 16 aplicado exclusivamente a las capas de lenguaje, que posteriormente se fusiono en los pesos finales. El entrenamiento se ejecuto en una unica GPU Modal A10G.

El conjunto de entrenamiento consta de 16.130 ejemplos en una sola pasada: 6.430 lineas manuscritas en ingles del conjunto de entrenamiento de IAM, 5.918 lineas de paginas de entrenamiento de GNHK (notas manuscritas fotografiadas en condiciones reales) y 3.782 campos de formulario impresos de FUNSD, heredados de v3 para preservar la capacidad de lectura de formularios. El modelo aprende a copiar la ortografia del escritor, incluyendo errores, en lugar de normalizarla. No se menciona el uso de RLHF o DPO en la informacion disponible.

## Capacidades

- Transcripcion de lineas de escritura manuscrita en ingles con fidelidad literal, incluyendo errores ortograficos del autor.
- Lectura de campos de formularios impresos (FUNSD) manteniendo la capacidad heredada de v3.
- Generacion de texto condicionada por imagen (image-text-to-text) mediante decodificacion greedy.
- Deteccion de lineas (Mirage line boxes) en paginas completas cuando se usa el backend con `--json`, requiriendo rapidfuzz, huggingface_hub y cactus-compute 4.2.0.
- Variante separada Ultimate-OCR-4-Autocorrect que devuelve el texto con ortografia y gramatica corregidas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; los datos de evaluacion y entrenamiento son en ingles.
- Capacidades especiales: modo de lectura literal (sin correccion), backend transformers y backend con deteccion de lineas.

## Casos de uso

- Digitalizacion de archivos manuscritos historicos: el modelo transcribe lineas de escritura manuscrita en ingles con un CER del 2,63% en IAM, lo que lo hace adecuado para proyectos de preservacion documental donde se requiere fidelidad al original, incluidos errores del escribiente.
- Procesamiento de notas de campo fotografiadas: gracias a su entrenamiento con GNHK (CER del 6,07% en el conjunto de test), puede leer notas manuscritas capturadas con camara en condiciones no controladas, como las de inspecciones o trabajo de campo.
- Extraccion de datos de formularios: mantiene la lectura de campos impresos de FUNSD con un CER del 3,49%, util para pipelines de captura de datos de formularios escaneados.
- Revision forense o pericial de documentos: al copiar literalmente la ortografia del autor, permite comparar transcripciones con el original sin que el modelo "corrija" inadvertidamente el texto.
- Generacion de transcripciones corregidas: usando la variante Ultimate-OCR-4-Autocorrect, se puede obtener una version con ortografia y gramatica normalizadas para publicacion o indexacion.
- Despliegue en entornos con recursos limitados: con aproximadamente 853 M de parametros y variantes GGUF, MLX y OpenVINO, puede ejecutarse en hardware de consumo o en dispositivos Apple Silicon para tareas de OCR en local.
- Integracion en pipelines de digitalizacion masiva: la deteccion de lineas en paginas completas mediante el backend con `--json` permite segmentar y transcribir documentos de varias lineas de forma automatizada.

## Benchmarks y rendimiento

Los resultados publicados miden la tasa de error de caracteres (CER, sensible a mayusculas, tras normalizacion de espacios) con decodificacion greedy, todos los modelos en el mismo entorno (Transformers 5.25.0). Menor es mejor.

| Modelo | IAM test, 1.000 lineas | GNHK test, 600 lineas | FUNSD test, 200 campos |
|---|---:|---:|---:|
| TrOCR-large-handwritten | 5,87% | 19,84% | no disponible |
| GLM-OCR | 4,24% | 9,02% | 4,37% |
| Ultimate-OCR-v2 | no disponible | no disponible | 3,79% |
| Ultimate-OCR-v3 | 3,89% | 7,69% | 3,71% |
| Ultimate-OCR-4 | 2,63% | 6,07% | 3,49% |

La coincidencia exacta de linea pasa del 46,9% al 63,2% en IAM y del 40,8% al 49,5% en GNHK. En comparacion linea a linea con v3, Ultimate-OCR-4 mejora en 311 lineas de IAM y empeora en 67, mejora en 171 lineas de GNHK y empeora en 63, y mejora en 18 campos de FUNSD y empeora en 9. La puerta de liberacion se fijo antes del entrenamiento: CER inferior a v3 en IAM y GNHK, y CER de FUNSD como maximo 0,30 puntos por encima del de v3. Las tres condiciones se cumplieron.

Nota metodologica: los conjuntos de test de IAM y GNHK no son directamente comparables con benchmarks publicados, ya que se reconstruyeron las referencias a forma escrita y se aplicaron mascaras y filtros especificos. Los numeros cubren unicamente transcripcion de lineas y campos en ingles; no se midieron paginas completas, orden de lectura, tablas ni otros idiomas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con aproximadamente 853 M de parametros, en precision completa (fp16/bf16) el modelo ocupa del orden de 1,7 GB de pesos, y las cuantizaciones GGUF reducen sustancialmente ese requisito.
- GPU recomendadas: el autor entreno en una Modal A10G; para inferencia es suficiente una GPU con al menos unos pocos GB de VRAM, aunque no se especifican minimos oficiales.
- Cabe en GPU de consumo: si, dado el tamano del modelo y la disponibilidad de variantes GGUF, MLX y OpenVINO; no se detallan modelos concretos de GPU de consumo.
- Opciones de despliegue: backend Transformers (con torch, torchvision, transformers y pillow), backend con deteccion de lineas Mirage (requiere rapidfuzz, huggingface_hub y cactus-compute 4.2.0), variantes GGUF para llama.cpp/Ollama, MLX para Apple Silicon y OpenVINO para inferencia optimizada en Intel.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER IAM | CER GNHK | CER FUNSD | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Ultimate-OCR-4 | ~853 M | no disponible | 2,63% | 6,07% | 3,49% | Apache 2.0 | HF (safetensors, GGUF, MLX, OpenVINO) |
| Ultimate-OCR-v3 | no disponible | no disponible | 3,89% | 7,69% | 3,71% | Apache 2.0 | HF |
| GLM-OCR | no disponible | no disponible | 4,24% | 9,02% | 4,37% | no disponible | HF |
| TrOCR-large-handwritten | no disponible | no disponible | 5,87% | 19,84% | no disponible | MIT (segun el autor) | HF |

Ultimate-OCR-4 supera a los tres comparables en CER en los conjuntos medidos. Frente a TrOCR-large-handwritten la mejora es especialmente marcada en GNHK (6,07% frente a 19,84%). Frente a GLM-OCR la ventaja es menor pero consistente en las tres tareas. La comparacion con v3 muestra una mejora moderada pero validada con la puerta de liberacion predefinida.

## Limitaciones y advertencias

- El modelo esta entrenado y evaluado unicamente en ingles; no se midieron otros idiomas ni se declaran idiomas soportados.
- No se evaluaron paginas completas, orden de lectura ni tablas; los numeros cubren solo lineas y campos.
- Sigue cometiendo errores de lectura en escrituras dificiles; el autor cita ejemplos como "2 find e-book ever & read" en lugar de "I find e-books easier to read".
- Copia literalmente los errores ortograficos del autor, lo que puede no ser deseable en todos los flujos; para ello existe la variante Autocorrect.
- Riesgo de alucinacion: no se documenta explicitamente, pero al ser un modelo generativo de texto condicionado por imagen existe riesgo de generar texto no presente en la imagen, especialmente en entradas de baja calidad.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: el modelo es Apache 2.0, pero los datos de entrenamiento incluyen IAM, cuya licencia de FKI es solo para investigacion no comercial (la etiqueta MIT del espejo Teklia cubre el reempaquetado, no los datos). Aunque los datos no se redistribuyen, el uso comercial del modelo derivado debe evaluarse con cautela.
- Los conjuntos de test de IAM y GNHK no son comparables con benchmarks publicados debido a la reconstruccion de referencias y los filtros aplicados.
- Las filas de IAM no se incluyen en `predictions.json` por las restricciones de la licencia de IAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4
- Modelo base v3: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-v3
- Variante GGUF: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4-GGUF
- Variante MLX: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4-MLX
- Variante OpenVINO: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4-OpenVINO
- Variante Autocorrect: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4-Autocorrect
- Codigo, scripts de entrenamiento y evaluacion: https://github.com/Gitguy268/ultimate-ocr-v4
- Herramienta de calibracion: https://github.com/Gitguy268/lvw-calibrate
- TrOCR-large-handwritten: https://huggingface.co/microsoft/trocr-large-handwritten
- GLM-OCR: https://huggingface.co/zai-org/GLM-OCR
