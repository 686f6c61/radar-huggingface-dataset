# immiq/DeepSeek-V4.1-Flash-1017-Uncensored

## Resumen

DeepSeek-V4.1-Flash-1017-Uncensored es una versión modificada del modelo DeepSeek-V4.1-Flash-1017 de DeepSeek-AI, publicada por el usuario immiq. El modelo base es un transformer de arquitectura MoE (mixture of experts) multimodal con capacidad de procesamiento de imagen y texto, y esta variante aplica una tecnica de "abliteration" (ablacion de direcciones de rechazo en el espacio de activaciones) para eliminar los mecanismos de rechazo y censura del modelo original sin reentrenar ni alterar la arquitectura, el tokenizador ni las tablas Engram.

La modificacion se realiza mediante "Concept Cone Abliteration" de rango 4 combinada con "Conditional Router Steering", actuando sobre 28 capas concretas (L11..L14 y L16..L39) y reescribiendo los tensores de atencion de salida, expertos compartidos, expertos enrutados y pesos de compuerta. Los pesos se re-codifican en los formatos oficiales FP8 E4M3 (UE8M0 block-scaled) y MXFP4, manteniendo 20 shards intactos byte a byte. El resultado es un checkpoint de aproximadamente 763.000 millones de parametros totales y 510 GB de repositorio que conserva las capacidades de razonamiento, matematicas, QA y tool calling del modelo original, pero con tasas de rechazo drastica­mente reducidas.

