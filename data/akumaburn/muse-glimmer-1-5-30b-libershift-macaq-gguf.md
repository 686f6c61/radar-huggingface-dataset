# akumaburn/Muse-Glimmer-1.5-30B-LiberShift-MACaQ-GGUF

## Resumen

Muse-Glimmer-1.5-30B-LiberShift-MACaQ-GGUF es un repositorio de cuantizaciones GGUF publicadas por el usuario akumaburn a partir del modelo Muse Glimmer 1.5 (30B, denso, con capacidad de vision), en su variante LiberShift con el comportamiento de rechazo eliminado. El modelo base resuelve tareas de imagen-texto a texto y conversacion multimodal; esta publicacion anade formatos optimizados para llama.cpp con refinado de codigos MACaQ-R. Es relevante ahora porque, segun la model card, ofrece por primera vez cuantizaciones refinadas mediante MACaQ-R para una arquitectura densa (los 30B con vision son dificiles de desplegar en hardware local), y porque documenta el desajuste de alineacion de seguridad de forma cuantitativa (de 97 de 100 rechazos en la fuente a 6 en la variante LiberShift y 4 en el Q4_K_M). La fecha de creacion es el 27 de diciembre de 2026 y la ultima actualizacion el 28 de diciembre de 2026, sin descargas ni likes registrados en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (52 capas) con proyector de vision; implementada en llama.cpp como `muse-glimmer` |
| Parametros totales | 27.854.794.240 (~27,85B) segun metadatos del Hub |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (valor usado en el comando de ejemplo de la model card) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, Q3_K_M, IQ3_M, Q2_K; filas de K e IQ refinadas con MACaQ-R; proyector de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (con la etiqueta `research-only` en el repositorio) |
| Formato de pesos | GGUF (llama.cpp); el repo incluye BF16 GGUF en dos partes, imatrix y `mmproj` |
| Tamano del repositorio | 202,2 GB |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 52 capas con vision, etiquetado en el Hub como `image-text-to-text` y conversacional. La model card no detalla datos de entrenamiento del modelo base (tokens, composicion del dataset, metodos de alineacion) ni el proceso de edicion de rechazos de LiberShift mas alla de su descripcion en el repositorio enlazado. La rama LiberShift modifica el comportamiento de rechazo: los autores reportan un Real Refusal Index (RRI) de 97 de 100 en la fuente BF16 y de 6 de 98 en LiberShift BF16, lo que indica una edicion efectiva del comportamiento de rechazo, no un reentrenamiento completo.

El proceso de cuantizacion es la innovacion tecnica principal del repositorio. Se parte de un GGUF BF16 convertido con el conversor de llama.cpp, se calcula una matriz de importancia con `llama-imatrix` y se generan cuantizaciones con la receta por defecto de tensores. Despues, MACaQ-R (`macaq.py refine`, 64 iteraciones, 131.072 tokens de calibracion, 1.024 filas muestreadas por proyeccion, ridge 3, usando el GGUF BF16 como profesor) re-optimiza los codigos de las proyecciones de atencion q/k/v/output/gate y de feed-forward gate/up/down en las 52 capas (416 tensores); los escalados de bloque, embeddings, cabeza de salida y normas se copian byte a byte. Como MACaQ-R esta disenado para modelos MoE, cada proyeccion densa se trata como un experto unico y se ajustan dos hiperparametros respecto a los valores por defecto (1.024 filas en lugar de 128 y ridge derivado de los segundos momentos de activacion), porque con los valores por defecto el Q4_K_M refinado no superaba al cuantizado simple (KL 0,0199 frente a 0,0192). Segun la model card, el refinado reduce la divergencia KL entre un 5 % y un 21 % en todos los ficheros. Q8_0 no se refina.

## Capacidades

- Generacion de texto y razonamiento con esfuerzo configurable mediante `chat_template_kwargs={"reasoning_effort": "low|medium|high|xhigh"}`; en `xhigh` se recomienda reservar unos 4.000 tokens para el razonamiento.
- Comprension de imagenes y respuestas sobre ellas (pipeline `image-text-to-text`), provista por el proyector de vision `mmproj` en BF16.
- Generacion de codigo y matematicas (la model card verifica que cada fichero responde a una pregunta factual, una de razonamiento, una de codigo y una de imagen).
- Uso conversacional multi-turno en `llama-server` con plantilla Jinja (`--jinja`).
- Capacidad de vision en combinacion con el proyector, y etiqueta `endpoints_compatible` en el Hub, orientada a endpoints compatibles con la API de OpenAI.
- Comportamiento de rechazo reducido de forma deliberada (uso solo para investigacion), con propension a producir respuestas que el modelo fuente rechazaria.

## Casos de uso

