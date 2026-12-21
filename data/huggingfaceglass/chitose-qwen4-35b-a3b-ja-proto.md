# huggingfaceglass/chitose-Qwen4-35B-A3B-JA-proto

## Resumen

chitose-Qwen4-35B-A3B-JA-proto es un ajuste fino en japones del modelo Qwen4-35B-A3B, publicado por el usuario huggingfaceglass como checkpoint de prototipo. El objetivo declarado es mejorar la calidad del japones generado eliminando intrusiones de palabras o caracteres de otros idiomas (chino, coreano, ingles) en las respuestas en japones, manteniendo intactas las capacidades multilingues, de codigo y de llamada a herramientas del modelo base.

El modelo base Qwen4-35B-A3B es una arquitectura MoE (mezcla de expertos) de la familia Qwen4 con 35.000 millones de parametros totales y unos 3.000 millones activos, segun la nomenclatura del propio identificador. El ajuste se realizo mediante SFT en japones con LoRA, seguido de autodestilacion de salida y aprendizaje por preferencias IPO, con las LoRA fusionadas sobre los pesos ya cuantizados en Q4_K_M.

Se distribuye unicamente como GGUF cuantizado en Q4_K_M, dividido en tres shards (aproximadamente 33 GB en total), y es solo texto: no incluye proyector multimodal mmproj. Es relevante ahora porque el autor ha publicado una version oficial v1.0 (chitose-Qwen4-35B-A3B-JA) con mejoras sustanciales, por lo que este prototipo debe considerarse una referencia historica o un punto de partida experimental, no una version recomendada para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), derivada de Qwen4-35B-A3B; detalles internos no disponibles |
| Parametros totales | 55.518.065.792 (metadatos del Hub); el identificador indica 35B-A3B |
| Parametros activos | 3B segun la nomenclatura "A3B" del identificador (dato no confirmado en la model card) |
| Longitud de contexto | No disponible en la model card; el ejemplo de uso de llama-server emplea -c 32768 |
| Tipos de cuantizacion | Q4_K_M (unico formato publicado, en 3 shards) |
| Idiomas soportados | Japones (ja), ingles (en), chino (zh), coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (3 archivos, Q4_K_M, ~33 GB totales); solo texto, sin mmproj |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE del base Qwen4-35B-A3B (Apache-2.0). La model card no detalla la arquitectura interna del base (numero de capas, dimension de atencion, numero de expertos, mecanismo de enrutamiento), por lo que esos datos quedan como no disponibles. El proceso de ajuste documentado consta de tres etapas:

1. SFT en japones mediante LoRA.
2. Autodestilacion de salida: se uso el mismo modelo con instrucciones para responder en japones como profesor, corrigiendo fragmentos con palabras o caracteres extranjeros.
3. Aprendizaje por preferencias IPO con pares de respuestas corregidas frente a las originales. Los pares cubren tres categorias: mejora de calidad de redaccion, moderacion de afirmaciones excesivamente categoricas y conocimiento sobre la propia lengua japonesa. Ademas se mezclaron ejemplos de llamada a herramientas, respuestas sin censura sobre temas relacionados con China y ejemplos de referencia.

Las LoRA de cada etapa se fusionaron sobre los pesos ya cuantizados en Q4_K_M, lo que introduce diferencias menores respecto al BF16 original. Parte de los datos de entrenamiento fue generada por un modelo interno denominado Nipponium, que verificaba hechos mediante busqueda en tres ambitos: respuestas sin censura sobre temas de China, correccion de errores sobre la lengua japonesa (significado, etimologia, keigo) y reescritura de trazas de razonamiento (etiquetas think) que no eran utilizables tal cual.

## Capacidades

- Generacion de texto en japones con enfasis en naturalidad y riqueza lexica, segun la evaluacion interna del autor.
- Reduccion de intrusiones de palabras y caracteres de otros idiomas en respuestas en japones (tanto en la respuesta como en el razonamiento interno).
- Multilingue: responde en ingles, chino y coreano cuando se le solicita en esos idiomas.
- Generacion de codigo, heredada del modelo base Qwen4-35B-A3B.
- Llamada a herramientas (tool calling / function calling): evaluada internamente con 30 tareas, con 29 aciertos sin razonamiento y 28 con razonamiento.
- Modo de razonamiento (etiquetas think) disponible; el autor advierte que parte del razonamiento puede aparecer en ingles.
- Reduccion de reescrituras censuradoras en temas relacionados con China, segun el objetivo declarado del ajuste.
- Solo texto: no soporta entrada de imagenes ni audio (no se incluye mmproj).

## Casos de uso

- Atencion al cliente en japones: el modelo esta ajustado para producir respuestas en japones sin mezcla de caracteres chinos o coreanos, un fallo frecuente en modelos multilingues, lo que reduce la necesidad de postprocesado en conversaciones multi-turno.
- Generacion de contenido editorial en japones: redaccion de articulos, correos y avisos con vocabulario y estilo natural, aprovechando el entrenamiento IPO orientado a calidad de redaccion.
- Asistentes con llamada a herramientas: integracion en agentes que invocan APIs mediante function calling, con un rendimiento interno de 28-29 aciertos sobre 30 tareas.
- Traduccion y localizacion: generacion de textos en chino simplificado, coreano e ingles cuando se solicita explicitamente, aunque el autor documenta un caso de fallo al pedir chino simplificado en formato de aviso.
- Prototipado e investigacion sobre ajuste de modelos MoE: util como checkpoint intermedio para estudiar el efecto de SFT, autodestilacion e IPO sobre modelos cuantizados.
- Despliegue local en equipos con recursos limitados: al ser un MoE con unos 3B parametros activos y estar en Q4_K_M, la inferencia es viable en hardware de consumo con suficiente VRAM o RAM para los ~33 GB del modelo.
- Evaluacion comparativa de calidad linguistica en japones: el autor publica metodologia de lectura ciega y deteccion de intrusiones que puede replicarse como referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor incluye unicamente evaluaciones internas de pequeno tamano sobre 52 tareas en japones, que no constituyen benchmarks generales:

