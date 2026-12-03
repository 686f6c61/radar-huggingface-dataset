# DevGwardo/minicpm5-1b-toolcall

## Resumen

MiniCPM5-1B ToolCall es un adaptador LoRA publicado por DevGwardo sobre el modelo base openbmb/MiniCPM5-1B, un transformer de aproximadamente 1.000 millones de parametros. El adaptador no ensena el formato de tool calling desde cero, sino que corrige y mejora la precision de las llamadas a funciones del modelo base, que ya soporta un esquema XML de invocacion de herramientas. El problema que aborda es concreto: el modelo base genera llamadas a funciones con una tasa de acierto exacto muy baja (0,240) y tiende a sobreinvocar herramientas, mientras que el adaptador eleva esa tasa hasta 0,718 en un benchmark held-out reproducible.

El adaptador se entrena con perdida solo sobre los tokens de completacion (completion-only loss) y se distribuye como pesos PEFT (safetensors) de aproximadamente 0,1 GB, lo que lo hace muy ligero de almacenar y de cargar sobre el modelo base. Su relevancia actual radica en que demuestra que un ajuste fino pequeno y barato (LoRA r=16 sobre todas las capas lineales, 2 epocas) puede transformar el comportamiento de tool calling de un modelo de 1B, un tamano que cabe en GPU de consumo y es apto para despliegues en el borde o en entornos con recursos limitados.

