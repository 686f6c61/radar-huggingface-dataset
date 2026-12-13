# aaljuaid97/qwen3-4b-arabic-banking-lora

## Resumen

Qwen3-4B Arabic Banking Assistant es un adaptador LoRA (QLoRA) sobre el modelo base Qwen/Qwen3-4B-Instruct-2507, desarrollado por aaljuaid97 en el marco de un proyecto de curso universitario de PLN. Su funcion no es conversar con el cliente, sino convertir un mensaje de un cliente bancario en arabe estandar moderno (MSA) o en dialecto saudi (vocabulario najdi) en una unica decision JSON estructurada para un agente dotado de 10 herramientas bancarias: invocar una herramienta con argumentos, pedir aclaracion, rechazar una peticion invalida o no usar herramienta.

El modelo resuelve un problema muy concreto de ingenieria de agentes: la capa de enrutamiento entre lenguaje natural y tool calling en un dominio regulado y sensible como la banca, donde la ambiguedad de idioma y dialecto degrada fuertemente el rendimiento de los modelos generalistas. El adaptador entrena 33 millones de parametros (0,81 % del total) sobre un base de 4B en 4 bits, lo que permite ajustar el comportamiento sin reentrenar el modelo completo.

Es relevante ahora por su enfoque metodologico: test dorado escrito a mano y comprometido antes del entrenamiento, evaluacion con McNemar, y una mejora medida de 59,6 % a 92,7 % de turnos correctos frente al modelo base con prompt fuerte y few-shot. El repositorio incluye versiones GGUF (Q8_0 y Q4_K_M) para Ollama y llama.cpp, lo que facilita su despliegue local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (QLoRA) sobre transformer decoder-only Qwen3-4B-Instruct-2507 |
| Parametros totales | 33M entrenables en el adaptador (0,81 % del base); base de 4B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | Base entrenado en 4-bit (bnb-4bit de Unsloth); adaptador en safetensors; GGUF Q8_0 y Q4_K_M publicados aparte |
| Idiomas soportados | Arabe (MSA y dialecto saudi/najdi); el campo language de la model card declara ar, aunque la metadata de HF lista en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); GGUF en repositorio separado |
| Rango y alpha LoRA | r = 16, alpha = 32, dropout 0 |
| Modulos adaptados | Todas las proyecciones de atencion y MLP |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B-Instruct-2507, un transformer decoder-only de 4B parametros. El entrenamiento usa QLoRA con Unsloth sobre el checkpoint base cuantizado en 4 bits (unsloth/Qwen3-4B-Instruct-2507-unsloth-bnb-4bit), con LoRA de r=16 y alpha=32 sobre todas las proyecciones de atencion y MLP, sin dropout. La optimizacion emplea learning rate 2e-4 con scheduler coseno, 15 pasos de warmup, batch efectivo de 16 (2 x acumulacion de gradiente de 8), 2 epocas, 514 pasos totales en fp16. Todo el entrenamiento cupo en una unica GPU Colab T4 en 2 horas y 29 minutos.

La perdida se calcula exclusivamente sobre la decision JSON, enmascarando los tokens del prompt y sin packing. Los datos consisten en 4.110 ejemplos extraidos de 3.308 conversaciones, provenientes de plantillas saudies propias, del dataset Arabic_Function_Calling y de una muestra de ArBanking77. El modelo aprende reglas de dominio especificas: la moneda por defecto en transferencias es SAR, "precio de X" implica conversion X→SAR, el tipo de cuenta y el periodo nunca se asumen, y las confirmaciones si/no las gestiona el sistema, no el modelo. La perdida de validacion se mantuvo estable (0,026 en el paso 200, 0,022 en el 400, 0,021 en el 514), sin senales claras de sobreajuste dentro del regimen entrenado.

## Capacidades

- Generacion de decisiones JSON estructuradas con cuatro acciones posibles: tool_call, clarify, reject y no_tool.
- Tool calling y function calling sobre un conjunto fijo de 10 herramientas bancarias.
- Comprension de arabe estandar moderno y dialecto saudi (vocabulario najdi).
- Extraccion de argumentos a partir de lenguaje natural: importes, cuentas, periodos, tipos de operacion.
- Deteccion de ambiguedad y emision de peticiones de aclaracion cuando falta un argumento.
- Rechazo de valores invalidos (capacidad mas debil, 77,8 % en el test dorado).
- Razonamiento de un solo paso orientado a enrutamiento; no es un modelo conversacional ni genera respuestas al cliente.
- No dispone de vision, audio ni modo de razonamiento extendido propio mas alla del heredado del base.

## Casos de uso

