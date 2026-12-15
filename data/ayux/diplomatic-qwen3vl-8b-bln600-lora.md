# ayuX/diplomatic-qwen3vl-8b-bln600-lora

## Resumen

El modelo `ayuX/diplomatic-qwen3vl-8b-bln600-lora` es un adaptador LoRA de tipo PEFT entrenado sobre el modelo base multimodal `Qwen/Qwen3-VL-8B-Instruct`. Lo desarrolla el usuario ayuX como parte del proyecto `hiroshi75/diplomatic` y está orientado a una tarea muy concreta: la corrección post-OCR de textos históricos con información visual, preservando la ortografía diplomática (grafías históricas, puntuación original, diacríticos) y la estructura física de líneas del documento.

El adaptador se ha entrenado sobre el conjunto de datos BLN600 (`pykale/bln600-img-patch`), compuesto por fragmentos de línea de documentos históricos británicos con su imagen asociada y su transcripción OCR ruidosa. El modelo recibe conjuntamente la imagen del fragmento de línea y el texto OCR, y devuelve una transcripción corregida que respeta las convenciones diplomáticas del original. Es relevante porque demuestra que un adaptador LoRA de rango bajo (r=8) puede reducir el error de carácter del OCR bruto del 7,05 % al 0,39 % en el conjunto de test bloqueado, con una preservación del 98,7 % de las grafías históricas.

Al tratarse de un adaptador LoRA y no de un modelo completo, su huella en disco es de aproximadamente 0,1 GB y requiere cargar el modelo base Qwen3-VL-8B-Instruct para su uso. La licencia es mixta: los pesos del adaptador y el código se publican bajo Apache-2.0, pero los datos de entrenamiento BLN600 están bajo CC-BY-NC-ND-4.0, lo que restringe el uso comercial derivado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal Qwen3-VL-8B-Instruct (vision-language model) |
| Parametros totales | No disponible (adaptador LoRA r=8, alpha=16, dropout=0,05; el modelo base tiene 8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-VL-8B-Instruct) |
| Tipos de cuantizacion | No disponible (el adaptador se entrenó en BF16 no cuantizado; no se documentan cuantizaciones del adaptador) |
| Idiomas soportados | No disponibles (el conjunto de datos BLN600 contiene documentos históricos británicos en inglés) |
| Licencia | apache-2.0-adapter-nc-data (Apache-2.0 para pesos del adaptador y codigo; datos de entrenamiento bajo CC-BY-NC-ND-4.0) |
| Formato de pesos | safetensors (PEFT) |

## Arquitectura y entrenamiento

El adaptador se construye sobre `Qwen/Qwen3-VL-8B-Instruct` (commit `0c351dd01ed87e9c1b53cbc748cba10e6187ff3b`), un modelo de lenguaje y visión de 8.000 millones de parámetros. Se trata de un LoRA con rango 8, alpha 16 y dropout 0,05, entrenado en precisión BF16 no cuantizada sobre Apple M5 Ultra con MPS. El entrenamiento duró 266 pasos (1 época) sobre 8.507 fragmentos de entrenamiento de BLN600 con tamaño de lote efectivo 32, y requirió 26,3 minutos (5,921 s/paso). La configuración utilizada (`a_plus_qwen3vl_8b_mac.yaml`) se incluye en el repositorio.

La innovación técnica principal es el enfoque de corrección post-OCR informada por imagen: el modelo no corrige el texto OCR de forma aislada, sino que consulta la imagen del fragmento de línea para resolver ambigüedades tipográficas y de grafía. La evaluación se realiza sobre clústeres de grafemas extendidos (`\X`) sin normalización NFKC, lo que preserva mayúsculas, puntuación, diacríticos y ortografía histórica británica. El proyecto incluye un contrato JSON diplomático con funciones `align_graphemes` y `apply_edits_to_page` para aplicar las ediciones de forma reproducible.

## Capacidades

- Corrección post-OCR de textos históricos con información visual de la imagen del fragmento de línea.
- Transcripción diplomática: preserva grafías históricas, puntuación original, diacríticos y estructura física de líneas.
- Procesamiento multimodal: recibe imagen y texto OCR conjuntamente y genera texto corregido.
- Generación de texto condicionada a imagen mediante el modelo base Qwen3-VL-8B-Instruct.
- Alineación a nivel de grafema y aplicación de ediciones a la página completa mediante el contrato JSON del proyecto.
- No se documenta soporte de tool calling, agentes, modo de razonamiento explícito ni capacidades de audio en la información proporcionada.
- Capacidades multilingües: no disponibles; el entrenamiento se ha realizado sobre documentos históricos británicos en inglés.

## Casos de uso

