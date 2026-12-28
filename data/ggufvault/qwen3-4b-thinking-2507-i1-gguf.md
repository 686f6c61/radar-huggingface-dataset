# ggufvault/Qwen3-4B-Thinking-2507-i1-GGUF

## Resumen

`ggufvault/Qwen3-4B-Thinking-2507-i1-GGUF` es una coleccion de pesos GGUF cuantizados del modelo Qwen3-4B-Thinking-2507, publicado por el usuario ggufvault. No es un modelo entrenado desde cero: es una redistribucion en formatos compactos pensada para ejecucion local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI. El modelo base lo desarrolla el equipo Qwen de Alibaba y pertenece a la generacion Qwen3 en su variante "Thinking" de la revision 2507.

El interes de esta publicacion radica en la combinacion de un modelo de 4.022 millones de parametros con una ventana de contexto declarada de 262.144 tokens y cuantizaciones no lineales del tipo `IQ4_NL`, `IQ4_XS` e `IQ3_M` calibradas con un corpus mixto de chat, tool calling, codigo y cadena de razonamiento. Eso permite desplegar un modelo de razonamiento de ultima hornada en hardware de consumo, con perdidas de calidad reducidas gracias a la proteccion de tensores de embedding y salida en `Q8_0`.

La ficha describe las caracteristicas del paquete cuantizado y, cuando corresponde, las cifras del modelo base antes de cuantizar, que es la unica referencia de rendimiento disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only) |
| Parametros totales | 4.022.468.096 (4,02 B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (K-quants estaticos Q8_0, Q6_K, Q5_K_M, Q4_K_M en repo aparte) |
| Idiomas soportados | no disponible en la model card del paquete cuantizado |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (calibracion iMatrix) |

Otros datos del paquete: tamano del repositorio de 7,0 GB, plantilla de chat ChatML copiada del modelo base (4.049 caracteres, compatible con `--jinja`), tokens de parada `<|im_end|>` e `<|im_start|>`, y valores por defecto de muestreo `temperature=0.6`, `top_p=0.95`, `top_k=20`. Estado del repositorio: 2.564 descargas y 0 likes en el momento de la consulta. Fecha de creacion 2026-12-21, ultima actualizacion 2026-12-28.

## Arquitectura y entrenamiento

El modelo subyacente es un transformer decoder-only denso de 4,02 B de parametros de la familia Qwen3, en la variante "Thinking", orientada a generar cadenas de razonamiento antes de la respuesta final. La model card del paquete cuantizado no detalla la composicion exacta del dataset de entrenamiento del modelo base, el numero de tokens vistos ni si se emplearon etapas de RLHF, DPO u otras tecnicas de alineamiento. Tampoco documenta innovaciones especificas de atencion o decodificacion en esta publicacion.

La contribucion concreta de ggufvault es la cuantizacion con iMatrix: se utilizan cuantizaciones no lineales `IQ*` con proteccion de las matrices de embedding y de la capa de salida en `Q8_0`, bajo el perfil `sota_protect`. La calibracion emplea el corpus `bartowski_v6`, descrito como mezcla hibrida de chat, herramientas, codigo y CoT, compuesta a partir de `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. El objetivo declarado es preservar el comportamiento en conversacion multiturno, function calling, matematicas razonadas y fragmentos de codigo tras la cuantizacion. La plantilla ChatML va embebida en la clave `tokenizer.chat_template` del GGUF y soporta la seccion de herramientas en XML (`<tools>` y `<tool_call>`).

## Capacidades

- Generacion de texto y razonamiento en modo "Thinking", con produccion de cadena de razonamiento previa a la respuesta (la model card del wrapper menciona etiquetas think; el paquete no las reproduce literalmente en su plantilla embebida truncada).
- Resolucion de problemas matematicos y logicos, con cifras de AIME25 y HMMT25 en la tabla de benchmarks del modelo base.
- Generacion de codigo y tareas de programacion competitiva, con cifras de LiveCodeBench v6, CFEval y OJBench.
- Soporte de tool calling y function calling mediante plantilla ChatML con bloque `<tools>` y llamadas en `<tool_call>`.
- Soporte de agentes y razonamiento multipaso, respaldado por resultados en BFCL-v3 y las familias de benchmarks TAU1 y TAU2.
- Instrucciones y alineamiento conversacional, con resultados en IFEval, Arena-Hard v2, Creative Writing v3 y WritingBench.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision y audio: no soportados en este paquete, que es exclusivamente de texto.
- Ejecucion local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI gracias al formato GGUF y a la plantilla Jinja embebida.

## Casos de uso

- Razonamiento matematico asistido en local: el modelo puede resolver problemas de competicion o ejercicios de nivel universitario generando primero la cadena de razonamiento y despues la respuesta. Es adecuado porque su variante Thinking esta orientada explicitamente a ese flujo y cabe en GPU de consumo a 4 bits.
- Agentes de automatizacion con function calling: con la plantilla ChatML de herramientas, el modelo puede emitir llamadas JSON a funciones declaradas y encadenar varios pasos. Util para asistentes que consultan APIs internas o bases de datos en entornos on-premise.
- Generacion de codigo en pipelines de desarrollo: puede producir fragmentos de codigo y explicarlos, integrarse en editores o en scripts de revision y ejecutarse con llama.cpp o Ollama dentro de infraestructura controlada.
- Atencion al cliente automatizada: la ventana de 262.144 tokens permite mantener historiales largos de conversacion multi-turno y documentacion de producto en el mismo contexto, con el modelo ejecutandose en hardware propio.
- Analisis de documentos extensos: informes tecnicos, contratos o expedientes que superan decenas de miles de tokens pueden procesarse en una sola pasada sin troceado agresivo, gracias al contexto largo declarado.
- Prototipado rapido de agentes para investigacion: al ser un modelo Apache 2.0 ejecutable en un portatil con GPU, sirve para probar ideas de razonamiento y tool use antes de migrar a modelos mayores.
- Entorno con restricciones de privacidad: al desplegarse localmente sin dependencia de APIs externas, es apto para flujos donde los datos no pueden salir de la organizacion.
- Evaluacion de cuantizaciones: el paquete incluye tres niveles de compresion (`IQ4_NL`, `IQ4_XS`, `IQ3_M`), lo que permite medir el compromiso calidad/tamano en tareas concretas antes de fijar el perfil de produccion.

## Benchmarks y rendimiento

Las cifras que siguen corresponden al modelo base `Qwen/Qwen3-4B-Thinking-2507` antes de cuantizar, copiadas por el autor del paquete desde la model card original. No hay datos de evaluacion propios del GGUF cuantizado en la informacion disponible.

| Benchmark | Qwen3-30B-A3B Thinking | Qwen3-4B Thinking | Qwen3-4B-Thinking-2507 |
|---|---|---|---|
| MMLU-Pro | 78,5 | 70,4 | 74,0 |
| MMLU-Redux | 89,5 | 83,7 | 86,1 |
| GPQA | 65,8 | 55,9 | 65,8 |
| SuperGPQA | 51,8 | 42,7 | 47,8 |
| AIME25 | 70,9 | 65,6 | 81,3 |
| HMMT25 | 49,8 | 42,1 | 55,5 |
| LiveBench 20241125 | 74,3 | 63,6 | 71,8 |
| LiveCodeBench v6 (25.02-25.05) | 57,4 | 48,4 | 55,2 |
| CFEval | 1940 | 1671 | 1852 |
| OJBench | 20,7 | 16,1 | 17,9 |
| IFEval | 86,5 | 81,9 | 87,4 |
| Arena-Hard v2 | 36,3 | 13,7 | 34,9 |
| Creative Writing v3 | 79,1 | 61,1 | 75,6 |
| WritingBench | 77,0 | 73,5 | 83,3 |
| BFCL-v3 | 69,1 | 65,9 | 71,2 |
| TAU1-Retail | 61,7 | 33,9 | 66,1 |
| TAU1-Airline | 32,0 | 32,0 | 48,0 |
| TAU2-Retail | 34,2 | 38,6 | 53,5 |
| TAU2-Airline | 36,0 | 28,0 | 58,0 |

Las cifras muestran que la revision 2507 del modelo de 4 B iguala o supera al Qwen3-30B-A3B Thinking en varios indicadores de razonamiento y agentes (GPQA, AIME25, HMMT25, IFEval, WritingBench, BFCL-v3, TAU1 y TAU2), a pesar de su menor tamano. No hay mediciones de latencia ni de perplejidad de las variantes `IQ4_NL`, `IQ4_XS` e `IQ3_M`.

## Requisitos de hardware

- VRAM estimada para inferencia: con 4,02 B de parametros, a `Q8_0` ronda 4,3 GB, a `IQ4_NL` e `IQ4_XS` alrededor de 2,3-2,5 GB, y a `IQ3_M` en torno a 2,0 GB, sin contar la cache KV.
- Cache KV: con contexto de 262.144 tokens, la cache KV puede crecer hasta varios GB segun cuantizacion y numero de capas; en GPU de consumo conviene limitar el contexto o cuantizar la cache KV.
- GPU recomendadas: todoterreno para uso profesional con contexto largo, A100 40/80 GB, H100 o L40S; en consumer, una RTX 4090 (24 GB) permite cuantizaciones `IQ*` con contexto amplio, una RTX 4070 (12 GB) es suficiente para `IQ4_XS` con contexto moderado, y una RTX 3060 (12 GB) o incluso una GPU de 8 GB cubre `IQ3_M` con contexto corto.
- Cabe en GPU de consumo: si, desde tarjetas de 8 GB en cuantizaciones `IQ3_M` o `IQ4_XS` con contexto reducido.
- Opciones de despliegue: llama.cpp (binario `llama-server` o `llama-cli`), Ollama, LM Studio, Jan y Open WebUI, segun lista el autor en las etiquetas del repositorio. Tambien puede servirse con `--jinja` para explotar la plantilla de herramientas embebida.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del hardware, del perfil de cuantizacion y de la longitud real del contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Resultado de referencia |
|---|---|---|---|---|---|
| Qwen3-4B-Thinking-2507 (original) | 4,02 B | 262.144 | Apache 2.0 | Hugging Face, pesos safetensors | AIME25 81,3; LiveCodeBench v6 55,2; BFCL-v3 71,2 |
| Qwen3-4B-Thinking-2507 i1-GGUF (este paquete) | 4,02 B | 262.144 | Apache 2.0 | GGUF en Hugging Face, llama.cpp, Ollama, LM Studio | Mismas cifras del original; sin medicion de la cuantizacion |
| Qwen3-4B-Thinking-2507 GGUF (K-quants) | 4,02 B | 262.144 | Apache 2.0 | GGUF en Hugging Face (repo hermano) | Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Qwen3-4B Thinking | 4,02 B | no disponible | Apache 2.0 | Hugging Face | AIME25 65,6; LiveCodeBench v6 48,4; BFCL-v3 65,9 |
| Qwen3-30B-A3B Thinking | 30 B totales, 3 B activos (MoE) | no disponible | Apache 2.0 | Hugging Face | MMLU-Pro 78,5; AIME25 70,9; BFCL-v3 69,1 |

Frente al paquete de K-quants estaticos, este repositorio se distingue unicamente por el perfil de cuantizacion: `IQ*` con iMatrix y proteccion de tensores, lo que a igual tamano suele conservar mejor las metricas, aunque no hay mediciones publicadas que lo confirmen. Frente al Qwen3-4B Thinking original, la revision 2507 mejora de forma clara en razonamiento y agentes con el mismo presupuesto de parametros. No se dispone de comparativa con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: la model card del paquete no documenta evaluaciones de sesgo ni de toxicidad; los hereda del modelo base sin mitigaciones adicionales.
- Riesgo de alucinacion: inherente a un modelo de 4 B, incluso en modo razonamiento; las cadenas de pensamiento alargan la respuesta y pueden amplificar errores si el prompt no acota el dominio.
- Contexto e idioma: la ventana declarada es de 262.144 tokens, pero la model card no especifica los idiomas soportados ni su calidad relativa fuera del ingles y el chino, ni garantiza el rendimiento a plena longitud de contexto tras la cuantizacion.
- Cuantizacion agresiva: `IQ3_M` e `IQ4_XS` introducen perdidas medibles frente a `Q8_0` o safetensors; conviene validar con evaluaciones propias la degradacion en tool calling y matematicas, donde la cadena de razonamiento es sensible a errores acumulados.
- Licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de cambios; no impone clausulas de restriccion de uso como otras licencias de modelos.
- Consumo de tokens: el modo Thinking genera muchos mas tokens por respuesta, lo que incrementa latencia y coste en produccion; se recomienda fijar longitud maxima de razonamiento.
- Modo de razonamiento: la plantilla embebida truncada en la informacion disponible no muestra el manejo de etiquetas think, por lo que conviene revisar la plantilla completa antes de integrarla en agentes que dependan de esos marcadores.
- Rendimiento no medido en el GGUF: todas las cifras de benchmarks provienen del modelo base sin cuantizar; el repositorio no publica perplejidad ni evaluaciones de las variantes `IQ4_NL`, `IQ4_XS` e `IQ3_M`.
- Repositorio poco contrastado: 2.564 descargas y 0 likes en el momento de la consulta; conviene verificar el hash y la integridad de los ficheros antes de desplegarlos.

## Enlaces

- Repositorio del paquete cuantizado: https://huggingface.co/ggufvault/Qwen3-4B-Thinking-2507-i1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Repo hermano con K-quants estaticos: https://huggingface.co/ggufvault/Qwen3-4B-Thinking-2507-GGUF
- Perfil del autor en Hugging Face: https://huggingface.co/ggufvault
- Activos de marca citados por el autor: https://huggingface.co/datasets/ggufvault/brand-assets/resolve/main/ggufvault_logo.png
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibracion citado: `teknium/OpenHermes-2.5`
- Dataset de calibracion citado: `openai/gsm8k`
- Dataset de calibracion citado: `iamtarun/python_code_instructions_18k_alpaca`