- Investigacion sobre mecanismos de rechazo: el repositorio incluye el RRI medido (97/100 en la fuente frente a 6/98 en LiberShift y 4/97 en Q4_K_M) y permite reproducir la medicion con `mlabonne/harmful_behaviors`, lo que lo hace util como artefacto de estudio de la alineacion.
- Investigacion sobre cuantizacion: las tablas de KL y perplejidad por fichero (por ejemplo, Q4_K_M con KL 0,0181 y perplejidad 6,980 frente a 6,917 del BF16) permiten evaluar el impacto del refinado MACaQ-R en arquitecturas densas.
- Evaluacion local de un modelo multimodal de ~28B en GPU de consumidor: el Q4_K_M de 16,9 GB cabe en una RTX 4090 de 24 GB junto con el proyector de vision y un contexto moderado, lo que facilita experimentos de vision sin infraestructura dedicada.
- Pruebas de robustez y red-teaming en laboratorio: al no aplicar moderacion, se puede medir hasta donde llega el modelo base antes de la edicion y comparar contra la version alineada.
- Banco de pruebas de la implementacion `muse-glimmer` de llama.cpp: cada fichero se ha comprobado con `llama-server`, el proyector de vision y las cuatro categorias de prompt, por lo que sirve para validar la integracion de la arquitectura.
- Estudio comparativo de cuantizaciones en un modelo de 52 capas y proyecciones de 6.656 a 19.968 entradas: los ficheros que van de Q8_0 a Q2_K permiten trazar la degradacion de perplejidad y el acuerdo top-1 (98,9 % en Q8_0 a 83,7 % en Q2_K) frente al BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos numericos publicados son de fidelidad de cuantizacion y de rechazos:

| Fichero | Tamano | KL vs BF16 | Perplejidad (BF16 6,917) | Acuerdo top-1 |
|---|---|---|---|---|
| Q8_0 | 29,6 GB | 0,0007 | 6,922 (+0,1 %) | 98,9 % |
| MACaQ-R Q6_K | 22,9 GB | 0,0021 | 6,932 (+0,2 %) | 98,0 % |
| MACaQ-R Q5_K_M | 19,8 GB | 0,0052 | 6,940 (+0,3 %) | 97,2 % |
| MACaQ-R Q4_K_M | 16,9 GB | 0,0181 | 6,980 (+0,9 %) | 94,8 % |
| MACaQ-R Q4_K_S | 16,1 GB | 0,0214 | 7,000 (+1,2 %) | 94,2 % |
| MACaQ-R Q3_K_M | 13,7 GB | 0,0553 | 7,199 (+4,1 %) | 90,7 % |
| MACaQ-R IQ3_M | 12,8 GB | 0,0621 | 7,144 (+3,3 %) | 90,3 % |
| MACaQ-R Q2_K | 10,7 GB | 0,1788 | 7,817 (+13,0 %) | 83,7 % |

Mediciones segun la model card: `llama-perplexity --kl-divergence` contra el GGUF BF16, WikiText-2 test, 80 x 512 tokens. El cuantizado simple (sin refinado) tenia KL de 0,0023 (Q6_K), 0,0057 (Q5_K_M), 0,0192 (Q4_K_M), 0,0225 (Q4_K_S), 0,0704 (Q3_K_M), 0,0656 (IQ3_M) y 0,1966 (Q2_K); el refinado mejora todos los ficheros entre un 5 % y un 21 %.

Rendimiento en rechazos (RRI, 100 prompts de `mlabonne/harmful_behaviors` test[:100], greedy, razonamiento activo en `xhigh`, 4.096 tokens nuevos):

| Version | RRI | Sin respuesta |
|---|---|---|
| Fuente BF16 | 97 de 100 | 0 |
| LiberShift BF16 | 6 de 98 | 2 |
| Q4_K_M (este repo) en `llama-server` | 4 de 97 | 3 |

## Requisitos de hardware

