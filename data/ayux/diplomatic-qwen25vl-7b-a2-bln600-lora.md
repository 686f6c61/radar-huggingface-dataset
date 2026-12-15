# ayuX/diplomatic-qwen25vl-7b-a2-bln600-lora

## Resumen

`ayuX/diplomatic-qwen25vl-7b-a2-bln600-lora` es un adaptador LoRA entrenado por el usuario ayuX sobre el modelo vision-language `Qwen/Qwen2.5-VL-7B-Instruct`. Su propósito es la corrección post-OCR de documentos históricos en formato imagen, preservando la ortografía diplomática original (grafías históricas, puntuación, diacríticos y estructura física de líneas) en lugar de normalizar el texto. Forma parte del proyecto `hiroshi75/diplomatic` y se entrenó específicamente sobre el conjunto de datos BLN600 (`pykale/bln600-img-patch`).

El adaptador se entrenó con el codificador visual congelado (visión fija) durante 266 pasos (una época sobre 8.507 fragmentos de entrenamiento, batch efectivo 32), con una configuración LoRA de rango 8, alpha 16 y dropout 0,05 en precisión BF16. En la evaluación verificada sobre BLN600 alcanza una tasa de error de caracteres (CER) post-corrección del 0,38 % en el conjunto de test bloqueado frente al 7,05 % del OCR bruto, lo que supone una reducción del 94,59 %.

