# ggufvault/Huihui-Qwen3.5-2B-abliterated-GGUF

## Resumen

Huihui-Qwen3.5-2B-abliterated-GGUF es una coleccion de pesos cuantizados en formato GGUF del modelo multimodal Huihui-Qwen3.5-2B-abliterated, una variante "abliterada" (eliminacion selectiva de direcciones de rechazo) del Qwen3.5-2B de Qwen. La cuantizacion la publica ggufvault y esta pensada para ejecucion local mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI. El modelo combina entrada de imagen y texto (pipeline image-text-to-text) con generacion conversacional y soporte de llamadas a herramientas.

Con aproximadamente 2,27 mil millones de parametros y una arquitectura Qwen3_5ForConditionalGeneration, el modelo ocupa un rango de tamanos que permite ejecutarse en GPUs de consumo y en equipos con poca VRAM. El repositorio incluye cuantizaciones estaticas K-Quant en Q6_K, Q5_K_M y Q4_K_M, ademas de un archivo de proyeccion visual (mmproj) necesario para el modo multimodal.

Su relevancia radica en dos factores: el bajo coste de despliegue (unos 5,1 GB de repo y ficheros individuales aptos para portatiles) y la variante abliterated, que reduce las tasas de rechazo del modelo base, algo util para investigacion sobre alineacion y para aplicaciones donde las respuestas filtradas resultan limitantes. La licencia Apache 2.0 facilita el uso comercial siempre que se respeten sus condiciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, vision-lenguaje) |
| Parametros totales | 2,27 B segun la model card (1.942.653.248 parametros en metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); variantes iMatrix iQuants en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF; incluye mmproj para vision |
| Modelo base | huihui-ai/Huihui-Qwen3.5-2B-abliterated (a su vez derivado de Qwen/Qwen3.5-2B) |
| Plantilla de chat | ChatML (Qwen / Thinking-Ready), compatible con `--jinja` |
| Tokens de parada | `<|im_end|>`, `<|im_start|>` |

## Arquitectura y entrenamiento

El modelo original Qwen3.5-2B emplea una arquitectura de transformer multimodal disenada para procesar texto e imagen (y, segun la plantilla Jinja del tokenizer embebido, tambien referencia a video). La variante de huihui-ai aplica la tecnica de abliteration sobre el modelo base, una intervencion a nivel de pesos que modifica direcciones de activacion asociadas a los comportamientos de rechazo, sin necesidad de reentrenamiento completo. Esto reduce las negativas del modelo ante solicitudes ambiguas, aunque introduce riesgos de sesgo y de seguridad que conviene documentar.

