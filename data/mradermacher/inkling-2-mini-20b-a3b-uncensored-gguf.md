# mradermacher/Inkling-2-Mini-20B-A3B-Uncensored-GGUF

## Resumen

Inkling-2-Mini-20B-A3B-Uncensored-GGUF es una distribución de pesos en formato GGUF del modelo Nitral-AI/Inkling-2-Mini-20B-A3B-Uncensored, publicada por mradermacher, un conocido mantenedor de cuantizaciones estáticas para llama.cpp. El modelo subyacente es un transformer de mezcla de expertos (MoE) con aproximadamente 19.950 millones de parámetros totales y una arquitectura que, por el sufijo "A3B", declara unos 3.000 millones de parámetros activos por token. La variante "Uncensored" indica que el modelo base ha sido desalineado o desprovisto de los filtros de rechazo habituales, y la etiqueta "vision" sugiere capacidades multimodales a través de los ficheros mmproj incluidos.

El repositorio ofrece un conjunto completo de cuantizaciones estáticas (desde Q2_K hasta Q8_0, más IQ4_XS) junto con dos versiones del proyector multimodal (mmproj-f16 y mmproj-Q8_0), lo que permite desplegar el modelo en hardware de consumo con llama.cpp u Ollama. La licencia declarada es Apache 2.0, lo que facilita su uso comercial, aunque la naturaleza "uncensored" del modelo exige una revisión de seguridad propia en producción.

La relevancia de esta ficha radica en que concentra en un único repositorio los artefactos necesarios para ejecutar un MoE de ~20B con visión en equipos locales, algo poco habitual en modelos de este tamaño. No obstante, la información pública disponible es escasa: no se detallan la longitud de contexto, la composición del dataset de entrenamiento ni resultados de benchmarks, por lo que muchos campos de esta ficha se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), con módulo de visión (mmproj) |
| Parametros totales | 19.953.319.680 (~19,95 B) |
| Parametros activos | ~3 B (según el sufijo "A3B"; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; mmproj en f16 y Q8_0 |
| Idiomas soportados | en (inglés) según la model card; resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas) y safetensors (modelo base) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con enrutamiento disperso, tal como indican las etiquetas "mixture-of-experts", "expert-pruning" y "reap" (Reap the Experts, una técnica de poda de expertos). El sufijo "A3B" sugiere que, aunque el modelo contiene cerca de 20.000 millones de parámetros, solo se activan alrededor de 3.000 millones por token, lo que reduce el coste computacional en inferencia. La etiqueta "inkling2_loop" apunta a una arquitectura propietaria o derivada denominada Inkling 2, de la que no hay documentación pública en la información proporcionada.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras fases de alineación. La calificación "Uncensored" implica que el ajuste de alineación fue revertido o eliminado respecto al modelo original, pero se desconoce el método exacto empleado (abliteration, fine-tuning con datos sin censura, etc.). La presencia de un proyector multimodal (mmproj) confirma que el modelo incorpora un codificador visual, aunque no se especifica qué encoder se utiliza ni la resolución de imagen soportada.

## Capacidades

- Generación de texto conversacional en inglés, orientada a diálogo multi-turno.
- Capacidades de visión: los ficheros mmproj permiten procesar imágenes junto con texto (descripción, VQA, OCR básico), aunque no se detalla el alcance.
- Razonamiento y matemáticas: no hay evidencia documentada de modos de razonamiento extendido ni de etiquetas think en la model card.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Multilingüismo: limitado al inglés según la model card; no se declaran otros idiomas.
- Modo "uncensored": ausencia de filtros de rechazo, lo que permite generar contenido que otros modelos bloquearían.

## Casos de uso

- Asistente conversacional local con visión: el modelo puede mantener diálogos multi-turno e incorporar imágenes gracias a los ficheros mmproj, lo que permite construir asistentes de escritorio que describan capturas de pantalla o fotografías sin enviar datos a la nube.
- Procesamiento de documentos con OCR asistido: combinando el módulo visual con el LLM, se pueden extraer y resumir textos de imágenes o PDFs escaneados en entornos con requisitos de privacidad.
- Generación creativa sin restricciones: la variante uncensored es adecuada para escritura de ficción, guiones o contenido para adultos donde los modelos alineados rechazarían la petición; requiere revisión legal y de políticas internas.
- Investigación sobre alineación y seguridad: sirve como modelo de referencia para estudiar comportamientos no filtrados, sesgos y riesgos de modelos "uncensored" en comparación con sus versiones alineadas.
- Despliegue en hardware de consumo: con cuantizaciones Q4_K_M (13,5 GB) o IQ4_XS (11,4 GB), el modelo cabe en GPUs de 16-24 GB (RTX 4080/4090) y permite inferencia local con llama.cpp u Ollama.
- Prototipado rápido de aplicaciones multimodales: al estar en GGUF, se integra fácilmente en scripts de Python con llama-cpp-python para validar ideas de producto antes de invertir en infraestructura GPU.
- Fine-tuning ligero o experimentación con LoRA: el modelo base en safetensors (Apache 2.0) permite ajustes posteriores sobre el MoE, aunque el coste de entrenamiento de un MoE de 20B es elevado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin caché KV):
  - Q2_K: ~8,5 GB
  - IQ4_XS: ~11,4 GB
  - Q4_K_M: ~13,5 GB
  - Q5_K_M: ~15,3 GB
  - Q6_K: ~18,1 GB
  - Q8_0: ~21,4 GB
  - F16: ~40 GB (estimado a partir de 19,95 B parámetros)
