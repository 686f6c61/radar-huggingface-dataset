# Koshkasa/aimeri_spoomplesmaxx-catbird-26B-A4B-GGUF

## Resumen

`Koshkasa/aimeri_spoomplesmaxx-catbird-26B-A4B-GGUF` es una cuantizacion GGUF en precision mixta del modelo base `aimeri/spoomplesmaxx-catbird-26B-A4B`, un modelo de tipo mezcla de expertos (MoE) con aproximadamente 25.230 millones de parametros totales. La cuantizacion la firma el usuario Koshkasa y esta pensada para inferencia con llama.cpp, con un tamano de archivo de 15.143,4 MiB (unos 5,03 bits por peso), lo que la situa en la horquilla de un Q4_K_M convencional pero con un reparto de precision distinto: mas bits para las capas de atencion y menos para tensores considerados baratos.

El modelo base esta orientado a roleplay y escritura creativa, con plantilla de chat en formato ChatML y etiqueta `gemma4` en los metadatos, lo que sugiere una arquitectura derivada de la familia Gemma con mezcla de expertos. Esta cuantizacion concreta no introduce capacidades nuevas: su proposito es ofrecer una version mas ligera (un 5,46 % menos de tamano que la referencia `spoomplesmaxx-catbird-26B-A4B.i1-Q4_K_M.gguf`) manteniendo un rendimiento estadisticamente equivalente en las pruebas de sentido comun que reporta el autor.

Es relevante para quien quiera desplegar el modelo base en hardware modesto con llama.cpp sin renunciar a la calidad de la version Q4_K_M de referencia. La licencia es Apache 2.0, lo que facilita el uso comercial, aunque el modelo es de nicho y con muy poca traccion (0 descargas y 0 likes en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) derivada de la familia Gemma 4, segun metadatos del autor; detalles de capas no disponibles |
| Parametros totales | 25.233.142.046 (unos 25,23 mil millones) |
| Parametros activos | no disponible (el sufijo A4B sugiere unos 4 mil millones activos, pero no se confirma en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF en precision mixta, media de 5,03 bits por peso; tamano de archivo 15.143,4 MiB |
| Idiomas soportados | Ingles (etiqueta `en`); resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

La informacion disponible solo permite afirmar que el modelo base es una mezcla de expertos con unos 25,23 mil millones de parametros totales y que los metadatos lo etiquetan como `gemma4` y `moe`, lo que apunta a una arquitectura transformer con capas de mezcla de expertos inspirada en la familia Gemma. No se detalla el numero de expertos, el numero de expertos activos por token, la dimension oculta ni el mecanismo de atencion empleado.

Tampoco hay datos sobre el corpus de entrenamiento (numero de tokens, composicion, proporciones de codigo, matematicas o datos multilingues), ni sobre si se aplicaron fases de ajuste fino supervisado, RLHF o DPO. El autor de la cuantizacion indica que el reparto de bits se ajusto empiricamente con `target-bpw` y con una matriz de importancia (imatrix), dando mas precision a las capas de atencion y recortando en tensores de bajo impacto, pero no describe innovaciones arquitectonicas del modelo base.

## Capacidades

- Generacion de texto conversacional y de ficcion, con enfasis declarado en roleplay y escritura creativa.
- Conversaciones multi-turno con plantilla ChatML.
- Generacion de texto en ingles; no hay evidencia de soporte multilingue amplio.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso explicito.
- No se documenta modo de razonamiento (thinking), vision, audio ni otras modalidades.
- No se documentan capacidades especificas de codigo o matematicas.

## Casos de uso

- Roleplay y personajes conversacionales: el modelo base esta afinado para este fin y la cuantizacion conserva la precision en atencion, lo que ayuda a mantener la coherencia del personaje en dialogos largos con llama.cpp.
- Escritura creativa asistida: generacion de relatos, dialogos y borradores en ingles con un modelo de 25 mil millones de parametros que cabe en un solo archivo GGUF de unos 15 GB.
- Prototipado local de chatbots de ficcion: al ser un GGUF compatible con llama.cpp, se puede levantar en estaciones de trabajo sin GPU de datacenter y comparar respuestas frente a la version Q4_K_M de referencia.
- Evaluacion de cuantizaciones: util como punto de comparacion para estudiar el impacto de repartos de precision alternativos en tareas de sentido comun (CommonsenseQA, HellaSwag, PIQA).
- Experimentacion en investigacion sobre MoE: permite ejecutar un modelo de mezcla de expertos de 25B en entornos con recursos limitados para estudiar su comportamiento cualitativo.
- Generacion de contenido de ocio en ingles: guiones, tramas y variaciones narrativas donde el coste por token importa mas que la precision factual.

## Benchmarks y rendimiento

El autor compara esta cuantizacion con `spoomplesmaxx-catbird-26B-A4B.i1-Q4_K_M.gguf` sobre un conjunto reducido de tareas (100 a 400 ejemplos por prueba). Los valores son porcentajes de acierto normalizado (`acc_norm`) y las diferencias no son estadisticamente significativas segun los p-valores reportados.

| Prueba | Esta cuantizacion | Referencia Q4_K_M | Diferencia | p-valor |
|---|---|---|---|---|
| CommonsenseQA | 62,00 | 58,00 | +4,00 pp | 0,563 (n.s.) |
| CosmosQA | 37,00 | 39,00 | -2,00 pp | 0,771 (n.s.) |
| HellaSwag | 83,25 | 82,50 | +0,75 pp | 0,778 (n.s.) |
| OpenBookQA | 48,00 | 47,00 | +1,00 pp | 0,887 (n.s.) |
| PIQA | no disponible (truncado) | no disponible | no disponible | 0,579 (n.s.) |

No se han publicado resultados de benchmarks del modelo base frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 15,2 GB solo para los pesos; con cache KV y margen de trabajo, conviene disponer de 18-20 GB para contexto moderado.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), A100 40 GB, H100; tambien vale una RTX 4080 Super de 16 GB si se reduce el contexto o se descarga parte de las capas a CPU.
- Cabe en GPU de consumo de 24 GB con comodidad; en 16 GB requiere offloading parcial a RAM del sistema.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama y cualquier frontend compatible con GGUF (LM Studio, KoboldCpp, text-generation-webui). vLLM y TGI no consumen GGUF directamente sin conversion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| aimeri/spoomplesmaxx-catbird-26B-A4B (base) | 25,23B | no disponible | Apache 2.0 | safetensors | Modelo original sin cuantizar |
| spoomplesmaxx-catbird-26B-A4B.i1-Q4_K_M.gguf (referencia) | 25,23B | no disponible | Apache 2.0 | GGUF | 16.017,9 MiB, cuantizacion Q4_K_M estandar |
| Esta cuantizacion (Koshkasa) | 25,23B | no disponible | Apache 2.0 | GGUF | 15.143,4 MiB, 5,03 bpw, reparto mixto |

