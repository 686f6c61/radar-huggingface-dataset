# eaddario/Muse-Glimmer-1.5-30B-DKL

## Resumen

Muse-Glimmer-1.5-30B-DKL es una coleccion de cuantizaciones GGUF del modelo meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario eaddario el 23 de diciembre de 2026. El modelo base es un transformer causal de aproximadamente 27,85 mil millones de parametros, con encoder de percepcion dedicado, orientado a flujos agente y programacion, con soporte multimodal nativo de imagen y video y ventana de contexto superior a 1 millon de tokens segun la model card del autor original.

La particularidad de esta publicacion no es el modelo en si, sino el metodo de cuantizacion: "degrade-one Delta-KL". En lugar de asignar bits por peso con estimaciones de error derivadas solo de la matriz de importancia (imatrix), el autor cuantiza una unica matriz a la vez a baja precision, la desquantiza y mide la divergencia KL de las distribuciones de siguiente token frente al modelo sin modificar. Con esas medidas se construye una asignacion global de bits por peso ajustada a un presupuesto de tamano o BPW objetivo.

Es relevante ahora porque demuestra una via practica de obtener GGUF de tamano arbitrario (por ejemplo, `--target-bpw 4.5678`) con una asignacion guiada por datos, pensada para entornos con VRAM limitada (escritorio, portatil, edge), complementando las recetas estandar de llama.cpp. La licencia es Apache 2.0 y la compatibilidad declarada es con endpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con encoder de percepcion dedicado (Muse Glimmer 1.0); detalles finos no disponibles |
| Parametros totales | 27.854.794.240 (segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | mas de 1M tokens segun la model card del modelo base |
| Tipos de cuantizacion | GGUF cuantizado con asignacion global de BPW objetivo; sondas de cuantizacion q2_K (o q4_0 si la longitud de fila no es multiplo de 256); niveles concretos publicados no disponibles en la informacion proporcionada |
| Idiomas soportados | ingles (tag `en` del repositorio); el resto no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (el repositorio ocupa 273,6 GB, coherente con multiples variantes y/o conversiones F16) |

## Arquitectura y entrenamiento

El modelo base, Muse-Glimmer-1.5-30B, es un modelo de lenguaje causal de 30 mil millones de parametros construido sobre la arquitectura Muse Glimmer 1.0, con un encoder de percepcion dedicado que habilita entradas de imagen y video. La model card del autor original menciona entrenamiento con contexto extendido para habilitar ventanas de mas de 1M tokens, destilacion con reconocimiento de cuantizacion (quantization-aware distillation) y decodificacion especulativa para acelerar la inferencia local en hardware de consumo. No se indican en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO.

El proceso de esta publicacion es de post-entrenamiento experimental, no de entrenamiento del modelo. Segun la model card: (1) conversion de safetensors a GGUF F16; (2) calculo de perplejidad base sobre wikitext-2-raw-v1 guardando logits; (3) recogida de imatrix con `llama-imatrix` y generacion de sondas Delta-KL (se cuantiza una matriz cada vez, se desquantiza y se mide la KL frente al modelo sin tocar); (4) cuantizacion al BPW medio objetivo; (5) evaluacion de perplejidad, KL, ARC (Easy y Challenge), GPQA-Diamond, HellaSwag, MMLU-Redux, Truthful QA y WinoGrande por cada modelo generado. Las sondas emplean q2_K, o q4_0 cuando la longitud de fila de la matriz no es multiplo de 256; las matrices sin tipo de sonda adecuado se omiten y quedan sin sondear. La imatrix de calibracion proviene del dataset eaddario/imatrix-calibration. La model card tambien advierte de los riesgos de la conversion BF16 a F16 (recorte por saturacion por encima de aproximadamente ±65.504 y subnormales que pasan a cero), con validacion de saturacion previa.

## Capacidades

- Generacion de texto y razonamiento en conversaciones multi-turno.
- Programacion y tareas agente complejas, segun la model card del modelo base.
- Soporte multimodal nativo de imagen y video en el modelo base; la model card de esta cuantizacion no detalla los ficheros multimodales incluidos.
- Uso eficiente de herramientas y llamadas a funcion con trazas de razonamiento y secuencias de tool call mas concisas (caracteristica atribuida a la version 1.5).
- Manejo de contexto largo: mas de 1M tokens, pensado para flujos agente y de programacion de larga duracion.
- Inferencia local acelerada mediante destilacion con reconocimiento de cuantizacion y decodificacion especulativa en hardware de consumo.
- Compatible con endpoints (tag `endpoints_compatible`).
- Modo de pensamiento y demas detalles de plantilla de chat: no disponible.

## Casos de uso

- Despliegue en escritorio o portatil con VRAM justa: la asignacion por BPW objetivo permite elegir un tamano de fichero que encaje exactamente en la capacidad disponible, en lugar de caer en una receta estandar que no cabe o desaprovecha VRAM.
- Asistentes de programacion en local: el contexto de mas de 1M tokens permite mantener repositorios o sesiones largas de refactorizacion sin truncar; las cuantizaciones GGUF se ejecutan en llama.cpp u Ollama junto al editor.
- Automatizacion de tareas agente multi-paso: tool calling con secuencias de llamadas mas cortas reduce el coste por tarea, relevante cuando la latencia local es el cuello de botella.
- Atencion al cliente conversacional: conversaciones multi-turno con historial extenso, soportado por la ventana de contexto larga del modelo base.
- Analisis de documentos mezclados con imagen y video: el encoder de percepcion del modelo base permite entrada multimodal, aunque conviene verificar que las variantes GGUF publicadas incluyen los tensores del encoder.
- Evaluacion comparativa de metodos de cuantizacion: el propio autor califica estas variantes de experimentales; son utiles como referencia para medir KL, perplejidad y suites de benchmark frente a cuantizaciones de Bartowski, Unsloth o ISTA DAS Lab.
- Investigacion en asignacion de bits por matriz: la metodologia Delta-KL es reproducible y sirve de base para estudiar el compromiso entre tamano y degradacion de distribucion.

## Benchmarks y rendimiento

La model card describe la bateria prevista (perplejidad sobre wikitext-2-raw-v1, KL divergence, ARC Easy y Challenge, GPQA-Diamond, HellaSwag, MMLU-Redux, Truthful QA y WinoGrande), pero en la informacion proporcionada no se incluyen los resultados numericos de esas evaluaciones.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta, porque el repositorio de 273,6 GB agrupa varias variantes. Como referencia aritmetica, un modelo de 27,85 mil millones de parametros ocupa aproximadamente 3,5 GB a 1 bit por peso, 7 GB a 2 bpw, 14 GB a 4 bpw, 17,4 GB a 5 bpw y 27,9 GB a 8 bpw, sin contar la cache KV ni el encoder de percepcion.
- Estrategia de ajuste: la asignacion `--target-bpw` o `--target-size` permite fijar un presupuesto de fichero para encajar en la VRAM disponible; el margen restante debe cubrir cache KV (relevante con contexto de 1M tokens) y estados intermedios.
- GPU recomendadas: no indicadas en la informacion proporcionada. Por tamano, un modelo de aproximadamente 28 mil millones de parametros en 4-5 bpw es apto para GPUs de 24 GB en el limite bajo y para 40-80 GB con holgura; conviene validar cada variante en concreto.
- Encaje en GPU de consumo: no confirmado en la informacion proporcionada; la model card menciona hardware de consumo de forma generica ("supported consumer hardware") para la inferencia acelerada del modelo base.
- Opciones de despliegue: llama.cpp y sus derivados (Ollama, servidores compatibles) por el formato GGUF; `llama-imatrix` se usa en la generacion de la imatrix. vLLM y TGI no estan indicados para GGUF en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-DKL (este) | 27,85 mil millones | mas de 1M tokens | GGUF cuantizado | apache-2.0 | Cuantizacion experimental Delta-KL con BPW objetivo; autor individual |
| meta-models/Muse-Glimmer-1.5-30B | 30 mil millones | mas de 1M tokens | safetensors (base) | no disponible | Modelo base oficial; multimodal; sin cuantizar |
| Cuantizaciones GGUF de Bartowski del mismo base | no disponible | no disponible | GGUF | depende del base | Receta estandar de llama.cpp; sin asignacion por BPW objetivo |
| Cuantizaciones GGUF de Unsloth del mismo base | no disponible | no disponible | GGUF | depende del base | Comparativa habitual del autor para evaluar sus variantes |
| Cuantizaciones GGUF de ISTA DAS Lab del mismo base | no disponible | no disponible | GGUF | depende del base | Mencionadas por el autor como alternativa de alta calidad |

No hay modelos comparables de otra familia con datos suficientes en la informacion proporcionada para una comparacion cuantitativa.

## Limitaciones y advertencias

- Publicacion experimental: el autor la enmarca explicitamente en su investigacion personal sobre cuantizacion y poda; no es una distribucion oficial del modelo base.
- Sin resultados publicados: no se aportan numeros de perplejidad, KL ni de la bateria de benchmarks en la informacion disponible, por lo que la calidad real frente al base o frente a cuantizaciones de referencia no esta verificada.
- Sondas incompletas: las matrices con longitud de fila no divisible por 256 usan q4_0 como sonda, y las matrices sin tipo de sonda adecuado no se sondean, lo que introduce asimetria en la asignacion de bits.
- Riesgo de saturacion en la conversion BF16 a F16: pesos por encima de aproximadamente ±65.504 pueden recortarse y los subnormales pueden pasar a cero; el autor valida la saturacion, pero la degradacion es dependiente del modelo.
- Idiomas: el tag `language` del repositorio es `en`; el rendimiento en castellano u otros idiomas no esta documentado.
- Multimodalidad no garantizada en las variantes publicadas: el modelo base admite imagen y video, pero la model card de esta cuantizacion no detalla los componentes del encoder de percepcion ni su compatibilidad con GGUF.
- Contexto de 1M tokens: aunque el base lo soporta, el coste de cache KV en contexto muy largo es proporcional al contexto y puede invalidar el presupuesto de VRAM alcanzado con la cuantizacion.
- Alucinaciones y sesgos: no hay evaluaciones de veracidad ni de sesgo publicadas en la informacion proporcionada mas alla de la mencion a Truthful QA como metrica prevista.
- Licencia: apache-2.0 para esta publicacion; no se confirma en la informacion disponible la licencia del modelo base ni si impone restricciones adicionales que se hereden.
- Uso en produccion: no recomendado sin medir antes perplejidad y KL propias sobre el dominio objetivo, dado el caracter experimental y la ausencia de cifras publicadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/eaddario/Muse-Glimmer-1.5-30B-DKL
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Dataset de calibracion de imatrix: https://huggingface.co/datasets/eaddario/imatrix-calibration
- Paper de referencia citado en los tags (arxiv:2311.12022): https://arxiv.org/abs/2311.12022
- Referencias mencionadas en la model card sin URL en la informacion proporcionada: Bartowski, Unsloth (Daniel y Michael Han), ISTA DAS Lab, llama.cpp, wikitext-2-raw-v1
