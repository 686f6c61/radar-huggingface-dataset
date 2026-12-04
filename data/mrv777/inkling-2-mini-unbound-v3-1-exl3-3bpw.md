# mrv777/Inkling-2-Mini-Unbound-v3.1-EXL3-3bpw

## Resumen

Inkling-2-Mini-Unbound-v3.1-EXL3-3bpw es una cuantizacion de 3 bits del modelo nokeepai/Inkling-2-Mini-Unbound v3.1, que a su vez deriva de thinkingmachines/Inkling-2-Mini. Lo publica el usuario mrv777 en Hugging Face y esta empaquetado especificamente para TensorFold, un motor de inferencia orientado a Apple Silicon (Metal). El modelo original es un MoE multimodal con vision, y esta version conserva el encoder visual y un drafter especulativo DFlash2 dentro del mismo pack.

El objetivo de esta publicacion es ofrecer una version de ~3 bits por peso (3,02 bpw medidos) que quepa y funcione con fluidez en equipos Apple Silicon de gama alta, manteniendo calidad en codigo, razonamiento e instrucciones. El autor reporta que cuantizar las 9.216 matrices de expertos a K=3 (en lugar del esquema mixto 2/3 bits de 2,67 bpw) mejora de forma apreciable los resultados en sus pruebas locales, a cambio de unos 1,1 GB adicionales en disco.

El modelo tiene 6.040.805.440 parametros totales segun los safetensors, un contexto declarado de hasta 131.072 tokens en la configuracion de ejemplo y licencia Apache 2.0. Es relevante ahora porque demuestra que un MoE multimodal con vision y decodificacion especulativa puede ejecutarse en hardware de consumo Apple con velocidades de decodificacion cercanas a 140-230 tok/s, sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (image-text-to-text) con encoder de vision; etiqueta de pipeline `inkling2_loop` |
| Parametros totales | 6.040.805.440 |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 131.072 tokens (configuracion de ejemplo `--context 131072`) |
| Tipos de cuantizacion | EXL3 K=3 en expertos (3,02 bpw), EXL3 K=4 en embeddings, Block-FP8 E4M3FN en atencion densa y lm_head, NVFP4 4/6 en encoder de vision y drafter |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con metadatos EXL3, Block-FP8 y NVFP4); repo de 11,2 GB |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de thinkingmachines (Inkling-2-Mini), con atencion densa, capas de expertos y un encoder de vision para entrada de imagenes. La variante Unbound v3.1 de nokeepai aplica un ajuste orientado a reducir rechazos y restricciones (uncensored) sobre los pesos originales. Esta publicacion no entrena el modelo: es una conversion de pesos.

La conversion, realizada con los scripts V2 de grantoverton/Inkling-2-Mini-EXL3, aplica un esquema de cuantizacion por capas: las 9.216 matrices de expertos se cuantizan a EXL3 K=3 con codebook `mcg` (0 tensores en K=2, 3,02 bpw medidos) y rotaciones compartidas `gate_proj.suh`/`up_proj.suh` en 24/24; la atencion densa y el `lm_head` usan Block-FP8 OCP E4M3FN de 128x128 (145 tensores); los embeddings usan EXL3 K=4 (23,44 dB SQNR); el encoder de vision usa NVFP4 4/6 en 140 capas lineales (21,16 dB SQNR minimo). Se incluye un drafter especulativo DFlash2 r4 de 297,7 MB en NVFP4 4/6 con vocabulario `df2-vocab-32k.u32`, copiado de grant-ai/Inkling-2-Mini-EXL3-Liberated (originalmente de incoai/Inkling-2-Mini-DFlash2). No se ejecuto la etapa 5 de KL healing, por lo que es una cuantizacion directa previa al healing.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto largo (hasta 131.072 tokens en la configuracion probada).
- Razonamiento y pensamiento con esfuerzo configurable (el autor menciona modos "low-effort thinking" y thinking habilitado en vision).
- Generacion de codigo, con buen rendimiento reportado en HumanEval+ (25/25 en la eval local del autor).
- Matematicas y razonamiento numerico (MATH-500 y LiveBench Reasoning en la eval local).
- Vision image-text-to-text: comprension de imagenes mediante el encoder NVFP4 incluido.
- Tool calling / function calling agentico (11/12 en la prueba local de agentic tool calling).
- Decodificacion especulativa integrada mediante DFlash2 r4, que acelera la generacion.
- Capacidad uncensored: el ajuste Unbound reduce rechazos en comparacion con el modelo base.