No se dispone de comparaciones con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de nicho con 0 descargas y 0 likes: no hay validacion independiente de su calidad ni de su estabilidad.
- El autor reconoce que las diferencias frente a la referencia Q4_K_M no son estadisticamente significativas; las pruebas se hicieron con muestras pequenas (100-400 ejemplos), por lo que la evidencia es debil.
- Solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta verificado.
- No hay informacion sobre sesgos, datos de entrenamiento ni filtros de seguridad; el riesgo de contenido inapropiado en roleplay es real y debe mitigarse con moderacion externa.
- Riesgo de alucinacion no cuantificado, especialmente en tareas factuales fuera del dominio creativo.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base y de los datos con los que se entreno antes de un uso comercial.
- El sufijo A4B sugiere unos 4 mil millones de parametros activos, pero no se confirma; el rendimiento real por token puede diferir del esperado para un MoE.
- No se documentan capacidades de tool calling ni de agentes, por lo que no es adecuado para pipelines automatizados que dependan de ellas.

## Enlaces

- Repositorio Hugging Face de esta cuantizacion: https://huggingface.co/Koshkasa/aimeri_spoomplesmaxx-catbird-26B-A4B-GGUF
- Modelo base: https://huggingface.co/aimeri/spoomplesmaxx-catbird-26B-A4B
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Pull request de llama.cpp #15550 (mencionado por el autor, no verificado): https://github.com/ggml-org/llama.cpp/pull/15550
