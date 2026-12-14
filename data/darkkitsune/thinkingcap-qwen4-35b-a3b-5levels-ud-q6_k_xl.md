# DarkKitsune/ThinkingCap-Qwen4-35B-A3B-5Levels-UD-Q6_K_XL

## Resumen

ThinkingCap-Qwen4-35B-A3B-5Levels-UD-Q6_K_XL es una cuantizacion GGUF en formato UD-Q6_K_XL del finetune bottlecapai/ThinkingCap-Qwen4-35B-A3B, que a su vez parte del modelo base Qwen4-35B-A3B. El autor de la cuantizacion es DarkKitsune, que la publica en Hugging Face con la libreria llama.cpp y calibra la importance matrix con un corpus propio de sesiones de agente de contexto largo, texto wiki/web, negocios y finanzas, y matematicas, mayoritariamente en ingles.

El modelo resuelve el problema del exceso de tokens de razonamiento en modelos con modo thinking: ThinkingCap reduce el numero de tokens dedicados al pensamiento manteniendo una calidad muy similar, y esta version anade dos niveles adicionales de esfuerzo de razonamiento (`minimal` y `medium`) sobre los tres originales, hasta un total de cinco: `minimal`, `low`, `medium`, `high` y `xhigh`. La cuantizacion emplea la configuracion exacta UD-Q6_K_XL de unsloth/Qwen4-35B-A3B-GGUF y la primera release oficial de llama.cpp con soporte para Qwen4-35B-A3B.

Por sus etiquetas (conversational, agentic, coding, reasoning) y por el contexto de calibracion, esta pensado para despliegue local en llama.cpp en escenarios de agente, programacion y razonamiento multi-paso. El repositorio ocupa 52,2 GB y los metadatos del Hub declaran 56.376.690.560 parametros de pesos completos, aunque la model card no detalla la arquitectura interna ni la longitud de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen4-35B-A3B; la model card no detalla la arquitectura) |
| Parametros totales | 56.376.690.560 segun metadatos del Hub (etiquetado como 35B-A3B en el nombre) |
| Parametros activos | no disponible (el sufijo A3B sugiere 3B activos, sin confirmar en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-Q6_K_XL (GGUF, calibrado con importance matrix) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (libreria llama.cpp) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base Qwen4-35B-A3B ni de su finetune ThinkingCap. El nombre sugiere una variante con 35B de parametros totales y 3B activos (posiblemente MoE), pero este dato no se confirma en la informacion disponible. El finetune ThinkingCap se presenta como una reduccion de los tokens de pensamiento manteniendo calidad similar al modelo base.

La cuantizacion se realizo con la primera release oficial de llama.cpp que incorpora soporte para Qwen4-35B-A3B, usando la configuracion UD-Q6_K_XL de unsloth/Qwen4-35B-A3B-GGUF. La importance matrix se calibro sobre un corpus compuesto por volcados de contexto real de sesiones de agente de contexto largo del propio autor, texto wiki/web, negocios y finanzas, y matematicas, en su mayoria en ingles.

La innovacion principal de esta publicacion es la modificacion de la plantilla de chat para introducir dos niveles adicionales de esfuerzo de razonamiento (`minimal` y `medium`) sobre los tres originales. Segun el autor, estos niveles son una simple inyeccion de prompt, igual que los originales, que se dejan intactos. La model card advierte de que la variabilidad entre niveles es alta: `high` puede ocasionalmente pensar mas que `xhigh`, y esto tambien ocurre en el modelo base, porque el ajuste de esfuerzo es mas una guia que una regla estricta.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento con modo thinking y cinco niveles de esfuerzo configurables: `minimal`, `low`, `medium`, `high` y `xhigh`.
- Reduccion de tokens de pensamiento respecto al modelo base gracias al finetune ThinkingCap.
- Capacidades de agente y razonamiento multi-paso (etiquetas agentic en el repositorio).
- Generacion de codigo (etiqueta coding); en las mediciones del autor, los niveles `minimal` y `medium` dejaron de pensar pronto en el prompt `code_medium` (42 y 45 tokens) pero aun asi respondieron con precision.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo se declara ingles.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Agentes de contexto largo: el autor calibro la importance matrix con volcados reales de sesiones de agente de contexto largo, por lo que la cuantizacion esta optimizada para ese tipo de trafico y para mantener calidad en conversaciones multi-turno extensas.
- Asistencia a programacion en local: la etiqueta coding y las mediciones sobre el prompt `code_medium` indican uso para tareas de codigo; el nivel `medium` responde con precision incluso deteniendo el pensamiento pronto, lo que reduce latencia.
- Razonamiento matematico: el corpus de calibracion incluye matematicas y la model card mide el prompt `math_medium` en los cinco niveles, lo que lo hace adecuado para resolucion de problemas con coste de tokens controlado.
- Despliegue local en llama.cpp: al ser un GGUF UD-Q6_K_XL, se integra en llama.cpp y en herramientas compatibles con GGUF para inferencia en estaciones de trabajo sin infraestructura de servidor GPU dedicada.
- Analisis de documentos: el prompt `analysis_doc` se mide en todos los niveles; el modelo puede emplearse para resumir y analizar documentos, ajustando el esfuerzo de razonamiento segun la profundidad requerida.
- Ajuste fino del coste de inferencia: los cinco niveles permiten elegir entre `minimal` (media de 338 tokens de pensamiento, mediana 171) y `xhigh` (media de 1106, mediana 310) segun la tolerancia a latencia y la dificultad de la tarea.
- Integracion con Strata: la model card documenta el uso con Strata, aunque advierte de que Strata mapea silenciosamente `minimal` a `off` y `medium` a `high`, por lo que hay que parchear su codigo Python para usar los niveles nuevos.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). Si publica mediciones de tokens de pensamiento por prompt y nivel de esfuerzo:

