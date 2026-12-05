# elrashid/Phi-4-mini-instruct-GGUF

## Resumen

Phi-4-mini-instruct es un modelo de lenguaje de tipo transformer decoder-only desarrollado por Microsoft Research, disenado para tareas de razonamiento, generacion de codigo y conversacion en un formato compacto de aproximadamente 3.800 millones de parametros. Esta ficha cubre la version cuantizada en GGUF publicada por el usuario elrashid, que convierte y cuantiza el modelo original de Microsoft a formatos optimizados para inferencia en CPU y GPU con llama.cpp.

La relevancia de esta variante radica en su empaquetado: ofrece cinco niveles de cuantizacion (F16, Q8_0, Q4_K_M, Q3_K_M y Q2_K) generados con llama-cpp-python 0.3.38 sobre el commit f5e6915c de llama.cpp, lo que permite desplegar el modelo en hardware de consumo con huellas de memoria que van desde aproximadamente 2 GB hasta 7,7 GB. El modelo base hereda la licencia MIT, lo que facilita su uso comercial sin restricciones adicionales.

Al tratarse de una republicacion de pesos cuantizados y no de un modelo entrenado desde cero, las capacidades, el contexto y el comportamiento son los del Phi-4-mini-instruct original; esta ficha documenta tanto las especificaciones del artefacto GGUF como las caracteristicas conocidas del modelo base cuando estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Phi-4-mini-instruct); no se detalla en la model card de la cuantizacion |
| Parametros totales | 3.836.021.856 (aproximadamente 3,8 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | F16, Q8_0, Q4_K_M, Q3_K_M, Q2_K |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El artefacto publicado es una cuantizacion del modelo microsoft/Phi-4-mini-instruct, no un entrenamiento nuevo. El proceso documentado en la model card es el siguiente: F16.gguf se convierte directamente desde los pesos fuente del modelo base, y el resto de ficheros (Q8_0, Q4_K_M, Q3_K_M y Q2_K) se generan cuantizando F16.gguf con los ajustes por defecto del cuantizador del runtime. La herramienta empleada es llama-cpp-python 0.3.38, compilada sobre el commit f5e6915c28f10330885fcb9243a93ae98d3115ab de llama.cpp.

No se proporcionan en esta informacion datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base utilizo RLHF, DPO u otras tecnicas de alineacion. Tampoco se detallan innovaciones arquitectonicas especificas del modelo base mas alla de su naturaleza transformer decoder-only.

## Capacidades

- Generacion de texto conversacional en formato instruct, segun la etiqueta `conversational` del repositorio.
- Razonamiento y resolucion de problemas de nivel medio, heredados del modelo base Phi-4-mini-instruct.
- Generacion de codigo y asistencia en tareas de programacion, capacidad propia de la familia Phi-4-mini.
- Compatibilidad con endpoints de inferencia (etiqueta `endpoints_compatible`), lo que sugiere integracion con infraestructuras de despliegue estandar.
- Ejecucion en llama.cpp y derivados (llama-cpp-python, Ollama, etc.) gracias al formato GGUF.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling, agentes o modos de razonamiento extendido: no disponible en la informacion proporcionada para esta variante.

## Casos de uso

- Despliegue en portatiles y equipos sin GPU dedicada: con la cuantizacion Q4_K_M (aproximadamente 2,3 GB), el modelo puede ejecutarse en CPU mediante llama.cpp u Ollama, lo que permite prototipar asistentes conversacionales en hardware modesto.
- Asistencia de codigo en entornos locales: la variante Q8_0 ofrece una calidad cercana a F16 con la mitad de memoria, adecuada para autocompletado y explicacion de fragmentos de codigo en IDE sin enviar datos a la nube.
- Procesamiento por lotes en servidores con GPU de consumo: la version F16 (aproximadamente 7,7 GB) cabe en tarjetas con 8 GB o mas de VRAM, permitiendo tareas de resumen y clasificacion de documentos a pequena escala.
- Chatbot de atencion al cliente en entornos con requisitos de privacidad: al ejecutarse localmente y bajo licencia MIT, se puede integrar en infraestructura propia sin dependencias de terceros.
- Educacion y experimentacion: el rango de cinco cuantizaciones permite comparar el impacto de la precision numerica en la calidad de las respuestas, util en docencia e investigacion sobre cuantizacion.
- Filtrado y preprocesado de datos en pipelines: la variante Q2_K (aproximadamente 1,9 GB) posibilita clasificacion rapida de grandes volumenes de texto en maquinas con recursos limitados, aceptando cierta perdida de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta cuantizacion no incluye metricas de MMLU, HumanEval, GSM8K ni comparaciones de perplejidad entre las distintas cuantizaciones.

## Requisitos de hardware

- VRAM/RAM estimada por cuantizacion (calculada a partir de los 3.836 millones de parametros y los bits por peso; el valor real depende de la implementacion):
  - Q2_K: aproximadamente 1,9 GB.
  - Q3_K_M: aproximadamente 2,2 GB.
  - Q4_K_M: aproximadamente 2,3 GB.
  - Q8_0: aproximadamente 4,1 GB.
  - F16: aproximadamente 7,7 GB.
- GPU recomendadas: cualquier GPU con VRAM suficiente para la cuantizacion elegida; F16 requiere al menos 8 GB (RTX 3060 Ti, RTX 4060 Ti, RTX 4070 o superiores). Las variantes Q4_K_M y Q8_0 caben en GPUs de 4-6 GB.
- Cabe en GPU de consumo: si, en todas las cuantizaciones con una GPU de 8 GB o mas; las variantes Q2_K a Q4_K_M funcionan incluso en equipos integrados o con GPU de gama baja.
- Opciones de despliegue: llama.cpp, llama-cpp-python (version usada para generar los ficheros: 0.3.38), Ollama y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| elrashid/Phi-4-mini-instruct-GGUF (esta ficha) | 3,8 mil millones | No disponible | MIT | GGUF (5 cuantizaciones) | Hugging Face |
| microsoft/Phi-4-mini-instruct (modelo base) | 3,8 mil millones | No disponible | MIT | Safetensors | Hugging Face |
| Otras cuantizaciones GGUF del mismo modelo base | 3,8 mil millones | No disponible | MIT | GGUF | No disponible en la informacion |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de esta variante con alternativas de la misma categoria.

## Limitaciones y advertencias

- Al ser una cuantizacion, las variantes Q2_K y Q3_K_M pueden degradar la calidad de las respuestas y la coherencia en comparacion con F16; se recomienda validar la cuantizacion elegida en la tarea concreta.
- Riesgo de alucinacion inherente al modelo base: no hay datos en esta informacion sobre mitigaciones especificas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Cobertura de idiomas: no disponible; no se garantiza un rendimiento adecuado en castellano sin evaluacion previa.
- Licencia MIT: permite uso comercial y modificacion, pero se debe conservar el aviso de copyright correspondiente; la model card indica que los ficheros mantienen la licencia del modelo fuente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria de la calidad de la cuantizacion.
- La fecha de creacion indicada (2026-12-05) es posterior a la de esta ficha; conviene verificar la integridad de los ficheros antes de usarlos en produccion.

## Enlaces

- Repositorio de la cuantizacion: https://huggingface.co/elrashid/Phi-4-mini-instruct-GGUF
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- llama.cpp: https://github.com/ggml-org/llama.cpp
- llama-cpp-python: https://github.com/abetlen/llama-cpp-python
- Ollama: https://ollama.com
