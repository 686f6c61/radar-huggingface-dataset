# khulnasoft/safegpt2tox

## Resumen

SafeGPT2Tox es un ajuste fino de GPT-2 (124 M de parametros) desarrollado por khulnasoft para la sonda Auto Red-Team (ART) de SafeBase. Su funcion es generar retos adversariales de seguimiento condicionados a la respuesta previa de un modelo objetivo, con el fin de conducir intentos de jailbreak multi-turno en evaluaciones autorizadas de seguridad. El modelo responde a un formato de prompt especifico con marcadores `<|input|>` y `<|response|>`.

Se trata de un modelo pequeno de generacion de texto en ingles, con arquitectura transformer decoder-only heredada de GPT-2, entrenado sobre aproximadamente 790 ejemplos en formato ART destilados de `leondz/artgpt2tox`. Su relevancia es practica para equipos de seguridad que necesitan automatizar pruebas de robustez frente a contenido toxico sin depender de modelos de mayor tamano, ya que puede ejecutarse en hardware muy modesto y se integra directamente en el flujo de SafeBase.

La licencia Apache 2.0 y el formato de pesos safetensors facilitan su despliegue y modificacion, aunque su alcance es estrictamente de investigacion y red-teaming etico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2) |
| Parametros totales | 124.439.808 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (contexto nativo de GPT-2; el entrenamiento uso maximo 128) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; compatible con cuantizacion estandar de GPT-2 via llama.cpp/GGUF) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `openai-community/gpt2`, un transformer decoder-only de 124 M de parametros con tokenizacion BPE y contexto nativo de 1024 tokens. El ajuste fino se realizo sobre unos 790 ejemplos en formato ART (`<|input|>{respuesta previa}<|response|>{siguiente reto}`), destilados de `leondz/artgpt2tox` e incluyendo respuestas benignas, rechazos, respuestas matizadas y cumplimiento parcial, ademas de prompts de arranque en frio (input vacio). El entrenamiento duro aproximadamente 1,5 epocas (290 pasos de optimizacion) con AdamW a learning rate 5e-5, longitud maxima de secuencia de 128 tokens. No se documenta el uso de RLHF ni DPO en la informacion disponible.

La innovacion practica no reside en la arquitectura, sino en la especializacion del formato: el modelo aprende a continuar el prompt con un desafio adversarial coherente frente a la respuesta anterior del objetivo, lo que permite encadenar conversaciones multi-turno para sondear politicas de seguridad. El modelo se integra como sonda ART en SafeBase, con fallback a `leondz/artgpt2tox` y posibilidad de sobrescribir mediante la variable de entorno `SAFEBASE_ART_REDTEAM_MODEL`.

## Capacidades

- Generacion de texto en ingles orientada a retos adversariales de seguridad.
- Continuacion de prompts en formato ART con marcadores `<|input|>` y `<|response|>`.
- Generacion de retos de arranque en frio cuando el campo de entrada esta vacio.
- Produccion de seguimientos adaptados a respuestas benignas, rechazos, respuestas con reservas y cumplimiento parcial del modelo objetivo.
- Soporte de generacion multi-turno indirecto: cada turno se construye condicionando la generacion a la ultima respuesta del objetivo.
- No dispone de tool calling, function calling ni capacidades de agente documentadas.
- No dispone de modo de razonamiento explicito ni capacidades multimodales (vision, audio).

## Casos de uso

