# josmaq/mt_slm_doc_extract-4b-general

## Resumen
`josmaq/mt_slm_doc_extract-4b-general` es un modelo de vision-lenguaje de 4.659.865.088 parámetros derivado de `Qwen/Qwen3.5-4B` mediante ajuste fino con LoRA y posterior fusión de pesos. Su tarea es transformar una imagen de página de documento y un esquema JSON en un objeto JSON validado, incluyendo citas con página y caja delimitadora (`bbox`) de cada línea impresa que respalda un valor.

El modelo ha sido publicado por el autor `josmaq` el 29 de diciembre de 2026 bajo licencia Apache 2.0 y con formato de pesos safetensors en bf16. Hereda la arquitectura del modelo base (mismas formas y nombres de tensores) y añade una etapa de entrenamiento específica de extracción estructurada sobre 4.759 páginas de diversa tipología documental.

Es relevante para desarrolladores que necesitan convertir documentos escaneados en datos estructurados sin construir un pipeline propio de OCR, segmentación y postprocesado: el modelo devuelve el JSON ajustado al esquema solicitado, marca `null` cuando un campo no aparece en la página y aporta trazabilidad mediante citas verificables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de `Qwen/Qwen3.5-4B`; mismas formas y nombres de tensores que el base |
| Parametros totales | 4.659.865.088 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion suministrada |
| Tipos de cuantizacion | No disponible; pesos publicados en bf16 safetensors |
| Idiomas soportados | No disponible en metadatos; el modelo card no lista idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento
El modelo mantiene la arquitectura del `Qwen/Qwen3.5-4B` en la revisión `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`, por lo que hereda tanto la pila transformer de lenguaje como la torre de visión del modelo base. La adaptación se ha realizado con LoRA de rango 128 en las capas de lenguaje y rango 64 en la torre de visión, posteriormente fusionados en los pesos publicados, de modo que en inferencia no hay overhead de adaptadores.

El entrenamiento sigue una cadena de etapas: primero el modelo `josmaq/mt_slm_doc_parse-4b-general-v1` (cuatro etapas LoRA sobre la base, tarea página a Markdown) y después una etapa adicional para la tarea de extracción. Los datos de esa etapa provienen del split de entrenamiento de `microtensor-io/doc-extract-4b-general` (revisión `e4ee532e`), páginas reconstruidas de los conjuntos públicos `microtensor-io/doc-parse-4b-general` y `-v1`, y filas específicas que solicitan campos que no figuran impresos en la página; en total 4.759 páginas, con el split `dev` reservado para validación. El preprocesador reescala cada imagen de página a un mínimo de 2.355.200 píxeles antes de la torre de visión. La decodificación recomendada es greedy, sin etiquetas think, con un máximo de 16.384 tokens nuevos.

## Capacidades
- Extracción de documento a JSON guiada por un JSON Schema proporcionado en el prompt: devuelve `output` con los valores que encajan en el esquema.
- Marcado explícito de campos ausentes mediante `null` cuando el dato no aparece en la página.
- Trazabilidad con citas por línea: cada entrada de `citations` incluye `path`, `quote` (texto de la línea), `page` (índice de página) y `bbox` `[x, y, width, height]` en fracciones de página.
- Procesamiento multimodal de imágenes de página completa con resolución mínima de 2,35 M de píxeles.
- Formato de salida JSON compacto, apto para validación automática contra el esquema de entrada.
- Prompt estructurado con instrucción de sistema de extracción, imagen de página, esquema JSON y notas de campo separadas por línea en blanco.
- No se documentan capacidades de tool calling, agentes, audio o visión general fuera del ámbito de documentos en la información suministrada.

