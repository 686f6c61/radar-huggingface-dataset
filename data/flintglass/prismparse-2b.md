# flintglass/PrismParse-2B

## Resumen

PrismParse-2B es un modelo de visión-lenguaje (VLM) ultracompacto especializado en OCR y parseo de documentos, desarrollado por Flintglass Labs sobre el modelo base Qwen/Qwen3.5-2B. Con 2.213.241.664 parámetros (2,2B) y licencia Apache 2.0, está diseñado específicamente para extracción de tablas, digitalización de recibos y facturas, OCR de fórmulas matemáticas en LaTeX y DocVQA, con un enfoque explícito en despliegue en entornos edge, CPU, Apple Silicon y pipelines de ingesta RAG de alto rendimiento.

La propuesta de valor del modelo es su relación calidad-tamaño: según la model card, supera al Qwen3.5-9B (cuatro veces más grande) en extracción de tablas de PDFs científicos (79,58 % Cell F1 y 90,98 % HTML 1-NED frente a 76,81 % y 70,92 %) y en OCR de matemáticas impresas y manuscritas en LaTeX (95,07 % 1-NED y 57,04 % Exact Match frente a 92,52 % y 46,65 %). Además, alcanza un 100 % de JSON válido en recibos y facturas, con 87,27 % F1 en CORD-v2 y 91,45 % F1 en facturas.

