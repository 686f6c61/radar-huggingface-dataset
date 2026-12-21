# bartowski/GeneralReasoning_Relic-Y2K-20B-Chat-GGUF

## Resumen

Relic-Y2K-20B-Chat es un modelo de chat de 20B parametros desarrollado por GeneralReasoning, entrenado desde cero exclusivamente con texto escrito antes del ano 2000. Su corte de conocimiento esta fijado al 31 de diciembre de 1999, por lo que responde en el registro linguistico y con el marco conceptual de aquella epoca. El modelo esta disenado tanto para conversacion como para tareas de pronostico y estimacion planteadas "en la vispera del milenio".

La ficha corresponde a la version cuantizada en GGUF publicada por bartowski, generada con llama.cpp (release b13560) e imatrix. El checkpoint original tiene 20.356.438.400 parametros y el repositorio GGUF ocupa 246,4 GB en total, con 13 variantes de cuantizacion desde bf16 (40,72 GB) hasta IQ3_M (12,33 GB). El modelo base es GeneralReasoning/Relic-Y2K-20B-Chat y se distribuye bajo licencia Apache 2.0.

Su relevancia radica en ser un caso poco comun de modelo "point-in-time": util para investigacion sobre sesgos temporales, simulacion de perspectivas historicas y evaluacion de como los modelos de lenguaje razonan sin acceso a informacion posterior a una fecha de corte estricta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles especificos no disponibles) |
| Parametros totales | 20.356.438.400 (~20B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16, Q8_0, Q6_K, Q5_K_M, Q4_K_L, Q4_K_M, Q4_K_S, Q4_1, Q3_K_L, Q3_K_M, IQ3_M, Q4_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizacion de llama.cpp con imatrix) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de tratarse de un modelo transformer de 20B parametros. La model card indica que fue "construido desde cero sobre texto escrito antes de 2000", con corte de conocimiento el 31 de diciembre de 1999, orientado a conversacion y razonamiento en la voz de ese periodo y a preguntas de pronostico y estimacion formuladas como si fueran de finales de 1999.

No se especifican en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. Tampoco se mencionan innovaciones tecnicas como decodificacion especulativa (la model card indica explicitamente "Speculative decoding: no"). La cuantizacion se realizo con llama.cpp b13560 usando imatrix, lo que sugiere calibracion con un corpus de importancia para mejorar la fidelidad de las cuantizaciones bajas.

## Capacidades

- Generacion de texto conversacional en ingles con formato de chat tipo ChatML (`<|im_start|>`, `<|im_end|>`).
- Razonamiento y respuesta en el registro linguistico y marco conceptual de finales de los anos 90.
- Tareas de pronostico y estimacion planteadas con fecha de referencia del 31 de diciembre de 1999.
- Soporte de tool calling / function calling mediante formato XML especifico (`<tool_call>`, `<function=...>`, `<parameter=...>`), con definiciones de herramientas en el prompt de sistema.
- Capacidad de razonamiento multi-paso previo a la llamada a funcion (la model card permite razonamiento en lenguaje natural antes de la llamada, pero no despues).
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Simulacion de conversaciones historicas: el modelo responde como un interlocutor de finales de 1999, util para reconstrucciones narratives, juegos de rol ambientados en la epoca o material divulgativo sobre la cultura tecnologica del cambio de milenio.
- Investigacion sobre sesgos temporales: permite estudiar como un modelo entrenado con un corte estricto razona sobre tecnologia, sociedad o economia sin conocimiento posterior, y compararlo con modelos actuales.
- Pronostico contrafactual: planteando preguntas de estimacion "a fecha de 31 de diciembre de 1999" se pueden generar predicciones que sirvan de linea base para analisis retrospectivos de expectativas de la epoca.
- Evaluacion de tecnicas de cuantizacion: el repositorio ofrece 13 variantes GGUF con imatrix, lo que lo convierte en un banco de pruebas para medir el impacto de cada cuantizacion en calidad y rendimiento en llama.cpp.
- Integracion en agentes con tool calling: el formato XML documentado permite conectar el modelo a funciones externas (por ejemplo, consulta de precios o APIs simuladas) en pipelines de agentes experimentales.
- Docencia y formacion en IA: sirve como ejemplo didactico de modelo point-in-time, de prompt format tipo ChatML y de proceso de cuantizacion GGUF con imatrix.
- Generacion de contenido de ambientacion Y2K: guiones, dialogos o textos de ficcion con vocabulario y referencias propias de la transicion al ano 2000.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar KV cache):
  - bf16: ~40,7 GB
  - Q8_0 / Q6_K: ~21,6 GB
  - Q5_K_M: ~16,8 GB
  - Q4_K_M: ~15,6 GB (recomendada por el autor)
  - Q4_K_S: ~14,4 GB
  - Q3_K_M: ~12,9 GB
  - IQ3_M: ~12,3 GB
- GPU recomendadas: para bf16 se requiere una GPU de 48 GB o mas (A6000, A100 80GB, H100); para Q4_K_M caben en GPUs de 24 GB (RTX 3090, RTX 4090) con margen para contexto; para cuantizaciones Q3 o IQ3 puede ejecutarse en GPUs de 16 GB.
- Cabe en GPU de consumo: si, en RTX 4090/3090 (24 GB) con Q4_K_M o inferiores; en GPUs de 16 GB con Q3_K_M o IQ3_M.
- Opciones de despliegue: llama.cpp (formato nativo del repositorio), Ollama, LM Studio, y servidores compatibles con endpoints GGUF; la model card indica "endpoints_compatible".
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, el modelo se situa en la categoria de modelos densos de ~20B parametros en formato GGUF, pero no hay cifras de rendimiento que permitan una comparacion rigurosa con alternativas.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Relic-Y2K-20B-Chat (GGUF) | ~20B | No disponible | Apache 2.0 | GGUF | Corte de conocimiento 31-12-1999 |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Corte de conocimiento estricto al 31 de diciembre de 1999: el modelo no conoce hechos posteriores y puede producir respuestas desactualizadas o incorrectas si se le pregunta por eventos recientes.
- Entrenado unicamente en ingles; no se documenta soporte multilingue.
- Riesgo de alucinacion: como cualquier modelo generativo, puede inventar datos, especialmente en preguntas de pronostico o estimacion.
- Sesgos derivados del corpus pre-2000: es probable que refleje sesgos culturales, tecnologicos y sociales de la epoca, aunque no se documentan sesgos especificos.
- Longitud de contexto no disponible: no se puede garantizar el rendimiento en conversaciones largas o documentos extensos.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y la cuantizacion deben citarse conforme a la licencia.
- La model card incluye la etiqueta "(AI generated)" en la descripcion del modelo, lo que sugiere que parte del texto de la ficha original fue generado automaticamente; conviene verificar los detalles directamente en el modelo base.
- No se documenta soporte de decodificacion especulativa, lo que limita optimizaciones de latencia en produccion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y validacion comunitaria muy limitados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/bartowski/GeneralReasoning_Relic-Y2K-20B-Chat-GGUF
- Modelo base: https://huggingface.co/GeneralReasoning/Relic-Y2K-20B-Chat
- Cuantizacion recomendada Q4_K_M: https://huggingface.co/bartowski/GeneralReasoning_Relic-Y2K-20B-Chat-GGUF/blob/main/GeneralReasoning_Relic-Y2K-20B-Chat-Q4_K_M.gguf
- llama.cpp: https://github.com/ggml-org/llama.cpp/
- Release de llama.cpp b13560: https://github.com/ggml-org/llama.cpp/releases/tag/b13560
