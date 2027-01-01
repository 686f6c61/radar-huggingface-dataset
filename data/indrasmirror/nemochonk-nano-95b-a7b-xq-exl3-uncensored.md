# IndrasMirror/NemoChonk-Nano-95B-A7B-XQ-EXL3-Uncensored

## Resumen

NemoChonk-Nano-95B-A7B-XQ-EXL3-Uncensored es una cuantizacion comunitaria en formato EXL3 trellis de mezcla de precision del checkpoint de vista previa mistralai/NemoChonk-Nano-95B-A7B-Preview, publicado por el usuario IndrasMirror. Se trata de un modelo de mezcla de expertos (MoE) de 95.000 millones de parametros totales con unos 7.000 millones activos por token, derivado de la familia Mistral 5, que conserva una ventana de contexto de 512K tokens. El autor lo presenta como una alternativa ejecutable en hardware de consumo: 44,6 GB en un unico archivo y unos 130-150 tokens por segundo en un equipo con RTX 4090 y RTX 3060.

La cuantizacion es selectiva: 9.617 de los 14.848 expertos enrutados se reempaquetan en formatos trellis EXL3 de 1,5 a 4 bits, mientras que los 5.231 restantes conservan el formato MXFP4 original sin cambios; atencion, expertos compartidos, cabeza y codificador de vision pasan a MXFP8. Ademas, incorpora un sidecar de abliteracion aplicado en tiempo de ejecucion que elimina los rechazos en las 30 pruebas del autor, sin modificar los pesos. Requiere el motor Xolotl (fork de Basalt/Basalt-Ada), no es compatible con llama.cpp, Ollama ni LM Studio, y se distribuye bajo la Mistral 5 Ecosystem Open-Weight License, que exige licencia comercial a empresas de mas de 1.000 millones de dolares de ingresos y a negocios de modelo como servicio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) con codificador de vision y drafter MTP; cuantizacion mixta EXL3 trellis + MXFP8 + MXFP4 |
| Parametros totales | 95B (95.000 millones, segun el nombre del modelo) |
| Parametros activos | A7B (aproximadamente 7.000 millones por token) |
| Longitud de contexto | 512K tokens |
| Tipos de cuantizacion | EXL3 trellis de 1,5 a 4 bits (9.617 de 14.848 expertos enrutados), MXFP4 sin cambios (5.231 expertos), MXFP8 (atencion, expertos compartidos, cabeza, codificador de vision y drafter MTP); densidad media de 3,0 bpw |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia «other» con terminos comerciales) |
| Formato de pesos | archivo propio de Xolotl (`NemoChonk-Nano-95B-A7B-XQ-EXL3-3bpw.xolotl`) mas sidecar `abl/n-6-36.abl2`; no es GGUF ni safetensors estandar |

## Arquitectura y entrenamiento

El modelo base es un MoE de 95B parametros totales con 7B activos, de la familia Mistral 5, que incluye atencion estandar (almacenada en MXFP8 en esta cuantizacion), expertos compartidos, un codificador de vision y un drafter de decodificacion especulativa multi-token prediction (MTP). Sobre esa arquitectura, el autor aplica una cuantizacion de mezcla de precision: mide la perdida de cada uno de los 14.848 expertos enrutados y elige, caso por caso, entre formatos EXL3 trellis de 1,5 a 4 bits o mantener el MXFP4 original; el resultado es una densidad media de 3,0 bits por peso y un unico archivo de 44,6 GB.

El mecanismo de «uncensoring» es un sidecar de abliteracion (`abl/n-6-36.abl2`) que el motor Xolotl aplica en tiempo de ejecucion; sin el, el modelo se comporta como el checkpoint original. El autor no publica datos sobre tokens de entrenamiento, composicion del dataset ni si el modelo base empleo RLHF, DPO u otra fase de alineamiento. La fidelidad frente al MXFP4 original se mide con divergencia KL de 0,018 y un 98,0 % de coincidencia en el token top-1 sobre 841 posiciones de texto generado por el propio modelo.

## Capacidades

