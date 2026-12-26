# BlackwellBoy/Hy4.1-flash-UNCENSORED-JANGHT-3.5bit

## Resumen

Hy4.1-flash-UNCENSORED-JANGHT-3.5bit es una cuantizacion de 3,5 bits de un modelo de lenguaje tipo MoE derivado de lyber-ai/Hy4.1-flash-UNCENSORED-NVFP4, publicada por el usuario BlackwellBoy en Hugging Face el 25 de diciembre de 2026. El tag `hy_v4_flash` y la licencia `tencent-hy-license` apuntan a que la familia base es Hy4.1-flash, de Tencent; el sufijo "UNCENSORED" indica una variante con las capas de rechazo/aliniacion eliminadas o reducidas.

La ficha se centra en la version cuantizada, que reduce el peso del repositorio a 83,0 GB en formato safetensors, con el objetivo declarado por los tags (`dgx-spark`, `janght`) de ejecutarse en estaciones con memoria unificada tipo NVIDIA DGX Spark. Al ser una cuantizacion de terceros y no un modelo entrenado desde cero, su interes practico es la relacion entre consumo de memoria y calidad de inferencia, y su principal advertencia es que hereda las restricciones de la licencia de Tencent y la ausencia de garantias de una modificacion no oficial.

No hay informacion publicada sobre parametros, contexto, idiomas ni datos de entrenamiento en la ficha de Hugging Face; todo lo que sigue distingue explicitamente entre lo verificable y lo no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (segun el tag `moe`); detalles de capas y dimensiones: no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el tag `moe` implica que existen, pero no se publican cifras) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | "JANGHT 3.5bit" (cuantizacion propia del autor); el modelo base esta en NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license ("other"), acceso restringido en HF |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer disperso por expertos (Mixture of Experts), tal como indica el tag `moe`. El modelo no se entrena aqui: es una cuantizacion de lyber-ai/Hy4.1-flash-UNCENSORED-NVFP4, que a su vez procede de la familia Hy4.1-flash de Tencent. La cadena es, por tanto, tres derivaciones: modelo base de Tencent, ajuste/variante NVFP4 sin censura de lyber-ai, y cuantizacion a 3,5 bits de BlackwellBoy con el esquema que el autor denomina JANGHT.

La tecnica distintiva de esta ficha es esa cuantizacion a 3,5 bits, orientada a memoria unificada (tag `dgx-spark`) y no a GPUs discretas con VRAM reducida. No se publican numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO, ni detalles tecnicos del esquema JANGHT (granularidad, grupos, si aplica calibracion o decodificacion especulativa). Todo ello figura como no disponible. Tampoco hay informacion sobre las modificaciones exactas que justifican el sufijo UNCENSORED del modelo base.

## Capacidades

- Generacion de texto conversacional, segun los tags `text-generation` y `conversational`.
- Razonamiento multietapa y ejecucion de conversaciones multiturno: esperable en un modelo de la familia Hy4.1-flash, aunque sin documentacion especifica para esta cuantizacion.
- Capacidad de agente y tool calling: no documentada en la ficha.
- Capacidades multilingues: no disponibles; el campo de idiomas esta vacio.
- Vision o audio: no disponibles; el pipeline declarado es solo text-generation.
- Comportamiento "sin censura": el nombre indica la eliminacion de filtros de seguridad, sin especificacion tecnica publicada.
- Cuantizacion a 3,5 bits: permite cargar un MoE de gran tamano en memoria unificada, a costa de la perdida de precision habitual en cuantizaciones sub-4 bits.

## Casos de uso

