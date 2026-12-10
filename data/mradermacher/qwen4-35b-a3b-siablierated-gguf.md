# mradermacher/Qwen4-35B-A3B-Siablierated-GGUF

## Resumen

Qwen4-35B-A3B-Siablierated es un modelo derivado del Qwen4-35B-A3B, una arquitectura de mezcla de expertos (MoE) de la familia Qwen4. Esta variante concreta, publicada por el usuario moeshawky, aplica una tecnica de "ablacion de rechazo" (refusal ablation) mediante steering de activaciones, orientada a estudios de interpretabilidad mecanicista; el calificativo "Siablierated" hace referencia a ese proceso de modificacion del comportamiento de rechazo. La model card no documenta el proceso de entrenamiento ni los datos originales del modelo base.

La version aqui descrita es una cuantizacion estatica en formato GGUF publicada por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles. El repositorio incluye tanto los pesos cuantizados como un proyector multimodal (mmproj) en Q8_0 y f16, lo que indica que el modelo base conserva capacidades de vision.

El modelo tiene 56.376.690.560 parametros totales segun los safetensors del modelo base, aunque su nombre comercial indica 35B totales con 3B activos por token (arquitectura MoE). Esta discrepancia entre el nombre y el recuento real de parametros conviene tenerla en cuenta. La licencia es Apache 2.0 y el repositorio acumula 1165 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer; etiquetado como multimodal en la model card |
| Parametros totales | 56.376.690.560 (segun safetensors del modelo base); el nombre indica 35B |
| Parametros activos | 3B por token (segun el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16 |
| Idiomas soportados | en (segun la model card); resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna mas alla de las etiquetas "moe", "reasoning" y "multimodal". Por el nombre y la presencia de un proyector multimodal se deduce una arquitectura MoE con capacidades de vision, pero no se documentan el numero de expertos, la dimension oculta, la atencion (estandar o lineal) ni la longitud de contexto nativa.

Respecto al entrenamiento, la informacion disponible es practicamente nula. Se sabe que el modelo base es moeshawky/Qwen4-35B-A3B-Siablierated, que a su vez deriva de un Qwen4-35B-A3B no identificado en la documentacion. La modificacion "Siablierated" se asocia en las etiquetas a "refusal-ablation", "activation-steering" y "mechanistic-interpretability", lo que sugiere una intervencion sobre las activaciones internas para alterar el comportamiento de rechazo, no un reentrenamiento completo. No hay datos sobre volumen de tokens, composicion del dataset, RLHF, DPO ni proceso de destilacion.

## Capacidades

- Generacion de texto y razonamiento, segun las etiquetas "reasoning" del modelo.
- Procesamiento multimodal: el repositorio incluye proyectores mmproj, lo que habilita entrada de imagenes en llama.cpp y derivados.
- Soporte de tool calling y function calling: la etiqueta "endpoints_compatible" sugiere compatibilidad con APIs de inferencia, aunque no se detalla el esquema.
- Capacidades de agente y razonamiento multi-paso: inferidas de la etiqueta "reasoning", sin documentacion concreta.
- Multilingue: la model card solo declara ingles; no hay evidencia de soporte de otros idiomas.
- Modo de razonamiento extendido: no confirmado en la documentacion; la model card no menciona etiquetas think.
- Comportamiento de rechazo alterado: por diseno, la ablacion de rechazo modifica las respuestas ante peticiones que el modelo original rechazaria.

## Casos de uso

- Investigacion en interpretabilidad mecanicista: el modelo sirve para estudiar como el steering de activaciones afecta al comportamiento de rechazo, comparando respuestas con el modelo base sin modificar en experimentos controlados.
- Analisis de seguridad y alineacion: permite examinar que tipos de peticiones dejan de rechazarse tras la ablacion, util para evaluar la robustez de los mecanismos de seguridad de modelos MoE.
- Despliegue local con vision: gracias a los proyectores mmproj y las cuantizaciones Q4_K_M (36,7 GB), se puede ejecutar en estaciones de trabajo con GPU de 48 GB o en configuraciones CPU+GPU para tareas de descripcion de imagenes y VQA.
- Prototipado de asistentes conversacionales en ingles: el modelo puede gestionar dialogos multi-turno, aunque la longitud de contexto no esta documentada y debe validarse empiricamente.
- Generacion de codigo y razonamiento tecnico: las etiquetas "reasoning" y "moe" apuntan a un uso en tareas de logica y programacion, con la cautela de que no hay benchmarks publicados.
- Experimentos de cuantizacion comparada: el repositorio ofrece 11 niveles de cuantizacion, lo que permite medir la degradacion de calidad (perplejidad) entre Q2_K y Q8_0 en un mismo modelo.
- Fine-tuning sobre el modelo base: al estar en Apache 2.0, se puede partir de los pesos safetensors del modelo base para ajustes especificos, aunque la naturaleza modificada del modelo desaconseja usarlo como base de produccion sin auditoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos + overhead de contexto): Q2_K ~26 GB, Q4_K_M ~37 GB, Q8_0 ~60 GB; anadir 1-2 GB si se usa el proyector multimodal.
- GPU recomendadas: A100 80 GB o H100 para Q8_0 con contexto largo; A6000/L40S 48 GB para Q4_K_M; RTX 4090 24 GB solo con Q2_K y contexto reducido, o mediante offload parcial a CPU.
- Cabe en GPU de consumo: RTX 4090/3090 (24 GB) unicamente con Q2_K y contexto corto; en la practica conviene combinar GPU y RAM del sistema.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio) para GGUF; la etiqueta "sglang" sugiere compatibilidad con SGLang para el modelo base en safetensors; vLLM y TGI no estan confirmados para esta cuantizacion.
- Latencia y throughput: no disponibles. Al ser MoE con 3B activos, el throughput por token deberia ser notablemente superior al de un denso de 56B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Siablierated (este) | 56,4B (nominal 35B) | 3B | no disponible | Apache 2.0 | GGUF, safetensors |
| Qwen4-35B-A3B (base, sin ablacion) | no disponible | 3B | no disponible | no disponible | safetensors |
| Modelos MoE de ~30-50B de otras familias | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones verificables de alternativas comparables en la informacion proporcionada; la comparativa cuantitativa queda como no disponible.

## Limitaciones y advertencias

- La ablacion de rechazo elimina o debilita los filtros de seguridad del modelo original: no es apto para produccion orientada al publico sin una capa de moderacion externa.
- Riesgo elevado de alucinacion y de respuestas daninas, agravado por la falta de documentacion sobre el proceso de modificacion.
- Solo se declara soporte de ingles; el rendimiento en castellano no esta verificado.
- Longitud de contexto desconocida: no se debe asumir una ventana larga sin pruebas.
- Discrepancia entre el nombre (35B) y los parametros reales (56,4B): verificar el consumo de memoria antes de dimensionar el hardware.
- Licencia Apache 2.0 permite uso comercial, pero la modificacion de rechazo puede implicar riesgos legales y reputacionales si se despliega sin auditoria.
- Modelo de investigacion con 0 likes y publicacion reciente (diciembre de 2026): sin validacion de la comunidad.
- Las cuantizaciones Q2_K y Q3_K_M degradan la calidad de forma notable; para uso serio, partir de Q4_K_M o superior.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Siablierated-GGUF
- Modelo base: https://huggingface.co/moeshawky/Qwen4-35B-A3B-Siablierated
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Siablierated-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen4-35B-A3B-Siablierated-GGUF
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
