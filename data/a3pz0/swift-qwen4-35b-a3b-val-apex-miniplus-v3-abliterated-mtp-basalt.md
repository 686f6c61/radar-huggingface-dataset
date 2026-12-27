# A3Pz0/Swift-Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-Abliterated-MTP-basalt

## Resumen

Swift-Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-Abliterated-MTP-basalt es un modelo publicado en Hugging Face por el usuario A3Pz0 el 26 de diciembre de 2026. El identificador sugiere una variante derivada de la familia Qwen4 con 35B de parametros totales y 3B activos (esquema MoE), modificada mediante tecnicas de "abliteration" y con soporte de MTP (multi-token prediction). La model card distribuida con el repositorio contiene unicamente la declaracion de licencia, sin descripcion tecnica, datos de entrenamiento ni resultados de evaluacion.

El modelo se distribuye bajo licencia Apache 2.0, lo que permite uso comercial, modificacion y redistribucion con atribucion. En el momento de la consulta el repositorio registra 0 descargas y 0 likes, y no consta informacion sobre pipeline, idiomas soportados, formatos de pesos ni requisitos de hardware.

Dado que la unica informacion verificable es el identificador, la licencia y las fechas de creacion y actualizacion, esta ficha recoge esos datos y marca explicitamente como "no disponible" cualquier especificacion no documentada por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el identificador sugiere Mixture of Experts de la familia Qwen4) |
| Parametros totales | 35B (segun el identificador; no confirmado en la model card) |
| Parametros activos | 3B (segun el identificador; no confirmado en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura en la model card. El nombre del repositorio sugiere un modelo de tipo Mixture of Experts con 35B de parametros totales y 3B activos, probablemente derivado de la familia Qwen4, con soporte de multi-token prediction (MTP) y sometido a un proceso de abliteration (eliminacion de direcciones de rechazo en los pesos). Ninguno de estos extremos esta confirmado por documentacion del autor.

Tampoco consta informacion sobre el dataset de entrenamiento, el numero de tokens procesados, la composicion de los datos, la existencia de fases de RLHF o DPO ni innovaciones tecnicas adicionales.

## Capacidades

- No se documentan capacidades especificas en la model card.
- Por el identificador se puede inferir generacion de texto y, si se confirma la arquitectura MoE, eficiencia computacional en inferencia con 3B de parametros activos.
- El sufijo "MTP" sugiere soporte de multi-token prediction, pero no hay confirmacion tecnica en la informacion disponible.
- El sufijo "Abliterated" sugiere que se han modificado los pesos para reducir rechazos, sin documentacion de como afecta esto al comportamiento.
- Soporte de tool calling, agentes, vision, audio y capacidades multilingues: no disponible.

## Casos de uso

- Evaluacion comparativa de variantes abliterated: investigadores que estudian el efecto de la abliteration sobre el rendimiento y la seguridad pueden usar este modelo como caso de estudio frente a la version base de Qwen4, siempre que se documenten los resultados.
- Experimentacion con arquitecturas MoE de 35B/3B: util para medir latencia y throughput en entornos con recursos limitados, dado que solo 3B parametros estarian activos por token si se confirma la arquitectura.
- Pruebas de multi-token prediction: si el sufijo MTP corresponde a esa tecnica, el modelo puede servir para validar mejoras de velocidad de decodificacion en pipelines de generacion.
- Benchmarking interno de cuantizacion: al no haber formatos publicados, el equipo que lo despliegue puede generar sus propias cuantizaciones GGUF o AWQ y comparar calidad frente al modelo original.
- Prototipado de asistentes conversacionales en entornos de investigacion: la licencia Apache 2.0 permite integrarlo en prototipos sin restricciones comerciales, aunque sin garantias de calidad documentadas.
- Estudio de sesgos y seguridad en modelos abliterated: util para analizar como la eliminacion de direcciones de rechazo afecta a la tasa de respuestas daninas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia teorica, un modelo de 35B parametros en FP16 requiere aproximadamente 70 GB de VRAM; en cuantizacion de 4 bits, en torno a 18-20 GB, pero estos calculos no estan confirmados por el autor.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; si se confirma el tamano de 35B, cabria en GPUs de 24 GB o mas solo con cuantizacion agresiva.
- Opciones de despliegue: no disponible (no se indican formatos compatibles con vLLM, llama.cpp, Ollama o TGI).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-Abliterated-MTP-basalt | 35B / 3B activos (segun identificador) | No disponible | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen4 (familia base) | No disponible | No disponible | No disponible | No disponible |
| Alternativas MoE de ~35B | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa rigurosa con modelos comparables.

## Limitaciones y advertencias

- La model card no contiene informacion tecnica: no hay descripcion de arquitectura, entrenamiento, evaluacion ni uso previsto.
- El sufijo "Abliterated" indica que los pesos han sido modificados para reducir mecanismos de rechazo; esto puede aumentar el riesgo de generar contenido danino o inapropiado en produccion.
- No hay resultados de benchmarks que permitan estimar la calidad del modelo frente a la version base.
- El repositorio registra 0 descargas y 0 likes, lo que impide valorar su adopcion o verificacion por parte de la comunidad.
- No consta informacion sobre sesgos, idiomas soportados ni limitaciones de contexto.
- La licencia Apache 2.0 permite uso comercial, pero el despliegue en produccion sin documentacion tecnica conlleva un riesgo elevado de comportamiento impredecible.
- El modelo se ha creado el 26 de diciembre de 2026 y no se ha actualizado desde entonces; no hay historial de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/A3Pz0/Swift-Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-Abliterated-MTP-basalt
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