- Proyector multimodal: añadir 0,4 GB (Q8_0) o 0,7 GB (f16).
- GPU recomendadas:
  - Consumer: RTX 4090 (24 GB) para Q6_K/Q8_0; RTX 4080 (16 GB) para Q4_K_M/IQ4_XS; RTX 4060 Ti 16 GB para Q4_K_S.
  - Profesional: A100 40/80 GB, H100 80 GB para F16 o Q8_0 con contexto largo.
- ¿Cabe en consumer GPU? Sí, en GPUs de 12-24 GB con cuantizaciones Q4 y Q5; las versiones Q2/Q3 caben en 8-10 GB pero con pérdida de calidad notable.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python; también es posible usar vLLM o TGI con el modelo base en safetensors (no con GGUF).
- Latencia y throughput: no disponibles. Al ser un MoE con ~3 B activos, se espera un throughput superior al de un modelo denso de 20B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-20B-A3B-Uncensored (este) | ~19,95 B / ~3 B | no disponible | Apache 2.0 | GGUF, safetensors | MoE con visión y variante uncensored |
| Qwen3-30B-A3B (referencia de mradermacher) | 30 B / 3 B | 32k (típico en Qwen3) | Apache 2.0 | GGUF, safetensors | MoE sin visión, alineado; existe variante abliterated |
| Mixtral 8x7B | 46,7 B / 12,9 B | 32k | Apache 2.0 | GGUF, safetensors | MoE denso en activaciones, sin visión |
| Llama 3.1 8B | 8 B / 8 B | 128k | Llama 3.1 Community | GGUF, safetensors | Denso, sin visión, muy extendido |

La comparación directa con Qwen3-30B-A3B es la más pertinente por tratarse de otro MoE con ~3 B activos y cuantizaciones del mismo autor, aunque Inkling-2-Mini añade visión y elimina la alineación. Frente a Mixtral, este modelo activa muchos menos parámetros por token, lo que reduce el coste de inferencia. No hay datos de rendimiento que permitan comparar calidad.

## Limitaciones y advertencias

- Modelo "uncensored": no aplica filtros de rechazo, por lo que puede generar contenido ofensivo, ilegal o peligroso; es imprescindible implementar moderación propia en producción.
- Riesgo de alucinación: al no haber benchmarks ni documentación del entrenamiento, no se puede estimar su fiabilidad factual; se recomienda validación humana en dominios sensibles.
- Idiomas: solo se declara inglés; el rendimiento en castellano es desconocido y probablemente deficiente.
- Contexto: se desconoce la longitud máxima de contexto; no se debe asumir ventanas largas sin pruebas.
- Visión: el proyector multimodal está presente, pero no se documenta la resolución, el encoder ni la calidad; requiere validación empírica.
- Licencia Apache 2.0: permite uso comercial, pero el usuario asume toda la responsabilidad legal sobre el contenido generado y sobre posibles infracciones de derechos de terceros en los datos de entrenamiento (no documentados).
- Procedencia del modelo base: Nitral-AI no es un laboratorio ampliamente documentado; la arquitectura "inkling2_loop" carece de paper o documentación pública en la información disponible.
- Sin garantías de mantenimiento: el repositorio tiene 0 likes y fue creado en diciembre de 2026; no hay evidencia de soporte a largo plazo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Inkling-2-Mini-20B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Nitral-AI/Inkling-2-Mini-20B-A3B-Uncensored
- Cuantizaciones imatrix (i1): https://huggingface.co/mradermacher/Inkling-2-Mini-20B-A3B-Uncensored-i1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#Inkling-2-Mini-20B-A3B-Uncensored-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- GitHub del autor: https://github.com/mradermacher
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de perplejidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
