# fdehay/Step-3.7-Flash-Basalt

## Resumen

Step-3.7-Flash-Basalt es un empaquetado en formato Basalt del modelo Step-3.7-Flash de StepFun, una arquitectura de mezcla de expertos (MoE) orientada a razonamiento y llamada a herramientas. El paquete no realiza una recuantizacion propia: convierte sin recuantizar los GGUF oficiales de StepFun, los GGUF de Unsloth y los GGUF APEX originales de mudler, reempaquetandolos en ficheros `.basalt` con checksums publicados. El autor del empaquetado es fdehay, y el modelo base y las recetas de cuantizacion pertenecen a StepFun y mudler respectivamente.

La relevancia de esta publicacion radica en que ofrece una via de despliegue alternativa para un MoE de gran tamano en un servidor Basalt propio (fork de fdehay, rama `step35`), con soporte para una GPU NVIDIA Blackwell o reparto en dos tarjetas por capas. El repositorio ocupa 610,5 GB e incluye seis packs de cuantizacion que van de 68,63 GiB (UD-Q2_K_XL) a 121,18 GiB (UD-Q4_K_XL), con metricas de fidelidad frente a BF16 (ratio de perplejidad, KLD medio y acuerdo Top-1) para cada uno.

La informacion publicada no detalla el numero de parametros totales ni activos del modelo base, la longitud de contexto nativa ni los idiomas soportados; estos datos deben consultarse en la ficha del modelo base `stepfun-ai/Step-3.7-Flash`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), segun etiquetas del repo |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la ficha; el ejemplo de servicio usa `--max-context 8192` |
| Tipos de cuantizacion | UD-Q2_K_XL, APEX-I-Mini, APEX-I-Compact, Q3_K_M, Q4_K_S, UD-Q4_K_XL |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Basalt (`.basalt`), convertido desde GGUF sin recuantizar |
| Tamano del repositorio | 610,5 GB |
| Modelo base | stepfun-ai/Step-3.7-Flash |
| Libreria | basalt |
| Descargas / likes | 518 / 0 |

## Arquitectura y entrenamiento

El modelo base Step-3.7-Flash es una arquitectura de mezcla de expertos (MoE) segun las etiquetas del repositorio, con capacidades declaradas de razonamiento y llamada a herramientas. La model card de este empaquetado no aporta detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO; esa informacion corresponde al modelo base y no esta incluida aqui.

La innovacion tecnica de este repositorio es el propio formato Basalt: un empaquetado que conserva los pesos cuantizados de los GGUF de origen (oficiales de StepFun, de Unsloth y APEX de mudler) sin volver a cuantizar, y que anade un servidor con prefill adaptativo (`--prefill auto`), llamadas a herramientas en streaming, preservacion del razonamiento devuelto junto a las llamadas a herramientas en el turno activo y vision opcional mediante `--vision dynamic`. El soporte de MTP (multi-token prediction) es experimental en una rama separada `step35-mtp` y no forma parte de la rama `step35` anunciada.

## Capacidades

- Generacion de texto y razonamiento, segun las etiquetas `reasoning` del repositorio.
- Llamada a herramientas (tool calling / function calling) con soporte de streaming en el servidor Basalt.
- Preservacion del razonamiento asociado a llamadas a herramientas dentro del turno activo.
- Vision opcional mediante `--vision dynamic` en los packs compatibles (Step3VL), con proyecciones transitorias en GPU; el test de servicio con imagenes anchas se realizo con Q4_K_S y los packs APEX incluyen el proyector pero no se han probado de extremo a extremo con vision.
- Capacidades multilingues: no disponible.
- Modo de pensamiento explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Servicio de agentes con llamada a herramientas: el servidor Basalt soporta tool calls en streaming y conserva el razonamiento del turno activo, lo que permite integrar el modelo en flujos de agente multi-paso con contexto de hasta 8192 tokens en la configuracion de ejemplo.
- Despliegue en una unica GPU Blackwell: la rama `step35` del fork de Basalt soporta ejecucion en una GPU NVIDIA Blackwell, adecuada para entornos con una sola tarjeta de gran memoria y suficiente RAM de host para los pesos de expertos enrutados.
- Despliegue en dos tarjetas con reparto por capas: el servidor admite `--gpu 0,1 --gpu-mode split`, util para equipos con dos GPU de memoria moderada que no alcanzan el pack completo en una sola.
- Evaluacion de cuantizaciones para produccion: los packs publicados incluyen metricas de fidelidad frente a BF16 (ratio de perplejidad, KLD medio, acuerdo Top-1), lo que permite elegir el compromiso entre tamano (68,63 GiB en UD-Q2_K_XL frente a 121,18 GiB en UD-Q4_K_XL) y calidad antes de desplegar.
- Vision en documentos o imagenes anchas: con `--vision dynamic` y un pack compatible (Q4_K_S probado), el modelo puede procesar entradas visuales en el mismo servidor que atiende texto y herramientas.
- Razonamiento y generacion de codigo en pipelines internos: aunque las metricas publicadas miden acuerdo con BF16 y no exito en codigo o tool-use, el modelo base esta etiquetado para razonamiento y tool calling, por lo que es candidato para tareas de generacion asistida y automatizacion con herramientas.
- Reproducibilidad y auditoria de pesos: el repositorio publica `SHA256SUMS` y un informe de referencia de Q3_K_M en `quality/`, lo que facilita verificar la integridad de los packs en entornos regulados.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cada pack frente a BF16 (no de tareas como MMLU o HumanEval). Las filas de 20 chunks usan la misma porcion de referencia WikiText BF16 (5.100 filas puntuadas); Q3_K_M y UD-Q2_K_XL son mediciones publicadas anteriormente y no estan emparejadas.

