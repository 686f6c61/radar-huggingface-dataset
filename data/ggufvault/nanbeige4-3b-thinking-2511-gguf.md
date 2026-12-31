# ggufvault/Nanbeige4-3B-Thinking-2511-GGUF

## Resumen

Nanbeige4-3B-Thinking-2511-GGUF es la version cuantizada en formato GGUF del modelo Nanbeige4-3B-Thinking-2511, desarrollado por Nanbeige (vinculado a BOSS直聘 segun la plantilla de chat del modelo). El paquete ha sido generado por ggufvault mediante conversion estatica K-Quant con llama.cpp, y ofrece los ficheros Q8_0, Q6_K, Q5_K_M y Q4_K_M listos para su uso en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

Se trata de un modelo de lenguaje causal de 3.933.637.120 parametros (3,93B) con arquitectura LlamaForCausalLM y una ventana de contexto maxima de 65.536 tokens. Su orientacion "Thinking" implica un modo de razonamiento en cadena de pensamiento (etiquetas think) integrado en la plantilla de chat ChatML, con soporte de tool calling y conversacion multi-turno. Los idiomas declarados son ingles y chino.

Su relevancia practica radica en que permite ejecutar un modelo con capacidad de razonamiento y ventana de 64K en hardware de consumo, gracias a cuantizaciones que reducen el peso desde aproximadamente 8 GB en BF16 hasta alrededor de 2,5-3 GB en Q4_K_M, bajo licencia Apache 2.0 y con 1.470 descargas registradas desde el 22 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer causal, densidad estandar) |
| Parametros totales | 3.933.637.120 (3,93B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); iQuants IQ4_NL, IQ4_XS, IQ3_M en repo separado |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (conversion desde safetensors del modelo base) |

Datos adicionales: plantilla de chat ChatML (Qwen / Thinking-Ready) copiada del modelo base, con 5.028 caracteres y compatible con `--jinja`. Tokens de parada: `<|im_end|>` y `<|im_start|>`. Tamano del repositorio: 13,5 GB. Libreria declarada: transformers (repo orientado a llama.cpp).

## Arquitectura y entrenamiento

La arquitectura es LlamaForCausalLM, un transformer causal denso convencional con 3,93B parametros, sin mezcla de expertos ni mecanismos hibricos SSM/linear attention segun la informacion disponible. La nomenclatura "Thinking" del modelo base indica entrenamiento orientado a razonamiento con modo de cadena de pensamiento, cuyas trazas quedan delimitadas con etiquetas think dentro del flujo de generacion. La plantilla de chat ChatML integra ejemplos de tool calling en formato JSON dentro de etiquetas `tool_call`, y da soporte explicito a multi-step tool use con resultados de herramientas envueltos en etiquetas `tool_response`.

En cuanto al entrenamiento del modelo base, no se dispone de datos publicados en la informacion de esta ficha: no consta numero de tokens, composicion del dataset, ni si hubo RLHF, DPO o GRPO. Lo que si se detalla es el corpus de calibracion empleado por ggufvault para la cuantizacion K-Quant: `bartowski_v6`, una mezcla estratificada multi-dominio que combina Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con el objetivo de equilibrar chat multi-turno, tool calling, matematicas CoT y codigo. Esta mezcla busca minimizar la degradacion de las capacidades de razonamiento y function calling tras la cuantizacion.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Razonamiento explicito en modo cadena de pensamiento (etiquetas think) heredado del modelo base Thinking.
- Tool calling y function calling en formato JSON, con soporte de multiples llamadas por turno y resultados encadenados.
- Aplicaciones agente multi-paso, con la plantilla Jinja gestionando historial de llamadas y respuestas de herramientas.
- Matematicas y problemas aritmeticos de varios pasos, reforzados por el uso de gsm8k en la calibracion.
- Generacion y asistencia de codigo, con ejemplos Python en el corpus de calibracion.
- Ventana de contexto larga de 65.536 tokens, adecuada para documentos extensos y conversaciones largas.
- Compatibilidad con ecosistema llama.cpp: Ollama, LM Studio, Jan, Open WebUI y endpoints compatibles con API.
- No se declara soporte de vision, audio ni multimodalidad.

## Casos de uso