- Generacion de texto y razonamiento en modo «thinking» (el modelo base escribe pensamiento, respuestas y llamadas a herramientas segun el autor).
- Capacidades de vision mediante el codificador de vision, cuantizado en MXFP8.
- Decodificacion especulativa con drafter MTP incluido en el archivo, que acelera la generacion.
- Contexto de 512K tokens, con lectura de prompts a 4.600-6.165 tokens por segundo en el hardware medido.
- Comportamiento «uncensored» al activar el sidecar de abliteracion: 0 rechazos en 30 prompts de prueba y 0 en 12 prompts inocuos.
- Soporte de tool calling y llamadas a funciones: el autor menciona llamadas a herramientas entre el texto generado evaluado, aunque no detalla el formato exacto.
- Idiomas: no disponible (no se publica lista de idiomas soportados).
- Compatibilidad de motor limitada: requiere Xolotl (`xolotl-ada`); no es ejecutable con llama.cpp, Ollama ni LM Studio.

## Casos de uso

- Asistente local de contexto largo en estacion de trabajo con RTX 4090: con 512K tokens de contexto y 130-150 tok/s en configuracion de doble GPU, permite procesar repositorios completos, libros tecnicos o transcripciones extensas sin trocear el contexto.
- Programacion y revision de codigo asistida en local: un MoE de 7B activos mantiene velocidad interactiva en hardware de consumo y puede alimentar tareas de autocompletado, explicacion y refactorizacion sin enviar codigo a la nube.
- Analisis de documentos e imagenes en escritorio: al incluir codificador de vision, sirve para extraer informacion de capturas, diagramas o PDF renderizados y resumirlos en el mismo contexto de 512K.
- Investigacion sobre abliteracion y seguridad de modelos: el sidecar aplicado en tiempo de ejecucion permite comparar el modelo alineado y el modelo sin rechazos con el mismo archivo de pesos, lo que resulta util para estudiar el efecto de la abliteracion.
- Despliegue en entornos sin conectividad o con requisitos de confidencialidad: al caber en unas dos GPUs de consumo y necesitar unos 64 GB de RAM del sistema, es viable en puestos de trabajo aislados.
- Experimentacion con cuantizacion de mezcla de precision: el reparto documentado entre EXL3 trellis y MXFP4 por experto sirve como caso de estudio para replicar la metodologia de asignacion de bits por perdida medida.
- Inferencia de produccion con presupuesto de VRAM limitado: 44,6 GB en un archivo frente a un modelo de 95B en precision completa permite montar servicios de generacion en infraestructura de una o dos tarjetas, siempre que sea aceptable depender del runtime Xolotl.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo publica metricas de velocidad y degradacion de la cuantizacion:

| Metrica | Valor | Contexto |
|---|---|---|
| Divergencia KL frente al MXFP4 original | 0,018 | 841 posiciones de texto generado por el modelo |
| Coincidencia en el token top-1 | 98,0 % | Misma evaluacion |
| Rechazos con sidecar | 0 de 30 prompts | Prompt de prueba del autor |
| Rechazos en prompts inocuos | 0 de 12 | Con sidecar activo |
| Lectura de prompt, 4090 + 3060 | 4.794-6.165 tok/s | Prompts de 6.994 a 73.851 tokens |
| Decodificacion, 4090 + 3060 | 133-152 tok/s | 300 tokens generados, contexto 512K, KV int8, MTP, sidecar y vision activos |
| Decodificacion, solo 4090 | 76-106 tok/s | Contexto 512K; 142-156 tok/s con 15K de contexto y sin sidecar |
| Siguiente turno (~300-350 tokens) | 0,7-1,5 s | Segun configuracion |

## Requisitos de hardware

