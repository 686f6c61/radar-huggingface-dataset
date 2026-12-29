# fedegr/zm1

## Resumen

zm1 es un ajuste fino (fine-tune) del modelo base Qwen/Qwen3.5-4B, publicado por el usuario fedegr en Hugging Face bajo el identificador `fedegr/zm1`. El autor lo describe como "Zils d3-mini Calibrated Decision Body", un modelo de decisión orientado a dominios multiples y calibrado sobre resultados del mundo real ya resueltos. Por los metadatos del Hub, cuenta con aproximadamente 4.539 millones de parametros en pesos completos y se distribuye con licencia Apache 2.0.

El modelo es relevante como ejemplo de especializacion de un backbone de 4B en una tarea acotada (toma de decisiones calibrada) mediante ajuste fino supervisado sobre datos etiquetados por desenlace. Al heredar la arquitectura y la ventana de contexto de Qwen3.5-4B, ofrece un coste de inferencia bajo y compatibilidad con el ecosistema Qwen, lo que lo hace viable en hardware de consumo.

No obstante, la informacion publicada es minima: la model card apenas tiene dos frases y no detalla datos de entrenamiento, hiperparametros, metodologia de calibracion ni evaluaciones. Esta ficha refleja esa escasez y marca explicitamente como "no disponible" todo dato no documentado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen/Qwen3.5-4B (fine-tune); detalles internos no disponibles |
| Parametros totales | 4.539.265.536 (~4,5B) segun metadatos del Hub |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo contiene safetensors en precision completa; se puede cuantizar a GGUF/AWQ/GPTQ con herramientas estandar, pero no esta publicado el autor) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 9,1 GB |
| Modelo base | Qwen/Qwen3.5-4B |

## Arquitectura y entrenamiento

zm1 parte del backbone Qwen/Qwen3.5-4B, un transformer de ~4,5B parametros al que se ha aplicado un ajuste fino supervisado (finetune) sobre un conjunto de "resultados del mundo real resueltos en multiples dominios", segun la model card. La nomenclatura del autor ("Calibrated Decision Body") sugiere que el ajuste busca producir predicciones o decisiones con confianza calibrada, pero no se documenta la funcion de perdida, la metodologia de calibracion, el numero de tokens de entrenamiento ni la composicion del dataset.