- Asistente local de razonamiento en estaciones de trabajo: con Q4_K_M (en torno a 2,5-3 GB en peso) y 64K de contexto, el modelo puede resolver problemas matematicos y de logica paso a paso con las etiquetas think, sin enviar datos a la nube.
- Atencion al cliente en chino o ingles con contexto largo: la ventana de 65.536 tokens permite cargar historial completo de incidencias o politicas de la empresa en el prompt de sistema, manteniendo coherencia en conversaciones de decenas de turnos.
- Agente de automatizacion con herramientas: la plantilla integra `tool_call` y `tool_response` en formato JSON, de modo que el modelo puede encadenar busquedas, consultas a bases de datos o creacion de tickets dentro de un flujo multi-paso orquestado por el runtime.
- Asistente de codigo offline en IDE: con la libreria transformers o un servidor llama.cpp local, se usa como autocompletado y explicacion de fragmentos Python en entornos sin acceso a internet o con requisitos de confidencialidad.
- Procesamiento de documentos extensos: resumen, extraccion de entidades y preguntas y respuestas sobre contratos o informes de hasta decenas de miles de tokens, aprovechando la ventana de 64K y el bajo coste de inferencia de un modelo de 3,93B.
- Prototipado en investigacion: como modelo pequeno de referencia para evaluar tecnicas de prompting con CoT, comprobar convergencia de cuantizaciones o servir de baseline en experimentos de razonamiento, gracias a su licencia Apache 2.0 y a la disponibilidad de varias precisiones (Q8_0 a Q4_K_M).
- Integracion via API compatible en entornos de desarrollo: la etiqueta `endpoints_compatible` permite conectarlo a clientes OpenAI-like en Open WebUI, Jan o servidores propios para pruebas internas de chatbots.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card del repositorio GGUF enlaza dos figuras del modelo base (`nbg_performance.png` y `nbg.png`) como referencia pre-cuantizacion, pero no incluye tablas con valores de MMLU, HumanEval, GSM8K ni comparaciones numericas con otros modelos. Tampoco se proporcionan mediciones de perplejidad tras la cuantizacion.

## Requisitos de hardware

- VRAM estimada en inferencia (peso de los ficheros GGUF): Q8_0 en torno a 4,2 GB; Q6_K en torno a 3,3 GB; Q5_K_M en torno a 2,9 GB; Q4_K_M en torno a 2,5 GB. A estos valores hay que sumar la cache KV, que crece con la longitud de contexto; con 65.536 tokens completos puede anadir varios GB, por lo que conviene reducir el contexto efectivo en GPUs con poca memoria.
- GPUs recomendadas: A100, H100, L40S o RTX 4090 para mayor comodidad; cualquier GPU consumer con 8 GB o mas (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080) ejecuta sin problemas las variantes Q4_K_M y Q5_K_M con contextos moderados.
- Cabe en GPU consumer: si, incluso en modelos de 6-8 GB de VRAM si se usa Q4_K_M con contexto reducido o descarga de capas a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y cualquier runtime compatible con GGUF y plantilla ChatML; la tag `endpoints_compatible` sugiere su uso con servidores de API compatibles con OpenAI.
- Latencia y throughput: no disponibles en la informacion proporcionada (dependen de GPU, cuantizacion y longitud de contexto).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato disponible | Rendimiento |
|---|---|---|---|---|---|
| Nanbeige4-3B-Thinking-2511-GGUF | 3,93B | 65.536 | Apache 2.0 | GGUF (Q8_0 a Q4_K_M, e iQuants) | No disponible (sin cifras publicadas) |
| Qwen2.5-3B-Instruct | 3,1B | 32.768 (128K en variantes) | Apache 2.0 | safetensors, GGUF | No disponible en esta ficha |
| Llama-3.2-3B-Instruct | 3,2B | 131.072 | Llama 3.2 Community License | safetensors, GGUF | No disponible en esta ficha |

Nota: los modelos alternativos se citan a modo de referencia de categoria (3-4B, orientados a chat y tool calling); no se dispone de datos verificados de benchmarks comparativos en la informacion proporcionada. La ventaja diferencial destacable de Nanbeige4-3B-Thinking-2511 es su licencia Apache 2.0 pura (frente a la licencia comunitaria de Llama), su modo Thinking y su soporte nativo de tool calling en plantilla ChatML, con ventana de 65.536 tokens.

## Limitaciones y advertencias

- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado y cabe esperar degradacion.
- Riesgo de alucinacion propio de un modelo de 3,93B parametros, especialmente en tareas factuales y en dominios alejados de chat, matematicas y codigo de la calibracion.
- La cuantizacion a Q4_K_M y Q5_K_M puede introducir perdidas de precision frente al modelo base BF16, particularmente en razonamiento de larga cadena y tool calling complejo; Q8_0 es la opcion mas fiel.
- No se han publicado evaluaciones cuantitativas de la degradacion por cuantizacion en este repositorio.
- La plantilla de chat incluye un prompt de sistema por defecto en chino para tool calling, por lo que conviene revisar el prompt de sistema en despliegues en ingles para evitar respuestas mezcladas de idioma.
- Con contexto cercano a 65.536 tokens el consumo de memoria de la cache KV puede desbordar GPUs consumer pequenas; es necesario limitar `n_ctx` o usar cuantizacion de cache KV.
- Licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas, pero deben respetarse las condiciones de atribucion de la licencia.
- El modelo base no documenta datos de entrenamiento, sesgos ni evaluaciones de seguridad en la informacion disponible; se recomienda validacion propia antes de produccion.
- El repo tiene 13,5 GB por incluir todas las cuantizaciones, pero descargar un solo fichero reduce el almacenamiento a 2,5-4,2 GB segun la variante.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Nanbeige4-3B-Thinking-2511-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4-3B-Thinking-2511
- Modelo base upstream de linaje: https://huggingface.co/Nanbeige/Nanbeige4-3B-Base
- Repositorio iQuants (IQ4_NL, IQ4_XS, IQ3_M): https://huggingface.co/ggufvault/Nanbeige4-3B-Thinking-2511-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
