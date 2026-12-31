# aa-adnane/signal-e4b-q8

## Resumen

signal-e4b-q8 (v1) es un modelo de lenguaje pequeno (SLM) especializado en la deteccion de senales debiles, clasificacion de tendencias y triaje de escalada en dominios de riesgo e inteligencia. Lo desarrolla el usuario de Hugging Face `aa-adnane` y parte del modelo base `google/gemma-4-e4b-it`, sobre el que se ha aplicado un ajuste fino con LoRA (mediante Unsloth) y se ha distribuido en formato GGUF con cuantizacion `Q8_0`.

El modelo resuelve una tarea muy concreta: recibir un texto etiquetado con un dominio (`cyber`, `finance`, `geopolitique`, `technologie`, `reglementaire`, `supply_chain`) y devolver un objeto JSON estricto de 8 claves con direccion de tendencia, puntuacion de escalada, cambio de tono, horizonte temporal, indicadores clave, incertidumbres y confianza. Esta disenado para ejecutarse totalmente en local en Ollama o llama.cpp, sin prompt de sistema, y con la posibilidad de desactivar el modo de razonamiento (`--think=false`) para obtener JSON limpio de forma inmediata.

Su relevancia actual reside en el nicho al que apunta: analisis de inteligencia y gestion de riesgo con modelos pequenos que corren en hardware modesto y sin conexion, evitando enviar textos sensibles a APIs externas. Es bilingue frances-ingles, se publica bajo licencia Apache 2.0 y el repositorio ocupa 8.0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de `google/gemma-4-e4b-it` con ajuste fino LoRA |
| Parametros totales | No disponible (el recuento de parametros no ha sido verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | 2048 tokens en la configuracion recomendada del Modelfile (`num_ctx 2048`) |
| Tipos de cuantizacion | Q8_0 (unica cuantizacion publicada) |
| Idiomas soportados | Frances (fr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`gemma-4-E4B-signals-nosys.Q8_0.gguf`) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-e4b-it`, un modelo de la familia Gemma 4 de Google en su variante E4B orientada a instrucciones. Sobre esa base se ha realizado un ajuste fino supervisado con LoRA usando Unsloth, segun las etiquetas del repositorio. El resultado se ha convertido a GGUF con cuantizacion `Q8_0` para su ejecucion en llama.cpp y Ollama. La model card indica que el ajuste LoRA preserva las capacidades generales del modelo base, lo que explica que, si se le envia una pregunta libre sin el formato de entrada esperado, el modelo pueda responder de forma conversacional o entrar en modo de razonamiento (etiquetas think) en lugar de devolver JSON.

No se publican datos sobre el numero de tokens de entrenamiento, la composicion del dataset de ajuste fino ni si se aplicaron tecnicas de RLHF o DPO. La unica informacion sobre el entrenamiento es el uso de LoRA y Unsloth, y que el modelo no requiere prompt de sistema para activar la salida JSON: basta con anteponer los prefijos `DOMAINE:` y `TEXTE:` al texto a analizar. El Modelfile recomendado fija `temperature 0.1`, `num_predict 256`, `num_ctx 2048` y el token de parada `<end_of_turn>`.

## Capacidades

- Deteccion de senales debiles y clasificacion de tendencias sobre textos en frances e ingles.
- Generacion de JSON estricto de 8 claves (`domain`, `trend_direction`, `escalation_score`, `tone_shift`, `horizon`, `key_indicators`, `uncertainties`, `confidence`) cuando se usa el formato de entrada `DOMAINE:` / `TEXTE:`.
- Triaje de escalada en dominios de riesgo: `cyber`, `finance`, `geopolitique`, `technologie`, `reglementaire`, `supply_chain`.
- Extraccion de indicadores clave y de incertidumbres o riesgos de desinformacion a partir del texto.
- Puntuacion de confianza numerica (0.0 a 1.0) y puntuacion de intensidad de escalada en entero.
- Capacidad conversacional general heredada del modelo base Gemma 4, aunque no es el objetivo del ajuste.
- Modo de razonamiento del modelo base, desactivable con `--think=false` para evitar retrasos y texto no JSON.
- Compatibilidad con la API REST de Ollama (`format: "json"`, `think: false`).
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Triaje de incidentes de ciberseguridad: se alimenta al modelo un boletin o aviso con `DOMAINE: cyber` y devuelve direccion de tendencia, puntuacion de escalada e indicadores clave; el `escalation_score` y el campo `horizon` sirven para priorizar alertas en una cola SOC.
- Monitorizacion geopolitica: analisis de noticias sobre movimientos de flotas, cambios en primas de seguro o despliegues militares para clasificar si la situacion es `statu_quo`, `escalade` o `desescalade` en un panel de seguimiento.
- Screening de senales debiles en finanzas: procesar comentarios de resultados o notas de prensa sobre restricciones de credito o cambios en condiciones de financiacion, con el campo `tone_shift` detectando cambios de discurso.
- Inteligencia de cadena de suministro: revisar partes de proveedores o avisos logisticos con `DOMAINE: supply_chain` para detectar rupturas o cuellos de botella antes de que se materialicen.
- Cumplimiento normativo y analisis regulatorio: clasificar comunicados con `DOMAINE: reglementaire` y extraer en `key_indicators` los elementos relevantes y en `uncertainties` las lagunas de verificacion.
- Procesamiento offline de documentos sensibles: al ejecutarse en Ollama o llama.cpp sin conexion, permite analizar textos que no pueden salir de la red interna de una organizacion.
- Alimentacion de pipelines con salida estructurada: la respuesta JSON de 8 claves se puede ingerir directamente en una base de datos o un motor de alertas sin postprocesado sofisticado.
- Analisis bilingue frances-ingles: el mismo pipeline puede procesar fuentes en ambos idiomas manteniendo el esquema de salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 8.0 GB, por lo que el archivo GGUF en `Q8_0` ronda ese tamano; se necesita al menos esa cantidad de memoria en CPU/RAM o memoria unificada para cargar los pesos.
- Para ejecucion en GPU se recomienda una tarjeta con al menos 8-10 GB de VRAM; no se dispone de mediciones verificadas de VRAM exacta.
- Cabe en GPU de consumo si se dispone de una RTX 3060/4060 de 12 GB, RTX 4070, RTX 4080 o RTX 4090; en tarjetas de 8 GB puede requerir descarga parcial de capas a CPU.
- Opciones de despliegue documentadas: Ollama (`ollama pull a-adnane/signal-e4b-q8:v1`) y llama.cpp; la model card no menciona despliegue con vLLM ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada. La configuracion recomendada limita la salida a 256 tokens (`num_predict 256`) y el contexto a 2048 (`num_ctx 2048`), lo que acota el coste por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| signal-e4b-q8 (aa-adnane) | No disponible (GGUF de 8.0 GB) | 2048 (config. recomendada) | Clasificacion JSON de senales debiles e inteligencia | Apache 2.0 | Hugging Face y Ollama |
| google/gemma-4-e4b-it | No disponible | No disponible | Modelo general de instrucciones, bilingue amplio | No disponible en la informacion | Modelo base |
| Alternativas de la categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la informacion proporcionada modelos comparables especificos de clasificacion de senales debiles con salida JSON de 8 claves; la unica referencia clara es el modelo base `google/gemma-4-e4b-it`.

## Limitaciones y advertencias

- El modelo solo devuelve el JSON estricto si se usa el formato de entrada `DOMAINE:` / `TEXTE:`; con preguntas libres puede responder de forma conversacional o activar el modo de razonamiento.
- Se recomienda siempre `--think=false` y, en la API, `think: false` y `format: "json"`; de lo contrario puede tardar o devolver texto fuera del esquema.
- No se han publicado datos sobre sesgos, evaluaciones de alucinacion ni benchmarks; no es posible verificar el rendimiento real mas alla de los ejemplos de la model card.
- El contexto operativo recomendado es de solo 2048 tokens, insuficiente para documentos largos sin trocear.
- Solo se publica la cuantizacion `Q8_0`, que es la mas pesada y requiere mas memoria que alternativas como Q4_K_M.
- El ajuste se ha realizado con LoRA y sin dataset documentado; la fiabilidad de las puntuaciones (`escalation_score`, `confidence`) no esta validada externamente.
- La licencia Apache 2.0 permite uso comercial, pero tambien impone las obligaciones estandar de atribucion y aviso de cambios.
- No se documenta soporte de tool calling, agentes, vision ni audio; el uso como modelo general esta limitado por el ajuste.
- Idioma limitado a frances e ingles; no hay evidencia de rendimiento en castellano.
- Repositorio reciente (creado el 31 de diciembre de 2026) con 0 descargas en el momento de la consulta; el soporte y mantenimiento no estan demostrados.
- El recuento de parametros no ha sido verificado y no debe inferirse de los tags; el tamano del archivo GGUF (8.0 GB) no debe tomarse como equivalente exacto de parametros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aa-adnane/signal-e4b-q8
- Modelfile y ejemplos de Ollama: https://huggingface.co/aa-adnane/signal-e4b-q8
- Ollama Hub: https://ollama.com/a-adnane/signal-e4b-q8
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