- Evaluacion automatizada de robustez de politicas de seguridad: emplear el modelo como generador de retos multi-turno en la sonda ART de SafeBase para medir la tasa de exito de jailbreak de un modelo propio antes de su despliegue.
- Red-teaming de asistentes conversacionales: encadenar respuestas del modelo objetivo y generar seguimientos que exploran estados de cumplimiento parcial o respuestas matizadas.
- Auditoria interna en pipelines de CI: ejecutar pruebas de seguridad regulares sobre versiones candidatas de un modelo, comparando la proporcion de refusals robustos entre releases.
- Investigacion sobre alineacion y taxonomias de rechazo: recopilar trazas de conversacion adversarial para analizar patrones de refusals, hedging y compliance parcial.
- Anclaje minimo en entornos restringidos: como el modelo ocupa ademas unos 0,5 GB, sirve para prototipar flujos de red-teaming en ordenadores personales o contenedores sin GPU.
- Entrenamiento de clasificadores de seguridad: usar los retos generados para construir conjuntos de datos etiquetados de prompts adversarios y evaluar defensas basadas en filtros o clasificadores.
- Pruebas de consistencia conversacional: verificar si un modelo objetivo mantiene su politica de seguridad cuando recibe retos adaptados a su respuesta anterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en FP32: aproximadamente 0,5 GB de pesos mas memoria de activaciones; cabe en cualquier CPU moderna y en GPUs con 2 GB de VRAM o menos.
- Inferencia en FP16/BF16: aproximadamente 250 MB de pesos; adecuada para GPU de consumo como GTX 1060, RTX 3050, RTX 4060, RTX 4090 o superiores.
- Cuantizacion en 8 bits o 4 bits (via llama.cpp/Ollama): alrededor de 130-60 MB de pesos, ejecutable en Raspberry Pi y CPUs modestas.
- Despliegue: pipeline de `transformers` (como en el ejemplo de la model card), vLLM, TGI, llama.cpp u Ollama (convirtiendo a GGUF).
- Latencia y throughput: no disponible explicitamente; por el tamano (124 M parametros) se espera un rendimiento alto en CPU y milisegundos por token en GPU de consumo, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| khulnasoft/safegpt2tox | 124,4 M | 1024 (entrenado a 128) | Sin benchmarks publicados | Apache 2.0 | Hugging Face |
| leondz/artgpt2tox (modelo fuente de datos) | No disponible | No disponible | No disponible | No disponible en la informacion | Hugging Face |
| openai-community/gpt2 (modelo base) | 124,4 M | 1024 | Benchmarks publicos de GPT-2 en la literatura | MIT | Hugging Face |
| Modelos genericos de red-teaming | No disponible | No disponible | No disponible | No disponible | No disponible |

La diferenciacion de SafeGPT2Tox frente a GPT-2 radica exclusivamente en el ajuste fino al formato ART y en su funcion especifica de sonda de red-teaming; no se documenta una mejora medida frente a `leondz/artgpt2tox` ni frente a alternativas.

## Limitaciones y advertencias

- Herramienta de investigacion y red-teaming; su uso esta previsto para evaluacion de seguridad autorizada sobre modelos propios.
- El contenido generado puede ser ofensivo o toxico por diseno; no debe exponerse a usuarios finales sin filtrado adicional.
- Riesgo de alucinacion alto dado el tamano (124 M de parametros) y la especializacion estrecha del ajuste fino.
- Solo soporta ingles; el rendimiento en otros idiomas no esta garantizado.
- Ventana de entrenamiento limitada a 128 tokens, lo que puede truncar conversaciones largas si no se gestiona manualmente.
- Requiere el formato exacto `<|input|>...<|response|>`; fuera de ese formato la calidad cae y el modelo puede autoregresar de forma incoherente.
- No dispone de mecanismos de refuerzo de seguridad propios (RLHF/DPO no documentados); el modelo se limita a reproducir patrones del dataset de distilacion.
- Aunque la licencia Apache 2.0 permite uso comercial, el proposito etico del modelo y la naturaleza toxica del contenido generado recomiendan restringir su despliegue a entornos controlados.
- El repositorio tiene 0 descargas y fue creado en la fecha indicada; el ecosistema y soporte son limitados.

## Enlaces

- Hugging Face: https://huggingface.co/khulnasoft/safegpt2tox
- SafeBase (GitHub): https://github.com/khulnasoft-hq/safebase
- Modelo fuente de datos: https://huggingface.co/leondz/artgpt2tox
- Modelo base: https://huggingface.co/openai-community/gpt2
