# LorisYounger/ChatVPet-qw35-9B-v1

## Resumen

ChatVPet-qw35-9B-v1 es un ajuste fino (finetune) en chino del modelo Qwen3.5-9B, desarrollado por LorisYounger para dar voz a «Loris», la mascota virtual del videojuego *Virtual Pet Simulator* (虚拟桌宠模拟器). El modelo resuelve un problema muy concreto: mantener conversaciones multi-turno coherentes con memoria de lo dicho por el jugador y, cuando hace falta, solicitar acciones al host (consultar el diario, observar la pantalla o preguntar precios en la tienda del juego) mediante etiquetas especiales en el texto de respuesta.

Tecnicamente es un transformer multimodal de 9.653.104.368 parametros (aproximadamente 9,65 mil millones), derivado del modelo base Qwen3.5-9B mediante un LoRA de rango 128 entrenado con LLaMA-Factory y posteriormente fusionado en pesos BF16. El repositorio ocupa 19,3 GB repartidos en cuatro shards de safetensors y se distribuye bajo licencia Apache 2.0.

Su relevancia es acotada pero interesante: muestra un patron de integracion LLM-videojuego basado en delegacion de herramientas por etiquetas en lugar de function calling estructurado, y documenta con detalle el proceso de seleccion de checkpoint y una edicion manual de pesos orientada a corregir un comportamiento indeseado (peticiones de diario innecesarias). No es un modelo de proposito general, sino un componente de personaje para un producto concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivada de Qwen3.5-9B |
| Parametros totales | 9.653.104.368 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (repo principal); GGUF con Q5_K_M de 6,19 GiB como opcion recomendada por el autor |
| Idiomas soportados | Chino (zh) declarado en la model card; resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (4 shards, BF16, ~19,3 GB); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer multimodal capaz de procesar imagen y texto, y se ajusta mediante LoRA de rango 128 con LLaMA-Factory. El conjunto de entrenamiento chino inicial, denominado `release-v21`, contiene 60.543 muestras distintas que, tras ponderacion, suman 61.029 ejemplos. Sobre esa base se realizo un entrenamiento adicional centrado en operaciones del juego, recepcion de resultados de herramientas y recuperacion de entradas del diario, seleccionando el paso 24 de la ronda de correccion.

La innovacion mas peculiar del proceso no esta en la arquitectura sino en la intervencion sobre los pesos: el autor edita manualmente 8 columnas de los pesos de una capa MLP para reducir las peticiones de consulta al diario cuando la respuesta ya se ha dado en el turno actual. La version v1 publicada incorpora estos pesos editados (denominados P2). El modelo no emplea function calling nativo; en su lugar, emite etiquetas en texto plano como `[delegate]`, `[recall]`, `[screenshot]` y `[expression:...]` que el host del juego interpreta, ejecuta y devuelve como contexto en el siguiente turno.

## Capacidades

- Generacion de texto conversacional en chino con continuidad multi-turno: retoma lo dicho por el jugador en turnos anteriores.
- Memoria de conversacion basada en contexto: responde preguntas del tipo «¿que nombre te dije antes?» a partir del historial incluido en el prompt.
- Emision de etiquetas de accion para delegar tareas al host: `[delegate]` para consultas a la tienda del juego, `[recall]` para recuperar chat o diario, `[screenshot]` para solicitar observacion de pantalla.
- Etiquetas de expresion facial (`[expression:...]`) en la primera linea de la respuesta, consumidas por el motor del personaje.
- Procesamiento de imagen y texto (pipeline image-text-to-text heredado del modelo base), aunque el uso documentado es exclusivamente conversacional.
- No se documenta soporte de tool calling estructurado, agentes autonomos, codigo, matematicas ni modo de razonamiento explicito.

## Casos de uso

- Dialogo de personaje en videojuego: ChatVPet actua como modelo de dialogo de Loris dentro de *Virtual Pet Simulator*, gestionando conversaciones multi-turno con el jugador y manteniendo coherencia con lo dicho previamente en la sesion.
- Consulta de precios en la tienda del juego: ante preguntas como «¿cuanto cuesta el pan?», el modelo emite `[delegate]`, el host consulta la tienda simulada y devuelve el resultado, y el modelo compone la respuesta final («lo he consultado, el pan cuesta 8; no lo he comprado, solo miraba el precio»).
- Recuperacion de historial y diario: cuando el jugador pregunta por conversaciones o eventos pasados, el modelo emite `[recall]` y el host inyecta las entradas correspondientes para que el modelo responda con datos reales en lugar de inventarlos.
- Observacion de pantalla asistida: con `[screenshot]`, el modelo solicita al host una descripcion de lo que hay en pantalla para responder preguntas sobre el estado visual del juego.
- Expresiones faciales sincronizadas con el dialogo: la etiqueta `[expression:conscientious]` en la primera linea permite al motor del personaje seleccionar la animacion facial adecuada al tono de la respuesta.
- Prototipo de arquitectura LLM-host por delegacion: sirve como referencia tecnica para integrar un LLM en un motor de juego donde el modelo no ejecuta acciones directamente, sino que solicita operaciones a un orquestador externo mediante etiquetas de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor documenta evaluaciones propias de comportamiento:

