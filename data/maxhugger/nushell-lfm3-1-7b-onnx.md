# maxhugger/nushell-lfm3-1.7b-onnx

## Resumen

`maxhugger/nushell-lfm3-1.7b-onnx` es una compilacion ONNX de 4 bits del modelo LFM3 1.7B de Liquid AI, adaptada mediante un LoRA especifico para generar llamadas a herramientas (tool calls) del shell Nushell. El autor, maxhugger, parte del checkpoint `onnx-community/LFM3-1.7B-ONNX` y anade ramas de bajo rango junto a cada peso cuantizado, de modo que el adaptador se aplica sobre la representacion comprimida sin necesidad de descomprimir el modelo. El resultado es un artefacto de 1,1 GB pensado para ejecutarse en el navegador con Transformers.js y WebGPU, lo que lo convierte en una pieza poco habitual: un modelo de generacion de comandos de shell que corre integramente en el cliente.

El problema que resuelve es concreto: traducir lenguaje natural a invocaciones correctas de comandos Nushell, incluyendo la firma de la herramienta y los argumentos. Segun la model card, el modelo base acierta el valor de referencia en el 8 % de las peticiones evaluadas (3 de 40), mientras que con el adaptador alcanza el 95 % sobre esas mismas 40 peticiones y el 92,6 % sobre un conjunto de 231 peticiones retenidas. Son cifras del autor, no verificadas de forma independiente, y corresponden al modelo MLX de 8 bits con el adaptador, no a esta build ONNX.

