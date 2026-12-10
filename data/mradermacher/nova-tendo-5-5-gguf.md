# mradermacher/NOVA-Tendo-5.5-GGUF

## Resumen

NOVA-Tendo-5.5-GGUF es una recopilación de cuantizaciones estáticas en formato GGUF del modelo base NOVA-Tendo-5.5, publicado por el usuario mradermacher en Hugging Face. El modelo original procede del repositorio cortex-ai-nova/NOVA-Tendo-5.5, y esta versión se limita a ofrecer los pesos ya convertidos y cuantizados para su uso con herramientas de inferencia local compatibles con GGUF, como llama.cpp u Ollama.

El modelo cuenta con 31.221.488.576 parámetros (aproximadamente 31,2 mil millones), según los datos reales de los tensores en safetensors del repositorio. El tamaño total del repo es de 116,7 GB, lo que refleja la inclusión de múltiples variantes de cuantización, desde f16 hasta Q2_K. La información pública disponible no detalla la arquitectura interna, el contexto máximo ni los datos de entrenamiento.

La relevancia de esta ficha es limitada por la escasez de documentación: la model card del repositorio es prácticamente un stub generado automáticamente por el pipeline de cuantización, y no se han encontrado papers, blogs ni demos asociados. Aun así, se trata de un modelo conversacional de gran tamaño con cuantizaciones listas para desplegar en entornos con recursos moderados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 31.221.488.576 (~31,2 B) |
| Parametros activos | no disponible (no se confirma que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (repo original presumiblemente en safetensors) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base NOVA-Tendo-5.5. El repositorio únicamente indica que se trata de cuantizaciones estáticas (quantize_version 2, output_tensor_quantised 1, convert_type hf) generadas a partir del modelo original. No se especifica si emplea un transformer denso, una arquitectura MoE, SSM o híbrida, ni se detallan el número de tokens de entrenamiento, la composición del dataset o si hubo fases de RLHF o DPO.

La única innovación técnica documentada es el propio proceso de cuantización: el pipeline de mradermacher ha generado 12 variantes de cuantización, incluyendo IQ4_XS (importante para GPUs con poca VRAM) y Q2_K para escenarios de memoria muy restringida. No hay información sobre decodificación especulativa, atención lineal ni otras optimizaciones de inferencia.

## Capacidades

- Generación de texto conversacional: la etiqueta "conversational" del repositorio sugiere un modelo afinado para diálogo multi-turno.
- Razonamiento y código: no confirmado en la documentación disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; no se declaran idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Despliegue de chat local en estaciones de trabajo: con las cuantizaciones Q4_K_M o Q5_K_M, el modelo puede ejecutarse en GPUs de consumo con 24 GB de VRAM, ofreciendo un asistente conversacional privado sin dependencia de la nube.
- Prototipado de asistentes conversacionales: la variante f16 o Q8_0 permite evaluar la calidad del modelo base antes de comprometerse con una cuantización más agresiva en producción.
- Investigación sobre cuantización: el repositorio ofrece un abanico amplio de cuantizaciones del mismo modelo, útil para estudiar la degradación de calidad entre Q2_K, Q4_K_M y f16 en tareas conversacionales.
- Inferencia en entornos con VRAM limitada: IQ4_XS y Q3_K_M permiten ejecutar un modelo de 31 B en GPUs de 12-16 GB, aunque con pérdida de calidad esperable.
- Servicio de chat autoalojado con llama.cpp u Ollama: el formato GGUF es directamente compatible con estos runners, lo que facilita montar un endpoint conversacional interno.
- Evaluación comparativa de modelos de ~30 B: sirve como punto de referencia en pruebas internas frente a otros modelos del mismo orden de magnitud, siempre que se validen previamente sus capacidades reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (31,2 B de parámetros):
  - f16: ~62 GB (no cabe en GPUs de consumo).
  - Q8_0: ~33 GB.
  - Q6_K: ~26 GB.
  - Q5_K_M: ~22 GB.
  - Q4_K_M: ~19 GB.
  - Q3_K_M: ~15 GB.
  - Q2_K: ~11 GB.
  - IQ4_XS: ~17 GB.
- GPU recomendadas: A100 80 GB o H100 para f16/Q8_0; RTX 4090 (24 GB) para Q5_K_M o Q4_K_M; RTX 4080/3090 (16-24 GB) para Q3_K_M o IQ4_XS.
- Cabe en GPU de consumo: sí, con cuantizaciones Q4_K_M o inferiores en tarjetas de 24 GB; Q3_K_M e IQ4_XS en tarjetas de 16 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runner compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que requerirían el modelo original en safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento que permitan establecer una comparación rigurosa con alternativas de ~30 B.

## Limitaciones y advertencias

- Documentación prácticamente inexistente: la model card es un stub generado por el pipeline de cuantización; no hay información sobre arquitectura, entrenamiento, idiomas ni licencia.
- Licencia no especificada: no se puede confirmar si el uso comercial está permitido; es imprescindible consultar el repositorio original cortex-ai-nova/NOVA-Tendo-5.5 antes de cualquier despliegue en producción.
- Riesgo de alucinación: no evaluado; sin benchmarks ni evaluaciones publicadas no hay evidencia sobre la fiabilidad factual del modelo.
- Sesgos: no documentados.
- Limitaciones de contexto e idioma: desconocidas; no se declara ventana de contexto ni cobertura lingüística.
- Repositorio sin descargas ni tracción: 0 descargas y 1 like en el momento de la consulta, lo que reduce la validación comunitaria disponible.
- Fecha de creación futura (2026-12-10): conviene verificar la integridad y procedencia del repositorio antes de confiar en él.
- Las cuantizaciones agresivas (Q2_K, Q3_K_S) pueden degradar notablemente la calidad conversacional en un modelo de este tamaño.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/NOVA-Tendo-5.5-GGUF
- Modelo original: https://huggingface.co/cortex-ai-nova/NOVA-Tendo-5.5
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la búsqueda web.