- Inferencia local en DGX Spark: el tag `dgx-spark` y el tamano de 83 GB indican que el modelo esta pensado para esa plataforma de memoria unificada; se cargaria el safetensors directamente y se serviria con un backend compatible con MoE cuantizado.
- Investigacion sobre cuantizacion sub-4 bits: comparar la salida de esta version 3,5 bits contra el NVFP4 de lyber-ai en tareas de codigo y matemáticas para medir la degradacion por cuantizacion.
- Generacion de codigo en entornos aislados: pipeline de text-generation en un entorno sin salida a internet; la naturaleza no censurada no es relevante salvo para evitar rechazos en tareas legitimas de pentesting o analisis de exploits.
- Prototipado de asistentes conversacionales de dominio tecnico: el pipeline declarado es conversacional, y el modelo cabe en una sola maquina con memoria unificada, lo que simplifica el despliegue.
- Evaluacion de seguridad y red-teaming: una variante sin censura sirve para estudiar tasas de aceptacion de prompts daninos antes de desplegar una version filtrada.
- Servido con un backend de compilacion cuantizada: si el esquema JANGHT es compatible con kernels existentes de 4 bits, se puede integrar en un servidor de inferencia tipo vLLM o TGI para lotes pequenos.
- Filtrado y derivacion de datos: generacion masiva de texto sintetico para entrenar o depurar datasets, siempre que la licencia lo permita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay cifras de MMLU, HumanEval, GSM8K ni de latencia o throughput para esta cuantizacion ni para su modelo base.

## Requisitos de hardware

- Peso del repositorio en safetensors: 83,0 GB; la VRAM o memoria unificada necesaria para la inferencia es de al menos ese tamano, mas la sobrecarga de contexto y las estructuras del MoE.
- Plataforma objetivo declarada por el autor: NVIDIA DGX Spark (memoria unificada), segun los tags `dgx-spark` y `janght`.
- GPU discretas: con 80 GB (A100, H100) el modelo no cabe en una sola tarjeta con margen para el contexto; haria falta reparto por tensor en dos o mas GPUs.
- GPUs de consumo: no cabe en RTX 4090 (24 GB) ni en tarjetas de 32 o 48 GB en una sola unidad.
- Despliegue: no se especifican backends compatibles; la cuantizacion propietaria de 3,5 bits condiciona el uso de vLLM, llama.cpp, Ollama o TGI, y no hay confirmacion de soporte por parte del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Acceso |
|---|---|---|---|---|---|
| BlackwellBoy/Hy4.1-flash-UNCENSORED-JANGHT-3.5bit | no disponible | no disponible | JANGHT 3,5 bits | tencent-hy-license | restringido |
| lyber-ai/Hy4.1-flash-UNCENSORED-NVFP4 | no disponible | no disponible | NVFP4 | no disponible | no disponible |
| Modelo base Hy4.1-flash (Tencent) | no disponible | no disponible | pesos originales (probablemente BF16) | tencent-hy-license | no disponible |

La comparativa se limita a la cadena de derivacion conocida: la version JANGHT 3,5 bits ocupa 83,0 GB y esta pensada para memoria unificada, mientras que la NVFP4 y la original no tienen cifras publicadas en la informacion disponible. No hay datos de rendimiento que permitan comparar calidad.

## Limitaciones y advertencias

- Licencia `tencent-hy-license` con condiciones adicionales; el acceso al repositorio esta restringido (gated) y requiere aceptar condiciones en Hugging Face. Verificar si el uso comercial esta permitido antes de desplegar.
- Cuantizacion a 3,5 bits de un modelo ya ajustado y cuantizado a NVFP4: la perdida acumulada de precision no esta medida por el autor.
- Esquema de cuantizacion propietario ("JANGHT"): sin documentacion tecnica, soporte en herramientas de terceros incierto y riesgo de rotura en actualizaciones de los backends.
- Variante "UNCENSORED": comportamiento sin filtros de seguridad, con riesgo de generar contenido danino, ilegal o verazamente incorrecto; requiere supervisar las salidas en cualquier uso con usuarios finales.
- Riesgo de alucinacion no evaluado; sin benchmarks no hay base para estimarlo.
- Idiomas, contexto y parametros no publicados: no se puede planificar el coste de la ventana de contexto ni la cobertura linguistica.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y el autor (BlackwellBoy) no aporta mas que los tags; hecho a tener en cuenta para su uso en produccion.
- Repositorio de 83,0 GB: la descarga y el almacenamiento son un coste considerable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BlackwellBoy/Hy4.1-flash-UNCENSORED-JANGHT-3.5bit
- Modelo base referenciado: https://huggingface.co/lyber-ai/Hy4.1-flash-UNCENSORED-NVFP4
- No se han encontrado en la busqueda web papers, blogs, repositorios de codigo ni demos adicionales.