| Metrica (evaluacion interna, 52 tareas) | SFT solo | Autodestilacion | Enpitsu-JA v2.1 (referencia) | Esta version |
|---|---|---|---|---|
| Respuestas con intrusion de otro idioma (sin razonamiento) | 5/52 (9,6%) | 4/52 (7,7%) | 2/52 (3,8%) | 1/52 (1,9%) |
| Respuestas con intrusion de otro idioma (con razonamiento) | 19/52 (36,5%) | 11/52 (21,2%) | 15/52 (28,8%) | 5/52 (9,6%) |
| Caracteres simplificados o hangul en respuesta (sin razonamiento) | 4/52 | 2/52 | 3/52 | 2/52 |
| Caracteres simplificados o hangul en respuesta (con razonamiento) | 18/52 | 6/52 | 8/52 | 6/52 |
| Caracteres simplificados o hangul en razonamiento interno | 22/52 | 8/52 | 9/52 | 6/52 |
| Llamada a herramientas (30 tareas), sin/con razonamiento | no disponible | 29/30 | 29/29 | 29/28 |

Evaluacion de naturalidad en japones mediante lectura ciega de 104 respuestas por modelo, en escala de 1 a 5:

| Modelo | Media sin razonamiento | Media con razonamiento | Veces 1.º de 3 | Veces 3.º de 3 |
|---|---|---|---|---|
| Enpitsu-JA v2.1 (referencia) | 3,58 | 3,04 | 28 | 45 |
| Autodestilacion | 3,83 | 3,38 | 44 | 25 |
| Esta version | 4,06 | 3,48 | 54 | 19 |

En comparacion 1 contra 1 frente a Enpitsu-JA v2.1: 57 victorias, 31 empates y 16 derrotas. El autor advierte que las condiciones de ejecucion no fueron homogeneas (Enpitsu-JA v2.1 con llama.cpp y el resto con Strata-Red), por lo que los resultados incluyen diferencias de motor.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 32,9 GB en Q4_K_M; se necesita al menos esa cantidad de memoria unificada o repartida entre VRAM y RAM para cargar los tres shards completos, mas el espacio de la cache KV segun la longitud de contexto.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, encajan GPUs de 48 GB o superiores (A6000, L40S, A100 80 GB, H100) o configuraciones multi-GPU. En GPUs de consumo de 24 GB no cabe el modelo completo en VRAM, aunque puede ejecutarse con descarga parcial de capas a RAM del sistema.
- Opciones de despliegue: llama.cpp (el autor proporciona el ejemplo `llama-server -m Qwen4-35B-A3B-Q4_K_M-00001-of-00003.gguf -c 32768`), y en general cualquier motor compatible con GGUF. El autor menciona tambien Strata-Red en sus evaluaciones.
- Latencia y throughput: no disponibles. Al ser un MoE con unos 3B parametros activos, el coste por token es inferior al de un modelo denso de 35B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento interno (intrusion sin razonamiento) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chitose-Qwen4-35B-A3B-JA-proto (este) | 35B totales / 3B activos (segun identificador) | no disponible | 1/52 (1,9%) | Apache-2.0 | GGUF Q4_K_M, 3 shards |
| chitose-Qwen4-35B-A3B-JA (v1.0 oficial) | 35B totales / 3B activos | no disponible | no disponible | Apache-2.0 | publicada por el mismo autor, con mejoras declaradas |
| Enpitsu-JA v2.1 (referencia del autor) | no disponible | no disponible | 2/52 (3,8%) | no disponible | GGUF Q4_K_M |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | no disponible | Apache-2.0 | modelo original de Qwen |

La comparativa se limita a los datos que el propio autor incluye en la model card; no hay informacion sobre otros modelos japoneses comparables en el material proporcionado.

## Limitaciones y advertencias

- Es un checkpoint de prototipo: el autor indica que el contenido puede cambiar sustancialmente en versiones futuras y recomienda usar la v1.0 oficial (chitose-Qwen4-35B-A3B-JA).
- La exactitud factual no fue objeto de mejora en esta version.
- Parte del razonamiento interno (etiquetas think) puede aparecer en ingles.
- Las LoRA se fusionaron sobre pesos ya cuantizados en Q4_K_M, por lo que hay diferencias menores respecto al BF16 original del base.
- El autor documenta un fallo persistente: al pedir explicitamente chino simplificado en formato de aviso, el modelo puede responder en japones (1 de 4 respuestas en su evaluacion).
- El detector de intrusiones usado en la evaluacion no detecta palabras chinas escritas con kanji japoneses (por ejemplo, terminos como los citados en la card), por lo que la tasa real de contaminacion puede ser mayor que la reportada.
- Las evaluaciones son internas, con 52 tareas y 30 tareas de tool calling, y con motores de inferencia distintos entre modelos; no equivalen a benchmarks estandar.
- Licencia Apache-2.0, igual que el modelo base: permite uso comercial con las obligaciones de atribucion correspondientes.
- Al ser solo texto, no sirve para tareas multimodales; no incluye mmproj.
- El numero de parametros activos (3B) se deduce del identificador "A3B" y no esta confirmado en la documentacion del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/huggingfaceglass/chitose-Qwen4-35B-A3B-JA-proto
- Version oficial v1.0: https://huggingface.co/huggingfaceglass/chitose-Qwen4-35B-A3B-JA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
