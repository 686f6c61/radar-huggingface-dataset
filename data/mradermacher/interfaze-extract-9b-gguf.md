# mradermacher/interfaze-extract-9b-GGUF

## Resumen

`mradermacher/interfaze-extract-9b-GGUF` es la version cuantizada en formato GGUF del modelo `CodeMan62/interfaze-extract-9b`, un modelo de lenguaje de 8.953.803.264 parametros (aproximadamente 9B) orientado a la extraccion estructurada de informacion, la generacion de JSON y el procesamiento de contexto largo. La cuantizacion la realiza mradermacher, un autor conocido por publicar versiones GGUF de modelos open source para su uso con llama.cpp y entornos de inferencia local.

El modelo base esta disenado para tareas de structured output: convertir texto no estructurado en JSON valido siguiendo esquemas predefinidos, lo que lo hace relevante para pipelines de extraccion de datos, automatizacion documental y agentes que necesitan salidas parseables. Su licencia Apache 2.0 permite uso comercial sin restricciones significativas, y el repo GGUF ofrece 12 variantes de cuantizacion (desde Q2_K de 4,0 GB hasta f16 de 18,0 GB) para adaptarse a distintos presupuestos de VRAM.

La relevancia actual radica en la combinacion de tamano manejable (9B), soporte de contexto largo y especializacion en salidas estructuradas, lo que permite desplegar extraccion de informacion de calidad en hardware consumer o en una unica GPU de datacenter, sin depender de APIs propietarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer, detalles no especificados en la informacion proporcionada) |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (etiquetado como "long-context" pero sin cifra concreta) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo cuantizado); modelo base en formato transformers/HF |
| Tamano del repo | 81,9 GB |
| Modelo base | CodeMan62/interfaze-extract-9b |
| Descargas | 1626 |
| Libreria | transformers |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la documentacion proporcionada. Los metadatos del Hub indican un total de 8.953.803.264 parametros y la libreria `transformers`, lo que es consistente con un transformer decoder-only de ~9B, pero no se confirma si emplea atencion completa, atencion lineal u otra variante. Tampoco se especifican datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO o SFT).

La unica informacion tecnica concreta proviene de la model card del repo cuantizado: se trata de cuantizaciones estaticas (quantize_version 2, output_tensor_quantised 1) generadas por mradermacher a partir del modelo base. El autor indica que las cuantizaciones ponderadas/imatrix no estaban disponibles en el momento de publicar la ficha. Las etiquetas del modelo (`structured-output`, `json`, `information-extraction`, `long-context`) sugieren que el entrenamiento del modelo base se ha orientado a tareas de extraccion de informacion y generacion de JSON conforme a esquemas, aunque no se detalla la metodologia.

## Capacidades

- Generacion de texto en ingles con enfasis en salidas estructuradas (JSON).
- Extraccion de informacion a partir de texto no estructurado, orientada a esquemas definidos por el usuario.
- Soporte de contexto largo (etiquetado como `long-context`, sin cifra concreta disponible).
- Generacion de JSON valido para integracion en pipelines de datos.
- Uso conversacional (tag `conversational` en los metadatos del Hub).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de vision, audio, tool calling explicito ni modo de razonamiento extendido en la informacion disponible.
- Capacidad multilingue limitada al ingles segun el campo `language: en`.

## Casos de uso

