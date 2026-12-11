# CK0607/terminal-wrench-qwen

## Resumen

terminal-wrench-qwen es un ajuste fino (fine-tune) del checkpoint Qwen/Qwen3.5-4B, publicado por el usuario CK0607 en Hugging Face. El modelo está especializado en extracción de JSON estructurado sujeto a un esquema (schema-constrained structured JSON extraction), es decir, generar salidas JSON válidas y fieles a un esquema predefinido a partir de texto, documentos con OCR, imágenes y transcripciones de audio. Según la model card, se trata de un checkpoint concreto del entrenamiento (`S4-R9-q4b-r9d`) en precisión completa bf16, con la clase `Qwen3_5ForConditionalGeneration`.

El modelo parte de una arquitectura Qwen 3.5 de aproximadamente 4.539 millones de parámetros (4,54 mil millones) según los pesos safetensors del repositorio, que ocupa 9,1 GB. La model card menciona además un codificador de visión de unos 0,46 mil millones de parámetros (0,92 GB en VRAM), lo que confirma que el modelo base es multimodal image-text-to-text aunque el ajuste se centre en la extracción estructurada.

Su relevancia práctica radica en el caso de uso: convertir documentos, OCR, audio y textos largos en JSON conforme a un esquema, con una tasa de éxito de parseo JSON del 99,77 % reportada por el autor. Es un modelo de nicho, sin descargas ni likes en el momento de la consulta, y con licencia e idiomas no especificados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de la familia Qwen 3.5 (`Qwen3_5ForConditionalGeneration`), con codificador de visión |
| Parametros totales | 4.539.265.536 (4,54 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; pesos publicados en bf16 (safetensors) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un fine-tune del checkpoint Qwen/Qwen3.5-4B, con la arquitectura `Qwen3_5ForConditionalGeneration`, que combina un modelo de lenguaje de unos 4,54 mil millones de parámetros con un codificador de visión de aproximadamente 0,46 mil millones de parámetros. El autor indica que el checkpoint publicado corresponde a la iteración `S4-R9-q4b-r9d` en bf16 completo. La model card no detalla la composición del dataset de entrenamiento, el número de tokens utilizados, ni si se aplicaron técnicas de RLHF o DPO.

La innovación principal declarada es la especialización en salidas estructuradas: el modelo está optimizado para generar JSON que respete un esquema, incluyendo la fidelidad de los valores extraídos (Value Token F1 / Faithfulness). El autor recomienda decodificación greedy (`temperature=0.0`) y desactivar el modo de razonamiento (`enable_thinking=False`) en la plantilla de chat. Para servir en vLLM con entradas de solo texto, OCR o transcripciones, sugiere la opción `--language-model-only`, que evita cargar el codificador de visión no utilizado y ahorra unos 0,92 GB de VRAM sin pérdida de precisión según sus pruebas.

## Capacidades

- Extracción de JSON estructurado sujeto a esquema a partir de texto plano.
- Extracción desde documentos procesados con OCR e imágenes (image-text-to-text).
- Extracción desde transcripciones de audio (según la model card, con rendimiento notablemente inferior).
- Procesamiento de documentos largos con múltiples campos.
- Generación de texto y conversación (pipeline text-generation, tag conversational).
- Salidas estructuradas (structured-output) y extracción JSON (json-extraction).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Modo de razonamiento configurable mediante la plantilla de chat (etiquetas think), desaconsejado por el autor para esta tarea.
- Soporte de tool calling / function calling: no disponible en la información.
- Capacidades multilingües: no disponible en la información.

## Casos de uso

- Extracción de datos de facturas y albaranes: el modelo recibe el texto OCR de un documento y devuelve un JSON con campos como emisor, CIF, fecha, base imponible e IVA, ajustándose al esquema definido por la aplicación.
- Procesamiento de formularios escaneados: a partir de la imagen o del OCR, se extraen campos estructurados para volcarlos directamente en una base de datos o ERP, aprovechando la capacidad image-text-to-text del modelo base.
- Digitalización de contratos y documentos legales multi-campo: el modelo maneja documentos largos con muchos campos y genera un JSON con partes, fechas, cláusulas y cuantías, con una fidelidad de valores reportada del 89,31 % (Value Token F1).
- Enriquecimiento de tickets de soporte: convertir correos o mensajes de texto libre en JSON con categoría, prioridad, producto y descripción, para alimentar sistemas de ticketing automatizados.
- Extracción de entidades de transcripciones: aunque el rendimiento en audio es bajo (19,41 % en el split de audio), puede usarse en pipelines donde la transcripción ya viene de un ASR externo y el modelo solo estructura el texto.
- Integración en pipelines de datos con vLLM: servir el modelo con `--language-model-only` para tareas de solo texto y ahorrar VRAM, con decodificación greedy para maximizar la estabilidad del JSON generado.
- Validación y normalización de registros: dado un esquema fijo, el modelo puede reformatear registros desestructurados en JSON canónico con una tasa de parseo del 99,77 %, reduciendo errores en etapas posteriores.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card:

| Benchmark / split | Resultado |
|---|---:|
| StructOutputBench (ponderado, 5.324) | 83,87 % |
| StructOutputBench (sin ponderar, 1.840) | 82,92 % |
| Texto (`val-clean`, n=1.679) | 86,03 % |
| OCR de imagen (`image-holdout`, n=104) | 67,55 % |
| Transcripción de audio (`audio-holdout`, n=57) | 19,41 % |
| Value Token F1 / Faithfulness (5.324 ponderado) | 89,31 % |
| Éxito de parseo JSON (5.324 ponderado) | 99,77 % |
| `doc-eval-v3` (n=158) | 68,39 % |
| `lxb-sliced` (n=97) | 59,29 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: alrededor de 9 GB solo para los pesos (4,54 mil millones de parámetros), más overhead de activaciones y caché KV; el repositorio ocupa 9,1 GB.
- VRAM con `--language-model-only` en vLLM: se ahorran aproximadamente 0,92 GB al no cargar el codificador de visión.
- GPU recomendadas: no especificadas por el autor. Por tamaño, encaja en GPUs con 16 GB o más (RTX 4090, A10, L4 con cuantización) y en A100/H100 para mayor throughput.
- ¿Cabe en GPU de consumo? Sí, en bf16 cabe en una RTX 4090 de 24 GB; en GPUs de 16 GB requeriría cuantización, cuyos formatos no están documentados en la información disponible.
- Opciones de despliegue: transformers (librería declarada) y vLLM (el autor menciona la opción `--language-model-only`). No se confirman llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| terminal-wrench-qwen | 4,54 mil millones | no disponible | Extracción JSON estructurada | no disponible | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-4B (base) | ~4,54 mil millones | no disponible | Modelo general multimodal | no disponible | Hugging Face |
| Otros fine-tunes de extracción JSON | no disponible | no disponible | Extracción estructurada | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con alternativas en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento muy bajo en transcripciones de audio (19,41 %), por lo que no es adecuado como extractor principal sobre audio sin un ASR previo fiable.
- Rendimiento moderado en OCR de imagen (67,55 %) y en `doc-eval-v3` (68,39 %) y `lxb-sliced` (59,29 %), lo que indica margen de error en documentos reales.
- Riesgo de alucinación en valores extraídos: aunque el Value Token F1 es del 89,31 %, un 10 % de valores pueden ser incorrectos; conviene validar contra el esquema y contra fuentes.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingüe.
- Longitud de contexto no disponible; el rendimiento en documentos largos no está cuantificado más allá de los splits reportados.
- Modelo con 0 descargas y 0 likes: poca validación comunitaria y sin garantías de mantenimiento.
- El autor recomienda greedy y `enable_thinking=False`; usar otras configuraciones puede degradar la calidad del JSON.
- No hay información sobre sesgos conocidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CK0607/terminal-wrench-qwen
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
