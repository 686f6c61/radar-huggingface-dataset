# jeremyfowers/NVIDIA-Nemotron-3-Nano-4B-NPU2

## Resumen
NVIDIA-Nemotron-3-Nano-4B-NPU2 es una conversion del modelo NVIDIA-Nemotron-3-Nano-4B (publicado por NVIDIA en formato GGUF) realizada por el usuario jeremyfowers al formato q4nx de FastFlowLM, pensado para ejecutarse en la NPU XDNA 2 de los procesadores AMD Ryzen AI. El modelo original es un hibrido Mamba-2 / atencion de 4.000 millones de parametros, y esta variante lo adapta para inferencia local en hardware AMD con aceleracion NPU.

La relevancia de esta ficha radica en que demuestra una via practica para ejecutar modelos de lenguaje modernos sobre NPU integradas en ordenadores personales con Ryzen AI, sin depender exclusivamente de GPU. El modelo conserva soporte de tool calling, ventana de contexto configurable de hasta 256k tokens (32k por defecto) y un modo de razonamiento opcional activable mediante el comando `/think`.

El repositorio ocupa 3,3 GB y se distribuye bajo la NVIDIA Nemotron Open Model License, con el framework FastFlowLM como libreria de ejecucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba-2 / atencion (familia Nemotron-H) |
| Parametros totales | 4B (segun el nombre del modelo; desglose exacto no disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 256k tokens (32k por defecto) |
| Tipos de cuantizacion | Q4_1 en pesos, Q8_0 en LM head (formato q4nx) |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Nemotron Open Model License |
| Formato de pesos | q4nx (FastFlowLM); modelo base en GGUF |

## Arquitectura y entrenamiento
El modelo sigue la familia Nemotron-H de NVIDIA, una arquitectura hibrida que combina capas Mamba-2 con capas de atencion. La mayor parte de las capas son Mamba-2, que mantienen un estado de tamano fijo en lugar de una cache KV creciente; esto explica que la velocidad de decodificacion apenas se degrade al aumentar el contexto. El modelo base fue entrenado por NVIDIA, pero en la informacion disponible no se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion practica de esta variante es la conversion al formato q4nx de FastFlowLM para ejecutar en la NPU XDNA 2 de Ryzen AI. El prefill se ejecuta integramente en la NPU; el decode se reparte entre NPU y 3 hilos de CPU que calculan una cuarta parte de cada proyeccion. La variable de entorno `FLM_NEMOTRON_GEMV_SPLIT=1` permite mantener el decode completamente en la NPU, a costa de reducir el rendimiento a unos 17 tok/s.

## Capacidades
- Generacion de texto y razonamiento, con modo de pensamiento opcional activable con `/think` (desactivado por defecto).
- Soporte de tool calling / function calling.
- Capacidades de agente y razonamiento multi-paso derivadas del soporte de tool calling.
- Contexto largo de hasta 256k tokens, con 32k por defecto.
- Ejecucion en NPU AMD Ryzen AI (XDNA 2) mediante FastFlowLM.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso
- Asistente local en portatil o mini-PC con Ryzen AI: el modelo se ejecuta en la NPU integrada mediante `flm run nemotron3-nano:4b`, permitiendo un asistente de texto sin GPU dedicada y con consumo reducido.
- Agentes con tool calling en escritorio: el soporte de function calling permite integrar el modelo en flujos que consultan APIs locales o herramientas del sistema operativo.
- Procesamiento de documentos largos: gracias a la ventana de hasta 256k tokens, puede resumir o responder preguntas sobre contratos, informes o codigo extenso sin truncar el contexto.
- Chat multi-turno con contexto creciente: la arquitectura Mamba-2 mantiene estable la velocidad de decode al alargar la conversacion, lo que resulta adecuado para sesiones largas de atencion al usuario.
- Generacion de codigo asistida en IDE local: el modelo puede integrarse en extensiones de editor que ejecuten inferencia en la NPU del equipo del desarrollador.
- Prototipado de aplicaciones de IA en entornos sin GPU: util para investigadores que necesitan validar pipelines de agentes en hardware AMD con NPU.
- Razonamiento con modo think: activando `/think` se obtienen respuestas con cadena de razonamiento para tareas de matematicas o logica, a costa de mayor latencia.

## Benchmarks y rendimiento
Rendimiento medido con `flm bench nemotron3-nano:4b -c 8192` en un AMD Ryzen AI MAX+ 395 (Linux), comparado con Qwen3-4B en la misma maquina:

| Contexto | Prefill (tok/s) | Decode (tok/s) | Qwen3-4B prefill (tok/s) | Qwen3-4B decode (tok/s) |
|---|---|---|---|---|
| 1k | 578 | 21,3 | 564 | 20,2 |
| 2k | 654 | 20,9 | 636 | 19,0 |
| 4k | 717 | 20,6 | 655 | 17,1 |
| 8k | 699 | 19,8 | 620 | 14,2 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware
- VRAM/espacio: el repositorio ocupa 3,3 GB en disco; al ejecutarse en NPU, el consumo de memoria del sistema debe contemplar el modelo cuantizado en q4nx.
- Hardware objetivo: NPU XDNA 2 de procesadores AMD Ryzen AI; el benchmark se realizo en un Ryzen AI MAX+ 395.
- GPU dedicada: no es necesaria; el modelo esta pensado para ejecutarse en NPU con apoyo de CPU.
- Despliegue: FastFlowLM (`flm run nemotron3-nano:4b`). No se indica soporte para vLLM, llama.cpp, Ollama o TGI en esta variante.
- Throughput: prefill entre 578 y 717 tok/s y decode entre 19,8 y 21,3 tok/s segun contexto en el hardware de referencia; con `FLM_NEMOTRON_GEMV_SPLIT=1` el decode baja a unos 17 tok/s.
- Reparto de computo: prefill en NPU; decode en NPU con 3 hilos de CPU colaborando en una cuarta parte de cada proyeccion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (decode en Ryzen AI MAX+ 395) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3-Nano-4B-NPU2 | 4B | Hasta 256k (32k por defecto) | 19,8-21,3 tok/s (1k-8k) | NVIDIA Nemotron Open Model License | Hugging Face (FastFlowLM) |
| Qwen3-4B (qwen3-it:4b) | 4B | no disponible | 14,2-20,2 tok/s (1k-8k) | no disponible en la informacion | Ejecutable en FastFlowLM |
| NVIDIA-Nemotron-3-Nano-4B-GGUF (base) | 4B | no disponible | no disponible | NVIDIA Nemotron Open Model License | Hugging Face |

La ventaja principal de Nemotron-3-Nano-4B-NPU2 frente a Qwen3-4B en este hardware es la menor degradacion del decode al crecer el contexto, atribuible a las capas Mamba-2.

## Limitaciones y advertencias
- Modelo de 4B parametros: capacidad de razonamiento y conocimiento limitada frente a modelos de mayor tamano; riesgo de alucinacion en tareas de conocimiento factual.
- Idiomas soportados no documentados en la informacion disponible; no se garantiza un rendimiento multilingue homogeneo.
- La licencia NVIDIA Nemotron Open Model License no es una licencia open source estandar; es necesario revisar sus terminos antes de uso comercial.
- Dependencia de FastFlowLM y de la NPU XDNA 2: no es portable a otros backends sin reconversion.
- El modo de razonamiento (`/think`) esta desactivado por defecto; activarlo incrementa la latencia.
- El reparto de decode entre NPU y CPU puede introducir variabilidad segun la carga del sistema.
- Repositorio con muy pocas descargas y sin likes en el momento de la consulta; es una conversion de terceros, no una publicacion oficial de NVIDIA.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/jeremyfowers/NVIDIA-Nemotron-3-Nano-4B-NPU2
- Modelo base en GGUF: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-GGUF
- Licencia NVIDIA Nemotron Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