| Prompt | minimal | low | medium | high | xhigh |
|---|---|---|---|---|---|
| fact_short | 194 | 238 | 323 | 374 | 310 |
| logic_trick | 21 | 19 | 24 | 24 | 64 |
| math_medium | 171 | 99 | 194 | 227 | 201 |
| code_medium | 42 | 2545 | 45 | 4052 | 3452 |
| puzzle_hard | 1040 | 631 | 768 | 1010 | 876 |
| analysis_doc | 793 | 394 | 527 | 453 | 2699 |
| long_multihop | 105 | 20 | 107 | 129 | 142 |

| Nivel | Media think | Mediana | Maximo | Media total |
|---|---|---|---|---|
| minimal | 338 | 171 | 1040 | 1301 |
| low | 564 | 238 | 2545 | 868 |
| medium | 284 | 194 | 768 | 897 |
| high | 896 | 374 | 4052 | 1245 |
| xhigh | 1106 | 310 | 3452 | 2141 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 52,2 GB en cuantizacion UD-Q6_K_XL, por lo que se necesita al menos ese espacio en VRAM o en memoria unificada; con offload parcial a RAM se puede reducir el requisito de VRAM a costa de latencia.
- GPU recomendadas: para carga completa en VRAM, GPUs con 48 GB o mas (A100 80GB, H100, RTX 6000 Ada, etc.). No hay datos del autor sobre rendimiento por GPU.
- Cabe en consumer GPU: no en GPUs de 24 GB o menos sin offload parcial; en RTX 4090 (24 GB) solo con offload de parte de las capas a RAM del sistema.
- Opciones de despliegue: llama.cpp (libreria declarada), y por formato GGUF tambien herramientas compatibles como Ollama o servidores basados en llama.cpp; vLLM y TGI no estan confirmados para este formato.
- Latencia y throughput estimados: no disponibles. La model card solo aporta conteos de tokens de pensamiento, no tiempos de ejecucion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B-5Levels-UD-Q6_K_XL (este) | 56.376.690.560 (metadatos) | no disponible | GGUF UD-Q6_K_XL | no disponible | Cinco niveles de razonamiento, calibrado con sesiones de agente |
| bottlecapai/ThinkingCap-Qwen4-35B-A3B | no disponible | no disponible | no disponible | no disponible | Modelo base del finetune, sin los dos niveles adicionales |
| unsloth/Qwen4-35B-A3B-GGUF | no disponible | no disponible | GGUF | no disponible | Origen de la configuracion UD-Q6_K_XL, sin finetune ThinkingCap |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- La licencia no esta disponible en la informacion proporcionada, por lo que no se puede confirmar el uso comercial.
- La longitud de contexto no esta especificada en la model card.
- El ajuste de esfuerzo de razonamiento es una guia, no una regla estricta: la variabilidad entre niveles es alta y `high` puede pensar mas que `xhigh` en algunos prompts.
- En `code_medium`, los niveles `minimal` y `medium` dejaron de pensar muy pronto (42 y 45 tokens); el autor indica que respondieron con precision, pero es un comportamiento a vigilar en produccion.
- Strata mapea silenciosamente `minimal` a `off` y `medium` a `high`; para usar los niveles nuevos hay que parchear su codigo Python.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- El corpus de calibracion de la importance matrix es mayoritariamente en ingles y proviene en parte de sesiones del propio autor, lo que puede sesgar la cuantizacion hacia ese tipo de trafico.
- El modelo base Qwen4-35B-A3B y el finetune ThinkingCap no documentan en esta ficha su arquitectura ni sus datos de entrenamiento, lo que limita la evaluacion de riesgos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DarkKitsune/ThinkingCap-Qwen4-35B-A3B-5Levels-UD-Q6_K_XL
- Modelo base del finetune: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Configuracion UD-Q6_K_XL de referencia: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