- Digitalización de archivos históricos: el modelo permite corregir transcripciones OCR ruidosas de documentos británicos antiguos consultando la imagen de cada línea, reduciendo el error de carácter del 7,05 % al 0,39 % en el conjunto de test, lo que lo hace adecuado para proyectos de humanidades digitales que requieren fidelidad diplomática.
- Edición crítica de fuentes primarias: investigadores que necesitan transcripciones que respeten grafías históricas (por ejemplo, ortografía británica del siglo XVIII o XIX) pueden usar el adaptador para preservar el 98,7 % de las grafías originales sin normalizar el texto.
- Reconstrucción de líneas en páginas escaneadas: gracias a la preservación de la estructura física de líneas, el adaptador sirve para pipelines que segmentan páginas en fragmentos de línea y necesitan mantener la correspondencia entre imagen y texto corregido.
- Integración en pipelines de OCR de archivos: el adaptador se puede cargar con PEFT sobre Qwen3-VL-8B-Instruct y encadenar tras un motor OCR (por ejemplo, Tesseract o similar) para una segunda pasada de corrección informada por imagen.
- Evaluación reproducible de sistemas de corrección post-OCR: el proyecto incluye un contrato JSON diplomático (`align_graphemes` / `apply_edits_to_page`) y un conjunto de evaluación bloqueado de 2.379 artículos (120 documentos), útil para comparar métodos de corrección.
- Prototipado en hardware Apple Silicon: el entrenamiento y la inferencia se han validado en Apple M5 Ultra con MPS (≈4 líneas por segundo con lote 8), lo que permite desarrollar y evaluar el adaptador en estaciones de trabajo Mac sin GPU dedicada.
- Corrección de fragmentos con ambigüedad tipográfica: al condicionar la corrección a la imagen, el modelo puede resolver confusiones entre caracteres similares (por ejemplo, `c`/`e`, `u`/`n` o ligaduras históricas) que un corrector puramente textual no detectaría.

## Benchmarks y rendimiento

Los resultados publicados en la model card se han calculado sobre clústeres de grafemas extendidos (`\X`) sin normalización NFKC, preservando mayúsculas, puntuación, diacríticos y ortografía histórica británica.

| Split | N (articulos) | CER OCR bruto | CER post-correccion (reduccion) | Reduccion WER | Exact Match | Corrupcion de lineas limpias | Ortografia historica preservada | Velocidad (MPS, bs=8) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `val` | 1280 (60) | 6,68 % | 0,56 % (+91,60 %) | +90,99 % | 76,6 % | 1,59 % | 35/35 (100,0 %) | 3,97 l/s |
| `test` (bloqueado) | 2379 (120) | 7,05 % | 0,39 % (+94,41 %) | +92,54 % | 77,6 % | 1,23 % | 78/79 (98,7 %) | 4,08 l/s |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible; el adaptador está especializado en corrección post-OCR y no se evalúa en tareas generales.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA ocupa aproximadamente 0,1 GB en disco; el modelo base Qwen3-VL-8B-Instruct en BF16 requiere del orden de 16 GB de memoria, aunque no se proporciona una cifra oficial en la información disponible.
- GPU recomendadas: no se especifican en la información proporcionada. El entrenamiento y la evaluación se realizaron en Apple M5 Ultra con MPS.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; un modelo de 8B en BF16 normalmente requiere GPUs de gama alta (por ejemplo, RTX 4090 de 24 GB) o cuantización para caber en GPUs de menor memoria, pero este dato no está documentado para este adaptador.
- Opciones de despliegue: el ejemplo de uso de la model card emplea `transformers` (`AutoModelForImageTextToText`, `AutoProcessor`) junto con `peft` (`PeftModel`). No se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: en Apple M5 Ultra con MPS y lote 8 se reportan 3,97 líneas/s en `val` y 4,08 líneas/s en `test`. No hay datos de latencia en GPU.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. El adaptador está especializado en corrección post-OCR diplomática sobre documentos históricos británicos y no se han documentado alternativas directas en la model card ni en los datos de la búsqueda web. Por tanto, la comparativa se indica como no disponible.

## Limitaciones y advertencias

- Licencia restringida para uso comercial: aunque los pesos del adaptador y el código se publican bajo Apache-2.0, los datos de entrenamiento BLN600 (`pykale/bln600-img-patch`, revisión `72944d6472bd37f5b87d0e131761c0cb6c774d31`) están bajo CC-BY-NC-ND-4.0 (no comercial, sin obras derivadas). Los usuarios aguas abajo deben respetar los términos del conjunto de datos original.
- Dominio muy específico: el adaptador está entrenado exclusivamente sobre documentos históricos británicos; su rendimiento fuera de ese dominio (otros idiomas, documentos modernos, otras tradiciones ortográficas) no está documentado.
- Dependencia del modelo base: no es un modelo autónomo; requiere cargar `Qwen/Qwen3-VL-8B-Instruct` y aplicar el adaptador con PEFT, lo que implica los requisitos de memoria y licencia del modelo base.
- Riesgo de alucinación: no se documenta una evaluación específica de alucinación; en tareas de transcripción, el modelo podría introducir caracteres no presentes en la imagen si la calidad de la imagen es baja.
- Corrupción de líneas limpias: aunque baja (1,59 % en `val` y 1,23 % en `test`), el modelo puede modificar líneas que ya eran correctas, lo que requiere revisión humana en flujos de producción sensibles.
- Cobertura de ortografía histórica: se preserva el 100 % en `val` (35/35) pero el 98,7 % en `test` (78/79), por lo que existe un caso de fallo documentado en el conjunto de test.
- Idiomas soportados no documentados: la model card no declara una lista de idiomas; el entrenamiento se ha realizado sobre documentos en inglés histórico.
- Longitud de contexto no documentada: no se especifica en la información proporcionada; depende del modelo base Qwen3-VL-8B-Instruct.
- Sin benchmarks generales: no hay resultados en MMLU, HumanEval, GSM8K ni otras tareas estándar, por lo que no se puede evaluar el rendimiento general del adaptador fuera de la corrección post-OCR.

## Enlaces

- Hugging Face: https://huggingface.co/ayuX/diplomatic-qwen3vl-8b-bln600-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Repositorio del proyecto: https://github.com/hiroshi75/diplomatic
- Conjunto de datos BLN600: https://huggingface.co/datasets/pykale/bln600-img-patch