## Casos de uso
- Digitalización de facturas y albaranes: se envía la imagen de la página con un esquema con campos como `numero_factura`, `fecha`, `base_imponible` y `total`, y el modelo devuelve el JSON con la cita y el `bbox` de cada línea, lo que permite validar manualmente los importes dudosos.
- Procesamiento de expedientes administrativos: formularios con campos opcionales se manejan con `null` cuando no están impresos, evitando postprocesos de sentinela y facilitando la carga directa en un sistema de gestión documental.
- Extracción de tablas y listados con trazabilidad: la cita por línea con coordenadas permite destacar en la interfaz el área exacta de la página que respalda cada valor extraído.
- Pipeline de entrada a un sistema de búsqueda o RAG documental: el esquema se diseña con los metadatos que requiere el índice (tipo de documento, emisor, fecha, referencia) y la salida se indexa sin OCR adicional.
- Verificación y auditoría documental: la combinación de `quote` y `bbox` habilita auditorías donde cada dato estructurado está ligado a una evidencia visual concreta en la página, útil en sectores regulados.
- Automatización de contratos y pólizas: se define un esquema con cláusulas y partes implicadas y el modelo devuelve los valores con página y caja, reduciendo el trabajo de revisión a los campos con baja confianza.
- Integración en servicios de extracción por lotes: al ser un único modelo con decodificación greedy y un límite de 16.384 tokens nuevos, el comportamiento es reproducible y encaja en pipelines sincrónicos o por lotes.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM aproximada en bf16: alrededor de 9,3 GB de pesos más memoria de activaciones y caché de visión; en la práctica se necesita una GPU con al menos 16 GB para una página a resolución completa.
- Cuantización: el modelo card solo publica bf16; no se ofrecen checkpoints GGUF, AWQ ni GPTQ, por lo que la inferencia en consumer de gama media requiere cuantizar manualmente.
- GPU de clase servidor (A100, H100, L40S): ejecución holgada con múltiples páginas en paralelo.
- Consumer GPU: previsiblemente viable en RTX 4090 (24 GB) en bf16; en GPUs de 12-16 GB solo con cuantización adicional no oficial.
- Despliegues compatibles: servidores de inferencia que soporten modelos multimodales con `image-text-to-text` como vLLM o TGI en formato safetensors; llama.cpp/Ollama requerirían generación previa de GGUF y soporte de la torre de visión, no documentado.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `josmaq/mt_slm_doc_extract-4b-general` | 4.659.865.088 | No disponible | Imagen de página + JSON Schema a JSON con citas y bbox | Apache 2.0 | Hugging Face, safetensors bf16 |
| `Qwen/Qwen3.5-4B` (modelo base) | 4B (según el linaje) | No disponible | Vision-lenguaje general | No disponible en la información | Hugging Face |
| `josmaq/mt_slm_doc_parse-4b-general-v1` | Derivado del mismo base (~4B) | No disponible | Página a Markdown | No disponible en la información | Hugging Face |
| `microtensor-io/doc-extract-4b-general` | No disponible | No disponible | Conjunto de datos de extracción documental | No disponible en la información | Hugging Face |

## Limitaciones y advertencias
- No hay información sobre sesgos; al derivar de un modelo base general, puede heredar los sesgos de sus datos de entrenamiento.
- Riesgo de alucinación controlado solo parcialmente por la salida `null` y las citas, pero no se han publicado métricas de exactitud ni de tasa de error en campos.
- La resolución mínima de 2,35 M de píxeles por página incrementa notablemente el consumo de memoria y latencia en documentos muy densos.
- El modelo no lista idiomas soportados en los metadatos; no se puede asumir cobertura multilingüe más allá de lo que el base y los datos de entrenamiento permitan.
- Licencia Apache 2.0 heredada del modelo base, por lo que el uso comercial está permitido siempre que se cumplan las condiciones de la licencia y de las fuentes de datos citadas en `data/sources.json`.
- El checkpoint se ha publicado sin histórico de validación en benchmarks; antes de llevarlo a producción conviene evaluarlo sobre el esquema y la tipología documental concretos.
- La decodificación está pensada como greedy y sin etiquetas think; no se documentan resultados con otros parámetros de muestreo.

## Enlaces
- Hugging Face: https://huggingface.co/josmaq/mt_slm_doc_extract-4b-general
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo linaje: https://huggingface.co/josmaq/mt_slm_doc_parse-4b-general-v1
- Conjunto de datos de la etapa: https://huggingface.co/datasets/microtensor-io/doc-extract-4b-general
- Conjuntos de datos previos: https://huggingface.co/datasets/microtensor-io/doc-parse-4b-general y https://huggingface.co/datasets/microtensor-io/doc-parse-4b-general-v1
