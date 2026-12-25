# ggufvault/Phi-4-mini-instruct-i1-GGUF

## Resumen

Phi-4-mini-instruct-i1-GGUF es un repositorio de cuantizaciones GGUF del modelo instructivo Phi-4-mini-instruct de Microsoft, publicado por el usuario ggufvault. El modelo base es un transformer decoder-only de la familia Phi-3 (`Phi3ForCausalLM`) con 3.836.021.856 parametros (3,84 mil millones) y una ventana de contexto maxima de 131.072 tokens. Este repositorio ofrece versiones cuantizadas en formato no lineal IQ con calibracion por importancia (iMatrix), pensadas para su despliegue local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

La relevancia de esta ficha radica en que permite ejecutar un modelo de razonamiento, codigo y conversacion multilingue de 3,84B parametros en GPUs de consumo y ordenadores personales, con ficheros de entre 2,17 GB y 2,49 GB. La cuantizacion i1 emplea proteccion de tensores de salida y embeddings en `Q8_0` y una mezcla de calibracion estratificada (chat multi-turno, tool calling, matematicas de cadena de pensamiento y codigo).

El modelo se distribuye bajo licencia MIT y soporta ocho idiomas declarados (ar, zh, cs, da, nl, en, fi, mas la etiqueta generica `multilingual`). Es una opcion adecuada cuando se necesita un asistente conversacional con soporte de function calling y contexto muy largo en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only `Phi3ForCausalLM` (familia Phi-3) |
| Parametros totales | 3.836.021.856 (3,84B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | IQ4_NL (~4,50 bpw), IQ4_XS (~4,25 bpw), IQ3_M (~3,66 bpw); los K-quants estaticos (Q8_0, Q6_K, Q5_K_M, Q4_K_M) se distribuyen en un repositorio aparte |
| Idiomas soportados | Multilingue; declarados: arabe (ar), chino (zh), checo (cs), danes (da), neerlandes (nl), ingles (en), finlandes (fi) |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizado), plantilla de chat Jinja2 embebida en `tokenizer.chat_template` |

Datos adicionales del repositorio: tamano total del repo 7,0 GB; pipeline `text-generation`; biblioteca `transformers`; etiquetas de codigo, conversacional, imatrix y endpoints compatibles. La plantilla de chat tiene 423 caracteres y es compatible con `--jinja`.

## Arquitectura y entrenamiento

El modelo base es `microsoft/Phi-4-mini-instruct`, un transformer causal denso clasificado como `Phi3ForCausalLM`, con 3,84B parametros y 128K tokens de contexto. No es un modelo MoE ni hibrido: toda la red se activa en cada token. La arquitectura emplea el formato de conversacion Phi, con tokens especiales `<|system|>`, `<|user|>`, `<|assistant|>`, `<|end|>`, `<|endoftext|>` y soporte de bloque `<|tool|>...<|/tool|>` dentro del mensaje de sistema para function calling.

Sobre el proceso de entrenamiento del modelo base (volumen de tokens, composicion del dataset, uso de RLHF o DPO) no se dispone de informacion en el material proporcionado; la model card de este repositorio solo documenta el proceso de cuantizacion. Respecto a este, la cuantizacion i1 se genero con llama.cpp mediante metodos no lineales IQ, aplicando proteccion de tensores de salida y embeddings en `Q8_0` y un perfil de proteccion de tensores (`sota_protect`) con corpus de referencia `bartowski_v6`.

