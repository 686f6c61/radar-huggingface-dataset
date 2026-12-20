# mradermacher/zombyi-9b-GGUF

## Resumen

`mradermacher/zombyi-9b-GGUF` es un repositorio de cuantizaciones GGUF estáticas del modelo base `reallad/zombyi-9b`, un modelo de lenguaje de aproximadamente 8,83 mil millones de parámetros. El trabajo de cuantización lo realiza mradermacher, un autor conocido en el ecosistema de Hugging Face por publicar versiones GGUF de modelos open source para su uso con llama.cpp, Ollama y otros motores de inferencia local.

El modelo está etiquetado únicamente para inglés y no dispone de model card descriptiva del modelo base en la información disponible: la ficha del repositorio se limita a documentar el proceso de cuantización y los ficheros GGUF generados. No se especifican arquitectura, longitud de contexto, licencia ni datos de entrenamiento.

Su relevancia práctica reside en que permite ejecutar un modelo de ~9B parámetros en hardware de consumo mediante cuantizaciones desde Q2_K (3,5 GB) hasta f16 (17,8 GB), con opciones intermedias Q4_K_M (5,4 GB) y Q8_0 (9,5 GB) que cubren el rango habitual de despliegue en GPU de gama media y alta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | 8.829.407.232 (~8,83B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones del modelo base en safetensors/transformers) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo base `reallad/zombyi-9b` en los datos disponibles. Los metadatos del Hub indican que el modelo original se distribuye en formato transformers y que el recuento de parámetros es de 8.829.407.232, lo que sitúa al modelo en la categoría de ~9B. No hay datos sobre tipo de transformer, número de capas, dimensión de atención, uso de atención lineal o mecanismos MoE.

Tampoco se dispone de información sobre el corpus de entrenamiento (número de tokens, composición, idiomas), ni sobre si se aplicaron técnicas de alineación como RLHF, DPO o SFT. La cuantización realizada por mradermacher es de tipo estático (quantize_version 2, output_tensor_quantised 1, convert_type hf) y no incluye cuantizaciones ponderadas con imatrix en el momento de la consulta, según indica la propia model card.

## Capacidades

- Generación de texto en inglés (único idioma declarado en los metadatos).
- No se documentan capacidades específicas de razonamiento, código, matemáticas o visión en la información disponible.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan modos especiales (thinking, visión, audio) en la información disponible.
- Compatible con endpoints (etiqueta `endpoints_compatible` en el Hub), lo que sugiere uso vía Inference Endpoints de Hugging Face.

## Casos de uso

- Inferencia local en equipos de consumo: la cuantización Q4_K_M (5,4 GB) permite ejecutar el modelo en GPUs con 8 GB de VRAM (por ejemplo, RTX 3060 Ti, RTX 4060) o en Apple Silicon con memoria unificada, usando llama.cpp u Ollama, sin depender de servicios en la nube.
- Prototipado de aplicaciones de chat en inglés: al ser un modelo de ~9B con cuantizaciones ligeras (Q3_K_S de 4,0 GB), es adecuado para pruebas rápidas de pipelines de generación de texto en entornos de desarrollo con recursos limitados.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 12 variantes (desde Q2_K hasta f16), lo que permite medir el impacto de la cuantización en perplejidad y calidad de salida sobre una misma arquitectura, útil para investigación en compresión de modelos.
- Despliegue en entornos con restricciones de memoria: la variante Q2_K (3,5 GB) permite cargar el modelo en dispositivos con 4-6 GB de VRAM o en CPUs con RAM limitada, a costa de una pérdida de calidad notable.
- Integración en pipelines de CI/CD para pruebas de regresión de prompts: al poder ejecutarse en CPU con llama.cpp, el modelo puede incorporarse a tests automáticos que validen respuestas ante cambios de prompt sin coste de API.
- Fine-tuning y destilación experimental: al estar disponible el modelo base en formato transformers (`reallad/zombyi-9b`), los investigadores pueden partir de los pesos originales para ajuste fino y luego generar sus propias cuantizaciones GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización):
  - Q2_K (3,5 GB): ~4-5 GB de VRAM/RAM.
  - Q3_K_S (4,0 GB): ~4,5-5,5 GB.
  - Q3_K_M (4,4 GB): ~5-6 GB.
  - Q3_K_L (4,8 GB): ~5,5-6,5 GB.
  - IQ4_XS (4,9 GB): ~5,5-6,5 GB.
  - Q4_K_S (5,2 GB): ~6-7 GB.
  - Q4_K_M (5,4 GB): ~6-7 GB.
  - Q5_K_S (6,2 GB): ~7-8 GB.
  - Q5_K_M (6,4 GB): ~7-8 GB.
  - Q6_K (7,3 GB): ~8-9 GB.
  - Q8_0 (9,5 GB): ~10-11 GB.
  - f16 (17,8 GB): ~18-20 GB.
- GPU recomendadas: no hay datos específicos del autor, pero por tamaño de pesos encajan GPUs consumer como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090, y GPUs de datacenter como A100 40/80 GB o H100 para las variantes de mayor precisión (Q8_0, f16).
- Cabe en GPU de consumo: sí, al menos hasta Q6_K (7,3 GB) en GPUs de 8-12 GB; Q8_0 y f16 requieren GPUs de 12-24 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y cualquier runtime compatible con GGUF; también es posible usar los pesos originales vía transformers.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas del modelo base que permitan una comparación rigurosa con alternativas de la misma categoría. Se indica "no disponible".

## Limitaciones y advertencias

- El modelo está etiquetado únicamente para inglés; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- No hay model card del modelo base con información sobre sesgos, datos de entrenamiento o riesgos de alucinación; se desconoce su comportamiento en dominios sensibles.
- La licencia no está especificada en el repositorio, lo que impide confirmar si el uso comercial está permitido. Es imprescindible consultar la licencia del modelo base `reallad/zombyi-9b` antes de cualquier despliegue en producción.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_S) degradan notablemente la calidad de salida; para producción se recomienda Q4_K_M o superior.
- No se han publicado cuantizaciones ponderadas con imatrix (IQ) más allá de IQ4_XS, lo que limita las opciones de alta calidad en rangos de 4-5 GB.
- El repositorio ocupa 78,2 GB en total, pero cada fichero GGUF es independiente; hay que descargar solo la variante deseada.
- No se dispone de información sobre longitud de contexto máxima, por lo que no se puede garantizar el comportamiento en conversaciones largas o documentos extensos.
- El número de descargas (227) y likes (0) es bajo, lo que sugiere poca validación comunitaria del modelo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/zombyi-9b-GGUF
- Modelo base: https://huggingface.co/reallad/zombyi-9b
- Página de descargas del autor: https://hf.tst.eu/model#zombyi-9b-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
