# ggufvault/Mistral-7B-Instruct-v0.2-GGUF

## Resumen

Mistral-7B-Instruct-v0.2-GGUF es la version cuantizada en formato GGUF del modelo instructivo Mistral-7B-Instruct-v0.2 de Mistral AI, publicada por el usuario ggufvault. El modelo base es un transformer causal de 7.241.732.096 parametros (7,24 B) con una ventana de contexto de 32.768 tokens, afinado para conversacion y con plantilla de chat Mistral. Esta variante empaqueta los pesos en cuantizaciones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp, lo que permite ejecutarlo en hardware consumer sin GPU dedicada de datacenter.

La relevancia de esta publicacion radica en que facilita el despliegue local del modelo con Ollama, llama.cpp, LM Studio, Jan u Open WebUI, manteniendo la licencia Apache 2.0 del original. El repositorio ocupa 23,4 GB e incluye varios niveles de cuantizacion calibrados con un corpus hibrido (chat, tool calling, codigo y cadena de pensamiento) denominado GGUFVault v6 Hybrid.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MistralForCausalLM (transformer causal, decoder-only) |
| Parametros totales | 7.241.732.096 (7,24 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); variantes iQuants IQ4_NL, IQ4_XS, IQ3_M en repositorio separado |
| Idiomas soportados | no disponibles (la model card no declara lista de idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con versiones derivadas en safetensors/pytorch en el modelo base) |

## Arquitectura y entrenamiento

El modelo es un transformer causal decoder-only de 7,24 B de parametros, con la arquitectura MistralForCausalLM y una ventana de contexto ampliada a 32.768 tokens, caracteristica distintiva de la version v0.2 frente a las anteriores de la familia. La plantilla de chat es la plantilla Mistral estandar (9.320 caracteres, compatible con `--jinja`), con tokens EOS/stop `[/INST]` y `</s>`, y soporte para bloque de herramientas `[AVAILABLE_TOOLS]` y `[TOOL_CALLS]`.

La cuantizacion se realizo mediante conversion K-Quant estatica con llama.cpp. La calibracion utilizo el corpus `bartowski_v6` — GGUFVault v6 Hybrid (Chat + Tool + Code + CoT) — compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` y `iamtarun/python_code_instructions_18k_alpaca`, con los parametros de paso `--chunks 40` y `--chunk 512` (unos 20.480 tokens de calibracion). La model card no aporta detalles sobre los datos de entrenamiento del modelo base (numero de tokens, composicion, RLHF/DPO).

## Capacidades

- Generacion de texto conversacional con plantilla de chat Mistral y soporte de system prompt.
- Razonamiento de cadena de pensamiento y resolucion de problemas matematicos (se cita GSM8K en el corpus de calibracion).
- Generacion de codigo en varios lenguajes (se citan instrucciones de Python en el corpus de calibracion).
- Soporte de tool calling / function calling mediante bloques `[AVAILABLE_TOOLS]` y `[TOOL_CALLS]` en la plantilla de chat.
- Multi-turno: ventana de 32.768 tokens permite conversaciones largas con historial extenso.
- Compatibilidad con ecosistemas de inferencia local: llama.cpp, Ollama, LM Studio, Jan, Open WebUI.
- Capacidad de modo conversacional (etiqueta `conversational` en los metadatos).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a sus 32.768 tokens de ventana, manteniendo el historial de la interaccion y aplicando un system prompt de politica de atencion.
- Generacion de codigo en local: su condicion de GGUF Q5_K_M/Q6_K permite desplegarlo en portatiles o estaciones sin GPU de datacenter para autocompletar y explicar fragmentos de codigo.
- Function calling en flujos de agentes: la plantilla Mistral con `[AVAILABLE_TOOLS]` y `[TOOL_CALLS]` permite integrarlo en orquestadores que exponen funciones JSON para automatizaciones.
- Asistente personal offline con LM Studio u Ollama: el modelo corre en equipos consumer con cuantizaciones Q4_K_M, ofreciendo un asistente conversacional sin dependencia de servicios en la nube.
- Procesamiento de documentacion larga: la ventana de 32K tokens permite resumir y responder preguntas sobre documentos extensos (informes, contratos, bases de codigo) en una sola pasada.
- Prototipado de evaluaciones y fine-tuning descendente: al ser Apache 2.0, permite usar el modelo como base para ajustes adicionales o para construir pipelines de evaluacion sobre cuantizaciones GGUF.
- Integracion en aplicaciones con Open WebUI o Jan: el formato GGUF y la plantilla Mistral preconfigurada reducen el tiempo de puesta en marcha de interfaces conversacionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun tamano y cuantizacion): no se han facilitado cifras de tamano por archivo en la informacion disponible; como referencia generica, las cuantizaciones K-Quant de un modelo de 7 B suelen situarse entre aproximadamente 4 y 8 GB de pesos, pero no se confirma en esta ficha.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Si cabe en consumer GPU: no confirmado en la informacion disponible.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (todos citados en la model card); la libreria declarada en el repositorio es transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No se declaran los idiomas soportados en la informacion disponible; el rendimiento fuera del ingles y del castellano no esta documentado.
- Riesgo de alucinacion: el modelo base es un modelo de 7 B, sin datos de evaluacion publicados en esta ficha que permitan acotar su tasa de alucinacion.
- La model card no detalla sesgos conocidos, ni datos de entrenamiento del modelo base, ni evaluaciones de seguridad.
- La licencia es Apache 2.0, que permite uso comercial, pero el repositorio es una cuantizacion generada por un tercero (ggufvault), no oficial de Mistral AI; conviene verificar la integridad de los pesos frente al modelo base `mistralai/Mistral-7B-Instruct-v0.2`.
- El repositorio pesa 23,4 GB y contiene varias cuantizaciones; no se detalla en la informacion disponible el tamano ni los hashes de cada archivo individual.
- La plantilla Jinja2 y las etiquetas del bloque de chat/tool calling deben aplicarse correctamente; un formateo incorrecto del prompt degrada notablemente la respuesta esperada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Mistral-7B-Instruct-v0.2-GGUF
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.2
- Repositorio de iQuants: https://huggingface.co/ggufvault/Mistral-7B-Instruct-v0.2-i1-GGUF
- Perfil del autor de la cuantizacion: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
