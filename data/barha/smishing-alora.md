# barha/smishing-alora

## Resumen

`barha/smishing-alora` es un adaptador aLoRA (activated LoRA) sobre `ibm-granite/granite-4.1-8b`, entrenado por el usuario barha para clasificar mensajes SMS como smishing (phishing por SMS) a partir unicamente del texto del mensaje, sin abrir los enlaces que contenga. El adaptador se publica bajo licencia Apache-2.0 en la libreria `peft` y ocupa 0,4 GB en el repositorio.

El adaptador responde con un JSON booleano (`{"smishing": true}` o `{"smishing": false}`) y utiliza el mismo formato de turno que la capa de texto de Granite Switch for Security: el turno de usuario es `Text message:` seguido del texto en la linea siguiente. La invocacion se activa mediante el encabezado del asistente, con `alora_invocation_tokens` [100264, 78191, 100265].

Es relevante porque el repositorio incluye el adaptador `with_uci_ham`, entrenado con datos sinteticos y con el corpus UCI SMS Spam Collection, y la model card reporta mejoras sustanciales frente al modelo base invocado con el criterio de la capa de texto: 0,9763 de accuracy en el conjunto de test de 1.899 mensajes frente a 0,9573 del base, con una reduccion de falsos negativos de 70 a 30.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adapter aLoRA sobre transformer (base `ibm-granite/granite-4.1-8b`) |
| Parametros totales | No disponible para el adaptador; el modelo base es de 8B (rango 32, alpha 64 en q, k, v, o, gate, up y down_proj) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el corpus de entrenamiento es en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria `peft`, tamano del repo 0,4 GB) |

## Arquitectura y entrenamiento