- VRAM/archivo: el archivo de pesos ocupa 44,6 GB; el autor indica que los expertos necesitan unos 35 GB de RAM y recomienda un minimo de 64 GB de RAM del sistema.
- Configuracion medida: RTX 4090 (PCIe 4.0 x16) + RTX 3060 de 12 GB (PCIe 3.0 x4), Ryzen 7 5700X, DDR4.
- Cualquier reparto entre tarjetas funciona «siempre que la tarjeta principal sea de la serie RTX 40».
- GPU recomendadas: RTX 4090 como tarjeta principal; el autor cita RTX 3060 de 12 GB como secundaria y se apoya en herramientas para RTX 40 (Basalt-Ada). No se publican cifras para A100, H100 u otras GPUs de datacenter.
- Cabe en GPU de consumo: si, en el esquema 4090 + 3060 12 GB o 4090 sola con el reparto documentado; una sola 4090 da 76-106 tok/s con 512K de contexto y 142-156 tok/s con 15K.
- Opciones de despliegue: exclusivamente Xolotl (`xolotl-ada`, repositorio `Indras-Mirror/Xolotl`), que influye codigo de Basalt y Basalt-Ada (MIT). No hay soporte de vLLM, llama.cpp, Ollama, TGI ni LM Studio.
- Latencia y throughput estimados: lectura de prompt de 4.623-6.165 tok/s y 76-156 tok/s en decodificacion segun configuracion, medidos con KV cache int8, decodificacion especulativa MTP y vision activada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-XQ-EXL3-Uncensored | 95B totales / 7B activos (MoE) | 512K | 76-106 tok/s (4090 sola, 512K); KL 0,018 frente a MXFP4 | mistral-5-ecosystem-open-weight-license | Requiere Xolotl; 152 descargas, 2 likes |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (MXFP4 original) | 95B totales / 7B activos (MoE) | 512K | 97-102 tok/s (4090 sola, segun el autor) | Mistral 5 Ecosystem Open-Weight License | Motor oficial de Mistral |
| NemoChonk-Nano-95B-A7B con cuantizacion GGUF (llama.cpp/Ollama) | no disponible | no disponible | no disponible | no disponible | El autor indica que estos formatos no sirven para este archivo |
| Modelos comparables segun benchmark estandar (MMLU, HumanEval, GSM8K) | no disponible | no disponible | no disponible | no disponible | No se han publicado resultados de benchmarks en la informacion disponible |

## Limitaciones y advertencias

- Se trata de un cuantizacion de un checkpoint de vista previa; la version oficial puede cambiar y las metricas de calidad del autor son suyas (KL de 0,018 sobre 841 posiciones de texto autogenerado), no una evaluacion independiente.
- La cuantizacion introduce perdida: aunque la coincidencia top-1 es del 98 %, un 2 % de divergencias puede ser relevante en tareas sensibles a tokens exactos como codigo o matematicas.
- El autor no publica lista de idiomas soportados; no hay garantia documentada de calidad en castellano ni en lenguas minoritarias.
- La abliteracion reduce o elimina los rechazos de seguridad; activa el sidecar solo si el caso de uso admite riesgo de contenido sensible y valora ese comportamiento.
- Licencia restrictiva: la Mistral 5 Ecosystem Open-Weight License exige licencia comercial a empresas de modelo como servicio y a companias con mas de 1.000 millones de dolares de ingresos; revisar LICENSE.md antes de cualquier despliegue en produccion.
- Dependencia critica del motor: los pesos no son GGUF ni safetensors estandar, por lo que no funcionan en llama.cpp, Ollama, LM Studio, vLLM ni TGI, y la carga depende de un proyecto comunitario (Xolotl) con estado «pesos completos, motor en repositorio publico» a 22 de diciembre de 2026.
- Requisitos de memoria altos para hardware de consumo: 44,6 GB en disco, unos 35 GB para expertos y 64 GB de RAM del sistema recomendados.
- Riesgo de alucinacion inherente a los modelos generativos; el autor no publica evaluacion de fidelidad factual en este checkpoint.
- Sesgos no evaluados: no hay datos sobre sesgos conocidos ni sobre el efecto de la abliteracion en la calidad del modelo.
- El repositorio tiene traccion muy baja (152 descargas, 2 likes, creado el 19 de diciembre de 2026), lo que reduce las garantias de mantenimiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/IndrasMirror/NemoChonk-Nano-95B-A7B-XQ-EXL3-Uncensored
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Motor Xolotl: https://github.com/Indras-Mirror/Xolotl
- Componente del motor para Ada: https://github.com/Indras-Mirror/Xolotl/tree/main/src/ada
- Basalt: https://github.com/jesdga95/basalt
- Basalt-Ada: https://github.com/KurrynDev13/Basalt-Ada
- ExLlamaV3 (formato EXL3 trellis): https://github.com/turboderp-org/exllamav3
- Servicios de cuantizacion y abliteracion del autor: https://indrasmirror.au/quantisation-abliteration
