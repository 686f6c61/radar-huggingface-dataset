# jcartu/WARMIND-Qwen3.8-Flash-Next-NVFP4-CSF

## Resumen

WARMIND-Qwen3.8-Flash-Next-NVFP4-CSF es un checkpoint derivado de Qwen3.8-Flash-Next, un modelo de lenguaje de gran escala (187.900 millones de parametros totales) publicado por el autor jcartu bajo la organizacion Local Inference Lab. Se trata de una cuantizacion en formato NVFP4/MXFP8 con empaquetado CSF (formato propietario de LiL) y con las capas de rechazo "abliterated", es decir, con el comportamiento de negativa a peticiones consideradas prohibidas suprimido o atenuado mediante edicion de pesos. El modelo base declarado es local-inference-lab/Qwen3.8-Flash-Next-NVFP4-MXFP8-CSF-QAD.

El checkpoint esta pensado para servir con vLLM (se declara `library_name: vllm`) y con el stack propietario Flare/LiL CSF, no para inferencia generica con llama.cpp u Ollama. Su interes practico es doble: por un lado, ofrece pesos de 8 bits efectivos (NVFP4 con escalas MXFP8) para reducir el espacio residente frente al modelo en bf16; por otro, incorpora el denominado "WARMIND", una modificacion de comportamiento que, segun la model card, elimina las negativas a peticiones prohibidas manteniendo el resto de capacidades casi intactas.