- Enrutamiento de intenciones en un agente bancario: el modelo recibe el mensaje del cliente y devuelve la herramienta y los argumentos exactos, que un orquestador valida antes de ejecutar. Es adecuado porque su salida es JSON determinista con decodificacion greedy.
- Atencion al cliente en dialecto saudi: permite interpretar mensajes coloquiales (najdi) que los modelos generalistas suelen malinterpretar, reduciendo errores de extraccion de entidades.
- Conversion de divisas y consultas de precios: aplica la regla aprendida de que "precio de X" implica conversion a SAR, lo que simplifica la logica del backend.
- Solicitud de aclaraciones controlada: cuando falta un argumento obligatorio, el modelo emite clarify con la lista de campos faltantes, evitando que el agente invente datos.
- Filtrado y validacion previa: la accion reject permite descartar peticiones con valores invalidos antes de tocar sistemas reales, actuando como primera barrera de seguridad.
- Despliegue local en Ollama o llama.cpp: las versiones GGUF Q8_0 y Q4_K_M permiten ejecutar el adaptador en hardware modesto para pruebas, demos o entornos con requisitos de privacidad.
- Prototipado academico y evaluacion de pipelines de tool calling: el repositorio incluye pipeline de datos, prompting y evaluacion, util como referencia metodologica para proyectos similares.

## Benchmarks y rendimiento

Evaluacion sobre un test dorado escrito a mano y comprometido antes del entrenamiento: 100 conversaciones (60 saudies, 40 en MSA), 151 turnos puntuados.

| Configuracion | Turnos correctos | Saudi | MSA |
|---|---|---|---|
| Modelo base + prompt fuerte + 5 ejemplos | 59,6 % | 52,6 % | 71,4 % |
| Este adaptador (base en 4 bits) | 92,7 % | 90,5 % | 96,4 % |
| GGUF Q8_0 | 90,1 % | 88,4 % | 92,9 % |

Comparacion estadistica frente al base: 50 turnos pasaron de incorrecto a correcto y 0 de correcto a incorrecto (test exacto de McNemar, p < 0,0001). El caso mas debil son los valores invalidos que deberian rechazarse (77,8 %), atribuido a la baja proporcion de ejemplos de rechazo en entrenamiento (4,7 %). En el agente completo con GGUF Q8_0 se reporta un 93 % de exito de tarea sobre 100 conversaciones y 0 transferencias sin confirmacion.

## Requisitos de hardware

- Inferencia del adaptador sobre el base en 4 bits: aproximadamente 3-4 GB de VRAM, estimacion orientativa a partir del tamano del base cuantizado.
- GPU consumer: cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 y similares; el entrenamiento se realizo en una T4 de 16 GB.
- GPU de datacenter: A100 y H100 no son necesarias para este tamano, pero permiten mayor throughput en batch.
- Despliegue: vLLM o TGI para servir el base con el adaptador PEFT; llama.cpp y Ollama mediante los GGUF Q8_0 y Q4_K_M publicados.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Recomendacion de decodificacion: greedy y parada en el token `<|im_end|>` para reproducir el comportamiento entrenado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen3-4B Arabic Banking LoRA) | 33M adaptador sobre 4B | No disponible | Tool calling bancario en arabe/MSA | Apache 2.0 | HF + GGUF |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4B | No disponible en esta ficha | Instruccion general, multilingue | Apache 2.0 | HF |
| Modelos de function calling arabes genericos | No disponible | No disponible | Tool calling general | No disponible | No disponible |

No se dispone de datos publicados de benchmarks de alternativas comparables en la informacion proporcionada, por lo que la comparacion cuantitativa de rendimiento no esta disponible.

## Limitaciones y advertencias

- Entrenado y evaluado sobre un banco simulado con 10 herramientas; no probado con clientes reales ni con sistemas bancarios reales.
- Los importes escritos en palabras (por ejemplo, "بمية وخمسين") se interpretan mal en ocasiones, con mas frecuencia tras la conversion a GGUF.
- Las peticiones sobre otra persona ("كم رصيد فهد؟") pueden responderse con los datos del propio usuario.
- El test dorado y las plantillas saudies fueron escritos por el mismo autor, por lo que parte de la mejora puede deberse a coincidencia de estilo.
- Solo se evaluaron MSA y dialecto saudi (najdi); otros dialectos arabes no estan cubiertos.
- El rechazo de valores invalidos es el punto mas debil (77,8 %), con solo un 4,7 % de ejemplos de rechazo en entrenamiento.
- Debe ejecutarse detras de codigo que valide argumentos y confirme movimientos de dinero; no debe permitirse que ejecute acciones por si solo.
- El prompt debe construirse exactamente como en entrenamiento (system_prompt, history_messages, to_chatml del repositorio); desviarse de ese formato degrada la salida.
- Riesgo de alucinacion en argumentos no presentes en el mensaje si el orquestador no valida la salida; el diseno con acciones clarify y reject mitiga parte del problema, pero no lo elimina.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aaljuaid97/qwen3-4b-arabic-banking-lora
- Version GGUF (Q8_0, Q4_K_M): https://huggingface.co/aaljuaid97/qwen3-4b-arabic-banking-gguf
- Repositorio de codigo, pipeline de datos y evaluacion: https://github.com/aaljuaid97-byte/arabic-banking-assistant
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
