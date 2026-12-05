# elrashid/gemma-2-9b-it-HQQ-2bit

## Resumen

`elrashid/gemma-2-9b-it-HQQ-2bit` es una cuantizacion del modelo `google/gemma-2-9b-it` realizada con la herramienta HQQ (Half-Quadratic Quantization) en su version 0.2.8.post1, con un tamano de grupo de 64 y aritmetica en bfloat16. El autor es elrashid y el repositorio contiene una copia guardada de los pesos cuantizados a 2 bits, generados a partir del modelo original de Google. El modelo base es un transformer decoder-only de 9.000 millones de parametros, instruido mediante fine-tuning, perteneciente a la familia Gemma 2.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 9B en entornos con recursos muy limitados: el repositorio ocupa 4,5 GB, lo que supone una reduccion drastica frente a los aproximadamente 18 GB que ocupan los pesos en bfloat16. HQQ es una tecnica de cuantizacion post-entrenamiento que no requiere calibracion con datos y que preserva razonablemente el rendimiento del modelo original, lo que la hace atractiva para despliegues en GPU de consumo y para experimentacion con modelos grandes en hardware modesto.

No obstante, debe tenerse en cuenta que la model card es extremadamente escueta: no se documentan resultados de evaluacion, idiomas soportados ni detalles sobre el impacto de la cuantizacion en la calidad. La licencia es la Gemma License, heredada del modelo base, lo que impone restricciones de uso comercial que el usuario debe revisar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 2), segun modelo base |
| Parametros totales | 9.000 millones (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Gemma 2 9B soporta 8.192 tokens, pero no se confirma en la model card) |
| Tipos de cuantizacion | 2 bits con HQQ, group size 64, aritmetica en bfloat16 |
| Idiomas soportados | No disponible |
| Licencia | Gemma License |
| Formato de pesos | Pesos cuantizados guardados por HQQ (formato propio de la libreria, no safetensors estandar ni GGUF) |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base `google/gemma-2-9b-it`, un transformer decoder-only de 9.000 millones de parametros desarrollado por Google. La model card de esta cuantizacion no aporta detalles adicionales sobre la arquitectura interna, los datos de entrenamiento ni el proceso de alineacion (RLHF/DPO) del modelo original; esa informacion debe consultarse en la model card oficial de Gemma 2 9B IT.

La innovacion tecnica de este repositorio es la cuantizacion HQQ a 2 bits con group size 64. HQQ es un metodo de cuantizacion post-entrenamiento que aproxima los pesos mediante una solucion de minimos cuadrados half-quadratic, sin necesidad de datos de calibracion. Segun la model card, la cuantizacion se realiza en memoria en cada carga y los archivos del repositorio son una copia guardada de los pesos resultantes; el autor indica que los mismos pesos pueden regenerarse desde el modelo fuente con la misma herramienta y configuracion (hqq 0.2.8.post1, torch 2.13.0, transformers 5.20.2).

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base instruido Gemma 2 9B IT.
- Razonamiento y respuesta a instrucciones, segun el fine-tuning del modelo original.
- Generacion de codigo y matematicas, capacidades propias del modelo base (no verificadas en esta cuantizacion).
- Soporte multilingue: no disponible en la informacion proporcionada.
- Tool calling / function calling: no documentado en esta cuantizacion.
- Capacidades de agente o razonamiento multi-paso: no documentadas.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Experimentacion en GPU de consumo: al ocupar 4,5 GB, el modelo puede cargarse en tarjetas con 6-8 GB de VRAM, lo que permite probar un modelo de 9B en hardware de gama media sin recurrir a APIs externas.
- Prototipado rapido de asistentes conversacionales: util para validar flujos de chatbot antes de migrar a una version de mayor precision o a un despliegue en produccion.
- Investigacion sobre cuantizacion: sirve como referencia para estudiar el impacto de HQQ a 2 bits en la calidad de las respuestas frente al modelo original en bfloat16.
- Despliegue en entornos con memoria limitada: adecuado para entornos de desarrollo, notebooks o contenedores con restricciones de RAM/VRAM donde no cabe la version completa.
- Evaluacion comparativa de tecnicas de cuantizacion: permite comparar HQQ 2 bits con otras alternativas (GPTQ, AWQ, GGUF Q4) sobre el mismo modelo base.
- Educacion y demos: facilita mostrar las capacidades de un modelo de 9B en talleres o charlas sin necesidad de infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,5-6 GB, segun el tamano del repositorio (4,5 GB) mas overhead de activaciones y cache KV.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090; tambien cabe en GPUs de 8 GB con margen ajustado.
- Cabe en GPU de consumo: si, en la mayoria de GPUs con 8 GB o mas de VRAM.
- Opciones de despliegue: la cuantizacion HQQ requiere la libreria `hqq` junto con `transformers`; no se documenta compatibilidad con llama.cpp, Ollama o vLLM en la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| elrashid/gemma-2-9b-it-HQQ-2bit | 9B | No disponible | HQQ 2 bits | Gemma License | Hugging Face |
| google/gemma-2-9b-it | 9B | 8.192 tokens (modelo base) | bfloat16 | Gemma License | Hugging Face |
| Otras cuantizaciones de Gemma 2 9B (GPTQ, AWQ, GGUF) | 9B | 8.192 tokens (modelo base) | 4-8 bits tipicamente | Gemma License | Hugging Face |

La comparativa se limita al modelo base y a otras cuantizaciones del mismo modelo, ya que no se dispone de datos de rendimiento de esta version que permitan una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- La cuantizacion a 2 bits puede degradar la calidad de las respuestas respecto al modelo en bfloat16; no se aportan evaluaciones que cuantifiquen esta perdida.
- Riesgo de alucinacion inherente al modelo base, potencialmente amplificado por la cuantizacion agresiva.
- Sesgos conocidos del modelo base Gemma 2, no documentados en esta model card.
- Idiomas soportados no especificados; se desconoce el impacto de la cuantizacion en idiomas distintos del ingles.
- La licencia Gemma License impone restricciones de uso comercial y obligaciones de atribucion; debe revisarse antes de cualquier despliegue en produccion.
- El formato de pesos es propio de HQQ, lo que limita la portabilidad a otros runtimes (llama.cpp, Ollama, vLLM) sin conversion adicional.
- La model card no documenta el proceso de calibracion ni validacion de la cuantizacion, por lo que la fidelidad respecto al modelo original no esta verificada.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni validacion externa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/elrashid/gemma-2-9b-it-HQQ-2bit
- Modelo base: https://huggingface.co/google/gemma-2-9b-it
- Libreria HQQ: no disponible en la informacion proporcionada
- Paper de HQQ: no disponible en la informacion proporcionada
- Blog o demo: no disponible en la informacion proporcionada
