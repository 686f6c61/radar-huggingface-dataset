# DavidHstar/mt_slm_doc_extract-4b-general

## Resumen

`mt_slm_doc_extract-4b-general` es un modelo ajustado (fine-tune) a partir de `Qwen/Qwen3.5-4B`, publicado por el usuario DavidHstar en Hugging Face el 29 de diciembre de 2026. Su objetivo es concreto: dado un documento de una sola página en formato imagen-texto, rellenar un JSON Schema y proporcionar una caja (bounding box) para cada valor extraído, lo que lo sitúa en el ámbito de la extracción estructurada de información documental con grounding espacial.

El modelo hereda la arquitectura y las capacidades multimodales de la familia Qwen3.5 y se distribuye bajo licencia Apache 2.0. Cuenta con 4.659.865.088 parámetros según los metadatos del Hub (tamaño de repo de 9,3 GB en safetensors) y el pipeline declarado es `image-text-to-text`. Es relevante por su nicho: en lugar de generar texto libre, obliga al modelo a producir una salida JSON alineada con un esquema y con evidencia visual localizada, algo útil para pipelines de digitalización de facturas, formularios y expedientes.

La model card es extremadamente breve y remite a la carpeta `training/` del repositorio para los datos y ajustes de entrenamiento; no se han publicado idiomas soportados ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformador multimodal, fine-tune de Qwen/Qwen3.5-4B); detalles internos no disponibles |
| Parametros totales | 4.659.865.088 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la ficha; al estar en safetensors, admite cuantizacion posterior mediante herramientas estandar (no confirmado por el autor) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune de `Qwen/Qwen3.5-4B`, una familia de modelos multimodales de Qwen con capacidad de entrada imagen-texto. La pipeline declarada (`image-text-to-text`) y la tarea descrita (rellenar un JSON Schema a partir de una página de documento y devolver una caja por valor) confirman que el modelo consume imágenes de documentos y produce texto estructurado en JSON. No se detalla en la información disponible si el fine-tune es completo o mediante LoRA, ni la composición del dataset, el número de tokens de entrenamiento o el uso de técnicas de alineación como RLHF o DPO.

La model card señala únicamente que los datos de entrenamiento y los ajustes están en la carpeta `training/` del repositorio. No hay más innovaciones técnicas documentadas (ni decodificación especulativa, ni atención lineal, ni mecanismos de reasoning) que se puedan atribuir al autor.

## Capacidades

- Extracción estructurada de información: rellena un JSON Schema a partir de una página de documento.
- Grounding espacial: devuelve una bounding box para cada valor extraído.
- Entrada multimodal imagen-texto (pipeline `image-text-to-text`).
- Conversacional (etiqueta `conversational` en el Hub).
- Capacidad de seguir esquemas JSON impuestos por el usuario.
- Idiomas soportados: no disponible.
- Tool calling, agentes, reasoning multietapa, visión general o audio: no disponible en la información proporcionada.

## Casos de uso

- Digitalización de facturas: el modelo recibe la imagen de la factura y un esquema JSON con campos como importe, fecha, NIF y proveedor; devuelve los valores y sus cajas, lo que permite trazabilidad visual y revisión humana.
- Procesamiento de formularios administrativos: rellenar un esquema con los campos de una página y guardar las coordenadas para resaltar los valores en la interfaz de validación.
- Extracción de expedientes y contratos: obtener campos concretos (partes, fechas, cláusulas) de cada página con evidencia espacial para auditoría.
- Pipelines de OCR con verificación: usar las bounding boxes como capa de control sobre el OCR tradicional, detectando discrepancias entre el texto reconocido y el valor extraído.
- Automatización de back-office: integrar el modelo en un flujo de ingesta documental que convierte páginas en registros JSON listos para una base de datos.
- Anotación asistida de datasets: generar pares valor-caja para acelerar el etiquetado de documentos en proyectos de visión documental.
- Validación de documentos de identidad o certificados: extraer campos con localización espacial para comprobar su presencia y posición antes de aceptar el documento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 4,66 mil millones de parámetros, en BF16/FP16 se requiere aproximadamente 9,3 GB solo para pesos, más overhead de imágenes y KV cache; en cuantización de 8 bits rondaría 5 GB y en 4 bits unos 3 GB. Son estimaciones basadas en el tamaño de parámetros, no datos publicados por el autor.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para despliegue en producción con lotes; RTX 4090 (24 GB) para inferencia en FP16 con margen.
- Consumer GPU: cabe en GPUs de 24 GB (RTX 3090, RTX 4090) en FP16; en GPUs de 12-16 GB requeriría cuantización a 8 o 4 bits.
- Opciones de despliegue: al ser un modelo multimodal con safetensors, es compatible con servidores tipo vLLM o TGI si soportan el procesador de imagen de Qwen3.5; para entornos locales se puede convertir a GGUF si existe soporte de la arquitectura en llama.cpp (no confirmado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mt_slm_doc_extract-4b-general | 4,66 B | no disponible | Extraccion JSON con cajas sobre documentos | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (modelo base) | ~4 B | no disponible | Multimodal imagen-texto general | Apache 2.0 (según el base) | Hugging Face |
| Donut (fine-tunes de extraccion documental) | ~0,2-1 B | no disponible | Extraccion documental | MIT / Apache 2.0 según variante | Hugging Face |

La comparativa se limita al modelo base y a la familia Donut por ser las referencias más cercanas a la tarea de extracción documental con localización espacial; no se dispone de datos de rendimiento para comparar.

## Limitaciones y advertencias

- La model card es mínima: no documenta idiomas, contexto, datos de entrenamiento ni evaluación, lo que dificulta estimar su fiabilidad en producción.
- Modelo centrado en una sola página por llamada; no está documentado su comportamiento con documentos multi-página.
- Riesgo de alucinación en campos del esquema cuando el documento no contiene el valor, agravado por la falta de benchmarks.
- Al ser un fine-tune reciente con 0 descargas y 0 likes, no hay evidencia comunitaria de uso ni informes de errores.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución y el cumplimiento de la licencia del modelo base Qwen3.5-4B.
- Las capacidades conversacionales y multilingües no están verificadas por el autor; la etiqueta `conversational` no garantiza un ajuste específico para diálogo.
- El tamaño del repositorio (9,3 GB) es mayor que el de los pesos en BF16, por lo que puede incluir artefactos adicionales de entrenamiento en `training/`; conviene revisar el contenido antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/DavidHstar/mt_slm_doc_extract-4b-general
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
