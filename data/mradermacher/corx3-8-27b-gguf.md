# mradermacher/CorX3.8-27B-GGUF

## Resumen

CorX3.8-27B-GGUF es la versión cuantizada en formato GGUF del modelo CorX3.8-27B, desarrollado originalmente por CorxLabs y convertido por mradermacher, un conocido publicador de cuantizaciones para el ecosistema llama.cpp. El modelo base cuenta con 26.895.998.464 parámetros (aproximadamente 26,9 mil millones), lo que lo sitúa en la categoría de modelos densos de gran tamaño orientados a generación de texto conversacional. Esta versión GGUF permite ejecutar el modelo en hardware de consumo mediante cuantizaciones que van desde Q2_K (10,8 GB) hasta Q8_0 (28,7 GB).

La relevancia de esta ficha radica en que facilita el despliegue local del modelo original sin necesidad de GPUs de datacenter, algo crítico para desarrolladores que trabajan con presupuestos limitados. La licencia Apache 2.0 del modelo base permite uso comercial sin restricciones adicionales, lo que lo convierte en una opción atractiva para integraciones en producción.

No obstante, la información pública disponible es extremadamente limitada: la model card del repositorio GGUF es una plantilla estándar de mradermacher que no incluye detalles sobre arquitectura, datos de entrenamiento ni benchmarks. Los datos técnicos presentados a continuación provienen exclusivamente de los metadatos del repositorio y de la información estructural del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base CorxLabs/CorX3.8-27B; presumiblemente transformer denso, sin confirmar) |
| Parámetros totales | 26.895.998.464 (26,9 B) |
| Parámetros activos | no aplica (no se ha confirmado que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estáticas); disponibles también cuantizaciones con imatrix en mradermacher/CorX3.8-27B-i1-GGUF |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de información pública sobre la arquitectura interna del modelo base CorxLabs/CorX3.8-27B en la documentación proporcionada. El recuento de parámetros (26,9 B) y la nomenclatura sugieren un transformer denso de escala media-grande, pero no se confirma si emplea atención lineal, mezcla de expertos u otras innovaciones. Tampoco se detallan el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO.

La contribución técnica de este repositorio es la cuantización estática realizada por mradermacher mediante su pipeline de conversión (convert_type: hf, output_tensor_quantised: 1, quantize_version: 2). Se ofrecen tanto cuantizaciones estáticas (este repositorio) como cuantizaciones ponderadas con imatrix en un repositorio separado, que suelen preservar mejor la perplejidad en modelos de este tamaño. La model card incluye una referencia a la gráfica de ikawrakow sobre calidad de cuantizaciones y al análisis de Artefact2 sobre elección de tipos de cuantización.

## Capacidades

- Generación de texto conversacional en inglés, según la etiqueta `conversational` del repositorio.
- Compatibilidad con text-generation-inference (TGI) y transformers, según los tags del repositorio.
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que facilita su despliegue en infraestructuras tipo Hugging Face Inference Endpoints.
- Ejecución local mediante llama.cpp y derivados (Ollama, LM Studio, etc.) gracias al formato GGUF.
- Soporte de tool calling / function calling: no disponible (no confirmado en la documentación).
- Soporte de agentes y razonamiento multi-paso: no disponible (no confirmado).
- Capacidades multilingües: limitadas al inglés según la model card; no se confirman otros idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: con la cuantización Q4_K_M (16,6 GB) el modelo cabe en una RTX 4090 (24 GB) o en una RTX 3090, permitiendo generar texto conversacional sin conexión a servicios en la nube.
- Prototipado de asistentes conversacionales en inglés: la naturaleza conversacional del modelo base y su licencia Apache 2.0 permiten integrarlo en productos comerciales sin obligaciones de atribución adicionales más allá de las de la licencia.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece once variantes de cuantización, lo que permite medir el impacto de la compresión en la calidad de las respuestas para un mismo modelo base, útil en investigación sobre eficiencia de inferencia.
- Inferencia en servidores con CPU y RAM abundante: las cuantizaciones Q2_K (10,8 GB) y Q3_K_S (12,2 GB) permiten ejecutar el modelo en máquinas sin GPU dedicada, con la penalización de latencia correspondiente.
- Integración en pipelines de TGI: el tag `text-generation-inference` indica compatibilidad con el servidor de Hugging Face, adecuado para despliegues con batching continuo en entornos de producción.
- Fine-tuning posterior sobre el modelo base: aunque este repositorio es GGUF (no apto para entrenamiento), el modelo base CorxLabs/CorX3.8-27B en safetensors puede adaptarse con LoRA y luego cuantizarse de nuevo siguiendo el mismo pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización):
  - Q2_K: ~10,8 GB de pesos; ~12-13 GB de VRAM total con contexto moderado.
  - Q4_K_M: ~16,6 GB de pesos; ~18-20 GB de VRAM total.
  - Q8_0: ~28,7 GB de pesos; requiere GPU de 32 GB o más, o descarga parcial a RAM.
- GPU recomendadas:
  - RTX 4090 (24 GB): Q4_K_M y Q5_K_M con contexto moderado; Q6_K ajustado.
  - RTX 3090 / 4080 (16-24 GB): Q4_K_S o IQ4_XS.
  - A100 40 GB / H100 80 GB: Q8_0 y Q6_K con contexto largo.
- ¿Cabe en GPU de consumo? Sí: desde Q4_K_S (15,7 GB) en adelante en GPUs de 16 GB o más; las cuantizaciones Q2_K y Q3_K_S caben en GPUs de 12 GB con contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-inference (TGI), y servidores compatibles con la API de endpoints.
- Latencia y throughput estimados: no disponible (no se han publicado mediciones).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| CorX3.8-27B-GGUF (este) | 26,9 B | no disponible | Apache 2.0 | GGUF | Hugging Face |
| Modelos densos de ~27B comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para establecer una comparativa rigurosa con alternativas de la misma categoría. Se recomienda consultar el modelo base CorxLabs/CorX3.8-27B para obtener datos de referencia antes de comparar con otros modelos de ~27B.

## Limitaciones y advertencias

- Información pública muy escasa: la model card del repositorio GGUF es una plantilla genérica; no se documentan arquitectura, datos de entrenamiento ni evaluación, lo que dificulta validar su calidad antes de desplegarlo.
- Idioma: el modelo está etiquetado únicamente para inglés; el rendimiento en castellano u otros idiomas no está garantizado y probablemente sea deficiente.
- Riesgo de alucinación: sin datos de alineación (RLHF/DPO) ni benchmarks publicados, no es posible estimar la tasa de alucinación; se recomienda validación humana en aplicaciones críticas.
- Cuantizaciones agresivas: Q2_K y Q3_K_M están marcadas por el autor como de menor calidad; para producción se recomienda Q4_K_M o superior.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base CorxLabs/CorX3.8-27B por si impone condiciones adicionales no reflejadas en este repositorio derivado.
- Sin garantías de soporte: el repositorio tiene 0 likes y 97 descargas en el momento de la consulta, lo que indica baja adopción y ausencia de una comunidad activa que reporte problemas.
- Fecha de creación futura (2026-08-20) en los metadatos: conviene verificar la vigencia y procedencia del repositorio antes de confiar en él para producción.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/CorX3.8-27B-GGUF
- Modelo base: https://huggingface.co/CorxLabs/CorX3.8-27B
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/CorX3.8-27B-i1-GGUF
- Página de resumen del autor: https://hf.tst.eu/model#CorX3.8-27B-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Análisis de Artefact2 sobre tipos de cuantización: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