Las cuantizaciones de ggufvault siguen un esquema K-Quant estatico generado con llama.cpp. La calibracion se realizo con un corpus propio denominado `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Esta mezcla estratifica conversaciones multiturno, llamadas a funciones, razonamiento matematico en cadena y fragmentos de codigo, por lo que las cuantizaciones deberian preservar mejor capacidades de chat, tool calling y codigo en niveles bajos de bits. No se dispone de informacion sobre el volumen total de tokens de entrenamiento del modelo original ni sobre etapas de RLHF o DPO.

## Capacidades

- Generacion de texto y conversaciones multiturno con plantilla ChatML.
- Entrada multimodal imagen-texto mediante el archivo mmproj (y soporte de video en la plantilla de chat).
- Soporte de tool calling / function calling con formato estructurado (`<tool_call>` y bloque `<tools>`).
- Razonamiento en cadena y modo thinking (plantilla "Thinking-Ready" con etiquetas think).
- Generacion y asistencia en codigo (el corpus de calibracion incluye instrucciones de Python).
- Resolucion de problemas matematicos basicos (gsm8k en la calibracion).
- Comportamiento "uncensored" por la abliteration, con menor tasa de rechazo.
- Uso en agentes de multiples pasos gracias al formato de tool calling y a la compatibilidad con clientes como Open WebUI.

## Casos de uso

- Asistente local de escritorio: desplegado en Ollama o LM Studio en un portatil con GPU consumer, el modelo puede gestionar conversaciones multiturno sin conexion, aprovechando su tamano de ~2,27B y las cuantizaciones Q4_K_M/Q5_K_M para reducir VRAM.
- Analisis de imagenes en local: con el archivo mmproj, el modelo responde preguntas sobre capturas de pantalla, fotos o diagramas sin enviar datos a la nube, util en entornos con requisitos de privacidad.
- Automatizacion de atencion al cliente: el soporte de tool calling permite al modelo consultar APIs internas (estado de pedidos, stock) mediante el formato `<tools>` y `<tool_call>` dentro de una conversacion multi-turno.
- Asistencia de programacion en el editor: integrado en un plugin que consuma llama.cpp, el modelo puede completar fragmentos de Python y responder dudas tecnicas gracias a la calibracion mixta con instrucciones de codigo.
- Prototipado de agentes con razonamiento en cadena: el modo thinking permite experimentar con cadenas de razonamiento cortas y llamadas encadenadas a herramientas, sin coste de API.
- Investigacion sobre alineacion y seguridad: la variante abliterated sirve para estudiar como cambia la tasa de rechazo del Qwen3.5-2B original y comparar comportamientos antes y despues de la intervencion de pesos.
- Sistemas de documentacion visualizada: combinando vision y texto, el modelo puede describir graficos o tablas extraidas de PDF y obtener un resumen en castellano o en otros idiomas.
- Chatbot educativo con matematica basica: el entrenamiento de calibracion con gsm8k ayuda a mantener el razonamiento aritmetico en cuantizaciones de bits bajos, adecuado para explicaciones paso a paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas MMLU, HumanEval, GSM8K ni comparativas numericas para las cuantizaciones publicadas.

| Benchmark | Resultado |
|---|---|
| MMLU | no disponible |
| HumanEval | no disponible |
| GSM8K | no disponible |
| Otros | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: ~4,5 GB en Q8_0, ~3,5 GB en Q6_K, ~2,9 GB en Q5_K_M y ~2,4 GB en Q4_K_M (solo pesos; anadir el mmproj y overhead del runtime).
- GPU recomendadas: NVIDIA RTX 3060 / 4060 / 4070 / 4090, Apple Silicon M1/M2/M3/M4 o iGPU con memoria compartida; para despliegue en servidor, A100 o H100 no son necesarios dada la escala.
- Cabe en GPUs consumer: si, en practicamente cualquier GPU con ≥4 GB de VRAM usando Q4_K_M. Tambien funciona en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y llama-server; usar la bandera `--jinja` para soporte completo de la plantilla de chat.
- Latencia y throughput: no disponible en la informacion proporcionada. Por tamano, es esperable alta velocidad en GPU consumer, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Huihui-Qwen3.5-2B-abliterated-GGUF (este) | 2,27 B | no disponible | Apache 2.0 | GGUF via ggufvault, pesos base en huihui-ai | Multimodal, abliterated, Q K-Quant |
| Qwen/Qwen3.5-2B | 2,27 B | no disponible | Apache 2.0 | HF oficial | Base sin abliterar, sin cuantizaciones del mismo autor |
| huihui-ai/Huihui-Qwen3.5-2B-abliterated | 2,27 B | no disponible | Apache 2.0 | HF | Formato safetensors, requiere transformacion a GGUF |
| ggufvault/Huihui-Qwen3.5-2B-abliterated-i1-GGUF | 2,27 B | no disponible | Apache 2.0 | HF | Variantes iMatrix iQuant (IQ4_NL, IQ4_XS, IQ3_M) |

## Limitaciones y advertencias

- La abliteration elimina mecanismos de rechazo y puede aumentar la probabilidad de contenido sensible, ofensivo o sesgado; no es recomendable desplegar sin filtros adicionales en aplicaciones publicas.
- Riesgo de alucinacion esperable en un modelo de ~2B; la calibracion del cuantizador no garantiza fidelidad factual.
- No hay datos oficiales sobre longitud de contexto maxima, idiomas soportados ni benchmarks, por lo que conviene validar casos concretos antes de produccion.
- El soporte multilingue en castellano no esta verificado en la informacion disponible; el modelo base es de origen Qwen y suele cubrir chino e ingles, pero debe comprobarse.
- Las cuantizaciones Q4_K_M y Q5_K_M pueden degradar ligeramente el rendimiento en tareas complejas de vision o tool calling; usar Q6_K/Q8_0 si la VRAM lo permite.
- La licencia Apache 2.0 permite uso comercial, pero el modelo derivado (abliterated) puede chocar con politicas de contenido de plataformas de terceros (Hugging Face endpoints, proveedores de API).
- El repositorio incluye el archivo de proyeccion visual (mmproj); olvidarlo desactiva la capacidad multimodal en llama.cpp y Ollama.
- El modelo tiene 0 likes y ~2.000 descargas en el momento de la consulta; el mantenimiento por parte de ggufvault puede no estar garantizado a largo plazo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Huihui-Qwen3.5-2B-abliterated-GGUF
- Repositorio de cuantizaciones iQuants: https://huggingface.co/ggufvault/Huihui-Qwen3.5-2B-abliterated-i1-GGUF
- Modelo base abliterated: https://huggingface.co/huihui-ai/Huihui-Qwen3.5-2B-abliterated
- Modelo original: https://huggingface.co/Qwen/Qwen3.5-2B
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