El modelo es relevante ahora porque cubre un nicho concreto —la digitalización estructurada de documentos— con un tamaño que cabe en hardware de consumo y con cuantizaciones GGUF de aproximadamente 1,5 GB en Q4_K_M, lo que permite integrarlo en flujos de producción sin depender de GPUs de datacenter. Existe un hermano mayor de 4,5B parámetros (PrismParse-4B) con mayor precisión media (90,05 % frente a 88,44 % en el promedio de 5 benchmarks).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (derivada de Qwen/Qwen3.5-2B); detalles internos de la arquitectura no disponibles |
| Parametros totales | 2.213.241.664 (2,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (4,2 GB) y GGUF Q4_K_M (~1,5 GB); otras cuantizaciones GGUF disponibles en el repo PrismParse-2B-GGUF |
| Idiomas soportados | inglés y multilingüe (según tags de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF con mmproj para llama.cpp / Ollama / LM Studio |

## Arquitectura y entrenamiento

La información disponible indica que PrismParse-2B es un fine-tune del modelo Qwen/Qwen3.5-2B, un VLM de la familia Qwen3.5, adaptado mediante ajuste supervisado para tareas de parseo de documentos. La model card no detalla la arquitectura interna (composición del encoder visual, número de capas, mecanismo de atención ni si emplea atención lineal o híbrida), por lo que esos datos figuran como no disponibles.

Tampoco se especifican el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card remite al modelo hermano PrismParse-4B para consultar la procedencia de datos ("permissive data provenance"), el desglose de LaTeX impreso y manuscrito y la tabla completa de referencia de prompts. La evaluación se realizó sobre 2.244 imágenes de documentos en held-out, descrita como "zero-leakage", lo que sugiere que el conjunto de test se mantuvo separado del entrenamiento. El modelo soporta un modo de generación sin etiquetas think (parámetro `enable_thinking=False` en el chat template).

## Capacidades

- Extracción de campos estructurados de recibos y facturas en JSON válido (100 % de validez JSON reportada).
- Extracción de tablas de documentos y PDFs científicos, con salida en HTML (Cell F1 y HTML 1-NED).
- OCR de fórmulas matemáticas impresas y manuscritas, con salida en LaTeX.
- Document visual question answering (DocVQA), con 88,82 % ANLS.
- Procesamiento de imágenes en formato RGB mediante pipeline image-text-to-text de transformers.
- Conversación multimodal multi-turno a través de chat template (soporte de roles user/assistant con contenido de imagen y texto).
- Capacidades multilingües declaradas, aunque el idioma principal documentado es el inglés.
- Compatible con endpoints (tag `endpoints_compatible`).
- No se documenta soporte explícito de tool calling, function calling ni razonamiento multi-paso agéntico.

## Casos de uso

- Digitalización de recibos en pipelines de gastos: el modelo extrae campos como `menu`, `sub_total` y `total` en JSON válido, lo que permite ingerir tickets de compra directamente en sistemas de contabilidad sin post-procesado de formato.
- Extracción de tablas de artículos científicos: convierte tablas de PDFs a HTML estructurado con 90,98 % HTML 1-NED, útil para bases de datos de literatura científica y motores de búsqueda académica.
- Procesamiento de facturas en cuentas por pagar: con 91,45 % F1 en facturas y 100 % JSON válido, se integra en flujos de validación automática de proveedores y conciliación contable.
- OCR de matemáticas para plataformas educativas: transcribe fórmulas impresas y manuscritas a LaTeX (95,07 % 1-NED), lo que permite digitalizar apuntes, exámenes y libros de texto para su renderizado o corrección automática.
- Ingesta RAG de documentos escaneados: al ser un modelo de 2,2B con cuantización Q4_K_M de ~1,5 GB, puede ejecutarse en el mismo nodo de ingesta para convertir PDFs e imágenes en texto estructurado antes de la indexación vectorial.
- Despliegue en edge y Apple Silicon: el tamaño reducido permite ejecutar el modelo en portátiles y dispositivos con CPU o GPU integrada mediante llama.cpp, Ollama o LM Studio, habilitando digitalización offline en campo (por ejemplo, auditorías in situ).
- DocVQA para atención al cliente documental: responde preguntas sobre el contenido de documentos escaneados (88,82 % ANLS), útil en portales de consulta de pólizas, contratos o extractos.

## Benchmarks y rendimiento

Evaluación sobre 2.244 imágenes de documentos held-out (fuente: model card del autor).

| Modelo | Avg 5-Bench | CORD-v2 F1 / JSON válido | Facturas F1 / JSON válido | PubTabNet Cell F1 / HTML 1-NED | LaTeX-OCR 1-NED / Exact | DocVQA ANLS |
|---|---:|---:|---:|---:|---:|---:|
| Qwen3.5-2B (base) | 49,65 % | 2,87 % / 99,0 % | 3,08 % / 100 % | 61,99 % / 64,50 % | 90,71 % / 37,68 % | 89,62 % |
| Qwen3.5-4B (base) | 53,83 % | 7,75 % / 100 % | 3,60 % / 78,9 % | 72,84 % / 67,84 % | 91,59 % / 40,67 % | 93,36 % |
| Qwen3.5-9B (base) | 54,06 % | 4,64 % / 100 % | 2,35 % / 76,3 % | 76,81 % / 70,92 % | 92,52 % / 46,65 % | 94,00 % |
| PrismParse-2B (2,2B) | 88,44 % | 87,27 % / 100 % | 91,45 % / 100 % | 79,58 % / 90,98 % | 95,07 % / 57,04 % | 88,82 % |
| PrismParse-4B (4,5B) | 90,05 % | 87,61 % / 100 % | 91,18 % / 100 % | 83,95 % / 93,00 % | 95,80 % / 59,33 % | 91,69 % |

Observación: PrismParse-2B obtiene un DocVQA ligeramente inferior al Qwen3.5-9B base (88,82 % frente a 94,00 %), por lo que su ventaja se concentra en tareas de extracción estructurada y OCR, no en VQA general.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 4,4 GB de pesos más overhead de activaciones y caché KV; en la práctica, entre 6 y 8 GB de VRAM para inferencia cómoda.
- VRAM estimada en Q4_K_M GGUF: ~1,5 GB de pesos, lo que permite ejecución en CPU con 4-6 GB de RAM.
- GPU recomendadas: RTX 4090, RTX 3090, A100 o H100 para BF16 y alto throughput; GPUs de gama media (RTX 3060 12 GB, RTX 4060 Ti 16 GB) suficientes para BF16 con margen.
- Cabe en GPU de consumo: sí, en cualquier GPU con 8 GB o más en BF16 y en GPUs con 4 GB o menos usando GGUF Q4_K_M.
- Opciones de despliegue: transformers (AutoModelForImageTextToText), llama.cpp, Ollama, LM Studio (vía repo GGUF con mmproj), y servidores compatibles con endpoints.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Avg 5-Bench | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| PrismParse-2B | 2,2B | no disponible | 88,44 % | Apache 2.0 | Hugging Face (transformers + GGUF) |
| PrismParse-4B | 4,5B | no disponible | 90,05 % | Apache 2.0 | Hugging Face |
| Qwen3.5-2B (base) | 2,2B | no disponible | 49,65 % | Apache 2.0 | Hugging Face |
| Qwen3.5-9B (base) | 9B | no disponible | 54,06 % | Apache 2.0 | Hugging Face |

La comparativa se limita a los modelos incluidos en la evaluación del autor; no se dispone de datos de otros VLMs especializados en OCR (como Donut, Nougat o Florence-2) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al derivar de Qwen3.5-2B, puede heredar sesgos del corpus de entrenamiento del modelo base.
- Riesgo de alucinación: no cuantificado; en tareas de extracción estructurada el riesgo se mitiga parcialmente por el formato JSON forzado, pero no se garantiza la veracidad de los valores extraídos.
- Limitaciones de idioma: el idioma principal documentado es el inglés; el soporte multilingüe se declara pero no se detalla ni se evalúa.
- Longitud de contexto: no disponible, lo que impide planificar documentos de muchas páginas sin pruebas previas.
- DocVQA por debajo del modelo base de 9B (88,82 % frente a 94,00 %), por lo que no es la mejor opción para VQA general.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-2B y de los datos de entrenamiento (la model card remite a PrismParse-4B para la procedencia de datos).
- Modelo con pocas descargas (40) y sin likes en el momento de la consulta: ecosistema pequeño y poca validación independiente.
- No se documenta soporte de tool calling ni comportamiento agéntico, por lo que no debe asumirse en producción sin pruebas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismParse-2B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Hermano mayor PrismParse-4B: https://huggingface.co/flintglass/PrismParse-4B
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismParse-2B-GGUF
- Qwen3.5-4B (referencia de benchmark): https://huggingface.co/Qwen/Qwen3.5-4B
- Qwen3.5-9B (referencia de benchmark): https://huggingface.co/Qwen/Qwen3.5-9B
