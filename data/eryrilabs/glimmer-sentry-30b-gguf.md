# EryriLabs/Glimmer-Sentry-30B-GGUF

## Resumen

Glimmer-Sentry-30B-GGUF es la distribucion cuantizada en formato GGUF de Glimmer-Sentry-30B, un modelo de lenguaje de ~27.850 millones de parametros especializado en ingenieria de deteccion para equipos defensivos (blue team). Lo desarrolla EryriLabs, un proyecto independiente de investigacion y hobby de Dwain Barnes, y su proposito es actuar como copiloto local para escribir, explicar, ajustar y traducir reglas de deteccion: Sigma a KQL y SPL, reglas YARA y reglas Wazuh, entre otras.

El modelo base es un transformer de 30B (27.854.794.240 parametros segun los metadatos del Hub) con un tower de vision congelado que no se incluye en estos ficheros: esta distribucion es solo texto. Se publica bajo licencia Apache 2.0 y en idioma ingles. Su relevancia practica reside en que permite ejecutar un asistente de deteccion completamente en local, sin enviar consultas ni reglas a servicios en la nube, con cuantizaciones que van desde 9,2 GB (IQ2_M) hasta 29,6 GB (Q8_0).

La model card documenta una validacion de cada cuantizacion contra un prompt holdout de Sigma a KQL comparado con la salida oficial de `sigma-cli`: las variantes Q4_K_M, Q5_K_M, Q6_K y Q8_0 resultaron byte-exactas, mientras que por debajo de Q4 aparece un patron de fallo concreto de deriva de nombre de campo. La cuantizacion recomendada es Q4_K_M (16,9 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia no detallada en la informacion disponible); tower de vision presente en el modelo base pero congelado y excluido de estos ficheros |
| Parametros totales | 27.854.794.240 (~27,85B) |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible en la model card; el ejemplo de ejecucion usa `-c 8192` |
| Tipos de cuantizacion | IQ2_M (9,2 GB), Q3_K_M (13,7 GB), Q4_K_M (16,9 GB), Q5_K_M (19,8 GB), Q6_K (22,9 GB), Q8_0 (29,6 GB), mas matriz de importancia (imatrix, 12,8 MB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors no se detalla en esta ficha |
| Tamano del repositorio | 112,8 GB |
| Plantilla de chat | Propia (`<|start|>`/`<|message|>`/`<|eot|>`) con canal de razonamiento; requiere `--jinja` |
| Versiones compatibles | llama.cpp master, commit `e79e4bf` (2026-08-13) o posterior |

## Arquitectura y entrenamiento

La informacion disponible describe el modelo base como un transformer con un tower de vision congelado que no fue tocado durante el fine-tune y que no se incluye en los ficheros GGUF. El detalle de la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset y si se emplearon tecnicas de RLHF o DPO no aparecen en esta model card: el autor remite a la model card del modelo base (EryriLabs/Glimmer-Sentry-30B) para los numeros completos de evaluacion, detalles de entrenamiento y licencias de datos.

La especializacion es en ingenieria de deteccion: los tags incluyen security, detection-engineering, sigma, yara, kql, splunk y blue-team. La matriz de importancia usada para IQ2_M se calculo sobre una mezcla 50/50 de texto general y contenido real de reglas de deteccion (Sigma, KQL, SPL y YARA de los pools de entrenamiento), con la receta del corpus documentada en GGUF_NOTES.md.

Un detalle tecnico relevante del proceso de conversion: el `tokenizer_config.json` del modelo base apunta a una version de transformers que no estaba en PyPI, lo que hacia fallar `AutoTokenizer` y el conversor de llama.cpp. El autor recargo el tokenizador por la ruta de carga de su pipeline, lo reserializo en el esquema actual de transformers y verifico nueve comprobaciones (vocabulario identico, IDs identicos para los 2048 tokens anadidos, codificaciones identicas en cadenas de prueba y salida de plantilla de chat byte-identica) antes de convertir. Cada cuantizacion se genero directamente desde el GGUF F16, nunca por recuantizacion de otra cuantizacion.

## Capacidades

- Generacion de texto en ingles orientada a tareas de seguridad defensiva.
- Escritura y traduccion de reglas de deteccion: Sigma a KQL (Microsoft 365 Defender Advanced Hunting), Sigma a SPL (Splunk), reglas YARA y reglas Wazuh.
- Explicacion y ajuste (tuning) de reglas existentes.
- Canal de razonamiento en la plantilla de chat propia (etiquetas think), activado a traves de `--jinja`.
- Generacion de consultas KQL y SPL estructuralmente correctas, segun la validacion de la model card.
- Conversacion multi-turno mediante la plantilla `<|start|>`/`<|message|>`/`<|eot|>`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles.
- Vision: no incluida (el tower de vision del base esta congelado y ausente de estos ficheros).
- Audio: no disponible.

## Casos de uso

- Traduccion de reglas Sigma a KQL para Microsoft 365 Defender: el modelo convierte una regla Sigma en una consulta de Advanced Hunting equivalente. La validacion holdout de Q4_K_M a Q8_0 dio resultado byte-exacto frente a `sigma-cli`, lo que lo hace apto como primer borrador en un flujo de deteccion en la nube de Microsoft.
- Traduccion de Sigma a SPL para Splunk: generacion de busquedas SPL a partir de reglas Sigma, util en equipos que mantienen deteccion en ambas plataformas y necesitan portar reglas sin reescribirlas a mano.
- Autorizacion de reglas YARA: redaccion de reglas YARA para analisis de malware y clasificacion de muestras. La model card advierte que hay que reservar al menos 1536 tokens de margen (`-n 1536` o mas) porque las reglas son largas y una regla truncada no compila.
- Reglas para Wazuh: generacion y ajuste de reglas de deteccion para el SIEM/HIDS Wazuh dentro de un despliegue on-premise.
- Copiloto local para blue team con requisitos de confidencialidad: al ejecutarse con llama.cpp en hardware propio, las reglas y consultas no salen de la infraestructura del equipo, algo critico cuando las reglas describen detecciones internas o TTPs propias.
- Explicacion y tuning de reglas existentes: el modelo explica que hace una regla y propone ajustes, util para formar analistas junior o para revisar reglas heredadas de baja calidad.
- Replicacion de cuantizaciones propias: el repositorio publica la imatrix (12,8 MB) y la receta del corpus en GGUF_NOTES.md, de modo que un equipo puede generar sus propias cuantizaciones IQ2_M adaptadas a su mezcla de datos.

## Benchmarks y rendimiento

La model card de esta distribucion GGUF no publica tablas de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.); remite a la model card del modelo base para los numeros completos de evaluacion. La unica validacion cuantitativa disponible es la prueba holdout de traduccion Sigma a KQL frente a `sigma-cli`:

