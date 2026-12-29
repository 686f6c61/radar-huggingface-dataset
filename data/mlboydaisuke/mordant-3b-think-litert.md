# mlboydaisuke/Mordant-3B-Think-LiteRT

## Resumen

Mordant-3B-Think-LiteRT es la conversion on-device del modelo Kezmark/Mordant-3B-Think a un paquete `.litertlm` para el runtime LiteRT-LM de Google AI Edge. El modelo original es un ajuste fino completo (full fine-tune) de ibm-granite/granite-4.1-3b especializado en la composicion de prompts para generacion de imagenes mediante IA, con razonamiento en cadena de pensamiento (chain-of-thought). El repositorio lo publica mlboydaisuke y el credito del modelo original corresponde a su autor.

Con 3.000 millones de parametros cuantizados en int8 dinamico (3,76 GB), el paquete esta pensado para ejecutarse en telefonos y equipos de escritorio sin GPU dedicada de datacenter. El valor practico reside en que permite generar prompts de imagen razonados completamente en el dispositivo, sin enviar datos a la nube.

La relevancia actual estriba en la combinacion de un modelo de 3B con modo de razonamiento y un runtime movil (LiteRT-LM, requerido en version 0.16 o superior), que alcanza 71,9 tokens/s de decodificacion en GPU en un Apple M4 Max segun las mediciones del autor. El paquete incluye la plantilla de chat original con etiquetas think integradas y una comprobacion de calidad de 8/8 respuestas correctas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de ibm-granite/granite-4.1-3b) |
| Parametros totales | 3.000 millones (3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 dinamico en capas lineales y en la tabla de embeddings |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | .litertlm (bundle de LiteRT-LM) |

## Arquitectura y entrenamiento

El modelo base es un full fine-tune de ibm-granite/granite-4.1-3b orientado a la composicion de prompts para generacion de imagenes, con razonamiento en cadena de pensamiento: la plantilla de chat abre el turno del asistente con etiquetas think y el modelo produce un bloque de razonamiento seguido de la respuesta final. El repositorio LiteRT no reentrena el modelo, solo lo empaqueta: la cuantizacion es int8 dinamico sobre lineales y embeddings, y la plantilla de chat del finetune se incrusta literalmente (1474 de 1474 bytes identicos al `chat_template.jinja` del checkpoint).

La conversion se realizo con la herramienta hf-to-litertlm el 25 de agosto de 2026, con un unico comando. Entre los ajustes de ingenieria destacan la eliminacion del token BOS espurio (esta familia declara bos igual a eos igual a `<|end_of_text|>`, y un BOS antepuesto por el motor provoca un bucle de vallas de codigo en salida greedy con el checkpoint bf16), la reduccion a 7 firmas (6 longitudes de prefill y decodificacion) porque las 11 completas provocan fallos en Metal init en iOS, y una verificacion de calidad de 8/8 respuestas correctas en 8 preguntas. No hay informacion sobre datos de entrenamiento, numero de tokens ni uso de RLHF/DPO.

## Capacidades

- Generacion de texto en ingles con razonamiento en cadena de pensamiento obligatorio (bloque think previo a la respuesta).
- Composicion de prompts para modelos de generacion de imagenes, su tarea principal.
- Uso en dispositivo: inferencia local en telefonos Android y equipos de escritorio mediante LiteRT-LM.
- Modo de razonamiento no desactivable: `ThinkingConfig(enable_thinking=False)` no tiene efecto segun el autor; es necesario configurar `thinking_token_budget`.
- Soporte de etiquetas de prompt de imagen (tag `image-prompt`).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni capacidades matematicas o de codigo fuera del razonamiento general.

## Casos de uso

- **Generacion de prompts en el movil**: una app Android puede embeber el motor LiteRT-LM y llamar al bundle para componer prompts de imagen a partir de una idea breve en lenguaje natural, sin conexion a red ni coste de API, gracias a los 3,76 GB del paquete int8.
- **Asistentes de creacion visual para usuarios finales**: el modo de razonamiento desglosa la peticion (sujeto, estilo, iluminacion, composicion) antes de escribir el prompt final, lo que produce descripciones mas detalladas que una instruccion directa.
- **Generacion offline de prompts publicitarios o de concept art**: el modelo puede ejecutarse en portatiles con CPU o GPU convencional mediante `litert-lm run`, lo que permite generar lotes de prompts en entornos aislados.
- **Integracion en hosts estilo Google AI Edge Gallery**: el bundle se carga directamente en apps que embeben el motor LiteRT-LM, sin necesidad de servidores intermedios.
- **Procesamiento de datos sensibles**: al ejecutarse localmente, las ideas de prompts no salen del dispositivo, lo que resulta adecuado para equipos con requisitos de privacidad.
- **Investigacion en modelos on-device**: como ejemplo de conversion de un transformer de 3B con razonamiento a LiteRT-LM, sirve de linea base para medir latencia y throughput en hardware movil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. Si se documentan mediciones de rendimiento de inferencia en Apple M4 Max con litert-lm 0.16.0 (`-p 256 -d 256 --runs 3 --cache no`):

| Backend | Prefill (tok/s) | Decode (tok/s) | TTFT |
|---|---:|---:|---:|
| CPU | 97,3 | 20,2 | 2,68 s |
| GPU | 1129 | 71,9 | 0,24 s |

El autor menciona ademas un control de calidad de 8/8 respuestas correctas sobre 8 preguntas.

## Requisitos de hardware

- **VRAM estimada**: no disponible como cifra de VRAM; el paquete int8 ocupa 3,76 GB, por lo que se necesita esa cantidad de memoria (dispositivo o unificada) para cargarlo.
- **GPU recomendadas**: no se especifican GPU de datacenter; las mediciones se hicieron en la GPU integrada de un Apple M4 Max. En Android, el backend depende del motor LiteRT-LM embebido.
- **Cabe en consumer**: si, en telefonos modernos y ordenadores de escritorio via CPU o GPU integrada; no se dispone de datos para GPUs discretas concretas.
- **Opciones de despliegue**: LiteRT-LM (obligatorio, version 0.16 o superior; el autor indica que la version 0.18 introduce content-parts al chat template). No es compatible con vLLM, llama.cpp, Ollama ni TGI porque el formato es `.litertlm`.
- **Latencia y throughput**: segun la tabla anterior; en GPU, 0,24 s de TTFT y 71,9 tok/s de decodificacion en M4 Max. El autor advierte de un `DEADLINE_EXCEEDED` fijo a 10 minutos en `send_message` bloqueante en litert-lm 0.18.x y 0.19.0.
- **Ajuste de longitud**: el razonamiento consume tokens; el autor recomienda fijar `thinking_token_budget` y un limite superior a ese presupuesto (ejemplo: con 700 tokens de tope y 300 de thinking se resolvio 17 x 23).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mordant-3B-Think-LiteRT | 3B int8 | no disponible | apache-2.0 | LiteRT-LM (on-device) |
| Kezmark/Mordant-3B-Think | 3B (bf16) | no disponible | no disponible en esta ficha | Hugging Face, formato original |
| ibm-granite/granite-4.1-3b | 3B | no disponible | no disponible en esta ficha | Hugging Face, modelo base |
| Qwen2.5-Coder-1.5B-Instruct | 1,5B | no disponible | no disponible en esta ficha | LiteRT-LM (mencionado en el texto como ejemplo de medicion) |

No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- **Solo ingles**: el tag de idioma es `en`; no se documenta soporte multilingue.
- **Razonamiento no desactivable**: `ThinkingConfig(enable_thinking=False)` no funciona en este archivo; con un tope de 400 tokens el canal de pensamiento agota el presupuesto y no aparece respuesta. Es imprescindible configurar `thinking_token_budget`.
- **Defecto de cache KV en conversaciones multi-turno**: segun el autor, en LiteRT-LM 0.16.0 a 0.18.1, tras una respuesta sin bloque think y desde el segundo turno, el runtime inserta el token de parada de la respuesta anterior en la cache KV con embedding cero, lo que puede alterar respuestas posteriores. Una pregunta por conversacion o iniciar una nueva con el historial previo evita el problema.
- **Puntuacion final perdida en versiones antiguas**: en LiteRT-LM anteriores a 0.17.0, la puntuacion final que forma un token propio puede desaparecer porque la lista de paradas incluye `<|end_of_text|>` y un salto de linea tras 13 caracteres; 0.17.0 y posteriores lo corrigen.
- **Fallo con prefaces de herramientas**: una conversacion con herramientas y sin mensajes provoca `Failed to apply template: undefined value` porque la plantilla lee `messages[0]` sin comprobar que la lista no este vacia.
- **Limite de 10 minutos**: en litert-lm 0.18.x y 0.19.0, `send_message` bloqueante falla con `DEADLINE_EXCEEDED` tras 10 minutos y la generacion en curso puede tumbar el proceso; usar `send_message_async`.
- **Dependencia de runtime**: requiere LiteRT-LM 0.16 o superior; no es portable a otros motores sin reconversion.
- **Riesgo de alucinacion**: no se documenta una evaluacion especifica; como modelo de 3B en tarea de generacion de prompts, la salida debe revisarse.
- **Licencia**: apache-2.0 en el repositorio de empaquetado; la licencia del modelo base no se indica en la informacion disponible y debe comprobarse antes de uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlboydaisuke/Mordant-3B-Think-LiteRT
- Modelo base: https://huggingface.co/Kezmark/Mordant-3B-Think
- Modelo original de IBM: https://huggingface.co/ibm-granite/granite-4.1-3b
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Herramienta de conversion: https://github.com/john-rocky/hf-to-litertlm
