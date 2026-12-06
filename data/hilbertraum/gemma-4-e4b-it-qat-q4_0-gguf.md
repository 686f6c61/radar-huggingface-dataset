# HilbertRaum/gemma-4-E4B-it-qat-q4_0-GGUF

## Resumen

Gemma 4 E4B Instruct es un modelo de lenguaje de Google, distribuido originalmente en formato GGUF con cuantizacion QAT (quantization-aware training) Q4_0. Esta ficha concreta corresponde a una copia espejo publicada por HilbertRaum, que mantiene una réplica sin modificar del fichero oficial `google/gemma-4-E4B-it-qat-q4_0-gguf` para garantizar la disponibilidad del binario exacto que su aplicación de escritorio ha validado y probado.

El modelo base, `google/gemma-4-E4B-it`, cuenta con 7.463.013.674 parametros totales segun los safetensors del repositorio base, y esta pensado para ejecucion local en equipos de consumo. La version QAT Q4_0 reduce el peso a 5,2 GB, lo que permite inferencia en GPUs de 6 GB de VRAM o en sistemas con 12 GB de RAM sin GPU dedicada utilizable.

Su relevancia practica radica en que combina la familia Gemma de Google con una cuantizacion entrenada (no post-hoc), lo que suele preservar mejor la calidad que una cuantizacion a posteriori. La licencia Apache 2.0 del modelo original facilita su uso comercial y su integracion en pipelines de produccion. No se dispone de informacion detallada sobre arquitectura interna, contexto o composicion del dataset en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Google Gemma 4 E4B) |
| Parametros totales | 7.463.013.674 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la configuracion de ejemplo de llama.cpp usa `-c 8192`) |
| Tipos de cuantizacion | QAT Q4_0 (unico fichero publicado) |
| Idiomas soportados | no disponible (el benchmark interno evalua aleman e ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (fichero `gemma-4-E4B_q4_0-it.gguf`, 5,2 GB) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la documentacion proporcionada. Por la denominacion "Gemma 4 E4B" y el tamano de parametros (7,46 mil millones), se trata de un transformer de la familia Gemma de Google, pero no se confirma en la model card el tipo exacto (denso o MoE), la composicion del dataset, el numero de tokens de entrenamiento ni si hubo fases de RLHF o DPO.

La innovacion tecnica destacable de esta version es la cuantizacion QAT (quantization-aware training) a Q4_0: el modelo se entrena teniendo en cuenta la cuantizacion, de modo que los pesos finales en 4 bits conservan mejor la calidad que una cuantizacion post-entrenamiento equivalente. El fichero GGUF es compatible con llama.cpp y con la aplicacion de escritorio HilbertRaum, que verifica su integridad mediante SHA-256 (`676c35070db6dbe52f93e9c864ee0fba4eddea94b9c875d9cb10daff453fbaee`).

## Capacidades

- Generacion de texto conversacional en modo instruct (sufijo `-it`).
- Razonamiento y respuesta a instrucciones de proposito general.
- Capacidades multilingues: el benchmark interno del publicador evalua aleman e ingles, aunque no se detalla la lista completa de idiomas.
- Compatible con el ecosistema llama.cpp, incluido el uso de plantillas Jinja (`--jinja`).
- Integracion en la app de escritorio HilbertRaum para ejecucion totalmente offline.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling explicito ni modo de razonamiento extendido.

## Casos de uso

- Asistente conversacional offline en equipos de sobremesa: el modelo cabe en 12 GB de RAM y responde en local sin conexion, adecuado para entornos con requisitos de privacidad.
- Despliegue en portatiles con GPU de 6 GB: la cuantizacion Q4_0 permite ejecutar el modelo completamente en tarjeta grafica con la configuracion de arranque de HilbertRaum.
- Prototipado rapido de aplicaciones de chat: al estar en GGUF y ser compatible con llama.cpp, se puede levantar un servidor con `llama-server` en minutos.
- Generacion de texto en pipelines de procesamiento por lotes: su tamano reducido (5,2 GB) permite ejecutar varias instancias en un mismo servidor sin agotar memoria.
- Evaluacion comparativa de modelos en local: el publicador lo incluye en un benchmark de 29 ficheros con siete tareas en aleman e ingles, util para contrastar calidad frente a otras cuantizaciones.
- Uso educativo y de investigacion: la licencia Apache 2.0 y la disponibilidad del binario verificado facilitan la reproducibilidad de experimentos.
- Integracion en aplicaciones de escritorio de terceros: el SHA-256 publicado permite verificar la integridad del fichero antes de cargarlo.

## Benchmarks y rendimiento

El publicador (HilbertRaum) reporta un benchmark interno propio, no estandar de la comunidad:

| Metrica | Resultado |
|---|---|
| Calidad global (0 a 100) | 82,9 |
| Aleman | 80,9 |
| Ingles | 85,1 |
| Ranking entre 29 ficheros de modelo | 17 |

Metodologia declarada: siete tareas en aleman e ingles, 5.700 peticiones por modelo, ejecucion local con llama.cpp, una sola pasada por modelo. El propio publicador advierte que diferencias de uno o dos puntos no constituyen un ranking fiable. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 6 GB para ejecucion completa en GPU con la configuracion de arranque de HilbertRaum.
- RAM: 12 GB como minimo y 12 GB como valor comodo segun el publicador (para ejecucion en CPU).
- GPU recomendadas: no se especifican modelos concretos; el requisito declarado es una GPU con al menos 6 GB de VRAM.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas (por ejemplo, gama RTX xx60 con 6 GB o superior).
- Opciones de despliegue: llama.cpp (`llama-server -m gemma-4-E4B_q4_0-it.gguf --jinja -c 8192`), aplicacion HilbertRaum; otros runners compatibles con GGUF no se confirman en la documentacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes para una comparativa rigurosa con alternativas concretas. El unico dato comparativo es el ranking interno de HilbertRaum (puesto 17 de 29 ficheros evaluados con su propio benchmark), sin identificacion de los modelos comparados ni de sus especificaciones. Se indica por tanto: no disponible.

## Limitaciones y advertencias

- Es una copia espejo, no un modelo original: el credito y la responsabilidad del modelo corresponden a Google; HilbertRaum solo replica el fichero oficial.
- La cuantizacion Q4_0 implica perdida de precision frente al modelo en precision completa; la calidad puede degradarse en tareas sensibles.
- No se documentan sesgos conocidos, pero al no detallarse la composicion del dataset de entrenamiento no es posible evaluarlos.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de factualidad.
- Idiomas soportados no confirmados oficialmente: el benchmark solo cubre aleman e ingles.
- Longitud de contexto no disponible; la configuracion de ejemplo usa 8192 tokens, lo que puede limitar conversaciones o documentos largos.
- El benchmark reportado es interno del publicador, con una sola ejecucion por modelo y sin validacion externa; debe interpretarse con cautela.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los terminos de uso de Gemma de Google aplicables al modelo base.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validacion muy limitado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HilbertRaum/gemma-4-E4B-it-qat-q4_0-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Fichero GGUF original: https://huggingface.co/google/gemma-4-E4B-it-qat-q4_0-gguf
- Aplicacion HilbertRaum: https://hilbertraum.ai
- Metodologia y resultados del benchmark: https://hilbertraum.ai/en/benchmark/
