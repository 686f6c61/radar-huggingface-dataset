# flintglass/Gemma-4-26B-A4B-PrismGitLabCI

## Resumen

Gemma-4-26B-A4B-PrismGitLabCI es un adaptador LoRA de tipo PEFT publicado por el usuario flintglass sobre el modelo base google/gemma-4-26b-a4b-it, un transformer de arquitectura Mixture-of-Experts con 26.000 millones de parametros totales y 4.000 millones activos. El adaptador especializa el modelo en la generacion y validacion de ficheros `.gitlab-ci.yml` conformes con el esquema oficial Draft-07 de GitLab, con especial enfasis en la resolucion de grafos aciclicos de dependencias mediante la clausula `needs:` y en controles de seguridad de la cadena de suministro.

El modelo se entrena sobre el corpus sintetico `flintglass/PrismGitLabCI-Hard-Corpus` (licencia Apache-2.0) y se distribuye como adaptador compacto (`adapter_model.safetensors`, aproximadamente 0,1 GB) que requiere cargar el modelo base para su inferencia. El autor reporta una mejora de All-Pass@1 del 58,40 % al 100,00 % en el conjunto de evaluacion hard_test (n=500 pipelines, cuatro dominios empresariales disjuntos), junto con una reduccion del 61,9 % en el numero medio de tokens de salida (de 1378,7 a 524,7).

Su relevancia radica en que aborda una tarea de nicho con requisitos estrictos de validez sintactica y semantica (esquema JSON oficial, ausencia de ciclos en el DAG, higiene de configuracion) donde los modelos frontera generalistas muestran tasas de acierto notablemente inferiores segun los datos del propio autor. Existe ademas una version GGUF Q4_K_M independiente para inferencia local en Ollama, llama.cpp y LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (modelo base google/gemma-4-26b-a4b-it) |
| Parametros totales | 26B (modelo base); el adaptador LoRA es compacto (~0,1 GB) |
| Parametros activos | 4B (A4B, modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Adaptador PEFT en safetensors; version GGUF Q4_K_M publicada en repositorio separado |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT LoRA); GGUF Q4_K_M en flintglass/Gemma-4-26B-A4B-PrismGitLabCI-GGUF |

## Arquitectura y entrenamiento

El adaptador se aplica mediante PEFT sobre el modelo base google/gemma-4-26b-a4b-it, que emplea una arquitectura Mixture-of-Experts con 26.000 millones de parametros totales y 4.000 millones activos por token. El adaptador LoRA se entrena sobre el corpus sintetico `flintglass/PrismGitLabCI-Hard-Corpus`, compuesto por pipelines `.gitlab-ci.yml` sinteticos validados contra el esquema JSON Draft-07 oficial de GitLab Inc. Segun la model card, los dominios de entrenamiento, validacion y test son estrictamente disjuntos.

La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. El autor etiqueta el adaptador como "execution-verified", lo que sugiere que las muestras del corpus han pasado validacion de ejecucion o linting contra el esquema oficial, aunque no se especifica el procedimiento completo. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de ficheros `.gitlab-ci.yml` conformes con el esquema oficial Draft-07 de GitLab.
- Construccion y validacion de grafos aciclicos de dependencias mediante la clausula `needs:`.
- Aplicacion de controles de seguridad de la cadena de suministro en pipelines de CI/CD (segun los criterios del corpus de entrenamiento).
- Higiene de configuracion de pipelines (el autor reporta 100 % en la metrica de higiene).
- Redaccion mas concisa que el modelo base: reduccion del 61,9 % en tokens de salida medios.
- Capacidades heredadas del modelo base Gemma-4-26B-A4B-IT (generacion de texto, razonamiento, codigo), aunque el adaptador esta especializado en GitLab CI.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles segun la model card.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion automatica de pipelines de CI/CD: el adaptador produce `.gitlab-ci.yml` validos contra el esquema Draft-07 oficial, lo que permite integrarlo en asistentes de desarrollo que propongan configuraciones de pipeline sin errores de sintaxis ni claves no reconocidas.
- Revision de merge requests con validacion de DAG: al especializarse en grafos aciclicos de `needs:`, puede detectar dependencias circulares o mal formadas en pipelines existentes antes de que fallen en ejecucion.
- Auditoria de seguridad de la cadena de suministro: el modelo aplica controles de seguridad (100 % en la metrica reportada) que resultan utiles en flujos DevSecOps para revisar imagenes, variables y permisos en ficheros de CI.
- Migracion de pipelines entre plataformas: equipos que trasladan configuraciones de CI hacia GitLab pueden usar el adaptador para reescribir jobs y dependencias respetando el esquema oficial.
- Asistencia en plantillas corporativas: organizaciones con requisitos de higiene estrictos pueden generar plantillas base conformes y luego personalizarlas, reduciendo el tiempo de revision manual.
- Integracion en flujos de SRE y DevOps automatizados: el adaptador puede alimentar bots que respondan a incidencias de pipeline proponiendo correcciones concretas y concisas (524,7 tokens medios frente a 1378,7 del base).
- Validacion previa a GitLab CI Lint: como paso intermedio en pipelines de generacion, el modelo puede actuar como filtro antes de la validacion oficial, aunque el autor recomienda validar siempre con GitLab CI Lint.

