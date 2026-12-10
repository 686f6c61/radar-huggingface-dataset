# FINAL-Bench/ZTC-Judge-27B

## Resumen

ZTC-Judge-27B es un modelo de verificacion de respuestas desarrollado por FINAL-Bench que evalua si una respuesta generada por otro modelo es fiable, sin generar un solo token. Se apoya en un transformer Qwen3.5 de 27.781.427.952 parametros (27,8B) y utiliza una sonda de lectura lineal sobre el estado oculto de la ultima capa (5.120 dimensiones) para producir una puntuacion de confianza mediante un unico producto escalar. El modelo no necesita acceso a los pesos, logits ni log-probabilidades del modelo que respondio: solo requiere el texto de la pregunta y de la respuesta.

El modelo forma parte del ecosistema Zero-Token Confidence (ZTC), que incluye tambien Darwin-397B-ZTC y varias demos interactivas. Su relevancia actual reside en que propone una alternativa de bajo coste computacional a los verificadores generativos: al no decodificar tokens, la latencia equivale a un unico forward pass y el batching se traduce directamente en throughput. En la leaderboard independiente Typed Decision Leaderboard (2.018 items, validacion leave-one-domain-out) alcanza un AUC de 0,7289, por encima de GPT-5.2 consultado directamente (0,7148) y cerca de JEV de TypeSafe AI (0,7350).