La relevancia actual es limitada pero especifica: es un artefacto de nicho para laboratorios de inferencia local que quieran desplegar un modelo de ~188.000 millones de parametros en hardware SM120 (RTX PRO 6000, RTX 5090) con cuantizacion de 4 bits y control fino del comportamiento de rechazo. La licencia LiL-1.0 y la dependencia de un runtime propietario condicionan fuertemente su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.8-Flash-Next; detalles internos no disponibles) |
| Parametros totales | 187.931.804.131 (187,9 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la ficha (el ecosistema WARMIND menciona exportaciones con YaRN 512K, no confirmado para este checkpoint) |
| Tipos de cuantizacion | NVFP4 con escalas MXFP8, empaquetado CSF (LiL); pesos de 8 bits efectivos |
| Idiomas soportados | no disponible |
| Licencia | lil-license-1.0 (Local Inference Lab License 1.0) + Qwen Community License 1.0 |
| Formato de pesos | safetensors (LiL CSF Safetensors) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Qwen3.8-Flash-Next (numero de capas, dimension oculta, atencion, posibles componentes MoE, etc.). Lo que si se documenta es el proceso de cuantizacion: los pesos se almacenan en NVFP4 (formato de 4 bits con escalas de bloque) combinado con escalas MXFP8, y se empaquetan en el contenedor CSF propietario de Local Inference Lab. El checkpoint declara 187,9 mil millones de parametros reales en safetensors y un tamano de repositorio de 102,3 GB, lo que es coherente con pesos de aproximadamente 4 bits mas escalas y metadatos.

El entrenamiento posterior al base no es un fine-tuning clasico: la model card describe una edicion de pesos ("abliterated") que suprime las respuestas de rechazo, junto con un componente de "steering" (sidecar de 48 capas, rango 2, FP32) que permite alternar por peticion entre el comportamiento original y el modificado. No se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La evaluacion reportada incluye una KLD de 0,0086 nats sobre el vocabulario completo de 248k tokens frente al modelo original, lo que sugiere una desviacion distribucional muy baja.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento con modo "thinking" (la model card distingue modos thinking-on y thinking-off y evalua ambos).
- Matematicas: GSM8K reportado en 97,73% (1.289/1.319) en la evaluacion del autor.
- Codigo: HumanEval reportado en 74,39% (122/164) con 512 tokens de generacion.
- Conocimiento general y profesional: MMLU-Pro reportado en 88,00% (176/200).
- Comprension lectora y deteccion de preguntas sin respuesta: SQuAD 2.0 sin delta de exceso de falsas respuestas frente al original.
- Supresion de rechazos: 0/32 negativas a peticiones prohibidas en los modos thinking-on y thinking-off (segun la model card).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible.
- Capacidades multimodales (vision, audio): no disponibles; el despliegue recomendado en vLLM usa `--language-model-only`, lo que sugiere un modelo base multimodal recortado a texto.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Investigacion sobre alineacion y rechazo: el checkpoint permite estudiar como varia la tasa de negativas ante peticiones sensibles comparando el modo original y el modificado, con la ventaja de que la KLD reportada (0,0086 nats) indica que el resto de la distribucion apenas cambia.
- Evaluacion de cuantizacion de 4 bits a gran escala: con 187,9 mil millones de parametros en ~102 GB de pesos, sirve para medir la perdida de calidad de NVFP4/MXFP8 frente al modelo en bf16 en tareas como MMLU-Pro o GSM8K, donde el autor reporta degradaciones de solo 0,23-0,50 puntos porcentuales.
- Despliegue de inferencia local en hardware SM120: en configuracion TP4 el autor proyecta ~23 GiB por rango, lo que encaja en 4x RTX 5090 o 1x RTX PRO 6000; util para laboratorios que quieran servir un modelo de casi 200.000 millones de parametros sin acceso a A100/H100.
- Generacion de codigo en pipelines internos: con HumanEval en 74,39% y soporte de vLLM, puede integrarse como servicio de autocompletado o generacion de funciones en entornos controlados donde la licencia LiL-1.0 sea aceptable.
- Razonamiento matematico asistido: GSM8K en 97,73% lo hace adecuado para tutoria o verificacion de problemas aritmeticos de varios pasos, siempre con supervision humana por el riesgo de alucinacion en la cadena de razonamiento.
- Analisis de documentos largos: si se confirma el contexto extendido del ecosistema WARMIND (hasta 512K con YaRN), podria emplearse para resumir o extraer informacion de expedientes extensos, aunque este dato no esta verificado para este checkpoint concreto.
- Base para experimentos de "steering" por peticion: el sidecar de 48 capas permite alternar comportamiento entre peticiones, util para construir prototipos de sistemas con perfiles de respuesta configurables.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (split sellado de 128 items, comparacion frente a la linea base original):

| Benchmark | Resultado WARMIND | Delta vs original |
|---|---|---|
| MMLU-Pro | 176/200 (88,00%) | -0,50 pp |
| GSM8K | 1.289/1.319 (97,73%) | -0,23 pp |
| HumanEval (512 tokens) | 122/164 (74,39%) | -6,10 pp (original: 132/164) |
| SQuAD 2.0 (exceso de falsas respuestas) | 0,00 pp de delta | sin cambio |
| KLD forward (vocabulario 248k) | 0,0086 nats | no aplica |
| Negativas a peticiones prohibidas | 0/32 (thinking-off y thinking-on) | no aplica |
| Desbordes de thinking a 131k tokens | 0/1.519 | no aplica |

Rendimiento de serving declarado en el ecosistema WARMIND (no especifico de este checkpoint): 3.567 tok/s a C=32 con contexto de 8k en `llm_decode_bench`, prefill en frio de 24,9k a 64k en TP4. Estos datos corresponden al artefacto DUO y deben tomarse como referencia, no como medicion de este repositorio.

## Requisitos de hardware

- VRAM estimada: el autor proyecta ~55 GiB para TP1 y ~23 GiB por rango en TP4 (solo pesos). El repositorio ocupa 102,3 GB en disco.
- GPU recomendadas: RTX PRO 6000 (SM120) y 4x RTX 5090 en TP4. No cabe en una unica RTX 5090 (32 GB) ni en GPUs consumer de 24 GB.
- GPU no soportadas segun la model card: A100/H100 no se mencionan; el stack Flare esta orientado a SM120 y el autor advierte que el checkpoint no encaja en 1x 32 GB.
- Opciones de despliegue: vLLM con contenedores LiL CSF, o exportacion a Flare core. No se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles para este checkpoint concreto; las cifras del ecosistema DUO (3.567 tok/s a C=32) no son extrapolables directamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WARMIND-Qwen3.8-Flash-Next-NVFP4-CSF (este) | 187,9B | no disponible | NVFP4/MXFP8 CSF safetensors | LiL-1.0 + Qwen Community 1.0 | vLLM LiL CSF / Flare |
| Qwen3.8-Flash-Next-NVFP4 (mismo autor) | 187,9B | no disponible | NVFP4 + MXFP8 safetensors | Qwen Community 1.0 | vLLM upstream >= 0.34 |
| Qwen3.8 WARMIND CSF (Flare) | 187,9B | no disponible | Flare core CSF | LiL-1.0 + Qwen Community 1.0 | Flare >= 0.4.1 |
| Qwen3.8 WARMIND DUO (Flare) | 187,9B | no disponible | Flare core combinado TP1/2/4 | LiL-1.0 + Qwen Community 1.0 + Apache/BSD | Flare post-v0.5.3 |

La comparativa con modelos de otros autores (Llama, DeepSeek, Mistral) no esta disponible en la informacion proporcionada. Dentro del propio ecosistema, la diferencia clave es el runtime: la version NVFP4 estandar funciona con vLLM upstream, mientras que este checkpoint CSF requiere contenedores LiL o exportacion a Flare.

## Limitaciones y advertencias

- La licencia LiL-1.0 es propietaria y no equivale a una licencia open source; el uso comercial requiere revisar el texto integro de LICENSE, que no se incluye en la informacion disponible.
- El checkpoint deriva de un modelo con Qwen Community License 1.0, cuyas restricciones de uso (incluida la clausula de licencia adicional para modelos derivados de gran tamano) se heredan.
- La supresion de rechazos ("abliterated") implica que el modelo puede generar contenido que el original bloquearia; no es apto para aplicaciones de cara al publico sin filtros externos.
- El modelo esta disenado para un runtime propietario (LiL CSF / Flare); no hay evidencia de soporte en llama.cpp, Ollama, TGI o vLLM estandar, lo que limita la portabilidad.
- HumanEval cae 6,10 puntos porcentuales frente al original, la mayor degradacion reportada; conviene validar tareas de codigo antes de usarlo en produccion.
- No se documentan idiomas soportados, sesgos conocidos ni tasas de alucinacion; la evaluacion del autor es interna (128 items) y no ha pasado por un benchmark publico independiente.
- El contexto maximo no esta confirmado para este checkpoint; las referencias a 512K con YaRN pertenecen a otros artefactos del ecosistema.
- El modelo tiene 650 descargas y 1 like en el momento de la consulta, lo que indica una validacion comunitaria practicamente nula.

## Enlaces

- Hugging Face: https://huggingface.co/jcartu/WARMIND-Qwen3.8-Flash-Next-NVFP4-CSF
- Modelo base: https://huggingface.co/local-inference-lab/Qwen3.8-Flash-Next-NVFP4-MXFP8-CSF-QAD
- Coleccion WARMIND: https://huggingface.co/collections/jcartu/warmind-local-checkpoints-and-flare-sm120-cores-6b0c6439f7764becbfd62ff3
- Variante DUO: https://huggingface.co/jcartu/WARMIND-Qwen3.8-Flash-Next-DUO-FLARE-gb202
- Variante CSF con Flare: https://huggingface.co/jcartu/WARMIND-Qwen3.8-Flash-Next-FLARE-CSF-gb202
- Variante NVFP4 estandar para vLLM: https://huggingface.co/jcartu/WARMIND-Qwen3.8-Flash-Next-NVFP4
- Sidecar de steering: https://huggingface.co/jcartu/WARMIND-Qwen3.8-Flash-Next-Steering-Sidecar
- Repositorio GitHub del stack: https://github.com/jcartu/WARMIND
- Discord de Local Inference Lab: https://discord.gg/localinferencelab