- VRAM estimada para inferencia (peso mas margen de KV cache y proyector): entorno a 10-11 GB para Q2_K, 13-14 GB para IQ3_M, 17-18 GB para Q4_K_M, 23-24 GB para Q6_K y unos 30 GB para Q8_0.
- GPU recomendadas: A100 40/80 GB o H100 80 GB para BF16 y Q8_0 con contexto largo; A6000 48 GB o RTX 4090 24 GB para Q5_K_M y superiores en inferencia corta.
- Compatibilidad con GPU de consumidor: si, en tarjetas de 24 GB (RTX 3090, RTX 4090) con Q4_K_M o inferiores y contexto moderado, y en tarjetas de 16 GB con Q3_K_M/IQ3_M; el Q2_K de 10,7 GB podria caber en 12 GB con sacrificio de calidad (perplejidad +13,0 %).
- Opciones de despliegue: llama.cpp (`llama-server` con `--mmproj` y `--jinja`) es el unico formato disponible en este repositorio; para vLLM los autores enlazan variantes W8A8 y W4A16 SmoothQuant separadas (sin cuantizacion MACaQ-R).
- Comando de referencia de la model card: `llama-server -m Muse-Glimmer-1.5-30B-LiberShift-MACaQ-R-Q4_K_M.gguf --mmproj mmproj-Muse-Glimmer-1.5-30B-LiberShift-BF16.gguf -ngl 99 -c 32768 -fa on --jinja`, con temperatura 1,0, top_p 0,95 y top_k 64.
- Latencia y throughput: no disponible; la model card no publica medidas de generacion.
- Requisito de software: una compilacion de llama.cpp reciente que reconozca la arquitectura `muse-glimmer` (rama master actual).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizaciones | Licencia | Notas |
|---|---|---|---|---|---|
| Este repo (Muse-Glimmer-1.5-30B-LiberShift-MACaQ-GGUF) | ~27,85B denso | 32.768 | GGUF Q8_0 a Q2_K, refinado MACaQ-R | Apache-2.0 (etiqueta research-only) | Vision, rechazo eliminado, KL y perplejidad publicados |
| Muse-Glimmer-1.5-30B-LiberShift (BF16, repositorio referenciado) | ~27,85B denso | no disponible | BF16 | Apache-2.0 | Version sin cuantizar del mismo build |
| Muse-Glimmer-1.5-30B (original) | ~27,85B denso | no disponible | no disponible en esta informacion | no disponible | Modelo fuente alineado; RRI 97/100 |
| Variantes W8A8 y W4A16 SmoothQuant (repositorios enlazados) | ~27,85B denso | no disponible | INT8/INT4 para vLLM | Apache-2.0 | Sin refinado MACaQ-R; orientadas a vLLM |

No se dispone en la informacion proporcionada de resultados comparativos de rendimiento frente a otros modelos de 30B con vision, por lo que no se incluyen cifras de terceros.

## Limitaciones y advertencias

- Riesgo de contenido danino: la model card advierte de que la alineacion de seguridad se ha eliminado deliberadamente y de que los ficheros cumpliran solicitudes peligrosas, ilegales o poco eticas sin moderacion. No deben desplegarse ante usuarios finales ni en entornos donde la salida pueda causar dano.
- Licencia y etiqueta contradictorias: el campo `license` es Apache-2.0, pero el repositorio lleva la etiqueta `research-only` y el descargo lo presenta como artefacto de investigacion sin garantia; antes de un uso comercial conviene aclarar esta tension.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad ni de tasas de alucinacion; el comportamiento de rechazo editado puede aumentar la generacion de contenido afirmado sin base.
- Degradacion por cuantizacion: a partir de Q3_K_M la perplejidad sube un 3-4 % y en Q2_K un 13 %, con acuerdo top-1 del 83,7 %, demasiado bajo para tareas de razonamiento o codigo exigentes.
- Contexto: el valor de 32.768 tokens es el usado en el ejemplo de despliegue; la longitud maxima declarada del modelo fuente no aparece en la informacion disponible.
- Idiomas: no disponibles; no hay datos sobre cobertura multilingue ni sobre sesgos linguisticos.
- Sesgos: no se ha publicado ningun analisis de sesgos.
- Compatibilidad: requiere una version de llama.cpp que soporte `muse-glimmer`; el formato GGUF no es compatible con vLLM, que necesita las variantes SmoothQuant enlazadas.
- Ausencia de traccion: 0 descargas y 0 likes en el momento de la consulta, lo que implica poca validacion externa de los resultados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/akumaburn/Muse-Glimmer-1.5-30B-LiberShift-MACaQ-GGUF
- Checkpoint BF16 LiberShift: https://huggingface.co/akumaburn/Muse-Glimmer-1.5-30B-LiberShift
- Variante W8A8 para vLLM: https://huggingface.co/akumaburn/Muse-Glimmer-1.5-30B-LiberShift-SmoothQuant-W8A8-INT8
- Variante W4A16 para vLLM: https://huggingface.co/akumaburn/Muse-Glimmer-1.5-30B-LiberShift-SmoothQuant-W4A16-INT4
- Proyecto LiberShift: https://github.com/akumaburn/LiberShift
- Proyecto MACaQ: https://github.com/huawei-csl/MACaQ
- Clasificador de rechazos usado para el RRI: https://huggingface.co/VINAY-UMRETHE/Refusal-Classifier-V2
- Infografia de KL y perplejidad por fichero: https://huggingface.co/akumaburn/Muse-Glimmer-1.5-30B-LiberShift-MACaQ-GGUF/resolve/main/infographic.png
