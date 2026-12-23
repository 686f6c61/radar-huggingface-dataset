# ggufvault/VibeThinker-1.5B-i1-GGUF

## Resumen

VibeThinker-1.5B-i1-GGUF es la edicion cuantizada en formato GGUF del modelo WeiboAI/VibeThinker-1.5B, publicada por ggufvault. Se trata de un modelo de lenguaje de 1,78 mil millones de parametros con arquitectura Qwen2ForCausalLM, derivado a su vez de Qwen2.5-Math-1.5B, orientado a razonamiento matematico, generacion de codigo y tareas de tipo GPQA. Su ventana de contexto alcanza los 131.072 tokens, lo que lo hace apto para conversaciones largas y cadenas de razonamiento extensas.

La relevancia de esta publicacion radica en que ofrece cuantizaciones no lineales IQ4_NL, IQ4_XS e IQ3_M generadas con llama.cpp y calibradas con un corpus hibrido (chat, tool calling, codigo y chain-of-thought), lo que permite ejecutar el modelo en hardware de consumo mediante Ollama, llama.cpp, LM Studio, Jan u Open WebUI. El modelo se distribuye bajo licencia MIT y declara soporte unicamente para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only) |
| Parametros totales | 1.777.088.000 (1,78B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (edicion i1-GGUF con iMatrix); Q8_0, Q6_K, Q5_K_M y Q4_K_M en el repo hermano VibeThinker-1.5B-GGUF |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (tambien disponible el modelo base en safetensors en WeiboAI/VibeThinker-1.5B) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen2ForCausalLM, un transformer decoder-only denso de 1,78B parametros con atencion causal estandar y ventana de contexto de 131.072 tokens. La plantilla de chat es ChatML, copiada del modelo base WeiboAI/VibeThinker-1.5B, con tokens de parada `<|im_end|>` y `<|im_start|>` y soporte de `--jinja` en llama.cpp. La plantilla incluye un bloque especifico para tool calling basado en etiquetas XML `<tools>` y `<tool_call>`, y un prompt de sistema por defecto que instruye a razonar paso a paso y colocar la respuesta final en `\boxed{}`.

Esta edicion GGUF no ha sido reentrenada: es una cuantizacion del modelo base realizada con llama.cpp y protegida con tensores Q8_0 en las capas de salida y embedding. El perfil de cuantizacion es `sota_protect` con corpus de referencia `bartowski_v6`, compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Esta mezcla estratificada busca preservar el rendimiento en chat multi-turno, function calling, razonamiento matematico y fragmentos de codigo tras la cuantizacion. No se dispone de informacion sobre el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) en la documentacion proporcionada.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla ChatML.
- Razonamiento matematico paso a paso, con salida final en `\boxed{}` por defecto.
- Generacion y comprension de codigo (el corpus de calibracion incluye instrucciones de Python).
- Razonamiento cientifico de tipo GPQA, segun las etiquetas del repositorio.
- Soporte de tool calling / function calling mediante el formato XML `<tools>` y `<tool_call>` embebido en la plantilla Jinja.
- Capacidad de razonamiento multi-paso (chain-of-thought) inducida por el prompt de sistema.
- Ventana de contexto de 131.072 tokens para conversaciones y documentos largos.
- Plantilla compatible con `--jinja` en llama.cpp, lo que habilita el uso de herramientas en tiempo de ejecucion.

## Casos de uso