La ficha se centra en el adaptador y en su modelo base, ya que la informacion disponible sobre el modelo base es limitada y la model card del adaptador no detalla la arquitectura interna ni el entrenamiento original de MiniCPM5-1B. Los datos de rendimiento proceden exclusivamente de la model card del autor y de la evaluacion held-out que alli se documenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer MiniCPM5-1B; arquitectura interna del base no detallada en la informacion disponible |
| Parametros totales | Modelo base de aproximadamente 1B; el adaptador LoRA no declara su numero de parametros (repo de 0,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (el adaptador se usa en bfloat16 segun el ejemplo de uso) |
| Idiomas soportados | Ingles (declarado); datos de origen en ingles y chino segun limitaciones del autor |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado sobre todas las capas lineales del modelo base openbmb/MiniCPM5-1B, entrenado durante 2 epocas con una longitud maxima de 1.024 tokens y con perdida calculada unicamente sobre los tokens de completacion. El modelo base ya implementa un esquema de tool calling basado en etiquetas XML (`<function>`, `<param>`), que se conservan como tokens especiales y deben mantenerse en el texto decodificado; el adaptador no introduce un formato nuevo, sino que ajusta la probabilidad de emitir llamadas correctas y de abstenerse cuando no procede.

Los datos de entrenamiento provienen del dataset DevGwardo/toolcall-mini, derivado de Team-ACE/ToolACE (Apache-2.0), y se componen de 6.500 ejemplos de llamada de un solo turno, 1.100 ejemplos de abstencion y 590 bucles multiturno seguros respecto al conjunto de evaluacion. Las filas de test se reservan antes del entrenamiento y el autor publica `predictions.jsonl` con las generaciones crudas usadas en las tablas. No se documenta en la informacion disponible el uso de RLHF o DPO, ni innovaciones de decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles con soporte de plantilla de chat (`apply_chat_template`).
- Tool calling / function calling en formato XML con tokens especiales `<function>` y `<param>`.
- Decision de abstencion: responder sin invocar herramienta cuando no es necesaria.
- Bucles multiturno de una ida y vuelta: llamada, resultado de herramienta y respuesta de seguimiento.
- Razonamiento multi-paso limitado al patron de un unico round trip por conversacion (segun limitaciones del autor).
- Capacidades multilingues limitadas al ingles declarado; datos de origen en ingles y chino.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (thinking mode).

## Casos de uso

- Asistentes de atencion al cliente con integracion de herramientas: el adaptador permite que un modelo de 1B emita llamadas correctas a funciones como consulta de pedidos o estado de envio, con una tasa de acierto exacto de 0,718 en el benchmark del autor, adecuado para entornos de bajo coste.
- Agentes de consulta de datos meteorologicos o de calendario: el ejemplo de la model card (consulta del tiempo en Paris en celsius) ilustra el patron tipico de extraccion de parametros tipados con `enum` y campos requeridos.
- Pipelines de automatizacion con function calling en produccion ligera: al ser un adaptador de 0,1 GB sobre un base de 1B, puede desplegarse en GPUs de consumo o en el borde para tareas de enrutamiento de herramientas.
- Prototipado rapido de agentes multiturno: el modelo gestiona el ciclo llamada, resultado y respuesta de seguimiento con una decision llamada-versus-respuesta de 0,980 en el benchmark, util para demos y pruebas de concepto.
- Filtrado y abstención en asistentes: el adaptador incorpora ejemplos de abstencion, aunque con una precision de 0,720 y una tasa de falsos positivos de 0,280, por lo que es mas adecuado en escenarios donde una llamada erronea no sea critica.
- Investigacion sobre ajuste fino eficiente: sirve como caso reproducible de como un LoRA r=16 con 2 epocas y completion-only loss mejora el tool calling de un modelo pequeno, con dataset y predicciones publicados.
- Evaluacion comparativa de esquemas XML de tool calling: util para estudiar el comportamiento de formatos basados en etiquetas frente a JSON en modelos de menos de 2B.

## Benchmarks y rendimiento

Evaluacion con decodificacion greedy sobre una particion held-out de 500 ejemplos (400 llamadas y 100 de abstencion), segun la model card del autor:

| Metrica | Base | + LoRA |
|---|---|---|
| exact_call_rate | 0,240 | 0,718 |
| name_accuracy | 0,242 | 0,850 |
| parse_rate | 0,244 | 0,986 |
| abstention_accuracy | 0,990 | 0,720 |
| false_positive_rate | 0,010 | 0,280 |

Bucles multiturno (100 bucles held-out, decodificacion greedy, prompts identicos para ambos modelos):

| Etapa | Base | + LoRA |
|---|---|---|
| Stage 1: primera llamada exacta | 0,050 | 0,850 |
| Stage 2: decision llamada-versus-respuesta | 0,580 | 0,980 |
| Stage 2: segunda llamada exacta | 0,023 | 0,558 |
| Stage 2: respuesta no vacia | 1,000 | 1,000 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: un modelo de aproximadamente 1B en bfloat16 requiere del orden de 2 GB de pesos, mas overhead de activaciones y cache KV; el adaptador anade unos 0,1 GB. La cifra exacta no esta disponible en la informacion proporcionada.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM es suficiente en la practica para un modelo de 1B en bfloat16; A100 y H100 son sobredimensionadas para este tamano.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares, aunque la cifra concreta de VRAM no esta documentada.
- Opciones de despliegue: el ejemplo oficial usa transformers con PEFT (`PeftModel.from_pretrained`) y `device_map="auto"`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DevGwardo/minicpm5-1b-toolcall | Base ~1B + LoRA | No disponible | Tool calling XML, abstencion, multiturno | Apache-2.0 | Hugging Face (51 descargas) |
| openbmb/MiniCPM5-1B (base) | ~1B | No disponible | Tool calling XML nativo | No disponible en la informacion | Hugging Face |
| Alternativas de tool calling de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos con otros adaptadores o modelos de tool calling de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Solo se entrena con un round trip de herramienta por conversacion; las cadenas mas largas no estan probadas.
- Los datos de origen son en ingles y chino, y los valores de argumentos se normalizan en lugar de copiarse literalmente, lo que puede degradar la fidelidad en extracciones estrictas.
- La evaluacion se hizo solo con decodificacion greedy; no hay barrido de muestreo ni de temperatura.
- El adaptador empeora la abstencion respecto al base: baja de 0,990 a 0,720 y la tasa de falsos positivos sube de 0,010 a 0,280, por lo que puede inventar llamadas donde no procede.
- Riesgo de alucinacion en nombres de funciones y valores de argumentos, mitigado parcialmente por la `name_accuracy` de 0,850 pero no eliminado.
- La segunda llamada exacta en bucles multiturno es solo 0,558, lo que limita su uso en cadenas de herramientas encadenadas.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y el dataset de origen deben verificarse por separado; la licencia del base no se detalla en la informacion disponible.
- El modelo declara solo ingles; el soporte real de otros idiomas no esta verificado.
- Es un adaptador, no un modelo autonomo: requiere cargar el base openbmb/MiniCPM5-1B y la libreria PEFT.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/DevGwardo/minicpm5-1b-toolcall
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
- Dataset de entrenamiento: https://huggingface.co/datasets/DevGwardo/toolcall-mini
- Dataset de origen ToolACE: https://huggingface.co/datasets/Team-ACE/ToolACE
