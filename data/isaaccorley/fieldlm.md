# isaaccorley/fieldlm

## Resumen

FieldLM es un bundle de inferencia en navegador publicado por isaaccorley que implementa un codificador de texto ONNX, una cabeza de proyección y embeddings cuantizados de tipo Matryoshka para recuperación semántica en lenguaje natural sobre límites de parcelas agrícolas y características de observación de la Tierra multimodales. No se distribuye como un modelo generativo de pesos completos, sino como un paquete de artefactos de recuperación (encoder INT8, tokenizador WordPiece, embeddings precalculados y geometrías GeoJSON) listo para ejecutarse en cliente con WebGPU/WASM.

El componente de texto parte de `BAAI/bge-small-en-v1.5`, cuantizado a INT8, y una cabeza de proyección que produce embeddings de consulta Matryoshka de 256 dimensiones con prefijos truncables de 16, 32, 64, 128 y 256 dimensiones. El índice contiene embeddings cuantizados de 6.000 field-seasons procedentes de Dinamarca, Austria y Flandes (holdout zero-shot), lo que permite búsquedas semánticas sobre parcelas sin reentrenamiento.

Su relevancia actual radica en que permite desplegar búsqueda semántica geoespacial completamente en el navegador, sin servidor de inferencia, con un tamaño combinado de encoder y proyección de 34,421 MB y un índice de 1,992 MB. Es un caso de uso de recuperación especializada más que de razonamiento general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder transformer de texto (`BAAI/bge-small-en-v1.5`) + cabeza de proyección; índice de embeddings Matryoshka |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | INT8 (encoder de texto y embeddings); embeddings binarios de 64 dimensiones |
| Idiomas soportados | no disponible (el tokenizador es WordPiece de `bge-small-en-v1.5`) |
| Licencia | MIT (pesos y scripts); datos de parcelas y EO bajo sus licencias originales |
| Formato de pesos | ONNX (INT8), tokenizer.json, binarios de embeddings, GeoJSON |

## Arquitectura y entrenamiento

El bundle combina un codificador de texto transformer pequeño, `BAAI/bge-small-en-v1.5`, exportado a ONNX y cuantizado a INT8, junto con una cabeza de proyección (`text_projection.onnx`) que mapea la salida del encoder a un espacio de 256 dimensiones compatible con el índice de campos. La representación de consulta es de tipo Matryoshka, de modo que pueden usarse prefijos truncados de 16, 32, 64, 128 y 256 dimensiones según el compromiso entre coste y precisión de recuperación.

El índice contiene embeddings cuantizados de 6.000 field-seasons de Dinamarca, Austria y Flandes, con variantes gruesas de 64 dimensiones (binaria e INT8) y fina de 256 dimensiones INT8, más ficheros de escalas para desescalado. La model card no detalla volumen de tokens de entrenamiento, composición del dataset, ni si hubo RLHF/DPO; tampoco especifica el proceso de entrenamiento de la cabeza de proyección ni la función de pérdida de recuperación. El paquete incluye `manifest.json` con parámetros de calibración y `query_bank.json` con consultas predefinidas.

## Capacidades

- Recuperación semántica texto-a-campo: genera embeddings de consulta y los compara con embeddings de parcelas agrícolas.
- Embeddings Matryoshka truncables a 16, 32, 64, 128 y 256 dimensiones.
- Ejecución en cliente en navegador mediante ONNX Runtime con WebGPU o WASM.
- Tokenización WordPiece en cliente con `tokenizer.json`.
- Consulta sobre geometrías de parcelas y metadatos mediante `fields.geojson`.
- Recuperación zero-shot sobre regiones no vistas (holdout de Dinamarca, Austria y Flandes).
- No incluye generación de texto, tool calling, capacidades de agente, visión directa ni modo de razonamiento.

## Casos de uso

- Búsqueda de parcelas por descripción en lenguaje natural: el usuario escribe una consulta descriptiva y el encoder INT8 genera un embedding de consulta que se compara contra el índice de 6.000 field-seasons para devolver las parcelas más similares.
- Mapas interactivos en navegador: el bundle se sirve por HTTPS desde Hugging Face y se ejecuta con WebGPU/WASM, de modo que el mapa puede filtrar y destacar parcelas sin backend de inferencia.
- Exploración agrícola zero-shot: útil para demostrar recuperación sobre regiones no vistas durante la construcción del índice (Dinamarca, Austria y Flandes) sin reentrenar.
- Prototipado de asistentes de consulta geoespacial: permite integrar búsqueda semántica de parcelas en aplicaciones web de análisis agrario con despliegue puramente estático.
- Evaluación comparativa de embeddings Matryoshka: los prefijos de 16 a 256 dimensiones permiten medir el equilibrio entre tamaño de índice y calidad de recuperación en un mismo conjunto de consultas predefinidas (`query_bank.json`).
- Filtrado previo en pipelines de teledetección: usando `embeddings_coarse_64d_bin.bin` como etapa binaria rápida y `embeddings_fine_256d_int8.bin` para el re-ranking final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Encoder de texto y proyección: 34,421 MB en INT8, ejecutables en CPU, GPU integrada o GPU de consumo vía WebGPU.
- Índice de embeddings: 1,992 MB, apto para memoria de navegador de escritorio.
- GPU recomendadas: no se especifican; el diseño apunta a cualquier GPU compatible con WebGPU o a ejecución WASM en CPU.
- Cabe en GPU de consumo: sí, por el tamaño reducido del bundle, siempre que el navegador soporte WebGPU o WASM con memoria suficiente.
- Opciones de despliegue: ONNX Runtime Web (WebGPU/WASM), servido como ficheros estáticos; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| FieldLM (`isaaccorley/fieldlm`) | Bundle ONNX de recuperación texto-a-campo con índice Matryoshka | no disponible | MIT | Hugging Face, 0 descargas, 0 likes |
| `BAAI/bge-small-en-v1.5` | Encoder de texto generalista | no disponible | MIT | Hugging Face |
| Modelos CLIP geospaciales (p. ej. extractores de embeddings EO) | Recuperación multimodal imagen-texto | no disponible | variable | no disponible |
| Índices FAISS/Annoy de parcelas con encoder genérico | Recuperación vectorial sin encoder incluido | no disponible | variable | no disponible |

La comparativa directa con alternativas de la misma categoría (bundle geospacial listo para navegador con índice de parcelas incluido) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes; no hay evidencia pública de validación por terceros.
- El pipeline no está declarado y los idiomas soportados no están disponibles; el tokenizador WordPiece de `bge-small-en-v1.5` es de origen inglés.
- La longitud de contexto no está documentada, lo que impide estimar el límite práctico de consultas largas.
- No se han publicado benchmarks; el rendimiento de recuperación no puede verificarse con datos.
- El índice cubre solo 6.000 field-seasons de tres regiones; no hay garantía de generalización a otras zonas.
- El bundle no es un modelo generativo: no debe usarse para responder preguntas ni generar texto.
- Las licencias de las parcelas y datos EO subyacentes imponen condiciones adicionales (Dinamarca CC0-1.0, Austria CC-BY-4.0, Flandes Open Government, AlphaEarth Foundations CC-BY-4.0, Sentinel-2 Copernicus).
- La ejecución en navegador depende de WebGPU/WASM y de la memoria disponible para cargar el índice.

## Enlaces

- Hugging Face: https://huggingface.co/isaaccorley/fieldlm
- Modelo base del encoder: https://huggingface.co/BAAI/bge-small-en-v1.5
