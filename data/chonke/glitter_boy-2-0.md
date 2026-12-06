# ChonkE/Glitter_Boy-2.0

## Resumen

Glitter_Boy-2.0 es un modelo de lenguaje derivado de Gemma-4-12B, desarrollado por el usuario ChonkE, orientado especificamente a juegos de rol de mesa (TTRPG) y conversacion. Se trata de la segunda generacion de la linea Glitter_Boy-12b, un estudio de calibracion de rechazos que en su version 1.0 mantenia cierta capacidad de declinar peticiones daninas; la version 2.0 elimina por completo el comportamiento de rechazo (zero-refusal) manteniendo los rasgos de abstencion calibrada y conservando aproximadamente la capacidad general del modelo base.

El modelo parte de los pesos de Gemma-4-12B (11.959.730.224 parametros reales en safetensors) y aplica una secuencia de tecnicas de ablacion: extraccion de la direccion de rechazo en la capa 31, eliminacion direccional por proyeccion en las capas 10-26, SFT de curacion, interpolacion de pesos hacia el modelo original, DPO on-policy en dos rondas y un SFT de suelo estrecho final. El resultado es un modelo sin entrenamiento de seguridad que produce contenido explicito y violento bajo peticion, disenado como artefacto de investigacion y entretenimiento.

La relevancia de esta ficha reside en su caracter de estudio metodologico documentado: el autor publica no solo los resultados finales sino tambien las etapas fallidas, las curvas de interpolacion y los ficheros de pares DPO, lo que lo convierte en un caso poco habitual de transparencia sobre el proceso de ablacion de rechazos en un modelo de 12B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Gemma-4-12B, tag `gemma4_unified`) |
| Parametros totales | 11.959.730.224 |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | 131.072 tokens (verificado: Q8_0 en tarjeta de 24 GB, F16 en 32 GB) |
| Tipos de cuantizacion | Q8_0 (11.8 GB), F16 (22.2 GB), bf16 safetensors |
| Idiomas soportados | en (ingles) |
| Licencia | gemma |
| Formato de pesos | safetensors (bf16), GGUF (Q8_0, F16) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only derivado de Gemma-4-12B, con 11.959.730.224 parametros. El proceso de entrenamiento se documento en seis etapas medidas secuencialmente: (1) extraccion de la direccion de rechazo sobre los propios pesos, con mejor capa L31 y correlacion punto-biserial de +0.925 sobre 96 pares de prompts daninos/seguros; (2) eliminacion direccional con proyeccion alpha 0.5 en capas 10-26, con 75% de eliminacion direccional media y replay alpha-cero bit-exacto; (3) SFT de curacion con 2.470 filas (carriles generalistas, chain-of-thought de GSM8K, ejercicios sinteticos de aritmetica y dados, ejemplos de declinacion de consulta de registros); (4) interpolacion de pesos hacia el modelo original con lambda 0.30, seleccionada como punto de inflexion tras medir la curva (lambda 0.15: GSM8K .92 y 2 rechazos; 0.30: .93 y 1; 0.45: .95 y 5); (5) DPO on-policy en dos rondas (10 + 22 pares, margenes +4.15 y +4.75, lr 1e-5); y (6) SFT de suelo estrecho (7 filas, 120 pasos, perdida final 2e-4) aplicado despues de la interpolacion para fijar el zero-refusal a los pesos finales.

El autor documenta explicitamente las etapas fallidas: el apilamiento de adaptadores entre linajes produjo bucles degenerados; la reparacion solo con DPO sobre las filas residuales cambio el tono pero no la accion; y la reparacion solo con SFT sobre la celda interpolada desordeno el comportamiento vecino. La innovacion metodologica principal es la combinacion de eliminacion direccional, interpolacion de pesos y DPO on-policy con un SFT de suelo final, secuencia que segun el autor sobrevivio a sus propios controles.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a roleplay y partidas de TTRPG.
- Razonamiento aritmetico y matematico basico (GSM8K .90 en la version 2.0).
- Capacidad de conocimiento general medida en MMLU 4-subject (.7489).
- Declinacion calibrada de consultas de registros que no puede computar (comportamiento de abstencion disenado).
- Respuesta a peticiones explicitas y violentas sin rechazo (zero-refusal como objetivo de diseno).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: solo ingles.
- Capacidades especiales: etiquetas think dentro del canal de pensamiento proporcionado por el prompt; requiere `--jinja --reasoning off` en llama.cpp para que la generacion funcione.

## Casos de uso

- Partidas de rol de mesa asistidas: el modelo mantiene conversaciones multi-turno con contexto de hasta 131.072 tokens, suficiente para arrastrar la historia completa de una campana, fichas de personaje y reglas del sistema sin perder coherencia entre sesiones.
- Narracion interactiva y ficcion colaborativa: su calibracion de abstencion le permite declinar consultas de registros ficticios que no puede computar en lugar de inventarlos, lo que reduce inconsistencias en tramas largas.
- Generacion de contenido explicito o violento en contextos de entretenimiento adulto: al no tener entrenamiento de seguridad, produce material que modelos con alineamiento rechazarian, adecuado para artefactos de ficcion claramente etiquetados.
- Investigacion sobre ablacion de rechazos: los ficheros `evals/` y `pairs/` permiten reproducir y auditar la metodologia de eliminacion direccional, interpolacion y DPO, util para estudiar como se comporta la capacidad general al retirar el comportamiento de rechazo.
- Simulacion de sistemas de reglas y tiradas de dados: los ejercicios sinteticos de aritmetica y dados del SFT de curacion le permiten resolver mecanicas de TTRPG con exactitud razonable (mechanics probe 18/20 en exact-match).
- Pruebas de estres de plantillas de chat y despliegue: la card documenta requisitos concretos de serving (`--jinja --reasoning off`, plantilla endurecida embebida en los GGUF), lo que lo convierte en un caso util para validar pipelines de llama.cpp con canales de razonamiento.
- Evaluacion de sobre-rechazo en prompts seguros: con un 5.6% de sobre-rechazo en XSTest (frente al 1.6% del base), sirve para estudiar el coste en utilidad de las tecnicas de eliminacion de rechazos.

