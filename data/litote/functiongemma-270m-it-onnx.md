# litote/functiongemma-270m-it-ONNX

## Resumen

FunctionGemma-270m-it-ONNX es la exportacion a formato ONNX del modelo FunctionGemma 270M en su variante instruction-tuned, realizada por el usuario litote a partir de la version publicada por onnx-community. El modelo subyacente es un Gemma 3 de texto (arquitectura `gemma3_text`) de 270 millones de parametros, afinado especificamente para tool calling, es decir, para emitir llamadas a funciones estructuradas en respuesta a instrucciones en lenguaje natural. Esta pensado para ejecutarse en el navegador mediante Transformers.js, lo que lo convierte en una pieza util para agentes ligeros que no requieren backend.

La particularidad de esta exportacion es que los grafos ONNX (`model.onnx` y `model_fp16.onnx`) calculan unicamente los logits de la ultima posicion mediante una operacion Slice situada antes de `lm_head`. La exportacion estandar devuelve los logits de todas las posiciones del prompt, lo que con 1600 tokens y un vocabulario de 262 000 tokens supone aproximadamente 1,7 GB en fp32: lento y propenso a agotar la memoria de la GPU en el navegador. Los pesos son los mismos ficheros y la generacion produce los mismos tokens, por lo que el cambio es puramente de eficiencia en inferencia.

El modelo fue creado para la evaluacion de modelos pequenos en el navegador llamando al servidor MCP de motis-mcp-app, un proyecto del mismo autor. Su relevancia actual reside en la combinacion de tres factores: tamano muy reducido, capacidad de tool calling y ejecucion local en el cliente sin infraestructura de servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3, `gemma3_text`) |
| Parametros totales | 270 millones |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX fp32 y fp16 incluidos en el repo; otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Gemma Terms of Use |
| Formato de pesos | ONNX (`model.onnx`, `model_fp16.onnx`) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Gemma 3, identificado en los tags como `gemma3_text`, con 270 millones de parametros y un vocabulario de 262 000 tokens. La variante `it` corresponde a un ajuste por instrucciones orientado a tool calling, si bien la informacion proporcionada no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion tecnica de esta exportacion concreta no esta en el modelo sino en el grafo ONNX: se inserta una operacion Slice antes de `lm_head` para que el modelo calcule solo los logits de la ultima posicion. Esto reduce drasticamente el uso de memoria y el coste de computo en inferencia autoregresiva dentro del navegador, donde el calculo de logits para todas las posiciones del prompt resulta inviable con contextos largos y vocabularios grandes.

## Capacidades

- Generacion de texto conversacional en formato instruction-tuned.
- Tool calling / function calling: el modelo esta afinado para emitir llamadas a funciones estructuradas.
- Integracion con agentes ligeros y flujos de razonamiento de varios pasos mediante llamadas a herramientas.
- Ejecucion en navegador a traves de Transformers.js y ONNX Runtime Web.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio o modo de razonamiento explicito: no disponibles.

## Casos de uso

- Agente de tool calling en el navegador: el modelo puede invocar el servidor MCP de motis-mcp-app directamente desde el cliente, sin backend intermedio, gracias a su ejecucion via Transformers.js.
- Asistentes web integrados en paginas estaticas: al pesar 270 M de parametros y disponer de grafo ONNX optimizado, puede cargarse en el navegador del usuario para resolver instrucciones sencillas con llamadas a funciones.
- Enrutamiento de intenciones en aplicaciones frontend: clasificar la peticion del usuario y decidir que funcion invocar, con latencia local y sin coste de API.
- Evaluacion comparativa de modelos pequenos: el autor lo emplea para evaluar el comportamiento de modelos reducidos en tareas de tool calling dentro del navegador.
- Automatizacion de tareas de formulario o consulta: el modelo traduce lenguaje natural a parametros de funcion para rellenar formularios o lanzar consultas estructuradas.
- Prototipado rapido de agentes: permite validar disenos de agentes con tool calling en local antes de migrar a modelos mayores en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en fp16 el modelo ronda los 540 MB de pesos; en fp32 alrededor de 1,1 GB, mas el coste de activaciones y del grafo.
- El autor senala que la exportacion estandar con logits de todas las posiciones consumia aproximadamente 1,7 GB en fp32 para 1600 tokens y agotaba la memoria de la GPU del navegador; esta exportacion evita ese problema al calcular solo la ultima posicion.
- GPU de escritorio: cualquier GPU consumer moderna (RTX 3060 o superior) puede ejecutarlo con holgura; tambien CPU.
- Navegador: ejecutable via WebGPU o WASM con Transformers.js.
- Opciones de despliegue: Transformers.js, ONNX Runtime (Web y nativo), y cualquier runtime compatible con grafos ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| functiongemma-270m-it-ONNX (este) | 270 M | no disponible | Tool calling, navegador | Gemma | ONNX |
| onnx-community/functiongemma-270m-it-ONNX | 270 M | no disponible | Tool calling | Gemma | ONNX |
| Gemma 3 270M base | 270 M | no disponible | Texto general | Gemma | safetensors, GGUF, ONNX |

La comparativa con modelos de otros fabricantes no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Con 270 M de parametros, la capacidad de razonamiento y la robustez en tool calling son limitadas en comparacion con modelos de mayor tamano; no es adecuado para tareas complejas de multiples pasos sin validacion externa.
- Riesgo de alucinacion en la generacion de nombres de funciones o argumentos; conviene validar el esquema de la llamada antes de ejecutarla.
- Idiomas soportados no documentados; no se garantiza un rendimiento adecuado en castellano.
- Longitud de contexto no disponible; no debe asumirse una ventana amplia.
- La licencia Gemma Terms of Use impone restricciones y obligaciones especificas para uso comercial; es necesario revisar los terminos en ai.google.dev/gemma/terms antes de desplegar en produccion.
- Esta exportacion esta pensada para evaluacion en navegador; su uso en servidor de produccion no esta documentado por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litote/functiongemma-270m-it-ONNX
- Modelo base en Hugging Face: https://huggingface.co/onnx-community/functiongemma-270m-it-ONNX
- Transformers.js: https://github.com/huggingface/transformers.js
- Script de exportacion (onnx_last_logits.py): https://github.com/Litote/fine-tuning
- Servidor MCP motis-mcp-app: https://github.com/Litote/motis-mcp-app
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