El adaptador aplica aLoRA (activated LoRA) con rango 32 y alpha 64 sobre las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj` del modelo base `ibm-granite/granite-4.1-8b` en la revision `1504002f650e656a0a3789d99574df12e3e94ed0`. La activacion se produce al llegar al encabezado del asistente, mediante los tokens de invocacion [100264, 78191, 100265].

El entrenamiento se realizo durante una epoca con lotes de 16 y calculo de la perdida unicamente sobre la respuesta. Los datos combinan mensajes SMS escritos a partir de plantillas (atrayentes y mensajes ordinarios con las mismas marcas en ambos lados) y el corpus UCI SMS Spam Collection (Almeida e Hidalgo, CC BY 4.0). Se excluyo cualquier mensaje identico o que compartiera la mitad de sus 4-gramos de palabras con mensajes del conjunto limpio del benchmark de smishing (arXiv 2612.15995). El adaptador `with_uci_ham`: 5.158 mensajes entrenados, 323 actualizaciones y 7,5 minutos de entrenamiento; el adaptador `written`: 3.428 mensajes, 215 actualizaciones y 5,4 minutos.

## Capacidades

- Clasificacion binaria de mensajes SMS como smishing o no smishing a partir del texto, sin abrir enlaces.
- Salida estructurada en JSON con la clave booleana `smishing`.
- Encaje con el formato de turno de la capa de texto de Granite Switch for Security (`Text message:` seguido del texto), de modo que el modelo juzga el mensaje en un unico prefill dentro de ese flujo.
- Invocacion condicionada por los tokens de encabezado del asistente propios de aLoRA.
- Capacidades de generacion, razonamiento o tool calling del modelo base: no documentadas para este adaptador en la informacion disponible.

## Casos de uso

- Filtrado de SMS entrantes en una pasarela de mensajeria: el adaptador clasifica cada mensaje con una salida JSON booleana en un unico prefill, lo que permite anadir etiquetas de riesgo a nivel de mensaje antes de que el usuario lo vea.
- Integracion en Granite Switch for Security: al compartir formato de turno con la capa de texto, el adaptador puede sustituir o reforzar el criterio de juicio de la capa de texto para mensajes SMS.
- Modulo de puntuacion en pipelines de seguridad: la salida `{"smishing": true}` puede alimentar colas de revision, alertas o bloqueos automatizados en sistemas de deteccion de fraude por SMS.
- Ajuste de alto recall en entornos con coste alto de falsos negativos: el adaptador `with_uci_ham` reduce los falsos negativos de 70 a 30 sobre el test de 1.899 mensajes respecto al base, con 15 falsos positivos.
- Evaluacion de una arquitectura aLoRA aplicada a seguridad: la model card documenta la doble evaluacion (dev 211 mensajes, test 1.899) y los hiperparametros, lo que facilita la reproduccion del experimento.
- Despliegue ligero sobre el modelo base: al ocupar 0,4 GB el adaptador, se puede cargar sobre `ibm-granite/granite-4.1-8b` con PEFT sin duplicar los pesos completos en cada despliegue.

## Benchmarks y rendimiento

Resultados reportados en la model card (umbral 0,5; conjunto dev de 211 mensajes, test de 1.899 mensajes; comparacion frente al modelo base invocado con el criterio de la capa de texto):

| Conjunto | Accuracy | TP | FP | FN |
|---|---|---|---|---|
| `with_uci_ham` - dev | 0,9953 | 114 | 1 | 0 |
| `with_uci_ham` - test | 0,9763 | 911 | 15 | 30 |
| `written` - dev | 0,8578 | 114 | 30 | 0 |
| `written` - test | 0,8447 | 920 | 274 | 21 |
| Base - dev | 0,9668 | 109 | 2 | 5 |
| Base - test | 0,9573 | 871 | 11 | 70 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el adaptador pesa 0,4 GB y se aplica sobre un modelo base de 8B.
- GPU recomendadas: no disponibles en la informacion proporcionada; el modelo base de 8B sugiere GPUs con 16 GB o mas de VRAM en precision media y cuantizacion, dato no confirmado en la model card.
- Encaje en GPU consumer: no disponible.
- Opciones de despliegue: carga via libreria `peft` sobre `ibm-granite/granite-4.1-8b`; no se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles; si se reportan tiempos de entrenamiento (5,4 y 7,5 minutos) pero no de inferencia.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria; el unico punto de comparacion documentado es el propio modelo base `ibm-granite/granite-4.1-8b` con el criterio de la capa de texto (accuracy 0,9573 en test frente a 0,9763 del adaptador `with_uci_ham`).

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; los datos sinteticos con marcas duplicadas en ambas clases pueden no reflejar el sesgo de marcas del trafico real.
- Riesgo de alucinacion: el adaptador clasifica sin abrir enlaces, por lo que su juicio depende exclusivamente del texto; mensajes con enlaces cortos o ambiguos pueden generar errores.
- Idioma: el corpus de entrenamiento es en ingles; el soporte multilingue no esta documentado y los autores no declaran los idiomas soportados.
- Contexto: no se documenta la longitud de contexto del adaptador ni del modelo base.
- Restricciones de licencia: Apache-2.0 para el adaptador; debe verificarse la licencia del modelo base `ibm-granite/granite-4.1-8b` en su propio repositorio.
- Caveats de produccion: los resultados son sobre un benchmark propio (conjunto limpio de arXiv 2612.15995) con umbral fijo 0,5, sin curva ROC, calibracion ni evaluacion en trafico real; el adaptador `written` presenta 274 falsos positivos en test, por lo que no se recomienda su uso sin el conjunto UCI SMS Spam.
- Advertencia tecnica: la invocacion depende de los `alora_invocation_tokens` [100264, 78191, 100265] y del formato de turno `Text message:`; alterar esa plantilla invalida el comportamiento esperado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/barha/smishing-alora
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-8b
- Benchmark de smishing citado en la model card: arXiv 2612.15995
- Corpus UCI SMS Spam Collection (Almeida e Hidalgo, CC BY 4.0): no disponible como enlace en la informacion proporcionada
