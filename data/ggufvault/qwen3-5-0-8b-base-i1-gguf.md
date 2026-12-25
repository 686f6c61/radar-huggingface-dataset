# ggufvault/Qwen3.5-0.8B-Base-i1-GGUF

## Resumen

`ggufvault/Qwen3.5-0.8B-Base-i1-GGUF` es una coleccion de cuantizaciones GGUF de tipo `IQ*` (no lineales, generadas con llama.cpp) del modelo base `Qwen/Qwen3.5-0.8B-Base` de Alibaba Qwen. El repositorio lo mantiene el usuario `ggufvault` y su objetivo es permitir la ejecucion local del modelo en entornos con recursos muy limitados: Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo subyacente tiene 772.845.888 parametros (aproximadamente 0,77 B; el autor de la cuantizacion indica 873M) y una arquitectura declarada como `Qwen3_5ForConditionalGeneration`. El paquete de cuantizacion incluye proteccion de tensores de salida y de embedding en `Q8_0`, calibracion con el corpus `bartowski_v6` (mezcla de chat, tool calling, codigo y chain-of-thought) y una plantilla de chat ChatML con soporte para vision (imagen y video), lo que convierte este repo en una opcion practica para desplegar un modelo pequeno multimodal en portatiles y GPUs de consumo.

Su relevancia actual radica en que ofrece variantes `IQ4_NL`, `IQ4_XS` e `IQ3_M` de un modelo de menos de 1.000 millones de parametros, con licencia Apache 2.0 y exportacion lista para motores de inferencia locales, algo especialmente util para prototipado rapido, aplicaciones embebidas y pipelines de agentes con presupuesto de memoria muy ajustado. El repositorio acumula 2.552 descargas y ocupa 1,8 GB en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForConditionalGeneration` (transformer, segun la model card) |
| Parametros totales | 772.845.888 (metadatos del Hub); 873M segun el autor de la cuantizacion |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (proteccion de tensores de salida y embedding en Q8_0) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (generados con llama.cpp, compatibles con Ollama, LM Studio, Jan y Open WebUI) |

## Arquitectura y entrenamiento

El repositorio no contiene entrenamiento propio: es una cuantizacion del checkpoint base `Qwen/Qwen3.5-0.8B-Base`, cuya arquitectura el autor identifica como `Qwen3_5ForConditionalGeneration`. La plantilla Jinja2 incrustada incluye marcadores de vision (`<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>`, `<|vision_end|>`) y recuento de imagenes y videos, lo que apunta a un modelo multimodal de tipo image-text-to-text, aunque la model card no detalla la arquitectura concreta del codificador visual. Tampoco se especifican el numero de capas, la dimension de atencion ni la ventana de contexto.

La cuantizacion se ha realizado con llama.cpp mediante cuantizacion con matriz de importancia (imatrix). El perfil de calibracion se denomina `sota_protect` con corpus de referencia `bartowski_v6`, descrito como una mezcla estratificada de chat multi-turno, function/tool calling, razonamiento matematico y fragmentos de codigo. La composicion declarada del dataset de calibracion es `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. No se documentan datos de entrenamiento del modelo base, ni fases de RLHF o DPO.

## Capacidades

- Generacion de texto en un modelo base de menos de 1.000 millones de parametros, con plantilla de chat ChatML (stop tokens `<|im_end|>` y `<|im_start|>`).
- Soporte de tool calling / function calling mediante el formato `<tool_call>` documentado en la model card.
- Manejo de contenido multimodal: la plantilla admite items de tipo imagen y video, aunque no se detalla la calidad ni el soporte real del codificador visual en estos GGUF.
- Capacidad de razonamiento en modo cadena de pensamiento, dada la inclusion de `gsm8k` en el corpus de calibracion y la denominacion "Thinking-Ready" de la plantilla.
- Generacion de codigo y fragmentos de programacion, alineada con la inclusion de `python_code_instructions_18k_alpaca` en la calibracion.
- Ejecucion local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI gracias al formato GGUF.
- Idiomas soportados: no disponible en la informacion proporcionada.

## Casos de uso