La relevancia actual es doble: por un lado, demuestra que un modelo de 1,7 mil millones de parametros, cuantizado a 4 bits y ejecutado en WebGPU, puede resolver una tarea de tool calling acotada con una tasa de acierto alta; por otro, sirve como ejemplo de publicacion de adaptadores LoRA sobre pesos ONNX ya cuantizados, una practica aun poco extendida. La licencia LFM 1.0 impone restricciones que conviene revisar antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (LFM3 de Liquid AI), compilado a ONNX Runtime |
| Parametros totales | 1,7 mil millones (modelo base LFM3-1.7B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4 bits con `dtype: "q4f16"` en Transformers.js; el adaptador LoRA se aplica como ramas de bajo rango sobre los pesos cuantizados |
| Idiomas soportados | no disponible |
| Licencia | LFM 1.0 (`license_name: lfm1.0`, `license: other`); el modelo base es de Liquid AI |
| Formato de pesos | ONNX (repo de 1,1 GB); el adaptador original esta en MLX |
| Libreria de inferencia | transformers.js (WebGPU) |
| Tamano del repositorio | 1,1 GB |
| Modelo base | `onnx-community/LFM3-1.7B-ONNX` (a su vez derivado de `LiquidAI/LFM3-1.7B`) |
| Dataset de entrenamiento | `maxhugger/nushell-tool-calls` |
| Descargas | 77 |
| Fecha de creacion | 2026-11-19 |

## Arquitectura y entrenamiento

El modelo subyacente es LFM3 1.7B de Liquid AI, un transformer decoder-only de 1,7 mil millones de parametros. Sobre el checkpoint ONNX de 4 bits, el autor inserta un adaptador LoRA (Hu et al., ICLR 2022, arXiv:2106.09685) como ramas de bajo rango junto a cada peso cuantizado, de forma que la correccion del adaptador se suma a la salida de la capa cuantizada sin requerir una version en precision completa. El adaptador original, entrenado en MLX y publicado como `maxhugger/nushell-lfm3-1.7b-lora`, se ha portado a este formato ONNX para su uso con Transformers.js.

El entrenamiento del adaptador se hizo sobre el dataset `maxhugger/nushell-tool-calls`, construido a partir de las firmas de comandos de Nushell 0.117.0 y de pesos de muestreo procedentes del libro y el cookbook de Nushell, NL2Bash (Lin et al., LREC 2018), `spignelon/bash_history` y el corpus Shell Aliases (Schroder y Cito, 2022). La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; esa informacion no esta disponible. El prompt format (system prompt, definicion de herramienta y prefijo del asistente) se documenta en `prompt_format.json` del repositorio del adaptador y se construye en `webgpu-demo/index.html` del repositorio de codigo.

## Capacidades

- Generacion de llamadas a herramientas (tool calling) para el shell Nushell: produce la invocacion del comando con sus argumentos a partir de una peticion en lenguaje natural.
- Formato de salida estructurado segun el prompt format documentado en el repositorio del adaptador.
- Conversacion multi-turno: la model card etiqueta el modelo como `conversational`.
- Ejecucion en navegador mediante Transformers.js y WebGPU, sin backend remoto.
- Inferencia local en el cliente con un artefacto de 1,1 GB.
- No se documentan capacidades de vision, audio, modo thinking explicito ni soporte multilingue; no disponible.

## Casos de uso

- Asistente de shell en el navegador: el modelo se carga con Transformers.js sobre WebGPU y traduce peticiones en lenguaje natural a comandos Nushell, lo que permite ofrecer ayuda contextual sin enviar texto del usuario a un servidor.
- Generacion de comandos en una terminal web o notebook: integrado en una interfaz tipo playground, el modelo sugiere la invocacion correcta y el usuario la revisa antes de ejecutarla, reduciendo errores de sintaxis en Nushell.
- Ensenanza de Nushell: al mapear descripciones en lenguaje natural a comandos con firma y argumentos, sirve como tutor interactivo para quienes migran desde bash u otros shells.
- Automatizacion de scripts acotados: para pipelines donde el conjunto de comandos esta restringido y la salida se valida contra un valor de referencia, el modelo puede generar la llamada y un verificador comprobarla antes de ejecutar.
- Pruebas de concepto de tool calling en el cliente: util para evaluar latencia y calidad de un modelo de 1,7B cuantizado a 4 bits en WebGPU frente a llamadas a APIs alojadas.
- Demo educativa de LoRA sobre ONNX cuantizado: el repositorio sirve de referencia para publicar adaptadores que se aplican directamente sobre pesos comprimidos, un patron reutilizable en otros dominios acotados.
- Filtrado y sugerencia en editores o IDE: el modelo puede proponer la invocacion de Nushell adecuada mientras el usuario escribe, siempre que la ventana de contexto y la latencia encajen con la interfaz.

## Benchmarks y rendimiento

Los datos publicados por el autor corresponden al modelo MLX de 8 bits con el adaptador, no a esta build ONNX de 4 bits. Se reproducen tal cual, con la advertencia de que no son comparaciones como para como: las latencias del modelo propio son generacion en un solo Mac con MLX, mientras que las de los competidores son peticiones completas a un endpoint alojado.

| Sobre 231 peticiones retenidas | Bien formadas | Ejecutan | Devuelven el valor de referencia | Intervalo 95 % | Segundos por peticion |
|---|---|---|---|---|---|
| LFM3 1.7B con este adaptador | 100 % | 98 % | 92,6 % (214) | 88,5-95,4 % | 1,18 |
| gpt-6-luna (sin razonamiento) | 100 % | 74 % | 22,1 % (51) | 17,2-27,9 % | 2,05 |
| claude-haiku-5-5 | 100 % | 90 % | 13,0 % (30) | 9,3-17,9 % | 1,10 |

Sobre 24 peticiones retenidas, la build ONNX devuelve el valor de referencia en 22, igual que el modelo MLX de 8 bits con el mismo adaptador. El modelo base, antes de entrenar, acierta el 8 % de las 40 peticiones evaluadas (3 de 40); el adaptador alcanza el 95 % sobre esas mismas 40. La comparacion es exacta contra un unico valor de referencia por peticion, de modo que una llamada correcta pero con otra forma cuenta como fallo. No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el artefacto ONNX ocupa 1,1 GB; con `q4f16` la inferencia cabe holgadamente en GPUs integradas y en tarjetas de gama media. No se publica una cifra exacta de VRAM pico.
- GPU recomendadas: cualquier GPU con soporte WebGPU (Chrome/Edge recientes) para el caso de navegador; en servidor, tarjetas consumer como RTX 3060/4060 en adelante son suficientes por tamano.
- Cabe en GPU consumer: si, dado el tamano de 1,7B y la cuantizacion de 4 bits.
- Opciones de despliegue: Transformers.js con WebGPU (soporte documentado); ONNX Runtime en general; el adaptador original esta en MLX. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en esta build.
- Latencia: 1,18 s por peticion en el modelo MLX de 8 bits en un Mac, segun el autor; no se publica throughput ni latencia especifica para la build ONNX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| maxhugger/nushell-lfm3-1.7b-onnx | 1,7B (4 bits ONNX) | no disponible | Tool calling para Nushell, en navegador | LFM 1.0 | Hugging Face, 77 descargas |
| maxhugger/nushell-lfm3-1.7b-lora | 1,7B (8 bits MLX) | no disponible | Mismo adaptador, formato MLX | LFM 1.0 | Hugging Face |
| onnx-community/LFM3-1.7B-ONNX | 1,7B | no disponible | Modelo base sin adaptador | LFM 1.0 | Hugging Face |
| LiquidAI/LFM3-1.7B | 1,7B | no disponible | Modelo base original | LFM 1.0 | Hugging Face |

No se dispone de datos publicados para comparar con otros modelos especializados en generacion de comandos de shell (por ejemplo, adaptadores para bash) en la informacion proporcionada.

## Limitaciones y advertencias

- Las cifras de rendimiento (92,6 % en 231 peticiones) son del autor, no verificadas de forma independiente, y corresponden al modelo MLX de 8 bits, no a esta build ONNX de 4 bits.
- La evaluacion compara contra un unico valor de referencia por peticion de forma exacta; una respuesta correcta con otra forma se cuenta como fallo, lo que puede infravalorar o sobrevalorar segun el caso.
- Las latencias no son comparables entre filas: las del modelo propio son generacion local en un Mac con MLX y las de los competidores son peticiones completas a un endpoint alojado.
- Ambito muy restringido: el adaptador esta entrenado para Nushell 0.117.0 y el dataset asociado; su comportamiento fuera de ese dominio no esta documentado.
- No se documentan idiomas soportados; el entrenamiento se apoya en corpus mayoritariamente en ingles, por lo que el rendimiento en castellano es incierto.
- Riesgo de alucinacion en comandos y argumentos: aunque la tasa de ejecucion es del 98 %, un 2 % de llamadas mal formadas y un 7,4 % de valores incorrectos implican que la salida debe validarse antes de ejecutarse en produccion.
- Licencia LFM 1.0: conviene revisar el archivo LICENSE del repositorio antes de cualquier uso comercial, ya que impone condiciones adicionales sobre el modelo base de Liquid AI.
- El modelo no incluye mecanismos de seguridad para comandos destructivos; cualquier integracion que ejecute la salida de forma automatica necesita una capa de validacion y sandboxing.
- No hay informacion sobre sesgos, contexto maximo ni comportamiento multilingue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maxhugger/nushell-lfm3-1.7b-onnx
- Adaptador LoRA (MLX): https://huggingface.co/maxhugger/nushell-lfm3-1.7b-lora
- Modelo base ONNX: https://huggingface.co/onnx-community/LFM3-1.7B-ONNX
- Modelo base original: https://huggingface.co/LiquidAI/LFM3-1.7B
- Dataset: https://huggingface.co/datasets/maxhugger/nushell-tool-calls
- Demo en navegador: https://huggingface.co/spaces/maxhugger/nushell-lfm-demo
- Nushell en WebAssembly: https://huggingface.co/spaces/maxhugger/nu-wasm
- Codigo, notebook y proceso: https://github.com/maxtheman/nushell-lfm
- Repositorio de Nushell: https://github.com/nushell/nushell
- Paper de LoRA: https://arxiv.org/abs/2106.09685
