# davetha/Swift-Qwen4-35B-A3B-Uncensored-Radiance-IQ4R-V4-DFlash2

## Resumen

Swift-Qwen4-35B-A3B-Uncensored-Radiance-IQ4R-V4-DFlash2 es un repositorio de pesos cuantizados publicado por el usuario davetha en Hugging Face, identificado como un derivado "uncensored" del modelo Swift-Qwen4-35B-A3B, empaquetado en una cuantizacion IQ4R V4 junto con un drafter DFlash2. El nombre indica que se trata de la variante pequena de una familia que tambien incluye una version IQ6R V4, orientada a ejecucion en GPUs de consumo y en hardware CDNA2 (AMD).

El repositorio se encuentra en estado de staging: la model card indica explicitamente que la construccion esta en curso y que el archivo .rad se subira cuando este listo. En el momento de la consulta no hay pipeline declarado, ni licencia, ni idiomas, ni descargas registradas, y la unica interaccion es un like.

Por el nombre puede inferirse que el modelo base es un Qwen de cuarta generacion con arquitectura Mixture-of-Experts de 35.000 millones de parametros totales y 3.000 millones activos (notacion 35B-A3B), pero esta inferencia no esta confirmada por la documentacion disponible. La relevancia actual del repositorio es limitada: se trata de un artefacto en construccion, sin pesos publicados ni especificaciones verificables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere Mixture-of-Experts, sin confirmar) |
| Parametros totales | no disponible (el nombre indica 35B) |
| Parametros activos | no disponible (el nombre indica A3B, es decir, 3B activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4R V4 (segun el nombre del repositorio) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | .rad (segun la model card; archivo aun no subido) |

## Arquitectura y entrenamiento

No hay informacion en la model card sobre la arquitectura interna, los datos de entrenamiento, el numero de tokens vistos, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO. El nombre del repositorio sugiere un modelo base Qwen de cuarta generacion con arquitectura MoE de 35B totales y 3B activos, pero no se aporta ninguna confirmacion tecnica.

El unico detalle tecnico explicito es la inclusion de un "DFlash2 drafter", lo que apunta a decodificacion especulativa con un modelo borrador que acelera la generacion del modelo principal. La cuantizacion empleada es IQ4R en su version V4, un esquema de cuantizacion de 4 bits con calibracion por importancia, aunque no se documentan los detalles del proceso de cuantizacion ni la perdida de calidad asociada. El formato de pesos es .rad, un formato no estandar cuyo soporte depende del runtime que lo consuma (presumiblemente el ecosistema asociado a la comunidad Launch80 mencionada en la model card).

## Capacidades

- Generacion de texto: capacidad esperada por tratarse de un modelo de lenguaje, aunque no documentada.
- Razonamiento y matematicas: no documentado.
- Generacion de codigo: no documentado.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentado; el campo de idiomas del repositorio figura vacio.
- Modo "uncensored": segun el nombre del repositorio, el modelo ha sido modificado para eliminar o reducir filtros de rechazo, pero no se especifica la metodologia ni el alcance de la modificacion.
- Decodificacion especulativa: se incluye un drafter DFlash2 para acelerar la inferencia mediante decodificacion especulativa.

## Casos de uso

- Ejecucion local en GPU de consumo: el tamano de cuantizacion (4 bits) y la designacion "IQ4R" apuntan a un uso previsto en GPUs de consumo y en aceleradores AMD CDNA2, segun la comunidad Launch80 citada en la model card. Debe tenerse en cuenta que los pesos aun no estan disponibles.
- Experimentacion con decodificacion especulativa: la inclusion del drafter DFlash2 permite evaluar el impacto de la decodificacion especulativa sobre el throughput en el runtime .rad correspondiente.
- Investigacion sobre modelos "uncensored": el modelo puede servir para estudiar el comportamiento de variantes sin filtros de rechazo, siempre con las advertencias legales y eticas correspondientes.
- Comparativa de cuantizaciones: al existir un hermano IQ6R V4, el repositorio permite comparar calidad y tamano entre cuantizaciones de 4 y 6 bits del mismo modelo base.
- Integracion en pipelines de inferencia de la comunidad Launch80: el formato .rad y el drafter estan orientados a ese ecosistema concreto.
- Uso como base para fine-tuning: no confirmado, ya que no se documenta si los pesos cuantizados permiten un fine-tuning posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa, un modelo MoE de 35B totales en cuantizacion de 4 bits suele requerir del orden de 18-22 GB de VRAM solo para los pesos, pero esta cifra es una estimacion generica no confirmada por la documentacion.
- GPU recomendadas: no disponibles. La model card menciona la comunidad Launch80, centrada en GPUs de consumo y CDNA2 (AMD), lo que sugiere soporte para hardware AMD.
- GPU de consumo: probablemente viable en tarjetas con 24 GB de VRAM (por ejemplo, RTX 4090) segun el tamano implicado por el nombre, sin confirmar.
- Opciones de despliegue: no documentadas. El formato .rad no es compatible con vLLM, llama.cpp, Ollama o TGI de forma estandar; requerira el runtime especifico del ecosistema .rad.
- Latencia y throughput: no disponibles. La decodificacion especulativa con el drafter DFlash2 esta pensada para mejorar el throughput, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Uncensored-Radiance-IQ4R-V4-DFlash2 | 35B totales / 3B activos (segun nombre) | no disponible | no disponible | staging, sin pesos |
| Swift-Qwen4-35B-A3B-Uncensored-Radiance-IQ6R-V4-DFlash2 | 35B totales / 3B activos (segun nombre) | no disponible | no disponible | hermano en 6 bits, segun la model card |
| Modelo base Qwen (cuarta generacion, 35B-A3B) | 35B totales / 3B activos (segun nombre) | no disponible | no disponible | no confirmado en la informacion |

La unica comparativa documentada es con el hermano IQ6R V4 del mismo repositorio, que emplea una cuantizacion de 6 bits en lugar de 4. No se dispone de datos de rendimiento para comparar ninguno de los dos.

## Limitaciones y advertencias

- El repositorio esta en staging: la model card indica que la construccion esta en curso y que el archivo .rad se subira cuando este listo, por lo que los pesos no estan disponibles.
- No se declara licencia, lo que impide conocer las restricciones de uso comercial o de redistribucion.
- La etiqueta "uncensored" implica que el modelo puede no aplicar filtros de rechazo; esto conlleva riesgos legales, eticos y de seguridad en produccion, especialmente en aplicaciones expuestas a usuarios finales.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto.
- El formato .rad no es estandar y limita la portabilidad entre runtimes de inferencia.
- La cuantizacion de 4 bits puede degradar la calidad respecto al modelo base, sin que se documente la magnitud de la perdida.
- El repositorio tiene 0 descargas y 1 like, sin pipeline declarado, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/davetha/Swift-Qwen4-35B-A3B-Uncensored-Radiance-IQ4R-V4-DFlash2
- Comunidad Launch80 (Discord, mencionada en la model card): https://discord.gg/launch80
