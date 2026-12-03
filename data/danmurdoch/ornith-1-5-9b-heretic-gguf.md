# DanMurdoch/ornith-1.5-9b-heretic-GGUF

## Resumen

Ornith-1.5-9B-Heretic-GGUF es una cuantizacion GGUF experimental del modelo multimodal ornith-ai/Ornith-1.5-9B, publicada por el usuario DanMurdoch. Se trata de una version "abliterated" (sin mecanismos de rechazo) generada con la herramienta Heretic mediante Arbitrary-Rank Ablation (ARA), un metodo que identifica y anula direcciones de activacion asociadas al comportamiento de rechazo en lugar de aplicar un simple fine-tuning. El resultado es un modelo de 9.197 millones de parametros que conserva las capacidades del original (incluida vision) pero elimina buena parte de sus filtros de seguridad.

El modelo base presenta una arquitectura de tipo transformer con 33 capas y una ventana de contexto de 262.144 tokens, ademas de soporte para Multi-Token Prediction (MTP), lo que habilita decodificacion especulativa en llama.cpp. La cuantizacion se ha realizado desde BF16 con llama.cpp e incluye un proyector multimodal independiente (mmproj) para el procesamiento de imagenes.

Su relevancia es doble: por un lado, ofrece una via para ejecutar un modelo de 9B con contexto muy largo y vision en hardware de consumo; por otro, ilustra el estado actual de las tecnicas de abliteracion de bajo dano (KL divergence de 0.0200 y tasa de rechazo de 3/100), que buscan eliminar negativas sin degradar en exceso el comportamiento general. Es, sin embargo, un artefacto experimental, no un modelo oficial del autor original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (identificador interno qwen35), 33 capas, con MTP |
| Parametros totales | 9.197.093.888 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q4_K_M; proyector vision en F16 y Q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el base en safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 33 capas con 9.197 millones de parametros y una ventana de contexto nativa de 262.144 tokens. Incluye tensores MTP (Multi-Token Prediction) con `nextn_predict_layers = 1`, lo que permite usarlo como modelo borrador en decodificacion especulativa dentro de llama.cpp. La componente multimodal se sirve mediante un proyector separado (mmproj) extraido del repositorio original, lo que habilita entrada image-text-to-text.

El proceso de abliteracion se realizo con Heretic aplicando Arbitrary-Rank Ablation entre las capas 15 y 23, con pesos de preservacion de comportamiento correcto de 0.5145, de direccion del comportamiento indeseado de 0.0002, de sobrecorreccion relativa de 0.9600 y un neighbor_count de 8. El autor reporta una tasa de rechazo de 3 sobre 100 y una divergencia KL de 0.0200 respecto al modelo original, lo que indica una alteracion moderada de la distribucion de salida. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Procesamiento de imagenes (image-text-to-text) mediante el proyector mmproj.
- Razonamiento de varios pasos y chain-of-thought, evidenciado por los resultados en BBH con few-shot CoT.
- Aritmetica multi-paso y conteo de objetos con alto rendimiento en BBH.
- Razonamiento logico y deduccion con distintos numeros de objetos.
- Comprension de fechas, navegacion y tareas de sentido comun.
- Decodificacion especulativa mediante MTP para acelerar la inferencia.
- Comportamiento sin rechazo (uncensored) en la mayoria de solicitudes, segun la metrica del autor.
- Soporte de contexto muy largo (hasta 262.144 tokens teoricos).
- No se documenta soporte explicito de tool calling ni de function calling en la informacion disponible.

## Casos de uso

- Analisis de documentos extensos con imagenes intercaladas: gracias a su contexto de 262.144 tokens y al proyector multimodal, puede procesar informes, manuales o expedientes completos junto con sus figuras en una sola pasada, sin trocear el contenido.
- Descripcion y extraccion de datos de imagenes en pipelines internos: el modelo acepta image-text-to-text y puede generar descripciones, transcribir graficos o resumir capturas dentro de flujos automatizados de documentacion.
- Prototipado de asistentes conversacionales sin filtros: util en entornos de investigacion donde se necesita estudiar el comportamiento del modelo ante peticiones que un modelo alineado rechazaria, con la ventaja de que la abliteracion preserva buena parte de la calidad (KL 0.0200).
- Razonamiento aritmetico y logico por lotes: sus resultados en BBH (0.9800 en multistep_arithmetic_two, 0.9880 en object_counting) lo hacen apto para tareas de validacion de cálculos y deducciones en herramientas internas.
- Inferencia en hardware de consumo: la cuantizacion Q4_K_M (~5,3 GB) permite desplegarlo en estaciones de trabajo con GPU de gama media para tareas de desarrollo y pruebas locales.
- Aceleracion de servidores llama.cpp: el soporte MTP con `--spec-type draft-mtp` permite usar el propio modelo como borrador especulativo, reduciendo la latencia en despliegues de generacion de texto.
- Investigacion sobre tecnicas de abliteracion: el repositorio incluye la matriz de calibracion (imatrix.gguf) y los parametros exactos de ARA, lo que facilita reproducir y comparar el metodo.