| Cuantizacion | Tamano | Hardware objetivo | Resultado en holdout Sigma a KQL |
|---|---|---|---|
| IQ2_M | 9,2 GB | GPU de 12 GB, maquinas con poca RAM | Experimental: KQL coherente y bien formado, terminacion limpia, pero con la caveat de baja precision (deriva de un nombre de campo) |
| Q3_K_M | 13,7 GB | GPU de 16 GB | Traduccion estructuralmente correcta; una sustitucion de nombre de campo |
| Q4_K_M | 16,9 GB | GPU de 24 GB, Mac de 32 GB | Byte-exacto frente a `sigma-cli` (recomendado por defecto) |
| Q5_K_M | 19,8 GB | GPU de 24 GB (justo), Mac de 32 GB | Byte-exacto frente a `sigma-cli` |
| Q6_K | 22,9 GB | GPU o Mac de 32 GB o mas | Byte-exacto frente a `sigma-cli` |
| Q8_0 | 29,6 GB | GPU de 48 GB, Mac de 64 GB, CPU con paciencia | Byte-exacto frente a `sigma-cli` |

Todas las cuantizaciones superaron la misma prueba antes de subirse: prompt holdout de Sigma a KQL con la plantilla de chat real, comprobando terminacion, fuga de tokens especiales y fidelidad frente al conversor oficial `sigma-cli`. El autor senala que la cuantizacion hasta 4 bits no tuvo coste medible en esa prueba concreta.

## Requisitos de hardware