No se describen tecnicas de RLHF, DPO, decodificacion especulativa ni innovaciones arquitectonicas propias. La etiqueta `decision-model` y las etiquetas del ecosistema `zils` / `d3-mini` son las unicas claves sobre el proposito y el linaje del modelo; no hay paper, repositorio ni blog asociados en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Qwen3.5-4B (capacidades concretas del base no verificadas en esta ficha).
- Toma de decisiones calibrada y clasificacion de escenarios, segun el nombre y las etiquetas del modelo (`decision-model`).
- Capacidad de tool calling / function calling: no disponible (depende de lo que el ajuste fino haya preservado del base; no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible; no se mencionan etiquetas think en la model card.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Clasificacion de decisiones con umbral de confianza: integrar el modelo en un pipeline que recibe un caso descrito en texto y devuelve una decision (aprobar/rechazar, clasificar riesgo) junto con una probabilidad. El sufijo "calibrated" del modelo lo orienta a este escenario, aunque no hay metricas publicadas de calibracion.
- Triaje de incidencias en soporte: usar el modelo para asignar prioridad o categoria a tickets nuevos antes de derivarlos a un agente humano, con un coste bajo por peticion al estar construido sobre un backbone de 4,5B.
- Enrutamiento de peticiones en produccion: desplegar el modelo como decisor ligero que decide a que modelo mayor o a que flujo enviar cada consulta de usuario.
- Analisis de resultados historicos: entrenar o evaluar heuristicas de decision a partir de registros de decisiones pasadas; el modelo puede aplicarse como criba previa de casos con patron conocido.
- Experimentacion academica sobre calibracion: servir como punto de partida reproducible (licencia Apache 2.0, pesos abiertos) para estudiar la calibracion de modelos de decision de ~4,5B frente a su base Qwen3.5-4B.
- Prototipado en local: ejecutar el modelo en una estacion de trabajo con GPU de consumo y cuantizacion de 8 bits para evaluar su comportamiento antes de llevarlo a un despliegue con vLLM o TGI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card no incluye metricas de MMLU, HumanEval, GSM8K ni ninguna evaluacion de calibracion (ECE, Brier score). Tampoco se ofrecen comparativas con el modelo base Qwen3.5-4B.

## Requisitos de hardware

- VRAM estimada en FP16/BF16: unos 9 GB de pesos (4,54B x 2 bytes) mas overhead de activaciones y cache KV; entorno de 11-13 GB.
- VRAM estimada en 8 bits: unos 4,6 GB de pesos; entorno de 6-8 GB.
- VRAM estimada en 4 bits: unos 2,3-2,7 GB de pesos; entorno de 4-6 GB.
- GPU recomendadas: A100 40GB, H100, L40S o A6000 para produccion; una RTX 4090 (24 GB) ejecuta sin problema en FP16.
- GPU de consumo: cabe en RTX 3090/4090 en FP16; en 4/8 bits cabe en tarjetas de 8-12 GB (RTX 3060 12GB, RTX 4070, incluso GPUs de 8 GB ajustando contexto).
- Opciones de despliegue: vLLM, TGI y llama.cpp/Ollama tras convertir los safetensors a GGUF con `llama.cpp/quantize`; tambien transformers de Hugging Face.
- Latencia y throughput: no disponibles; no se han publicado mediciones del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| fedegr/zm1 | ~4,5B | No disponible | Apache 2.0 | Publicado en HF, 0 descargas, sin evaluaciones |
| Qwen/Qwen3.5-4B (base) | ~4,5B | No disponible en esta ficha | No disponible en esta ficha | Modelo base del que deriva |
| Otros fine-tunes de decisión sobre Qwen 4B | No disponible | No disponible | Variable | No se ha encontrado comparativa en la informacion disponible |

La unica comparativa fiable es frente a su propio modelo base: zm1 anade un ajuste fino sobre resultados resueltos que modifica el comportamiento del modelo, pero al no haber benchmarks publicados no puede afirmarse que mejore ni empeore al base en tareas generales. No disponible la comparativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Datos de evaluacion inexistentes: no hay benchmarks ni estudios de calibracion, por lo que las afirmaciones de "calibrated" en el nombre y la descripcion no estan respaldadas publicamente.
- Riesgo de alucinacion: es un modelo de lenguaje de 4,5B ajustado sin verificacion publicada; puede generar respuestas plausibles pero incorrectas, especialmente fuera del dominio del ajuste fino.
- Sesgos conocidos: heredados del modelo base Qwen3.5-4B y del dataset de entrenamiento, cuya composicion no se describe. No disponible analisis de sesgos.
- Contexto e idiomas: la longitud de contexto y los idiomas soportados no estan documentados; no se puede asumir el comportamiento multilingue del base.
- Licencia: Apache 2.0 permite uso comercial y modificacion con atribucion, pero conviene verificar la licencia del modelo base Qwen3.5-4B y de los datos de entrenamiento, no citados por el autor.
- Sin soporte ni comunidad: el repositorio tiene 0 descargas, 0 likes y el autor no ofrece documentacion adicional; no hay garantia de mantenimiento ni de correspondencia entre el nombre "d3-mini" y el cuerpo real del modelo.
- Riesgo en produccion: al no haber metricas ni num de tokens de entrenamiento, no se recomienda su uso en decisiones con impacto legal, financiero o de seguridad sin una evaluacion propia exhaustiva.

## Enlaces

- Hugging Face: https://huggingface.co/fedegr/zm1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio de inference con llama.cpp: https://github.com/ggml-org/llama.cpp
- vLLM: https://github.com/vllm-project/vllm
- No se han encontrado papers, blogs, repositorios ni demos adicionales asociados al modelo en la informacion disponible.