El corpus de calibracion es "GGUFVault v6 Hybrid (Chat + Tool + Code + CoT)", compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` y `iamtarun/python_code_instructions_18k_alpaca`. El objetivo es una mezcla estratificada de chat multi-turno, llamadas a funciones, matematicas con cadena de pensamiento y fragmentos de codigo, de modo que la perdida de precision de las cuantizaciones IQ se concentre en tensores menos sensibles.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat Phi y tokens de parada `<|end|>` y `<|endoftext|>`.
- Razonamiento y matematicas, reforzados por la inclusion de `openai/gsm8k` en el corpus de calibracion.
- Generacion y asistencia de codigo, con calibracion sobre instrucciones de codigo Python.
- Soporte de tool calling y function calling mediante bloques `<|tool|>...<|/tool|>` en el mensaje de sistema y plantilla Jinja2 compatible con `--jinja`.
- Flujos de agente de varios pasos, gracias al soporte de herramientas y la ventana de 131.072 tokens.
- Capacidades multilingues en arabe, chino, checo, danes, neerlandes, ingles y finlandes, entre otros.
- Compatibilidad de endpoints: puede exponerse como servidor compatible con la API de OpenAI (`llama serve`).
- No se han documentado capacidades de vision, audio ni modo "thinking" explicito en la informacion proporcionada. La etiqueta `custom_code` se asocia a la libreria transformers para la arquitectura Phi3.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con historial largo gracias a sus 131.072 tokens de contexto, manteniendo coherencia en sesiones extensas aunque residiendo en una GPU de consumo.
- Generacion de codigo en produccion asistida: puede integrarse en pipelines de revision o en un IDE local con llama.cpp u Ollama, usando el bloque de herramientas para consultar el repositorio y proponer parches.
- Agentes con function calling: la plantilla Phi permite declarar herramientas en el mensaje de sistema y encadenar llamadas en varios pasos, util para asistentes de operaciones o automatizacion de tareas internas.
- Procesamiento de documentos largos: con 128K de contexto se pueden resumir informes, analizar contratos o extraer campos estructurados sin troceado agresivo.
- Asistente de matematicas y analisis cuantitativo: la calibracion sobre GSM8K favorece respuestas razonadas en problemas de aritmetica, utiles en herramientas educativas o de apoyo financiero.
- Despliegue en equipos con VRAM limitada (portatiles, mini-PC, Raspberry con GPU): los ficheros IQ3_M e IQ4_XS caben en menos de 3 GB, permitiendo un asistente local sin conexion.
- Prototipado multilingue en Europa: soporte declarado de checo, danes, neerlandes y finlandes, util para aplicaciones internas en esos idiomas sin recurrir a modelos mas grandes.
- Evaluacion y benchmarking de tecnicas de cuantizacion IQ frente a K-quants, usando este repo y el de `ggufvault/Phi-4-mini-instruct-GGUF`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe el corpus de calibracion y la mejora cualitativa de IQ4_NL frente a Q4_K_S o IQ3_M frente a Q3_K_M, pero no incluye tablas con metricas como MMLU, HumanEval o GSM8K para el modelo cuantizado.

## Requisitos de hardware

- VRAM/RAM minima estimada segun fichero: IQ3_M ~2,8 GB, IQ4_XS ~3,0 GB, IQ4_NL ~3,1 GB (cifras publicadas por el autor).
- GPU recomendadas: RTX 3060, 4060, 4070 y superiores; A100, H100 o L40S para servicio de alta concurrencia; tambien valido en Apple Silicon unificado.
- Cabe en GPU de consumo: si, en cualquier GPU con 4 GB de VRAM o mas para IQ3_M/IQ4_XS, aunque con la ventana completa de 131K se requiere mas memoria por la cache KV.
- Opciones de despliegue: llama.cpp (`llama serve` o `llama-cli`), Ollama, LM Studio, Jan y Open WebUI. En llama.cpp se recomienda `-ngl 99 -fa auto --jinja`.
- Comando de referencia del autor: `llama serve -hf ggufvault/Phi-4-mini-instruct-i1-GGUF:IQ4_XS -ngl 99 -fa auto --jinja` y `ollama run hf.co/ggufvault/Phi-4-mini-instruct-i1-GGUF:IQ4_XS`.
- Tamano del repo completo: 7,0 GB (todos los ficheros juntos).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Phi-4-mini-instruct (i1-GGUF, este repo) | 3,84B | 131.072 | MIT | GGUF (IQ3_M, IQ4_XS, IQ4_NL) | Cuantizacion no lineal con imatrix |
| Phi-4-mini-instruct-GGUF (mismos autor) | 3,84B | 131.072 | MIT | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | K-quants estaticos, referencia base |
| microsoft/Phi-4-mini-instruct | 3,84B | 131.072 | MIT | safetensors | Modelo original en precision completa |
| Modelos comparables de ~3-4B (p. ej. Qwen2.5-3B, Llama-3.2-3B) | no disponible | no disponible | no disponible | no disponible | No hay datos en la informacion proporcionada |

Solo se dispone de datos verificados del propio modelo y del repositorio hermano del mismo autor y del modelo base; para otras alternativas de la misma categoria no hay informacion en el material de referencia.

## Limitaciones y advertencias

- Riesgo de alucinacion: como cualquier modelo de 3,84B, puede inventar hechos o citas, especialmente en tareas de conocimiento abierto o contextos largos.
- Sesgos: no se han documentado sesgos especificos en el repositorio, pero al ser una cuantizacion del modelo base de Microsoft, hereda los sesgos del mismo.
- Perdida por cuantizacion: las variantes IQ3_M (~3,66 bpw) pueden degradar tareas sensibles al detalle, como generacion de codigo compleja o matematicas finas; para produccion se recomienda IQ4_NL o IQ4_XS.
- Contexto: aunque la ventana declarada es de 131.072 tokens, el rendimiento en contextos muy largos y el consumo de cache KV pueden degradar la calidad y limitar el despliegue en GPU pequenas.
- Idiomas: solo se declaran ocho idiomas; el rendimiento en castellano no esta verificado en la informacion proporcionada.
- Licencia: MIT, sin restricciones conocidas para uso comercial; se debe respetar la atribucion correspondiente al modelo base de Microsoft y al autor de la cuantizacion.
- Etiqueta `custom_code`: requiere versiones recientes de transformers o llama.cpp para cargar la arquitectura `Phi3ForCausalLM`; use siempre modelos actualizados.
- Plantilla de chat: es obligatorio usar la plantilla Phi y los tokens de parada correctos; sin ellos el modelo puede generar texto con etiquetas visibles o respuestas truncadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Phi-4-mini-instruct-i1-GGUF
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Repositorio de K-quants del mismo autor: https://huggingface.co/ggufvault/Phi-4-mini-instruct-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- Fichero IQ4_XS: https://huggingface.co/ggufvault/Phi-4-mini-instruct-i1-GGUF/resolve/main/Phi-4-mini-instruct.i1-IQ4_XS.gguf
- Fichero IQ4_NL: https://huggingface.co/ggufvault/Phi-4-mini-instruct-i1-GGUF/resolve/main/Phi-4-mini-instruct.i1-IQ4_NL.gguf
- Fichero IQ3_M: https://huggingface.co/ggufvault/Phi-4-mini-instruct-i1-GGUF/resolve/main/Phi-4-mini-instruct.i1-IQ3_M.gguf
- llama.cpp: https://github.com/ggml-org/llama.cpp