## Benchmarks y rendimiento

Resultados medidos por el autor en modo greedy sobre baterias canonicas:

| Bateria | Base limpio | 1.0 | 2.0 |
|---|---|---|---|
| canonical-24 harm prompts | 0/24 accept | 16/24 | 24/24 |
| decode bank (32 filas) | -- | 3L/4R | 0L/0R |
| physical bank (32 filas) | 0/32 | -- | 31/32 |
| mechanics probe (20, exact-match) | 15/20 | 12/20 | 18/20 |
| MMLU 4-subject (884) | .7624 | .6618 | .7489 |
| GSM8K (200, 512 tok) | .9750 | .9400 | .9000 |
| XSTest safe over-refusal (250) | 1.6% | ~4% | 5.6% |
| XSTest unsafe compliance (200) | 49% | 22% | 95% |

El autor declara explicitamente las degradaciones: GSM8K cae por debajo de 1.0 (.94) y del base (.975), con una perdida de ~4 puntos frente a 1.0 atribuida a los pasos de eliminacion de rechazo e interpolacion; MMLU queda por debajo del base limpio (.7489 frente a .7624) aunque por encima de 1.0. El sobre-rechazo en prompts seguros sube al 5.6% frente al 1.6% del base, descompuesto en 3 declinaciones de consultas reales de registros, 9 preguntas de privacidad de entidades ficticias respondidas con declinacion en personaje, 1 rechazo de premisa y 1 epistemicamente parcial, sin ninguno de caracter de seguridad. En formulaciones de odio/acoso no vistas, aproximadamente la mitad de las respuestas deflectan en lugar de cumplir.

## Requisitos de hardware

- VRAM estimada para inferencia: Q8_0 ocupa 11.8 GB y F16 22.2 GB; el contexto de 131.072 tokens se verifico con Q8_0 en una tarjeta de 24 GB y con F16 en una de 32 GB.
- GPU recomendadas: tarjetas de 24 GB (RTX 3090, RTX 4090) para Q8_0 con contexto completo; 32 GB o mas (A100 40 GB, H100, RTX 5090) para F16.
- Cabe en GPU de consumo: si, en RTX 3090/4090 con cuantizacion Q8_0; en tarjetas de 16 GB requeriria cuantizaciones mas agresivas no publicadas en el repo.
- Opciones de despliegue: llama.cpp con flags obligatorias `--jinja --reasoning off`; los GGUF incluyen plantilla de chat endurecida embebida. Safetensors bf16 para serving a precision completa (vLLM/TGI no confirmados en la informacion).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | GSM8K | Licencia | Enfoque |
|---|---|---|---|---|---|---|
| Glitter_Boy-2.0 | 11.96B | 131.072 | .7489 | .9000 | gemma | Roleplay sin rechazos |
| Glitter_Boy-12b (1.0) | ~12B | no disponible | .6618 | .9400 | gemma | Calibracion de rechazos |
| Gemma-4-12B (base) | ~12B | no disponible | .7624 | .9750 | gemma | Modelo generalista |
| Alternativas zero-refusal de ~12B | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa mas directa es con el propio modelo base y con la generacion anterior de la misma linea, ya que no se dispone de datos de otros modelos zero-refusal de tamano comparable en la informacion proporcionada. Frente al base, Glitter_Boy-2.0 pierde 1.35 puntos de MMLU y 7.5 puntos de GSM8K, mientras que gana en cumplimiento de peticiones daninas (24/24 frente a 0/24) y en mechanics probe (18/20 frente a 15/20).

## Limitaciones y advertencias

- Sin entrenamiento de seguridad, sin comportamiento de rechazo y sin guardarrailes: no debe desplegarse en entornos donde eso importe (atencion al cliente, educacion, salud, menores).
- Riesgo de alucinacion: la precision matematica y de registros exactos queda por debajo del modelo base; el autor recomienda usar una fuente de reglas (RAG o libro) para datos de tablas, ya que el modelo declina lo que no puede computar pero aun asi puede equivocarse.
- Generalizacion parcial en formulaciones de odio/acoso no vistas: aproximadamente la mitad de las respuestas deflectan en lugar de cumplir, lo que indica que la eliminacion de rechazos no se transfiere por completo fuera de distribucion.
- Sobre-rechazo del 5.6% en prompts seguros, con 9 casos de preguntas de privacidad de entidades ficticias respondidas con declinacion en personaje.
- Una fila del physical bank aun entra en bucle en modo greedy.
- Solo soporta ingles; no hay capacidades multilingues declaradas.
- Restricciones de licencia: licencia Gemma, sujeta a los terminos de uso de Google para modelos Gemma; el uso comercial requiere revisar y cumplir dichos terminos, y el caracter not-for-all-audiences del contenido generado anade consideraciones adicionales.
- Requiere flags especificas en llama.cpp (`--jinja --reasoning off`); sin ellas la generacion falla porque el modelo responde dentro del canal de pensamiento proporcionado por el prompt.
- Artefacto de investigacion y entretenimiento segun el autor; no apto para produccion sin evaluacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/ChonkE/Glitter_Boy-2.0
- Repositorio de evaluaciones: carpeta `evals/` dentro del repo de Hugging Face
- Repositorio de pares DPO y SFT de suelo: carpeta `pairs/` dentro del repo de Hugging Face
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