- Asistente local de matematicas: el modelo puede resolver problemas de algebra, calculo o estadistica paso a paso con la instruccion por defecto de razonar y entregar la respuesta en `\boxed{}`, ejecutandose en un portatil con GPU de consumo gracias a las cuantizaciones IQ4.
- Generacion de codigo en entornos sin conexion: al soportar ChatML con bloque `<tool_call>`, puede integrarse en asistentes de edicion local (por ejemplo, continuacion de codigo en VS Code con extensiones basadas en llama.cpp) y ejecutar llamadas a funciones definidas por el usuario.
- Chatbot de atencion tecnica en ingles: la ventana de 131K tokens permite mantener contexto de conversaciones largas o adjuntar documentacion extensa sin truncar, y el formato ChatML facilita el despliegue en Open WebUI.
- Razonamiento cientifico asistido: con la capacidad GPQA declarada, puede emplearse como apoyo en preguntas de fisica, quimica o biologia a nivel universitario, siempre con verificacion humana.
- Prototipado rapido de agentes: la plantilla de tool calling y el soporte `--jinja` permiten construir agentes sencillos que consulten APIs o ejecuten funciones locales antes de responder.
- Evaluacion de cuantizaciones en investigacion: al ofrecer tres niveles IQ (IQ4_NL, IQ4_XS, IQ3_M) sobre el mismo modelo, sirve para medir la degradacion de calidad frente al modelo base en tareas de matematicas y codigo.
- Despliegue en dispositivos de borde: el tamano de 1,78B y las cuantizaciones IQ3_M permiten ejecutar el modelo en Raspberry Pi, mini-PC o moviles con llama.cpp, cubriendo tareas de generacion de texto en ingles sin dependencia de la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card del repositorio incluye dos imagenes de referencia copiadas de WeiboAI/VibeThinker-1.5B, pero sin cifras textuales que puedan tabularse. No se inventan valores.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2-1,5 GB en IQ4_NL/IQ4_XS y alrededor de 1,0-1,2 GB en IQ3_M, segun el tamano de los ficheros GGUF del repo (3,5 GB totales para el conjunto de cuantizaciones).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.); tambien funciona en CPU con llama.cpp.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna de gama baja o media; tambien en Apple Silicon (M1/M2/M3) y en CPU con 4-8 GB de RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el modelo base en safetensors puede servirse con transformers, vLLM o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VibeThinker-1.5B-i1-GGUF (este) | 1,78B | 131.072 | Matematicas, codigo, GPQA | MIT | GGUF en Hugging Face |
| Qwen2.5-Math-1.5B | 1,5B | 4.096 (segun model card publica de Qwen) | Matematicas | Apache 2.0 | Safetensors y GGUF comunitarios |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 | Chat general e instrucciones | Apache 2.0 | Safetensors y GGUF comunitarios |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | 131.072 | Razonamiento | MIT | Safetensors y GGUF comunitarios |

La comparativa se basa en datos publicos de los modelos citados; para VibeThinker-1.5B no se dispone de cifras de benchmarks que permitan contrastar rendimiento numerico frente a estas alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada; al estar entrenado principalmente en ingles, el rendimiento en otros idiomas puede degradarse.
- Riesgo de alucinacion: presente como en cualquier modelo de 1,78B; en tareas de matematicas o GPQA conviene verificar las respuestas, especialmente en cuantizaciones IQ3_M donde la perdida de precision es mayor.
- Limitaciones de idioma: la model card declara unicamente ingles (`language: en`); no hay soporte declarado de castellano.
- Restricciones de licencia: MIT, permite uso comercial y modificacion con atribucion; no obstante, el modelo base y la plantilla ChatML provienen de Qwen, por lo que conviene revisar las condiciones heredadas de Qwen2.5-Math-1.5B.
- Caveat de cuantizacion: las cuantizaciones IQ3_M e IQ4_XS pueden degradar el razonamiento matematico y la generacion de codigo respecto al modelo base; se recomienda validar en la tarea concreta antes de produccion.
- Contexto efectivo: aunque la ventana es de 131.072 tokens, el rendimiento en contextos muy largos no esta verificado en la documentacion disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de validacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/VibeThinker-1.5B-i1-GGUF
- Modelo base: https://huggingface.co/WeiboAI/VibeThinker-1.5B
- Repo hermano con K-Quants estaticos: https://huggingface.co/ggufvault/VibeThinker-1.5B-GGUF
- Linaje upstream: https://huggingface.co/Qwen/Qwen2.5-Math-1.5B
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