| Evaluacion | Resultado |
|---|---|
| 48 preguntas ciegas, pesos antes de la edicion | 29 aciertos |
| 48 preguntas ciegas, pesos editados (v1) | 33 aciertos |
| 18 preguntas que requieren consultar el diario (ambas versiones) | 18/18 en las dos |
| 18 preguntas de nombrar en el turno, respuesta correcta sin dudar | 5 antes, 7 despues de la edicion |
| Integracion con modelo de operaciones separado (Q5_K_M) | 21/21 pruebas superadas |
| ChatVPet como modelo de operaciones unico | 9/21 pruebas superadas |
| Loss medio sobre 128 dialogos de validacion (42.603 tokens) | 1,79824 (v1 BF16) frente a 1,74657 (BF16 temprano) |

## Requisitos de hardware

- Inferencia en BF16: los 19,3 GB de pesos requieren al menos 20-24 GB de VRAM; el autor valido el ejemplo con una RTX 5090 D.
- Cuantizacion GGUF Q5_K_M de 6,19 GiB: viable en GPU de consumo con 8 GB o mas de VRAM, y en CPU mediante llama.cpp o LM Studio.
- GPU recomendadas: RTX 5090, RTX 4090 o A100/H100 para BF16; RTX 3060/4060 Ti de 8-16 GB para Q5_K_M.
- Despliegue: Transformers 5.3.0 con PyTorch 2.7.0 y Accelerate (verificado por el autor, con `attn_implementation="sdpa"`), llama.cpp y LM Studio para GGUF. No se documenta soporte de vLLM ni TGI.
- Parametros de generacion por defecto en el paquete: decodificacion greedy, maximo 150 tokens, parada en `<|im_end|>` (id 248046).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ChatVPet-qw35-9B-v1 | 9,65 B | no disponible | Personaje de juego en chino con etiquetas de delegacion | Apache 2.0 | Hugging Face (BF16 y GGUF) |
| Qwen3.5-9B (base) | ~9 B | no disponible | Modelo multimodal generalista | Segun modelo base | Hugging Face |
| Modelos de rol en chino de tamano 7-9 B | 7-9 B | variable | Conversacion y roleplay generico | variable | Hugging Face y comunidades |

La comparacion con alternativas genericas de roleplay no puede cuantificarse porque no hay benchmarks publicos comparables en la informacion disponible. La diferencia funcional clave frente al modelo base es la capa de etiquetas de accion y el ajuste sobre el personaje concreto, no una mejora medible en capacidades generales.

## Limitaciones y advertencias

- Modelo especializado: su rendimiento fuera del dominio del personaje y del juego no esta evaluado y probablemente sea inferior al del Qwen3.5-9B base.
- Idioma: solo se declara chino; no hay evidencia de calidad en castellano u otros idiomas.
- Errores de memoria persistente: el autor reconoce fallos en renombrados consecutivos (por ejemplo, tras cambiar el nombre de una pala a «Youbai», el modelo a veces dice no recordarlo).
- Dependencia del host: sin un orquestador que interprete `[delegate]`, `[recall]` y `[screenshot]`, el modelo emite etiquetas sin efecto y la conversacion queda incompleta.
- Delegacion fragil: usado como modelo de operaciones unico solo supera 9 de 21 pruebas; requiere un modelo de herramientas separado para consultas y compras.
- Riesgo de alucinacion en datos del juego si el host no devuelve resultados reales de las herramientas.
- La edicion manual de pesos es una intervencion no estandar y dificil de auditar; puede afectar a comportamientos no cubiertos por las 48 preguntas de evaluacion.
- El loss de validacion empeora ligeramente respecto al checkpoint temprano (1,798 frente a 1,747), lo que sugiere una posible perdida de calidad general a cambio de mejor comportamiento en el caso de uso.
- Licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base Qwen3.5-9B incluidas en el paquete.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LorisYounger/ChatVPet-qw35-9B-v1
- Version GGUF: https://huggingface.co/LorisYounger/ChatVPet-qw35-9B-v1-GGUF
- Repositorio del proyecto (libreria de chat y plugin): https://github.com/LorisYounger/ChatVPet
- Convenciones de uso de datos de entrenamiento: https://github.com/LorisYounger/ChatVPet/blob/main/TrainingProtocol.md
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