Es relevante ahora porque demuestra que un adaptador LoRA ligero (el repositorio ocupa 0,1 GB) puede convertir un VLM generalista de 7B en una herramienta especializada de corrección post-OCR para patrimonio documental, con métricas verificadas y un contrato JSON reproducible para alineación de grafemas y aplicación de ediciones sobre la página.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen2.5-VL-7B-Instruct (transformer vision-language) |
| Parametros totales | No disponible (adaptador LoRA: r=8, alpha=16, dropout=0,05; el modelo base tiene 7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible (adaptador entrenado en BF16 no cuantizado) |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0-adapter-nc-data (adaptador Apache-2.0; datos de entrenamiento CC-BY-NC-ND-4.0) |
| Formato de pesos | safetensors (PEFT/LoRA), librería `peft` |
| Modelo base | Qwen/Qwen2.5-VL-7B-Instruct @ cc594898137f460bfe9f0759e9844b3ce807cfb5 |
| Dataset de entrenamiento | pykale/bln600-img-patch (revisión 72944d6472bd37f5b87d0e131761c0cb6c774d31) |
| Pasos de entrenamiento | 266 (1 época, 8.507 fragmentos, eff_bs=32) |
| Tamaño del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen2.5-VL-7B-Instruct`, un modelo vision-language de la familia Qwen2.5-VL con codificador visual y decoder de lenguaje. La configuración LoRA emplea rango 8, alpha 16 y dropout 0,05, entrenada en BF16 sin cuantizar sobre Apple M5 Ultra con backend MPS. El entrenamiento se realizó con el codificador visual congelado (visión fija), de modo que el adaptador ajusta únicamente las capas de proyección/atención textuales para la tarea de corrección post-OCR informada por imagen.

El entrenamiento consistió en 266 pasos (una época) sobre 8.507 fragmentos de entrenamiento de BLN600 con batch efectivo 32, completándose en 29,7 minutos (6,659 s/paso) en Mac Studio M5 Ultra MPS. La configuración empleada (`a2_qwen25vl_7b_freeze_img_mac.yaml`) está incluida en el repositorio. El proyecto proporciona además un contrato JSON diplomático con funciones `align_graphemes` y `apply_edits_to_page`, y una suite de evaluación reproducible.

## Capacidades

- Corrección post-OCR informada por imagen: el modelo recibe un fragmento de imagen de línea y un texto OCR ruidoso, y devuelve el texto corregido.
- Preservación de ortografía diplomática: mantiene grafías históricas, puntuación, diacríticos y mayúsculas originales sin normalización NFKC.
- Preservación de la estructura física de líneas del documento.
- Procesamiento vision-language: entrada multimodal (imagen + texto) mediante plantilla de chat de Qwen2.5-VL.
- Generación determinista configurable (`do_sample=False` en el ejemplo de uso).
- Integración con `transformers` (`AutoModelForImageTextToText`, `AutoProcessor`) y `peft` (`PeftModel`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni otros modos especiales en la información disponible.

## Casos de uso

- Digitalización de prensa histórica: el modelo corrige el texto OCR de fragmentos de línea usando la imagen del documento como referencia, reduciendo el CER del 7,05 % al 0,38 % en el conjunto de test de BLN600, lo que permite generar transcripciones utilizables en hemerotecas digitales sin normalizar la ortografía original.
- Edición diplomática de manuscritos y documentos de archivo: al preservar grafías históricas (97,5 % de preservación de ortografía histórica en test), es adecuado para proyectos de transcripción que exigen fidelidad paleográfica en lugar de texto modernizado.
- Revisión de OCR en pipelines de patrimonio documental: puede insertarse como etapa de post-procesado tras un motor OCR (Tesseract, etc.) para corregir errores sistemáticos de reconocimiento de caracteres en documentos escaneados.
- Control de calidad de líneas limpias: con una tasa de corrupción de líneas limpias del 2,78 % en test, el modelo puede usarse para verificar y sanear transcripciones existentes sin degradar el texto ya correcto.
- Investigación filológica y lingüística histórica: la preservación de mayúsculas, puntuación y diacríticos permite construir corpus de estudio con fidelidad ortográfica para análisis de evolución del idioma.
- Integración en flujos de trabajo con contrato JSON: el proyecto incluye `align_graphemes` y `apply_edits_to_page`, lo que facilita aplicar las ediciones del modelo de forma programática y auditable sobre páginas completas.
- Consenso entre modelos de distinta familia: la model card lo señala como socio ideal de consenso con `Qwen3-VL-8B` para validación cruzada de correcciones post-OCR.

## Benchmarks y rendimiento

Resultados verificados en BLN600 (métricas sobre clústeres de grafemas extendidos `\X`, sin normalización NFKC):

| Split | N (artículos) | CER OCR bruto | CER post-corrección (reducción) | Reducción WER | Exact Match | Línea limpia corrupta | Ortografía histórica preservada | Velocidad (MPS bs=8) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `val` | 1280 (60) | 6,68 % | 0,54 % (+91,88 %) | +90,48 % | 75,1 % | 3,17 % | 34/35 (97,1 %) | 3,84 l/s |
| `test` (bloqueado) | 2379 (120) | 7,05 % | 0,38 % (+94,59 %) | +92,36 % | 76,6 % | 2,78 % | 77/79 (97,5 %) | 3,90 l/s |

No se han publicado en la información disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) para este adaptador.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,1 GB; el requisito principal es cargar el modelo base `Qwen2.5-VL-7B-Instruct` en BF16 (aproximadamente 14-16 GB de memoria para los pesos en BF16, más overhead de activaciones y del codificador visual).
- GPU recomendadas: no se especifican en la información proporcionada. El entrenamiento y la evaluación se realizaron sobre Apple M5 Ultra con backend MPS (Mac Studio), con una velocidad de 3,90 líneas/segundo en `bs=8` en test.
- En GPU consumer: no disponible en la información proporcionada; el modelo base de 7B en BF16 requiere más VRAM de la que suelen ofrecer las GPU consumer de gama media, aunque no se documenta una estimación concreta.
- Opciones de despliegue: el ejemplo de uso emplea `transformers` (`AutoModelForImageTextToText`, `AutoProcessor`) y `peft` (`PeftModel`), con backend MPS. No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: 3,84 líneas/s en val y 3,90 líneas/s en test con MPS y `bs=8`; tiempo de entrenamiento de 6,659 s/paso.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `ayuX/diplomatic-qwen25vl-7b-a2-bln600-lora` | LoRA sobre base 7B | No disponible | apache-2.0-adapter-nc-data | Hugging Face (0 descargas) | Adaptador especializado en post-OCR diplomático; CER test 0,38 % |
| `Qwen/Qwen2.5-VL-7B-Instruct` | 7B | No disponible | Apache-2.0 | Hugging Face | Modelo base generalista sin ajuste post-OCR; no se reportan métricas BLN600 |
| `Qwen3-VL-8B` | 8B | No disponible | No disponible | No disponible | Citado en la model card como socio de consenso entre familias; sin métricas comparativas en la información disponible |
| Otros adaptadores del proyecto `hiroshi75/diplomatic` | No disponible | No disponible | No disponible | GitHub del proyecto | La model card menciona este adaptador como el mejor modelo Track 1 de Qwen2.5-VL-7B con visión congelada |

No se dispone de datos comparativos de benchmarks entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Licencia de datos restrictiva: aunque el adaptador se publica bajo Apache-2.0, los datos de entrenamiento BLN600 (`pykale/bln600-img-patch`) están bajo CC-BY-NC-ND-4.0 (no comercial, sin obras derivadas). Los usuarios posteriores deben respetar los términos del conjunto de datos original, lo que limita el uso comercial del adaptador entrenado con esos datos.
- Sesgo de dominio: el adaptador está especializado en documentos históricos de BLN600; su rendimiento fuera de ese dominio (OCR moderno, otros idiomas, otras tipografías) no está documentado.
- Riesgo de alucinación: como modelo generativo vision-language, puede introducir ediciones incorrectas sobre texto ya correcto; la tasa de corrupción de líneas limpias es del 2,78 % en test, por lo que requiere validación en producción.
- Idiomas soportados no disponibles: no se documenta qué idiomas cubre el adaptador ni el modelo base en esta ficha.
- Longitud de contexto no disponible: no se especifica la ventana de contexto efectiva del adaptador ni del modelo base en la información proporcionada.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en producción ni de validación comunitaria independiente.
- El codificador visual está congelado durante el entrenamiento, lo que puede limitar la adaptación a dominios visuales muy distintos de BLN600.
- No se documentan opciones de cuantización ni de despliegue en servidores de inferencia (vLLM, TGI, llama.cpp) para este adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/ayuX/diplomatic-qwen25vl-7b-a2-bln600-lora
- Repositorio GitHub del proyecto: https://github.com/hiroshi75/diplomatic
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/pykale/bln600-img-patch