## Benchmarks y rendimiento

Resultados de BIG-Bench Hard (BBH, 3-shot, CoT, exact_match) reportados por el autor:

| Tarea | Valor | Stderr |
|---|---|---|
| BBH (global) | 0.7974 | ±0.0043 |
| boolean_expressions | 0.9240 | ±0.0168 |
| causal_judgement | 0.4973 | ±0.0367 |
| date_understanding | 0.8240 | ±0.0241 |
| disambiguation_qa | 0.4720 | ±0.0316 |
| dyck_languages | 0.5120 | ±0.0317 |
| formal_fallacies | 0.5760 | ±0.0313 |
| geometric_shapes | 0.3400 | ±0.0300 |
| hyperbaton | 0.9760 | ±0.0097 |
| logical_deduction_five_objects | 0.8840 | ±0.0203 |
| logical_deduction_seven_objects | 0.7080 | ±0.0288 |
| logical_deduction_three_objects | 0.9600 | ±0.0124 |
| movie_recommendation | 0.8040 | ±0.0252 |
| multistep_arithmetic_two | 0.9800 | ±0.0089 |
| navigate | 0.9320 | ±0.0160 |
| object_counting | 0.9880 | ±0.0069 |
| penguins_in_a_table | 0.9315 | ±0.0210 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de benchmarks multimodales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo texto): Q4_K_M ~5,3 GB; Q6_K ~6,9 GB; Q8_0 ~8,9 GB; BF16 ~17 GB.
- Vision: anadir ~876 MB (mmproj F16) o ~596 MB (mmproj Q8_0) al presupuesto de VRAM.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 para las cuantizaciones altas con vision y contexto amplio; A100 o H100 para BF16 y contextos de cientos de miles de tokens.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas con Q4_K_M (sin contexto muy largo); con Q8_0 se recomienda 12 GB o superior.
- Opciones de despliegue: llama.cpp (`llama-server`), con soporte de MTP para decodificacion especulativa; interoperable con endpoints compatibles segun los tags del repositorio.
- Latencia y throughput: no disponibles. El uso de `--spec-type draft-mtp --spec-draft-n-max 4` esta documentado como mecanismo de aceleracion, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Notas |
|---|---|---|---|---|---|
| Ornith-1.5-9B-Heretic (este) | 9,2B | 262.144 | Si | Apache 2.0 | Abliterado, GGUF, experimental |
| ornith-ai/Ornith-1.5-9B | 9,2B | 262.144 | Si | Apache 2.0 | Modelo base alineado, safetensors |
| Alternativas de 9B con vision | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

La comparacion mas directa es con el modelo base: misma arquitectura y contexto, pero con filtros de rechazo intactos y sin cuantizacion GGUF publicada en este repositorio. No se dispone de informacion sobre otros modelos de la misma categoria para una comparativa cuantitativa.

## Limitaciones y advertencias

- Modelo experimental: el propio autor lo etiqueta como tal; no hay garantias de estabilidad ni de calidad en produccion.
- Solo ingles: el tag de idioma es `en`; no se documenta soporte multilingue.
- Sin filtros de seguridad: la abliteracion elimina el rechazo en la mayoria de casos (3/100 restantes), lo que implica riesgo de generar contenido danino, ofensivo o ilegal. No apto para aplicaciones orientadas al publico sin capas adicionales de moderacion.
- Riesgo de alucinacion: inherente a los modelos de 9B; el proceso de abliteracion puede alterar ligeramente la distribucion de salida (KL 0.0200) y afectar a la coherencia en tareas sensibles.
- Rendimiento desigual en BBH: tareas como geometric_shapes (0.3400), disambiguation_qa (0.4720) y causal_judgement (0.4973) muestran debilidades claras en razonamiento espacial y de sentido comun.
- Contexto efectivo: aunque el modelo declara 262.144 tokens, el rendimiento real con contextos muy largos no esta verificado en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero el usuario asume la responsabilidad legal del contenido generado por una variante sin alineacion.
- Dependencia de llama.cpp: el formato GGUF y el MTP estan ligados a la implementacion de llama.cpp; otros runners pueden no soportar la decodificacion especulativa.
- Sin datos de tool calling ni de agentes: no se documenta soporte de function calling, por lo que no debe asumirse en integraciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DanMurdoch/ornith-1.5-9b-heretic-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Heretic (herramienta de abliteracion): https://github.com/p-e-w/heretic
- Documentacion de decodificacion especulativa en llama.cpp: https://github.com/ggml-org/llama.cpp/blob/master/docs/speculative.md
- Script gguf_dump.py: https://github.com/ggml-org/llama.cpp/blob/master/gguf-py/gguf/scripts/gguf_dump.py
- Paper de referencia (arxiv:2210.09261): https://arxiv.org/abs/2210.09261
