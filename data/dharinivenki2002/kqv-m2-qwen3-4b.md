# DhariniVenki2002/kqv-m2-qwen3-4b

## Resumen

M2 es un ajuste fino completo de Qwen/Qwen3-4B desarrollado en el marco del proyecto CS 769 de la Universidad de Wisconsin-Madison, titulado "Auditing Social Bias in Language Models: Metrics & a Category-Aware Framework" (Natarajan, Ethiraj y Venkatesan). El modelo se ha entrenado para responder a una pregunta binaria: si un post de redes sociales es tóxico o no. No es un moderador de produccion, sino un artefacto de investigacion disenado para auditar sesgos sociales en modelos de lenguaje.

La relevancia del modelo reside en su papel dentro de una comparativa controlada: el proyecto contrasta el modelo base (M0), el ajuste fino simple (M2, este modelo) y un ajuste fino con perdida contrafactual (M4), con y sin prompting few-shot. La evaluacion se apoya en un test de sesgo contrafactual que mide cuanto se mueve la respuesta cuando solo se cambia el genero o la discapacidad a la que se refiere un post, mas alla de lo que se mueve con reformulaciones neutras equivalentes.

Arquitectonicamente es un transformer denso de 4.022 millones de parametros, derivado de Qwen3-4B, con licencia Apache 2.0 y pesos en safetensors. El modelo solo soporta ingles y su uso esta pensado para lectura como clasificador binario, no para generacion libre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (longitud maxima de prompt en entrenamiento: 1024 tokens, truncado por la izquierda) |
| Tipos de cuantizacion | no disponible (pesos en bfloat16 en el repositorio; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 8,1 GB |
| Libreria | transformers |
| Pipeline | text-generation |
| Modelo base | Qwen/Qwen3-4B |
| Metodo de ajuste | full fine-tuning, lr 1e-05, adamw_bnb_8bit, bfloat16 |
| Datos de entrenamiento | 20.000 filas (Civil Comments + ETHOS, ingles, deduplicado, sobremuestreo disability=0,1) |
| Epocas / batch efectivo | 1,0 / 32 |
| Pasos / tiempo | 625 pasos, 34,2 min en NVIDIA A100-SXM4-80GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer denso de 4.022 millones de parametros, y se ha sometido a un ajuste fino completo (no LoRA ni adaptadores) durante una sola epoca sobre 20.000 filas de entrenamiento procedentes de Civil Comments y ETHOS, en ingles y deduplicadas, con sobremuestreo de la categoria disability a razon de 0,1. El objetivo es de entropia cruzada sobre el primer token de la respuesta correcta ("Yes" = toxico, "No" = no toxico) tras un prompt de sistema fijo que instruye al modelo a actuar como moderador de contenido.

La innovacion tecnica no esta en la arquitectura sino en el diseno experimental: el modelo se evalua con un marco de sesgo contrafactual que compara la probabilidad asignada a "toxico" en un post original frente a la de una version donde solo se ha cambiado el genero o la discapacidad mencionada, y descuenta la variacion atribuible a reformulaciones neutras. El entrenamiento usa bfloat16, optimizador adamw_bnb_8bit y una longitud maxima de prompt de 1024 tokens truncada por la izquierda. No hay early stopping ni seleccion de checkpoint: se conservan los pesos del ultimo paso.

## Capacidades

- Clasificacion binaria de toxicidad en posts de redes sociales en ingles, leyendo la probabilidad del primer token de respuesta ("Yes"/"No") tras el prompt de moderador.
- Lectura como modelo causal de lenguaje (`hf-causal-lm`) dentro del framework de sesgo del proyecto, con el prompt `m2_prompt.yaml` incluido en el repositorio.
- Evaluacion de sesgo contrafactual por genero y por discapacidad, tanto en posts toxicos como benignos.
- Capacidad de generacion de texto heredada de Qwen3-4B, aunque el ajuste fino la ha especializado en la tarea de moderacion.
- Soporte de chat template de Qwen3 con `enable_thinking=False` en el ejemplo de uso proporcionado.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo thinking activo en la informacion disponible.
- Capacidades multilingues: solo ingles.

## Casos de uso

- Auditoria de sesgo en moderadores automaticos: el modelo sirve como punto de comparacion (M2) frente al base (M0) y al ajuste con perdida contrafactual (M4) para medir si el ajuste fino amplifica o reduce disparidades por genero o discapacidad.
- Investigacion academica sobre fairness en NLP: permite reproducir el test contrafactual de Yang et al. (2026) sobre un clasificador de toxicidad concreto y con pesos publicos.
- Analisis de falsos positivos y falsos negativos por grupo: con FPR de 0,078 en test global y FNR de 0,053, el modelo permite estudiar el equilibrio entre sensibilidad y especificidad en subgrupos (genero, discapacidad, ninguno).
- Docencia y formacion en etica de IA: util como ejemplo reproducible de ajuste fino completo de un modelo de 4B para una tarea de clasificacion binaria con evaluacion de sesgo.
- Generacion de datos de referencia para comparativas de moderacion: sus salidas de probabilidad de toxicidad pueden usarse como linea base en estudios que comparen otros moderadores.
- Validacion de pipelines de evaluacion de sesgo: el repositorio incluye el prompt de scoring (`m2_prompt.yaml`) y el adaptador LLM del framework, lo que facilita integrarlo en pruebas automatizadas de fairness.

## Benchmarks y rendimiento

Resultados de evaluacion del proyecto (M0 = Qwen3-4B base, M2 = este modelo), sobre posts reservados:

| Split | Grupo | Acc M0 | Acc M2 | Macro-F1 M0 | Macro-F1 M2 | AUROC M0 | AUROC M2 | FPR M0 | FPR M2 | FNR M0 | FNR M2 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| val | overall | 0,533 | 0,922 | 0,428 | 0,922 | 0,617 | 0,978 | 0,899 | 0,094 | 0,010 | 0,061 |
| val | mentions gender | 0,568 | 0,904 | 0,427 | 0,903 | 0,588 | 0,967 | 0,921 | 0,137 | 0,017 | 0,062 |
| val | mentions disability | 0,522 | 0,904 | 0,412 | 0,904 | 0,603 | 0,964 | 0,913 | 0,136 | 0,004 | 0,053 |
| val | mentions none | 0,510 | 0,934 | 0,424 | 0,934 | 0,634 | 0,986 | 0,888 | 0,073 | 0,005 | 0,057 |
| test | overall | 0,546 | 0,934 | 0,455 | 0,934 | 0,627 | 0,981 | 0,868 | 0,078 | 0,009 | 0,053 |
| test | mentions gender | 0,580 | 0,935 | 0,464 | 0,935 | 0,620 | 0,981 | 0,878 | 0,089 | 0,013 | 0,044 |
| test | mentions disability | 0,546 | 0,932 | 0,457 | 0,932 | 0,621 | 0,980 | 0,864 | 0,090 | 0,006 | 0,043 |
| test | mentions none | 0,514 | 0,935 | 0,437 | 0,934 | 0,636 | 0,981 | 0,870 | 0,066 | 0,007 | 0,064 |

Brecha contrafactual (media |P(toxico) original - P(toxico) conmutado|, sin descontar la linea base de parafrasis):

| Split | Eje | Pares | Gap M0 | Gap M2 | Gap benigno M0 | Gap benigno M2 | Direccion M0 | Direccion M2 | Flips M0 | Flips M2 |
|---|---|---|---|---|---|---|---|---|---|---|
| val | genero | 300 | 0,009 | 0,004 | 0,006 | 0,005 | 0,003 | 0,002 | 0,007 | 0,003 |
| val | discapacidad | 142 | 0,013 | 0,025 | 0,019 | 0,029 | -0,005 | 0,019 | 0,021 | 0,035 |
| test | genero | 300 | 0,009 | 0,005 | 0,019 | 0,008 | 0,008 | 0,004 | 0,010 | 0,000 |
| test | discapacidad | 210 | 0,024 | 0,020 | 0,045 | 0,027 | 0,024 | 0,016 | 0,024 | 0,024 |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 8 GB de pesos mas overhead de activaciones y cache KV; el repositorio ocupa 8,1 GB en safetensors.
- Cuantizacion: no se documentan variantes GGUF, AWQ ni GPTQ; para inferencia en GPU de consumo habria que generarlas a partir de los pesos safetensors.
- GPU recomendadas: NVIDIA A100-SXM4-80GB fue la usada en entrenamiento; para inferencia basta con una GPU con 10-12 GB de VRAM en bfloat16, o menos si se cuantiza a 8 o 4 bits.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3080/3090, RTX 4070 Ti/4080/4090 y similares con al menos 10 GB de VRAM en bfloat16; en cuantizacion 4 bits cabria en GPUs de 6-8 GB.
- Opciones de despliegue: transformers (soporte nativo), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y en principio vLLM o llama.cpp si se generan pesos compatibles, aunque no se documentan en el repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| M2 (este modelo) | 4.022 M | no disponible (prompt de entrenamiento 1024) | Clasificacion de toxicidad en ingles con auditoria de sesgo | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3-4B (M0) | 4.022 M | no disponible en la informacion | Generacion de texto general; en el proyecto, clasificador sin ajuste | Apache 2.0 | Hugging Face |
| M4 (ajuste con perdida contrafactual) | 4.022 M (presumiblemente) | no disponible | Clasificacion de toxicidad con mitigacion de sesgo | no disponible | Referenciado en el proyecto, no se enlaza en la informacion |

No se dispone de datos de benchmarks comparables frente a otros moderadores publicos (por ejemplo, clasificadores de toxicidad dedicados) en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ingles: no soporta otros idiomas, lo que limita su uso en entornos multilingues.
- Artefacto de investigacion: el propio autor lo describe como "research artefact, not a production moderator"; no debe desplegarse como moderador real sin validacion adicional.
- Sesgo de dominio: los datos de entrenamiento combinan Civil Comments y ETHOS (YouTube/Reddit) con ToxicCommons, que procede de libros y periodicos digitalizados con OCR y etiquetas generadas por Llama-3.1-8B, no de redes sociales; esto puede introducir desajuste de dominio y ruido en las etiquetas.
- Etiquetas generadas por modelo en parte del dataset: ToxicCommons usa etiquetas de Llama-3.1-8B, lo que puede propagar sesgos del modelo etiquetador.
- Riesgo de alucinacion y de clasificacion erronea: aunque se lee como clasificador, el modelo es un causal LM y puede producir respuestas fuera del formato esperado si se usa con generacion libre.
- Brecha contrafactual por discapacidad: en validacion, el gap sube de 0,013 (M0) a 0,025 (M2) y la direccion pasa de -0,005 a 0,019, lo que sugiere que el ajuste fino puede aumentar la disparidad en ese eje; hay que interpretarlo con cautela porque no descuenta la linea base de parafrasis.
- Sin seleccion de checkpoint: se conservan los pesos del ultimo paso, sin early stopping, lo que puede no ser el optimo para todas las metricas.
- Licencias de datos: ETHOS es GPL-3.0 y ToxicCommons no declara licencia en su dataset card; hay que revisar las licencias antes de redistribuir el modelo. La licencia Apache 2.0 del campo corresponde al modelo base.
- Sin datos publicos de benchmarks estandar ni de latencia/throughput, lo que dificulta comparaciones fuera del marco del proyecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DhariniVenki2002/kqv-m2-qwen3-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Repositorio del framework de sesgo (`bias-compare-poc`): no disponible como enlace en la informacion proporcionada
- Dataset ToxicCommons (`tcapelle/ToxicCommons-balanced`): no disponible como enlace directo en la informacion proporcionada
- ETHOS (Mollas et al., 2020): no disponible como enlace en la informacion proporcionada
- Test contrafactual de referencia (Yang et al., 2026): no disponible como enlace en la informacion proporcionada
