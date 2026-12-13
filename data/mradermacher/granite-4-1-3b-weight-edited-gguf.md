# mradermacher/granite-4.1-3b-weight-edited-GGUF

## Resumen

Granite-4.1-3b-weight-edited-GGUF es una compilación de cuantizaciones en formato GGUF del modelo zzzmahesh/granite-4.1-3b-weight-edited, publicada por mradermacher. El modelo subyacente es una edición de pesos (weight-space programming / model editing) sobre la familia IBM Granite 4.1 de 3B parámetros, orientada a tareas de código. Esta ficha describe la versión cuantizada distribuida por mradermacher, que conserva la licencia Apache 2.0 del modelo base.

El interés de esta publicación es práctico: ofrece el modelo en múltiples niveles de cuantización (desde Q2_K de 1,5 GB hasta f16 de 6,9 GB), lo que permite ejecutarlo en hardware de consumo. Con 3.402.836.480 parámetros totales, es un modelo denso de tamaño compacto pensado para despliegue local y entornos con recursos limitados.

La información disponible sobre arquitectura interna, datos de entrenamiento y capacidades específicas es escasa: la model card se limita a describir el proceso de cuantización estática. Los datos sobre contexto, idiomas y rendimiento no están publicados en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia IBM Granite 4.1; detalles no disponibles) |
| Parámetros totales | 3.402.836.480 |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | inglés (según model card); otros no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia IBM Granite 4.1, con 3.400 millones de parámetros en una arquitectura transformer densa. La variante "weight-edited" indica que se ha aplicado una técnica de edición de pesos en el espacio de parámetros (weight-space programming / model editing), un enfoque que modifica directamente los pesos del modelo para ajustar su comportamiento sin un reentrenamiento completo. La model card etiqueta el modelo con las categorías "weight-space-programming", "model-editing" y "code", lo que sugiere que la edición está orientada a mejorar el rendimiento en tareas de programación.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas como decodificación especulativa o atención lineal. La publicación de mradermacher se limita a generar cuantizaciones estáticas del modelo base, sin modificaciones adicionales de pesos ni datos de evaluación propios.

## Capacidades

- Generación de texto conversacional (la model card incluye la etiqueta "conversational").
- Tareas orientadas a código, según las etiquetas del modelo base.
- Edición de pesos orientada a modificar comportamiento específico sin reentrenamiento completo.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo se declara inglés; el resto no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Asistencia de código en local: el modelo puede integrarse en editores o IDE mediante llama.cpp u Ollama, aprovechando las cuantizaciones Q4_K_M (2,2 GB) para autocompletado y generación de fragmentos de código en máquinas sin GPU dedicada.
- Prototipado rápido de aplicaciones conversacionales: con la cuantización Q8_0 (3,7 GB) se obtiene la máxima calidad dentro del rango razonable, adecuada para validar flujos de chat antes de migrar a modelos mayores.
- Despliegue en dispositivos de borde: las cuantizaciones Q2_K (1,5 GB) y Q3_K_S (1,7 GB) permiten ejecutar el modelo en portátiles, mini-PC o incluso Raspberry Pi de gama alta, con la consiguiente pérdida de calidad.
- Investigación sobre edición de pesos: sirve como referencia para estudiar cómo las técnicas de weight-space programming afectan al comportamiento del modelo en tareas de código, comparando el modelo editado con el Granite original.
- Generación de documentación técnica: el modelo puede redactar docstrings y comentarios de código en inglés, su idioma declarado, integrándose en pipelines de documentación automatizada.
- Filtrado y clasificación de código en CI/CD: con un contexto limitado (no disponible) y 3B parámetros, puede emplearse para tareas de etiquetado ligero o detección de patrones en repositorios, siempre que la latencia sea prioritaria sobre la precisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización): Q2_K ~1,5 GB; Q3_K_M ~1,8 GB; Q4_K_M ~2,2 GB; Q5_K_M ~2,5 GB; Q6_K ~2,9 GB; Q8_0 ~3,7 GB; f16 ~6,9 GB. Añadir overhead de contexto y KV cache.
- GPU recomendadas: cualquier GPU consumer con 4-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente para las cuantizaciones Q4-Q8. Para f16 se recomienda al menos 8 GB.
- Cabe en GPU consumer: sí, en todas las cuantizaciones habituales (Q4_K_M en adelante con margen amplio en tarjetas de 6-8 GB).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF. Para el modelo base en safetensors, transformers con aceleración por hardware.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| granite-4.1-3b-weight-edited-GGUF (este) | 3,4B | no disponible | Apache 2.0 | GGUF | Edición de pesos orientada a código |
| IBM Granite 4.1 3B (original) | ~3,4B | no disponible | Apache 2.0 | safetensors, GGUF | Modelo base sin edición |
| Qwen2.5-Coder-3B | 3,1B | 32K (típico) | Apache 2.0 | safetensors, GGUF | Referencia en código de tamaño similar |
| Llama-3.2-3B | 3,2B | 128K | Llama 3.2 Community | safetensors, GGUF | Modelo generalista de tamaño comparable |

La comparativa con Qwen2.5-Coder-3B y Llama-3.2-3B es orientativa: no se dispone de datos de rendimiento del modelo editado que permitan una comparación cuantitativa rigurosa.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al ser una edición de pesos sobre un modelo base, hereda los sesgos del Granite original, no evaluados aquí.
- Riesgo de alucinación inherente a modelos de 3B parámetros, especialmente en tareas de código donde puede generar APIs o funciones inexistentes.
- Contexto no documentado: no se puede garantizar el manejo de conversaciones o repositorios largos.
- Idioma limitado al inglés según la model card; el rendimiento en castellano no está verificado.
- La edición de pesos puede degradar capacidades generales del modelo base; no hay evaluación publicada que lo confirme o descarte.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base original de IBM antes de producción.
- Las cuantizaciones Q2_K y Q3_K_M tienen calidad reducida según la propia model card; para producción se recomienda Q4_K_M o superior.
- No se ofrecen cuantizaciones ponderadas (imatrix) en el momento de la publicación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/granite-4.1-3b-weight-edited-GGUF
- Modelo base: https://huggingface.co/zzzmahesh/granite-4.1-3b-weight-edited
- Página de descargas del autor: https://hf.tst.eu/model#granite-4.1-3b-weight-edited-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Análisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