## Casos de uso

- Asistente de codigo en local sobre Mac: con 140-200 tok/s de decodificacion en un M5 Ultra y HumanEval+ al 100% en la eval del autor, es viable como copiloto de programacion en el propio equipo sin enviar codigo a la nube.
- Razonamiento y analisis de documentos largos: el contexto de hasta 131.072 tokens y los resultados en RULER 16K-26K (8/8) permiten resumir o consultar documentos extensos manteniendo coherencia.
- Procesamiento de imagenes con preguntas: el encoder de vision integrado permite describir capturas, extraer texto de imagenes o responder preguntas sobre diagramas; conviene reservar `max_tokens` alrededor de 1024 si se activa thinking.
- Agentes con tool calling: la puntuacion de 11/12 en la prueba agentica local lo hace util para flujos de automatizacion que invocan APIs o funciones, aunque requiere supervision por la tasa de fallo residual.
- Atencion al cliente o chat multi-turno: su naturaleza conversacional y el contexto largo permiten mantener historiales extensos; el modo uncensored puede ser util en dominios donde el modelo base rechaza temas legitimos.
- Evaluacion de modelos y experimentacion en Apple Silicon: sirve como banco de pruebas para TensorFold, cuantizacion EXL3/NVFP4 y decodificacion especulativa en hardware de consumo.
- Generacion de codigo en pipelines internos: combinado con TensorFold como servidor local (`tensorfold serve --port 8080`), puede integrarse en herramientas de CI o scripts de desarrollo que requieran un endpoint compatible.

## Benchmarks y rendimiento

Resultados de la eval local del autor (suite de 265 items, TensorFold 1.3.8, M5 Ultra 96 GB):

| Benchmark | Esta build (3,02 bpw) | EXL3-Liberated (2,67 bpw) | Qwen3.8-27B 4-bit |
|---|---:|---:|---:|
| HumanEval+ (25) | 25/25 (100%) | 23/25 (92%) | 25/25 (100%) |
| MATH-500 L3-5 (20) | 20/20 (100%) | 20/20 (100%) | 19/20 (95%) |
| LiveBench Reasoning (20) | 19/20 (95%) | 15/20 (75%) | 11/20 (55%) |
| IFEval (30 prompts / 54 reglas) | 27/30 (94,4% reglas) | 26/30 (92,6% reglas) | 25/30 (81,5% reglas) |
| MMLU-Pro 10 opciones (30) | 24/30 (80,0%) | 23/30 (76,7%) | 24/30 (80,0%) |
| HaluEval RAG (30) | 25/30 (83,3%) | 24/30 (80,0%) | 26/30 (86,7%) |
| RULER 16K-26K (8 x 3 needles) | 8/8 (35 s) | 8/8 (37 s) | 8/8 (140 s) |
| Vision (10 imagenes, 2 trampas) | 10/10 | 10/10 | 10/10 |
| Agentic tool calling (12) | 11/12 | 11/12 | 12/12 |
| Tiempo total de suite | 8,2 min | 10,6 min | 13,5 min |

Rendimiento en M5 Ultra 96 GB con `--context 131072 --vision`: carga en ~3,4 s, RAM lista 18,7 GiB (pico de 25,1 GiB), prefill en frio de 4.461 / 5.647 / 5.796 tok/s para 2K / 6K / 16K tokens. Decodificacion con `--recall`: 140,6 tok/s en chat muestreado, 199,3 tok/s en codigo muestreado, 229,6 tok/s en thinking de bajo esfuerzo; sin `--recall`: 126,9 tok/s chat, 195,8 tok/s codigo muestreado, 232,0 tok/s codigo greedy (2,7-4,0 tokens por ronda con DFlash2 r4 en prompts generales).