- Prototipado de asistentes conversacionales locales: el modelo se puede cargar via Ollama o LM Studio con la plantilla ChatML ya incrustada y responder en un portatil sin GPU dedicada, lo que acelera la iteracion sobre prompts y flujos conversacionales antes de pasar a un modelo mayor.
- Agentes sencillos con function calling: la plantilla documenta el formato de llamadas a herramientas, por lo que se puede construir un asistente que invoque funciones externas (consultas a APIs, lectura de ficheros o calculadoras) en entornos con pocos recursos.
- Clasificacion y etiquetado de texto por lotes: con 0,77 B de parametros y cuantizaciones de tipo `IQ4`, es viable procesar grandes volumenes de documentos en CPU o en GPUs de gama baja para tareas de etiquetado, extraccion de entidades o resumen corto.
- Analisis de imagenes en entornos embebidos: la plantilla admite imagenes y videos, de modo que puede usarse como descriptor o clasificador basico de imagenes en aplicaciones de escritorio o edge que no pueden alojar modelos multimodales mayores.
- Generacion asistida de codigo para scripts cortos: los fragmentos de codigo Python presentes en el corpus de calibracion y el tamano reducido lo hacen adecuado para autocompletado o generacion de funciones cortas en integraciones de editor o CI ligeras.
- Bot de atencion al cliente de bajo coste: desplegado con llama.cpp o vLLM en modo CPU/GPU mixto, puede gestionar conversaciones sencillas con la plantilla ChatML y los tokens de parada ya definidos, siempre que el contexto no requiera ventanas muy largas.
- Filtrado y moderacion preliminar: como primera etapa de un pipeline de moderacion, el modelo puede clasificar mensajes o sugerir etiquetas antes de delegar en un modelo de mayor tamano, reduciendo coste computacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de cuantizaciones `IQ4_NL`, `IQ4_XS` e `IQ3_M` de un modelo de ~0,77 B de parametros, la huella de pesos se situa en el rango de aproximadamente 0,4 a 0,6 GB, mas la memoria necesaria para el contexto y el estado de atencion (no disponible en detalle). El repositorio completo ocupa 1,8 GB porque incluye todas las variantes.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, cabe en cualquier GPU con 1-2 GB de VRAM libre (GTX 1650, RTX 3050, RTX 4060, integradas de Apple Silicon con Metal) y tambien en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo actual gracias al tamano inferior a 1.000 millones de parametros y a las cuantizaciones de 3-4 bits.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, segun la model card; tambien es compatible con transformers por los metadatos del Hub, aunque el artefacto principal es GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/Qwen3.5-0.8B-Base-i1-GGUF (este) | 772.845.888 | no disponible | sin benchmarks publicados | Apache 2.0 | GGUF en el Hub; 2.552 descargas |
| Qwen/Qwen3.5-0.8B-Base | 772.845.888 (metadatos) | no disponible | sin datos en la informacion disponible | Apache 2.0 | pesos originales en el Hub |
| ggufvault/Qwen3.5-0.8B-Base-GGUF (K-quants estandar) | 772.845.888 | no disponible | sin datos en la informacion disponible | Apache 2.0 | Q8_0, Q6_K, Q5_K_M, Q4_K_M en el Hub |

No se dispone en la informacion proporcionada de otros modelos comparables de la misma categoria (menos de 1.000 millones de parametros y formato GGUF) con datos verificables de rendimiento.

## Limitaciones y advertencias

- Es un modelo base (`Base`), no un modelo ajustado para instrucciones: el comportamiento conversacional depende de la plantilla ChatML y del prompting, y puede ser menos fiable que un checkpoint instruct en tareas de seguimiento de instrucciones.
- No hay benchmarks publicados, por lo que no se puede verificar el rendimiento real en tareas de razonamiento, codigo o vision; la evaluacion debe hacerse sobre casos propios.
- Riesgo de alucinacion elevado por el tamano reducido (menos de 1.000 millones de parametros), especialmente en contextos largos, matematicas complejas y preguntas factuales.
- La model card no detalla sesgos conocidos, idiomas soportados ni la longitud de contexto efectiva, lo que limita el diseno de aplicaciones sensibles a comportamiento multilingue o a ventanas largas.
- Aunque la plantilla incluye marcadores de vision, no se documenta el estado del codificador visual en los archivos GGUF ni su calidad; conviene validar el comportamiento multimodal antes de produccion.
- Las cuantizaciones `IQ3_M` e `IQ4_XS` introducen perdida adicional frente a los pesos originales; se recomienda comparar con la variante `IQ4_NL` o con los K-quants del repo hermano `ggufvault/Qwen3.5-0.8B-Base-GGUF`.
- Licencia Apache 2.0: permite uso comercial y modificaciones con atribucion, sin clausulas de uso aceptable especificas documentadas en la informacion disponible; aun asi, conviene revisar los terminos del modelo base de Qwen.
- El repositorio no tiene likes ni documentacion extensa mas alla de la model card; soporte y mantenimiento dependen del autor `ggufvault`.

## Enlaces

- Hugging Face: https://huggingface.co/ggufvault/Qwen3.5-0.8B-Base-i1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Cuantizaciones K-quants estandar del mismo autor: https://huggingface.co/ggufvault/Qwen3.5-0.8B-Base-GGUF
- Perfil del autor en el Hub: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibracion OpenHermes-2.5: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset python_code_instructions_18k_alpaca: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