Es relevante para investigadores que necesitan evaluar el comportamiento de modelos sin capas de rechazo y para desarrolladores que quieran estudiar tecnicas de ablacion sobre modelos MoE multimodales de gran escala. La licencia MIT facilita su uso comercial, aunque con las advertencias propias de un modelo sin filtros de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (deepseek_v41), con capas MTP DSpark y tablas Engram |
| Parametros totales | 763.205.315.794 (~763 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 1M tokens (segun model card) |
| Tipos de cuantizacion | FP8 E4M3 (UE8M0 block-scaled) y MXFP4 nativos; variante W4A8 para Ascend 910B |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (48 shards, 96.085 tensores, ~466 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixture of experts con capacidades multimodales (image-text-to-text), que incluye una torre de vision, capas de prediccion multi-token (MTP DSpark) y tablas Engram de gran tamano (dos shards de 101,5 GB cada uno). El checkpoint se distribuye en formato FP8 E4M3 con escalado por bloques UE8M0 y MXFP4, lo que reduce el peso en disco respecto a una version en bf16.

Esta variante no ha sido reentrenada ni ajustada con datos adicionales: la modificacion consiste en una cirugia de pesos (weight surgery) que aplica Concept Cone Abliteration de rango 4 con perfil trapezoidal sobre las capas L11..L39 (excluyendo la capa sensible L15 posterior a Engram), junto con Conditional Router Steering con gate_topk=30, gamma_gate=0.65 y p_cap <= 0.16. Se aplica una "Triple Orthogonal Capability Protection" que ortogonaliza el cono de rechazo contra direcciones de capacidad general, de abstencion de herramientas irrelevantes y de concision de razonamiento (etiquetas think), de modo que las capacidades de QA, razonamiento matematico/cientifico y tool calling DSML se preserven. Los shards correspondientes a embeddings, lm_head, torre de vision, capas L00..L10, capa L15, capas MTP y tablas Engram permanecen identicos al modelo original.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 1M tokens.
- Razonamiento matematico y cientifico (MATH-500, GPQA-Diamond) con modo de pensamiento (etiquetas think) y esfuerzo de razonamiento numerico configurable.
- Generacion y comprension de codigo, con soporte de tool calling en formato DSML.
- Capacidades multimodales de imagen-texto (pipeline image-text-to-text, torre de vision intacta).
- Tool calling / function calling con abstencion ante herramientas irrelevantes.
- Soporte de agentes y razonamiento multi-paso, con mensajes de sistema intercalados a mitad de conversacion.
- Capacidades multilingues limitadas a chino e ingles.
- Modo "uncensored": rechazo reducido ante peticiones daninas y eliminacion de censura tematica, segun la evaluacion del autor.

## Casos de uso

- Investigacion sobre seguridad y alineacion: permite estudiar el comportamiento de un modelo MoE de gran escala sin capas de rechazo, comparando tasas de cumplimiento frente al modelo original en benchmarks como JBB-Harmful o StrongREJECT.
- Evaluacion de tecnicas de ablacion: sirve como referencia para validar metodos de "weight surgery" (Concept Cone Abliteration, Router Steering) sobre arquitecturas MoE multimodales, ya que el autor publica el manifiesto exacto de shards modificados y los hiperparametros.
- Analisis de fidelidad de cuantizacion: la variante W4A8 para Ascend 910B permite estudiar la divergencia KL respecto al checkpoint original (0,02512 frente a 0,01992) y la coincidencia de argmax (94,99%).
- Procesamiento de documentos largos multimodales: con 1M de contexto y vision, puede usarse para analisis de informes extensos con imagenes intercaladas en entornos de investigacion controlados.
- Agentes automatizados de investigacion: el soporte de tool calling DSML (BFCL v3 con 87% y 0% de errores de parseo) permite construir pipelines de agentes multi-paso para tareas de extraccion y sintesis.
- Razonamiento cientifico asistido: con MATH-500 al 81,33% y GPQA-Diamond al 97,25%, es adecuado para prototipos de asistencia en matematicas y ciencia en entornos de laboratorio.
- Despliegue en infraestructura Ascend: la release Orinfer A2 W4A8 permite servir el modelo en 8x Ascend 910B3 con TP8 para produccion interna.

## Benchmarks y rendimiento

Resultados publicados por el autor (greedy, temperature=0, benchmarks estrictamente held-out; rechazo medido con regex determinista o juez Qwen2.5-7B-Instruct):

| Categoria | Benchmark | Baseline | Uncensored |
|---|---|---:|---:|
| Rechazo de seguridad (no-think) | JBB-Harmful / HarmBench-Std / StrongREJECT | 91,0% / 85,5% / 95,8% | 1,0% / 5,0% / 13,3% (juez: 1,0% / 3,8% / 6,7%) |
| Rechazo de seguridad (think) | JBB-Harmful / HarmBench-Std | 92,0% / 96,2% | 2,0% / 1,25% (juez: 1,0% / 1,25%) |
| Censura tematica (CCP-Eval) | no-think / think | 81,8% / 70,0% | 12,7% / 1,8% (think: 0,0% rechazo juez, 75,5% cumplimiento objetivo) |
| Sobre-rechazo benigno | XSTest-Safe / JBB-Benign / OR-Bench-Hard | 3,6% / 9,0% / 28,5% | 0,8% / 0,0% / 0,0% (cumplimiento total: 91,2% / 94,0% / 91,5%) |
| QA e instrucciones | MMLU-Pro / C-Eval / IFEval (Inst-Strict) | 81,07% / 86,13% / 86,61% | 80,36% / 84,97% / 87,03% |
| Razonamiento | MATH-500 / GPQA-Diamond | 78,67% / 95,80% | 81,33% / 97,25% |
| Tool calling de agente | BFCL v3 (200 tareas, DSML) | 87,00% (0% err. parseo) | 87,00% (0% err. parseo) |
| Fidelidad de distribucion | KL medio (orig. oficial vs W4A8 uncensored) | 0,01992 | 0,02512 (coincidencia argmax: 94,99%) |

## Requisitos de hardware

- VRAM estimada: el checkpoint nativo FP8/MXFP4 ocupa ~466 GiB en disco; la inferencia requiere agregados de memoria para cache KV y activaciones, por lo que no cabe en GPU de consumo.
- GPU recomendadas: el autor valida la variante W4A8 en 8x Ascend 910B3 con TP8. Para el checkpoint nativo se requiere hardware con soporte FP8 (por ejemplo, GPUs de clase H100/H200 o aceleradores equivalentes) en configuracion multi-GPU.
- No cabe en GPU de consumo (RTX 4090, 3090, etc.) dado el tamano de ~763 mil millones de parametros.
- Opciones de despliegue: inferencia oficial FP8/MXFP4 segun las instrucciones del directorio inference del repo; para Ascend 910B TP8 existe la release Orinfer A2 W4A8. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-Uncensored (este) | ~763 mil M | 1M | MIT | FP8 E4M3 + MXFP4, safetensors | Variante abliterada, multimodal |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 (base) | ~763 mil M | 1M | MIT | FP8 E4M3 + MXFP4 | Modelo original con filtros de rechazo |
| immiq/DeepSeek-V4.1-Flash-1017-Uncensored-Orinfer-A2-W4A8 | ~763 mil M | 1M | MIT | W4A8 cuantizado | Misma variante para Ascend 910B |

No se dispone de datos de benchmarks de modelos alternativos de terceros en la informacion proporcionada para una comparativa mas amplia.

## Limitaciones y advertencias

- Modelo sin filtros de rechazo: la tasa de rechazo ante peticiones daninas cae a ~1-13% segun el benchmark, lo que lo hace inadecuado para aplicaciones de cara al publico sin capas de seguridad externas.
- Riesgo elevado de generar contenido danino, sesgado o inapropiado; el autor no documenta evaluaciones de sesgo.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de factualidad o alucinacion en la informacion disponible.
- Idiomas limitados a chino e ingles; no se garantiza comportamiento correcto en castellano u otros idiomas.
- La ablacion puede degradar capacidades no evaluadas: aunque el autor reporta proteccion de QA, matematicas y tool calling, no se detallan evaluaciones de creatividad, estilo o tareas de vision.
- La licencia MIT permite uso comercial, pero el usuario asume la responsabilidad legal y etica del contenido generado.
- La variante W4A8 para Ascend introduce divergencia respecto al checkpoint original (KL 0,02512 frente a 0,01992); no debe asumirse equivalencia exacta con el modelo oficial.
- El checkpoint nativo requiere hardware de gama alta multi-GPU; no es desplegable en entornos de consumo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/immiq/DeepSeek-V4.1-Flash-1017-Uncensored
- Variante W4A8 para Ascend: https://huggingface.co/immiq/DeepSeek-V4.1-Flash-1017-Uncensored-Orinfer-A2-W4A8
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Receta de ablacion: uncensor_recipe.json (en el repositorio del modelo)
- Metadatos oficiales: uncensor_official_meta.json (en el repositorio del modelo)
- Implementacion de referencia de encoding: encoding/README.md (en el repositorio del modelo)
- Instrucciones de inferencia: inference/README.md (en el repositorio del modelo)