## Requisitos de hardware

- VRAM/RAM estimada: el autor reporta 18,7 GiB de RAM lista y picos de 25,1 GiB durante benchmarks con contexto 131K y vision. El repo ocupa 11,2 GB en disco.
- Hardware probado: Mac Studio M5 Ultra con 96 GB de memoria unificada. El modelo esta pensado para Apple Silicon (Metal) mediante TensorFold.
- GPU dedicadas: no se documentan pruebas en A100, H100 ni RTX 4090; el formato EXL3/NVFP4 depende de TensorFold, por lo que no es directamente desplegable en vLLM, llama.cpp, Ollama o TGI con estos pesos.
- Cabe en hardware de consumo Apple de gama alta (memoria unificada de 32-96 GB segun reserva para contexto y vision); no hay datos para GPUs de consumo con 24 GB o menos.
- Despliegue: TensorFold 1.3.8 o superior, con el perfil rapido M5 por defecto (`TF_INK_FAST_PROFILE=1`), comando `tensorfold serve ... --port 8080 --context 131072 --parallel auto --vision --recall`.
- Latencia y throughput: ver seccion de benchmarks (prefill 4.461-5.796 tok/s; decodificacion 126,9-232,0 tok/s segun modo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Esta build (Inkling-2-Mini-Unbound v3.1 EXL3 3bpw) | 6.040.805.440 | 131.072 | EXL3 K=3 / Block-FP8 / NVFP4 | Apache 2.0 | Motor TensorFold, Apple Silicon; sin KL healing |
| grant-ai/Inkling-2-Mini-EXL3-Liberated | no disponible | no disponible | EXL3 mixto 2,67 bpw | no disponible | Mismo linaje; menor calidad reportada en la eval del autor, ~1,1 GB menos |
| Qwen3.8-27B-Uncensored (MLX 4-bit) | no disponible (27B nominal) | no disponible | MLX 4-bit | no disponible | Mejor en HaluEval RAG y tool calling segun la eval del autor; mucho mas lento en RULER (140 s frente a 35 s) |

Los datos de los modelos comparables provienen unicamente de la eval local del autor; no hay benchmarks publicados independientes en la informacion disponible.

## Limitaciones y advertencias

- No se ejecuto la etapa 5 de KL healing: es una cuantizacion directa previa al healing, lo que puede implicar cierta perdida de calidad frente a builds curadas.
- Preguntas con premisa falsa sin busqueda: el autor reporta 13/20 en su comprobacion; con una linea en el system prompt sube a 17/20 y con busqueda web a 19/20. Riesgo de alucinacion y de aceptar afirmaciones no verificadas.
- Vision con thinking: si se activa el razonamiento, hay que dejar margen en `max_tokens` (alrededor de 1024) para que los tokens de razonamiento no corten la respuesta final.
- Tool calling agentico: 11/12 en la prueba local, con un fallo residual que requiere validacion en produccion.
- Idiomas soportados no documentados: no hay garantia de calidad multilingue mas alla de lo que soporte el modelo base.
- Dependencia de motor: los pesos EXL3/Block-FP8/NVFP4 estan pensados para TensorFold en Apple Silicon; no son portables a otros runtimes sin reconversion.
- El ajuste "uncensored" (Unbound) puede producir respuestas que no cumplen politicas de moderacion corporativas; revisar antes de uso comercial o expuesto a usuarios finales.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los pesos Unbound por si anaden restricciones adicionales.
- Verificacion de integridad: usar `SHA256SUMS`, que cubre los 41 archivos de pesos, configuracion, tokenizer y drafter.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mrv777/Inkling-2-Mini-Unbound-v3.1-EXL3-3bpw
- Modelo base Unbound: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Scripts de conversion EXL3: https://github.com/grantoverton/Inkling-2-Mini-EXL3
- Build Liberated 2,67 bpw: https://huggingface.co/grant-ai/Inkling-2-Mini-EXL3-Liberated
- Drafter DFlash2 original: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Motor de inferencia TensorFold: https://github.com/ashhart/TensorFold
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