La licencia es Apache 2.0, los idiomas declarados son ingles y coreano, y el repositorio ocupa 55,6 GB en formato safetensors. La model card advierte de que la puntuacion es una senal de ranking, no una probabilidad calibrada, y de que existen dos sondas distintas cuyo comportamiento diverge segun el conjunto de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 (tag `qwen3_5`), con sonda lineal de lectura sobre estado oculto |
| Parametros totales | 27.781.427.952 (27,8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, ko |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |
| Dimension del estado oculto leido | 5.120 |
| Tokens generados en inferencia | 0 |
| Tamano del repositorio | 55,6 GB |
| Pipeline declarado | text-classification |
| Fecha de creacion | 2026-09-19 |

## Arquitectura y entrenamiento

El modelo se construye sobre un transformer denso de la familia Qwen3.5 con 27,8B parametros. La innovacion principal no esta en el backbone sino en el mecanismo de lectura: tras un unico forward pass sobre la concatenacion de pregunta y respuesta, se extrae el estado oculto de la ultima capa en la ultima posicion (vector de 5.120 dimensiones) y se aplica un producto escalar con una sonda entrenada. El resultado es una puntuacion real no acotada donde valores mayores indican mayor probabilidad de correccion.

Se distribuyen dos sondas: `ztc_curve_probe.npz`, ajustada sobre el conjunto de 2.018 items del benchmark (donde el 79% de las respuestas provienen de una sola familia de modelos), y `ztc_curve_probe_v2.npz`, ajustada sobre respuestas de varios modelos y pensada para respuestas de modelos no vistos. La model card no detalla el numero de tokens de entrenamiento del backbone, la composicion del dataset ni si hubo RLHF o DPO; esa informacion no esta disponible. La evaluacion de las sondas se realizo con validacion leave-one-domain-out y comparaciones pareadas con 3.000 remuestreos bootstrap ponderados por dominio.

## Capacidades

- Verificacion de respuestas de cualquier modelo sin acceso a sus pesos, logits ni log-probabilidades.
- Deteccion de alucinaciones mediante puntuacion de fiabilidad de la respuesta.
- Estimacion de confianza en un unico forward pass, con cero tokens generados.
- Puntuacion por lotes (`score_batch`) para maximizar throughput al no existir fase de decodificacion.
- Clasificacion por dominio: la API acepta un parametro `domain` (por ejemplo, `scientific_reasoning`) que ajusta la lectura de la sonda.
- Capacidad multimodal declarada en los tags (`image-text-to-text`), aunque la model card no documenta casos de uso de vision.
- Soporte de tool calling y agentes: no documentado en la informacion disponible.
- Capacidades multilingues limitadas a ingles y coreano segun los metadatos.

## Casos de uso

- Filtrado de respuestas en pipelines RAG: puntuar cada respuesta generada antes de mostrarla al usuario y derivar a revision humana las que queden por debajo del umbral elegido, sin coste de decodificacion adicional.
- Control de calidad en produccion de asistentes: ejecutar el juez en modo batch sobre trazas de conversacion para detectar respuestas sospechosas y priorizar auditorias.
- Enrutamiento entre modelos: usar la puntuacion como senal para decidir si se acepta la respuesta de un modelo pequeno o se escala a uno mayor, reduciendo coste medio por consulta.
- Deteccion de alucinaciones en dominios cientificos: el parametro `domain` permite ajustar la sonda a conjuntos como razonamiento cientifico, donde la model card reporta AUC de 0,7410 en el ejemplo de uso.
- Verificacion de respuestas de modelos de terceros: al no requerir logits ni pesos del generador, se puede integrar como capa de validacion sobre APIs cerradas cuyo unico output es texto.
- Evaluacion offline de benchmarks: sustituir jueces generativos costosos en la construccion de leaderboards internos, aprovechando que el coste por item es un forward pass.
- Gate de ejecucion en agentes: la demo Gate Arcade ilustra el uso de la senal para decidir en tiempo real si ejecutar o retener una accion propuesta por un agente.

## Benchmarks y rendimiento

Protocolo A: Typed Decision Leaderboard, 2.018 items, validacion leave-one-domain-out.

| Sistema | AUC |
|---|---|
| JEV (TypeSafe AI) | 0,7350 |
| ZTC-Judge-27B | 0,7289 |
| Darwin-397B-ZTC | 0,7272 |
| GPT-5.2 consultado directamente | 0,7148 |
| open-jev 4B | 0,6844 |
| Solo longitud y formato de la respuesta | 0,6223 |

Protocolo B: respuestas de un modelo no visto (Claude Haiku 4.5), 1.939 respuestas sobre las mismas 2.018 preguntas.

| Sistema | AUC |
|---|---|
| `ztc_curve_probe_v2.npz` | 0,7752 |
| JEV | 0,7521 |
| `ztc_curve_probe.npz` (v1) | 0,7349 |
| Solo longitud y formato de la respuesta | 0,4334 |

Comparaciones pareadas (3.000 remuestreos bootstrap, ponderados por dominio):

| Comparacion | Diferencia | Intervalo 95% | Conclusion |
|---|---|---|---|
| v2 sobre JEV | +0,0230 | [+0,0056, +0,0412] | separable |
| v2 sobre v1 | +0,0402 | [+0,0247, +0,0562] | separable |
| v1 sobre JEV | −0,0172 | [−0,0356, +0,0001] | no separable |

La model card advierte de que ambas sondas no coinciden y que la direccion se invierte: bajo un metodo identico sobre el benchmark de 2.018 preguntas, v2 alcanza 0,7066 frente a v1. No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision nativa (BF16/FP16): aproximadamente 55,6 GB solo para pesos, mas overhead de activaciones; se recomienda un minimo de 64-80 GB.
- GPU recomendadas para precision completa: A100 80GB, H100 80GB, H200.
- En cuantizacion de 8 bits cabria en GPUs de 48 GB (A6000, L40S); en 4 bits, en torno a 16-20 GB, aunque la model card no documenta cuantizaciones oficiales ni su impacto en el AUC.
- Cabe en GPU de consumo (RTX 4090 24GB) solo con cuantizacion agresiva a 4 bits, con posible degradacion de la senal de la sonda no cuantificada por el autor.
- Opciones de despliegue: transformers (libreria declarada), con la API `ztc_judge.ZTCJudge`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: un unico forward pass por item, sin fase de decodificacion; el batching escala directamente el throughput. No se publican cifras concretas de latencia o tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AUC (protocolo A) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZTC-Judge-27B | 27,8B | no disponible | 0,7289 | Apache 2.0 | Hugging Face |
| JEV (TypeSafe AI) | no disponible | no disponible | 0,7350 | no disponible | no disponible |
| Darwin-397B-ZTC | 397B (segun nombre) | no disponible | 0,7272 | no disponible | Hugging Face |
| open-jev 4B | 4B | no disponible | 0,6844 | no disponible | no disponible |
| GPT-5.2 (consulta directa) | no disponible | no disponible | 0,7148 | propietaria | API |

La comparativa se limita al eje de verificacion de respuestas, ya que no se dispone de datos de otros ejes (parametros, contexto, licencia) para los sistemas alternativos.

## Limitaciones y advertencias

- La puntuacion es una senal de ranking, no una probabilidad calibrada; el umbral debe fijarse segun el presupuesto de revision de cada despliegue.
- Riesgo de especializacion a la familia de modelos dominante en el conjunto de ajuste (79% de las respuestas): la sonda v1 pierde rendimiento frente a v2 sobre respuestas de modelos no vistos.
- Las dos sondas no coinciden y la direccion de la ventaja se invierte segun el conjunto de evaluacion; elegir la sonda adecuada es critico y no trivial.
- Idiomas limitados a ingles y coreano; el rendimiento en castellano no esta documentado.
- Capacidad multimodal declarada en los tags pero no documentada en la model card; no debe asumirse soporte de vision en produccion.
- No se documentan sesgos conocidos, comportamiento ante contextos largos ni limites de longitud de entrada.
- El backbone de 27,8B exige hardware de gama alta en precision nativa; las cuantizaciones no estan validadas por el autor.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones de la sonda y del codigo `ztc_judge` antes de un uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FINAL-Bench/ZTC-Judge-27B
- Darwin-397B-ZTC: https://huggingface.co/FINAL-Bench/Darwin-397B-ZTC
- Darwin-35B-ZTC-ColdWeight: https://huggingface.co/FINAL-Bench/Darwin-35B-ZTC-ColdWeight
- Version GGUF de Darwin-35B-ZTC-ColdWeight: https://huggingface.co/FINAL-Bench/POCKET-Darwin-35B-ZTC-ColdWeight-GGUF
- Demo Gate Arcade: https://huggingface.co/spaces/FINAL-Bench/gate-tetris
- Typed Decision Leaderboard: https://huggingface.co/spaces/mayafree/typed-decision-leaderboard
- Verifier Playground: https://huggingface.co/spaces/mayafree/verifier-playground
- Sitio del proyecto: https://vidraft.net
