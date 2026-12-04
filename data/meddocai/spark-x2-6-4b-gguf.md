# MedDocAI/Spark-X2.6-4B-GGUF

## Resumen

Spark-X2.6-4B es un modelo de lenguaje de 4.112.079.360 parametros (aproximadamente 4,1 mil millones) desarrollado por XHToken, distribuido bajo licencia Apache-2.0. Esta ficha concreta corresponde al re-host que MedDocAI publica en Hugging Face de las cuantizaciones GGUF generadas por bartowski a partir del modelo original `XHToken/Spark-X2.6-4B`, cuyo checkpoint base es `XHToken/Spark-X2.6-4B-Base`. MedDocAI redistribuye los pesos sin modificar, preservando la licencia original tal como exige la seccion 4(a) de Apache-2.0.

El repositorio ofrece dos ficheros GGUF: Q6_K (3.611.148.928 bytes, unos 3,36 GiB) y Q4_K_M (2.621.104.768 bytes, unos 2,44 GiB). La cuantizacion se ha realizado con imatrix, segun las etiquetas del repositorio, lo que suele mejorar la fidelidad de los pesos cuantizados respecto a una cuantizacion estandar. El modelo esta orientado a uso conversacional y es compatible con endpoints de inferencia.

La relevancia de esta ficha es practica: permite ejecutar un modelo de ~4B parametros en hardware de consumo mediante llama.cpp u Ollama, con dos niveles de cuantizacion que equilibran tamano y calidad. No obstante, la informacion publica disponible es muy limitada: no se detallan arquitectura interna, contexto, idiomas ni resultados de benchmarks, por lo que las evaluaciones de rendimiento quedan pendientes de validacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer, segun convencion; no confirmado en la informacion) |
| Parametros totales | 4.112.079.360 |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K y Q4_K_M (GGUF, generadas por bartowski con imatrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (Copyright 2026 XHToken) |
| Formato de pesos | GGUF (safetensors en el modelo original) |

## Arquitectura y entrenamiento

No se dispone de informacion publica sobre la arquitectura interna del modelo en la documentacion proporcionada. Por el numero de parametros (4,1B) y el formato de distribucion (GGUF para llama.cpp), se trata de un modelo denso orientado a inferencia local, pero no se confirma si emplea attention estandar, atencion lineal u otra variante. El modelo base es `XHToken/Spark-X2.6-4B-Base`, y el modelo final `XHToken/Spark-X2.6-4B` incorpora presumiblemente un ajuste conversacional, aunque no se detalla el proceso de alineacion (SFT, RLHF o DPO).

Tampoco se especifican el volumen de tokens de entrenamiento, la composicion del dataset ni innovaciones tecnicas como decodificacion especulativa. La unica informacion tecnica concreta es el proceso de cuantizacion: bartowski genero los ficheros GGUF, y MedDocAI verifico y redistribuyo los pesos sin alterarlos, documentando hashes SHA-256 para ambos ficheros (Q6_K: `3a57c7c781fa8faa3ff20dc144acc04c2d63a3a01ad8a5504ed97655169db3a3`; Q4_K_M: `30b77e2ede85c37da7071048c91fcf47c3e8cbfad51971640530f8ba9753301a`).

## Capacidades

- Generacion de texto conversacional: el modelo esta etiquetado como "conversational" y su uso previsto es el dialogo multi-turno.
- Compatibilidad con endpoints de inferencia: la etiqueta `endpoints_compatible` indica que puede desplegarse en infraestructuras de inferencia estandar.
- Ejecucion local: el formato GGUF permite su uso con llama.cpp, Ollama y otros runners compatibles.
- Tool calling / function calling: no disponible en la informacion.
- Razonamiento multi-paso y agentes: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion.
- Vision, audio o modo thinking: no disponible en la informacion.

## Casos de uso

- Asistente conversacional local: el modelo puede desplegarse en un portatil o estacion de trabajo con GPU de consumo usando el fichero Q4_K_M (unos 2,44 GiB), lo que permite mantener conversaciones sin conexion a servicios en la nube.
- Prototipado rapido de chatbots: gracias a su tamano contenido y a la compatibilidad con endpoints, permite iterar sobre prompts y flujos conversacionales con coste de infraestructura bajo.
- Procesamiento por lotes de texto en CPU: con llama.cpp y la cuantizacion Q4_K_M, es viable ejecutar tareas de generacion o resumen sobre lotes de documentos en servidores sin GPU dedicada.
- Educacion e investigacion: sirve como modelo de referencia para experimentos con cuantizacion GGUF y para comparar la degradacion de calidad entre Q6_K y Q4_K_M.
- Integracion en aplicaciones de escritorio: al caber en memoria de equipos modestos, puede embeberse en herramientas ofimaticas o asistentes de escritorio que requieran inferencia local.
- Evaluacion de pipelines de cuantizacion: util para validar flujos de trabajo basados en imatrix y comparar hashes y ficheros entre re-hosts, dado que el repositorio documenta verificaciones de integridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GiB para Q4_K_M y 3,5-4 GiB para Q6_K, incluyendo overhead del contexto.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM (RTX 3060, RTX 4060, RTX 4090); tambien viable en CPU.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas graficas actuales con 6 GB o mas; en GPUs de 4 GB puede requerir contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; el modelo original en safetensors podria servirse con vLLM o TGI, aunque no se confirma.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Spark-X2.6-4B (esta ficha) | 4,1B | no disponible | Apache-2.0 | GGUF (Q6_K, Q4_K_M) | Re-host de MedDocAI; cuantizacion imatrix |
| Modelos comparables de ~4B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion para establecer comparacion |

No se dispone de informacion suficiente para comparar con alternativas concretas de la misma categoria sin inventar datos.

## Limitaciones y advertencias

- Informacion tecnica muy limitada: se desconoce la arquitectura exacta, el contexto maximo, los idiomas y el proceso de entrenamiento, lo que dificulta evaluar su idoneidad en produccion.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de este tamano; no hay evaluaciones publicadas que lo cuantifiquen.
- Sesgos: no documentados; al no conocerse la composicion del dataset de entrenamiento, no pueden evaluarse sesgos especificos.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero exige conservar avisos de copyright y la licencia; MedDocAI no esta avalado por XHToken (seccion 6 de Apache-2.0).
- El repositorio de cuantizacion original de bartowski no incluye fichero LICENSE, por lo que la licencia aplicable es la del modelo original de XHToken.
- Verificacion de integridad: conviene comprobar los hashes SHA-256 publicados antes de usar los ficheros en produccion.
- No hay garantias de soporte ni mantenimiento por parte del autor original ni del re-host.

## Enlaces

- Repositorio Hugging Face (esta ficha): https://huggingface.co/MedDocAI/Spark-X2.6-4B-GGUF
- Modelo original: https://huggingface.co/XHToken/Spark-X2.6-4B
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B-Base
- Cuantizaciones de bartowski: https://huggingface.co/bartowski/Spark-X2.6-4B-GGUF