- VRAM estimada para inferencia, segun cuantizacion: 9,2 GB (IQ2_M), 13,7 GB (Q3_K_M), 16,9 GB (Q4_K_M), 19,8 GB (Q5_K_M), 22,9 GB (Q6_K) y 29,6 GB (Q8_0), mas el overhead de contexto KV (el ejemplo usa `-c 8192`).
- GPU recomendadas por cuantizacion segun la model card: GPU de 12 GB para IQ2_M; GPU de 16 GB para Q3_K_M; GPU de 24 GB para Q4_K_M; GPU de 24 GB (justo) para Q5_K_M; GPU de 32 GB o mas para Q6_K; GPU de 48 GB para Q8_0.
- Mac: Mac de 32 GB para Q4_K_M y Q5_K_M; Mac de 64 GB para Q8_0.
- Cabe en GPU de consumo: Q4_K_M (16,9 GB) encaja en tarjetas de 24 GB como la RTX 4090; Q3_K_M (13,7 GB) encaja en tarjetas de 16 GB. IQ2_M (9,2 GB) encaja en tarjetas de 12 GB, pero con la caveat de precision descrita.
- CPU: Q8_0 puede ejecutarse en CPU "con paciencia", segun la model card. No se publican cifras de latencia ni throughput.
- Opciones de despliegue: llama.cpp (build master commit `e79e4bf` del 2026-08-13 o posterior), con `llama-cli` como ejemplo de la model card. El repo esta etiquetado como `endpoints_compatible` en el Hub. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Parametros de muestreo recomendados por el autor: `--temp 1.0 --top-p 0.95 --top-k 64`. Es obligatorio `--jinja` por la plantilla de chat propia.
- Margen de generacion: para YARA, usar `-n 1536` o mas, ya que las reglas largas truncadas no compilan.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas con modelos de la misma categoria (copilotos de ingenieria de deteccion o modelos de 30B orientados a seguridad). Los datos disponibles solo permiten comparar entre cuantizaciones del propio modelo, resumidas en la tabla de benchmarks y rendimiento. Tampoco se detallan en la model card los modelos base o de referencia sobre los que se evaluo el modelo.

## Limitaciones y advertencias

- Caveat de baja precision: por debajo de Q4 (Q3_K_M e IQ2_M) aparece un patron de fallo concreto en el que la estructura de la consulta es perfecta pero un nombre de campo deriva a algo plausible e incorrecto. La model card advierte que Q3_K_M y especialmente IQ2_M requieren revision campo a campo de la salida, no solo una lectura rapida. Si el hardware admite Q4_K_M, debe usarse Q4_K_M.
- Revision humana obligatoria: las reglas generadas deben ser revisadas y probadas por una persona antes de llegar a produccion, segun la propia model card.
- Riesgo de alucinacion: el disclaimer del autor advierte explicitamente de que los modelos de lenguaje pueden alucinar y producir salidas inexactas, incompletas, sesgadas o impredecibles.
- Idioma: solo ingles. No hay soporte multilingue documentado.
- Vision no disponible: el tower de vision del modelo base esta congelado y ausente de estos ficheros.
- Tool calling y agentes: no hay informacion que confirme soporte.
- Dependencia de version de llama.cpp: requiere un build del 2026-08-13 o posterior; versiones anteriores no soportan esta arquitectura.
- Plantilla de chat propia: sin `--jinja` el modelo no se comporta correctamente.
- Truncado en YARA: sin margen suficiente de tokens (`-n 1536` o mas) las reglas se cortan y no compilan.
- Licencia Apache 2.0, permisiva para uso comercial, pero el disclaimer del autor indica que el proyecto es un hobby de investigacion independiente de Dwain Barnes, no un proveedor comercial, y que se entrega "AS IS" sin garantia de ningun tipo, incluida la idoneidad para un proposito concreto. El autor declina toda responsabilidad por inestabilidad del sistema, fallos de memoria, perdida de datos o problemas de seguridad derivados del uso de estos ficheros.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Confidencialidad: aunque la ejecucion es local, las reglas generadas pueden contener informacion sensible de la organizacion; el control de acceso al endpoint queda del lado del despliegue.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/EryriLabs/Glimmer-Sentry-30B-GGUF
- Modelo base: https://huggingface.co/EryriLabs/Glimmer-Sentry-30B
- Notas de cuantizacion y receta del corpus de la imatrix: GGUF_NOTES.md (referenciado en la model card, ubicado en el repositorio)
- Script de conversion y resultados de verificacion del tokenizador: referenciados en el repositorio del modelo base
- llama.cpp, commit de referencia `e79e4bf` (2026-08-13): no se proporciona URL en la informacion disponible
- Paper, blog, demo o repositorio adicionales: no disponible en la informacion proporcionada