| Pack | Tamano (GiB) | Ratio PPL vs BF16 (menor mejor) | KLD medio (menor mejor) | Acuerdo Top-1 (mayor mejor) | Puerta de calidad |
|---|---:|---:|---:|---:|---|
| UD-Q2_K_XL | 68,63 | 1,777x | 0,587 | 78,40% | Ejecucion publicada anteriormente |
| APEX-I-Mini | 75,27 | 1,718x | 0,5310 | 80,88% | 20 chunks |
| APEX-I-Compact | 91,48 | 1,173x | 0,1728 | 91,04% | 20 chunks |
| Q3_K_M | 94,73 | 1,217x | 0,229 | 87,10% | 100 chunks |
| Q4_K_S | 111,20 | 1,049x | 0,0629 | 95,08% | 20 chunks |
| UD-Q4_K_XL | 121,18 | 1,020x | 0,0358 | 96,24% | 20 chunks |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La propia model card advierte de que estas metricas miden acuerdo con BF16, no exito en codigo o uso de herramientas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el tamano de cada pack va de 68,63 GiB a 121,18 GiB, por lo que la memoria necesaria para los pesos es del orden del tamano del pack mas la cache KV y el estado de ejecucion.
- GPU recomendadas: una GPU NVIDIA Blackwell unica o dos tarjetas con reparto por capas (`--gpu 0,1 --gpu-mode split`).
- Cabe en GPU de consumo: no disponible; los packs mas pequenos (68,63 GiB) superan la VRAM de las GPU de consumo habituales, por lo que no se confirma compatibilidad.
- RAM de host: la model card indica que hay que reservar suficiente RAM de host para los pesos de los expertos enrutados.
- Opciones de despliegue: servidor Basalt del fork de fdehay, rama `step35` (`basalt serve <pack>.basalt --max-context 8192`), con `--prefill auto` por defecto y `--vision dynamic` opcional.
- Latencia y throughput: no disponibles; la model card solo senala que la prueba de MTP con el pack Mini fue mas lenta y no coincidio con la salida greedy estandar.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye datos de modelos comparables en la misma categoria.

## Limitaciones y advertencias

- Las metricas publicadas miden fidelidad frente a BF16 (perplejidad, KLD, acuerdo Top-1) y no rendimiento en codigo, razonamiento o uso de herramientas; no deben interpretarse como calidad de tarea.
- Q3_K_M y UD-Q2_K_XL son mediciones publicadas anteriormente y no estan emparejadas con las filas de 20 chunks, por lo que la comparacion entre ellas es menos estricta.
- Vision: el proyector esta incluido en los packs APEX pero no se ha probado de extremo a extremo con vision; el unico test de servicio con imagenes anchas se hizo con Q4_K_S.
- MTP es experimental en la rama `step35-mtp` y no se ejecuta en la rama `step35` anunciada; la prueba con Mini fue mas lenta y no coincidio con la salida greedy.
- El despliegue requiere compilar la rama `step35` del fork de Basalt de fdehay; no se mencionan otros motores de inferencia compatibles.
- La longitud de contexto, los parametros totales y activos y los idiomas soportados no estan documentados en esta ficha; deben consultarse en el modelo base.
- Licencia Apache-2.0 segun el repositorio, heredada del modelo base y de los repositorios de cuantizacion enlazados; conviene verificar los terminos del modelo base antes de uso comercial.
- Sesgos conocidos y riesgo de alucinacion: no documentados en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fdehay/Step-3.7-Flash-Basalt
- Modelo base: https://huggingface.co/stepfun-ai/Step-3.7-Flash
- GGUF oficiales de StepFun: https://huggingface.co/stepfun-ai/Step-3.7-Flash-GGUF
- GGUF de Unsloth: https://huggingface.co/unsloth/Step-3.7-Flash-GGUF
- GGUF APEX de mudler: https://huggingface.co/mudler/Step-3.7-Flash-APEX-GGUF
- Fork de Basalt (rama step35): https://github.com/fdehay/basalt/tree/step35
- Checksums: https://huggingface.co/fdehay/Step-3.7-Flash-Basalt/blob/main/SHA256SUMS
- Informe de calidad Q3_K_M: https://huggingface.co/fdehay/Step-3.7-Flash-Basalt/tree/main/quality