## Benchmarks y rendimiento

Resultados reportados por el autor en `PrismGitLabCI hard_test` (n=500 pipelines, cuatro dominios empresariales disjuntos):

| Modelo | All-Pass@1 | Esquema oficial | Seguridad | Higiene | Tokens medios |
|---|---:|---:|---:|---:|---:|
| Gemma-4-26B-A4B-PrismGitLabCI (26B MoE, 4B activos) | 100,00 % | 100,00 % | 100,00 % | 100,00 % | 524,7 |
| DeepSeek-V3.2 (frontera) | 88,20 % | 89,40 % | 99,20 % | 99,00 % | 627,9 |
| Qwen3.6-35B-A3B (frontera) | 79,60 % | 82,20 % | 95,40 % | 100,00 % | 511,5 |
| GPT-OSS-120B (frontera) | 76,20 % | 83,60 % | 95,20 % | 93,80 % | 1287,9 |
| Qwen3.8-27B (frontera) | 76,00 % | 83,80 % | 89,60 % | 96,80 % | 471,9 |
| google/gemma-4-26b-a4b-it (base) | 58,40 % | 75,60 % | 82,80 % | 100,00 % | 1378,7 |
| Gemma-4-31B-IT (frontera) | 53,20 % | 53,20 % | 99,20 % | 99,20 % | 491,3 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos anteriores proceden exclusivamente del conjunto de evaluacion propio del autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia, el modelo base de 26B en precision completa requeriria aproximadamente 52 GB; en cuantizacion Q4_K_M (version GGUF publicada) el peso rondaria los 14-16 GB, aunque el autor no publica cifras exactas.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Encaje en GPU de consumo: no confirmado por el autor; la existencia de una version GGUF Q4_K_M sugiere viabilidad en GPUs de consumo con 16-24 GB de VRAM, pero no se documenta.
- Opciones de despliegue: Ollama, llama.cpp y LM Studio mediante la version GGUF Q4_K_M (`flintglass/Gemma-4-26B-A4B-PrismGitLabCI-GGUF`); carga del adaptador PEFT con `transformers` y `peft` sobre el modelo base.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | All-Pass@1 (hard_test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-PrismGitLabCI | 26B MoE (4B activos) + LoRA | Especialista GitLab CI | 100,00 % | Apache-2.0 | Adaptador PEFT y GGUF |
| google/gemma-4-26b-a4b-it | 26B MoE (4B activos) | Generalista | 58,40 % | no disponible en la informacion | Modelo base |
| DeepSeek-V3.2 | no disponible | Generalista de frontera | 88,20 % | no disponible en la informacion | no disponible en la informacion |
| Qwen3.6-35B-A3B | 35B MoE (3B activos) | Generalista de frontera | 79,60 % | no disponible en la informacion | no disponible en la informacion |

La comparativa se limita a los datos publicados por el autor en su propio conjunto de evaluacion; no hay resultados independientes que permitan contrastar estas cifras con benchmarks estandar.

## Limitaciones y advertencias

- Entrenamiento exclusivamente sintetico: el corpus procede de pipelines generados y validados contra el esquema, lo que puede no cubrir configuraciones reales complejas (includes remotos, componentes, reglas dinamicas, etc.).
- Sesgo de dominio: el adaptador esta especializado en GitLab CI; su uso fuera de esa tarea degrada las capacidades generalistas del modelo base.
- Riesgo de alucinacion: aunque el autor reporta 100 % de conformidad con el esquema en su test, el propio autor recomienda validar con GitLab CI Lint antes de fusionar, lo que implica que no se garantiza correccion absoluta en produccion.
- Idioma: solo ingles segun la model card; no se documenta soporte multilingue.
- Resultados no verificados de forma independiente: todas las metricas proceden del autor y del conjunto de evaluacion propio.
- Contexto: la longitud de contexto no esta documentada, lo que dificulta planificar pipelines muy extensos.
- Licencia: Apache-2.0 para el adaptador; el modelo base google/gemma-4-26b-a4b-it tiene su propia licencia que debe verificarse antes de uso comercial.
- Version GGUF: la cuantizacion Q4_K_M puede introducir degradacion adicional no cuantificada en la model card.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni validacion externa.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismGitLabCI
- Version GGUF Q4_K_M: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismGitLabCI-GGUF
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismGitLabCI-Hard-Corpus
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it