- Extraccion de datos de facturas y documentos financieros: el modelo recibe el texto OCR de una factura y devuelve un JSON con campos como proveedor, importe, fecha e impuestos, gracias a su especializacion en structured output y JSON.
- Procesamiento de curriculums y solicitudes de empleo: convertir CV en texto libre a un objeto JSON con experiencia, formacion y habilidades, facilitando la ingesta en bases de datos relacionales.
- Pipelines de enriquecimiento de datos en ETL: integrar el modelo como paso de transformacion que normaliza registros de texto no estructurado a un esquema fijo antes de cargarlos en un data warehouse.
- Extraccion de entidades en contratos y documentacion legal: identificar partes, clausulas, fechas y obligaciones en documentos largos aprovechando la ventana de contexto extendida.
- Generacion de respuestas JSON para APIs internas: usar el modelo como backend de un endpoint que recibe texto y devuelve payloads estructurados validables con JSON Schema.
- Analisis de resenas y feedback de clientes: extraer sentimiento, categoria de producto y quejas concretas en formato JSON para alimentar dashboards de analitica.
- Despliegue local en entornos con requisitos de privacidad: al estar disponible en GGUF y con licencia Apache 2.0, puede ejecutarse en infraestructura propia sin enviar datos sensibles a terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (solo pesos, sin contar KV cache):
  - Q2_K (4,0 GB): ~4-5 GB de VRAM.
  - Q3_K_M (4,8 GB): ~5-6 GB.
  - Q4_K_M (5,8 GB): ~6-7 GB.
  - Q5_K_M (6,6 GB): ~7-8 GB.
  - Q6_K (7,5 GB): ~8-9 GB.
  - Q8_0 (9,6 GB): ~10-11 GB.
  - f16 (18,0 GB): ~18-20 GB.
- GPU consumer: las cuantizaciones Q2_K a Q5_K_M caben en GPUs de 8 GB (RTX 3060 Ti, RTX 4060) y de 12-16 GB (RTX 3060 12GB, RTX 4070, RTX 4080); Q6_K y Q8_0 requieren 12-16 GB o mas; f16 requiere 24 GB (RTX 3090/4090).
- GPU de datacenter: A100 40/80 GB, H100, L40S y similares pueden ejecutar cualquier cuantizacion, incluida f16, con margen para KV cache en contextos largos.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y otros runners compatibles con GGUF. Para el modelo base en transformers, vLLM o TGI (no confirmado en la informacion disponible).
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen de la cuantizacion, la GPU y la longitud de contexto.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la informacion proporcionada. Como referencia estructural (sin datos de rendimiento):

| Modelo | Parametros | Contexto | Licencia | Formato GGUF |
|---|---|---|---|---|
| interfaze-extract-9b (este) | ~9B | no disponible (long-context) | Apache 2.0 | Si (12 cuantizaciones) |
| Modelos 7-9B genericos de la misma familia | ~7-9B | variable | variable | habitualmente si |
| Alternativas especializadas en extraccion JSON | no disponible | no disponible | no disponible | no disponible |

No se identifican en la informacion proporcionada modelos comparables concretos con datos verificables; se recomienda evaluar el modelo en la tarea especifica antes de adoptarlo en produccion.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de ingles (`language: en`); el rendimiento en castellano u otros idiomas no esta garantizado.
- Longitud de contexto: se etiqueta como `long-context` pero no se publica la cifra exacta, lo que impide planificar el consumo de KV cache en despliegues largos.
- Alucinacion: como todo modelo generativo, puede producir campos JSON inventados o valores incorrectos; se recomienda validar las salidas con JSON Schema y, cuando sea posible, con reglas de negocio.
- Formato de salida: aunque esta orientado a JSON, no se documenta si garantiza JSON estrictamente valido en todos los casos; conviene usar gramaticas o constrained decoding en llama.cpp para forzar el esquema.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base `CodeMan62/interfaze-extract-9b` por si anade restricciones adicionales.
- Cuantizaciones de baja precision (Q2_K, Q3_K_S) pueden degradar notablemente la calidad de la extraccion estructurada; para produccion se recomienda Q4_K_M o superior.
- No se dispone de informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad.
- El repo cuantizado tiene un tamano de 81,9 GB por incluir todas las variantes; descargar solo el archivo GGUF necesario.

## Enlaces

- Repo GGUF: https://huggingface.co/mradermacher/interfaze-extract-9b-GGUF
- Modelo base: https://huggingface.co/CodeMan62/interfaze-extract-9b
- Pagina de descargas del autor: https://hf.tst.eu/model#interfaze-extract-9b-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
