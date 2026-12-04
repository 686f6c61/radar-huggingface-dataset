# mradermacher/Neuron-27B-GGUF

## Resumen

Neuron-27B-GGUF es una colección de cuantizaciones estáticas en formato GGUF del modelo base Neuron-27B, publicada por el usuario mradermacher. El modelo original, alojado en el repositorio Sethblocks/Neuron-27B, cuenta con 26.895.998.464 parámetros (aproximadamente 27.000 millones), lo que lo sitúa en la categoría de modelos densos de gran tamano orientados a uso conversacional. Esta versión GGUF está pensada para facilitar la inferencia local y en entornos con recursos limitados mediante llama.cpp y herramientas compatibles.

La relevancia de esta ficha radica en que permite desplegar un modelo de 27B en hardware de consumo o en servidores modestos, algo inviable con los pesos completos en precisión nativa. El repositorio incluye múltiples niveles de cuantización (desde Q2_K hasta Q8_0, además de F16 e IQ4_XS), lo que ofrece un abanico amplio de compromisos entre calidad y consumo de memoria.

No obstante, la información pública disponible es muy limitada: no se especifican licencia, idiomas soportados, arquitectura detallada del modelo base ni resultados de benchmarks. Esta ficha refleja únicamente los datos verificables a partir del repositorio y de la model card del cuantizador.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: Sethblocks/Neuron-27B) |
| Parámetros totales | 26.895.998.464 (~27B) |
| Parámetros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas); pesos originales en safetensors en el repo base |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base Neuron-27B en la documentación proporcionada. El recuento de parámetros (26.895.998.464) corresponde a un modelo denso de aproximadamente 27.000 millones de parámetros, pero se desconoce si emplea atención estándar, atención lineal, mezcla de expertos u otra variante, así como la longitud de contexto nativa, el número de tokens de entrenamiento o si se aplicaron técnicas de alineación como RLHF o DPO.

Respecto al proceso de cuantización, la model card del repositorio GGUF indica los metadatos de conversión: `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`, lo que sugiere una conversión desde pesos Hugging Face con cuantización de tensores de salida. Se ofrecen cuantizaciones estáticas generadas con llama.cpp, incluyendo variantes K-quants e IQ4_XS, sin información adicional sobre calibración o dataset de cuantización.

## Capacidades

- Generación de texto conversacional: la etiqueta del repositorio indica uso "conversational".
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere que puede servirse mediante infraestructuras compatibles con la API de Hugging Face.
- Inferencia local mediante llama.cpp y derivados (Ollama, LM Studio, etc.) gracias al formato GGUF.
- Capacidades de razonamiento, código, matemáticas, tool calling, agentes o multimodalidad: no disponibles en la información proporcionada.
- Soporte multilingüe: no disponible.

## Casos de uso

- Despliegue local en estaciones de trabajo: con cuantizaciones Q4_K_M o Q5_K_M, el modelo puede ejecutarse en GPUs de consumo con 16-24 GB de VRAM, permitiendo prototipado conversacional sin depender de servicios en la nube.
- Asistente conversacional autoalojado: el tag "conversational" y el tamano de 27B lo hacen adecuado para chatbots internos donde la privacidad de los datos es crítica, siempre que se valide su calidad empíricamente.
- Experimentación e investigación: al ofrecer múltiples niveles de cuantización, permite estudiar el impacto de la compresión en la calidad de las respuestas de un modelo de 27B.
- Integración en pipelines con llama.cpp: mediante su servidor compatible con OpenAI, puede conectarse a aplicaciones existentes que consuman dicha API.
- Evaluación comparativa de cuantizaciones: investigadores pueden medir la degradación entre Q2_K, Q4_K_M y Q8_0 sobre el mismo modelo base.
- Entornos con restricciones de hardware: la variante Q2_K o IQ4_XS permite ejecutar el modelo en equipos con menos de 12 GB de VRAM, a costa de una pérdida de calidad que debe evaluarse.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, según cuantización y overhead de contexto):
  - Q8_0: ~28-30 GB
  - Q6_K: ~22-24 GB
  - Q5_K_M: ~18-20 GB
  - Q4_K_M: ~16-18 GB
  - Q3_K_M: ~13-15 GB
  - Q2_K: ~10-12 GB
  - F16: ~54 GB
- GPU recomendadas: A100 40/80 GB o H100 para F16 y Q8_0; RTX 4090 (24 GB) para Q5_K_M y Q4_K_M; RTX 3090/4080 (16-24 GB) para Q4; GPUs de 12 GB para Q2_K o IQ4_XS con contexto reducido.
- Cabe en GPU de consumo: sí, en RTX 4090, 3090, 4080 y modelos con 12-24 GB según la cuantización elegida.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores compatibles con la API de OpenAI basados en llama.cpp; vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Neuron-27B-GGUF (este) | ~27B | no disponible | no disponible | GGUF | Hugging Face |
| Modelos densos de ~27B en GGUF (p. ej. Gemma 2 27B, Mistral Small 24B) | 24-27B | 8K-128K según modelo | varía (Gemma: Gemma Terms; Mistral: Apache 2.0 en algunos) | GGUF | Hugging Face |

No se dispone de datos de rendimiento del modelo base que permitan una comparación cuantitativa con alternativas. La comparación anterior es meramente estructural y debe tomarse con cautela.

## Limitaciones y advertencias

- Licencia no especificada: no puede confirmarse si se permite uso comercial; es imprescindible consultar el repositorio base Sethblocks/Neuron-27B antes de cualquier despliegue en producción.
- Ausencia de benchmarks: no hay evidencia publicada sobre calidad, sesgos o robustez del modelo.
- Riesgo de alucinación: inherente a los modelos de lenguaje; sin datos de alineación no puede estimarse su magnitud.
- Idiomas soportados desconocidos: no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Contexto desconocido: no puede planificarse el uso en tareas de contexto largo sin verificar la ventana real del modelo base.
- Las cuantizaciones agresivas (Q2_K, IQ4_XS) degradan la calidad de forma notable; para producción se recomienda Q4_K_M o superior.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: no hay validación comunitaria que respalde su fiabilidad.
- El modelo base podría tener restricciones de uso adicionales no reflejadas en el repo GGUF.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Neuron-27B-GGUF
- Modelo base: https://huggingface.co/Sethblocks/Neuron-27B
