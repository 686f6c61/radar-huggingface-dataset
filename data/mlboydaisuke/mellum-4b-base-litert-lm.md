# mlboydaisuke/Mellum-4b-base-LiteRT-LM

## Resumen

Mellum-4b-base LiteRT-LM es una conversión cuantizada a int8 del modelo JetBrains/Mellum-4b-base, un modelo de autocompletado de código (fill-in-the-middle) desarrollado por JetBrains. El artefacto, publicado por el usuario mlboydaisuke, empaqueta los pesos en un único archivo `.litertlm` de 4,12 GB pensado para ejecutarse con el runtime LiteRT-LM de Google AI Edge sobre CPU (Linux x86-64 y Apple Silicon) o GPU de Mac.

El modelo resuelve la tarea de completar huecos de código: se le entrega el código anterior y posterior a un hueco y genera el fragmento intermedio. No es un modelo instructivo ni de chat, sino una base preentrenada para autocompletado, por lo que no incluye plantilla de conversación. Su relevancia radica en que permite ejecutar un modelo de código de 4.000 millones de parámetros en hardware de consumo sin GPU dedicada, con un formato de pesos optimizado para inferencia local.

La conversión mantiene la licencia Apache-2.0 del modelo original y se distribuye como un único archivo int8 con un límite práctico de 4.096 tokens por petición (prompt más salida), aunque el modelo original se entrenó con 8.192.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (según modelo base JetBrains/Mellum-4b-base; detalles internos no disponibles) |
| Parametros totales | 4.000 millones (aproximado, según nombre del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens en este archivo (prompt + salida); el original se entrenó con 8.192 |
| Tipos de cuantizacion | int8 |
| Idiomas soportados | No disponible (modelo orientado a código; idiomas naturales no especificados) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM), archivo único de 4,12 GB |

## Arquitectura y entrenamiento

El modelo base JetBrains/Mellum-4b-base es un transformer de aproximadamente 4.000 millones de parámetros especializado en código, entrenado para la tarea de fill-in-the-middle (rellenar un hueco entre código anterior y posterior). La model card del modelo original no se incluye en la información disponible, por lo que no se detallan la composición del dataset, el número de tokens de entrenamiento ni si hubo fases de RLHF o DPO.

La conversión a LiteRT-LM se realizó con LiteRT Torch 0.11.1 y el builder de LiteRT-LM 0.20.1 a partir de la revisión `83cce2605fbdf6a3868627e9b0a5924e0072b94d` del modelo original. Los pesos están cuantizados a int8 y el archivo solicita activaciones de 32 bits cuando se ejecuta en GPU (con el valor por defecto de 16 bits, 7 de 8 prompts cortos de prueba fallaron la comprobación frente a las continuaciones del original). El archivo no incluye plantilla de chat, igual que el original. El formato de prompt esperado es el del autor: `<filename>` con el nombre de archivo, `<fim_suffix>` con el código posterior al hueco, `<fim_prefix>` con el código anterior y `<fim_middle>` como marcador de generación.

## Capacidades

- Autocompletado de código fill-in-the-middle: genera el fragmento que falta entre código anterior y posterior.
- Generación de texto orientada a código (modelo base, no instructivo).
- Soporte de contexto de proyecto: la model card del autor permite anteponer otros archivos del proyecto, cada uno tras su etiqueta `<filename>`.
- No soporta tool calling ni function calling (es un modelo base sin ajuste instructivo).
- No soporta agentes ni razonamiento multi-paso de forma nativa.
- No dispone de modo de pensamiento (thinking), visión ni audio.
- Capacidades multilingües de lenguaje natural: no disponibles; el foco es código.

## Casos de uso

- Autocompletado en el editor: integrar el modelo en un plugin de IDE que envíe el código anterior y posterior al cursor con el formato `<fim_prefix>`/`<fim_suffix>`/`<fim_middle>` y recorte la salida en el primer salto de línea. Adecuado porque el modelo está específicamente entrenado para esta tarea y cabe en CPU de portátil.
- Generación de tests unitarios a partir de una firma de función: colocar la firma y el código de test existente como prefijo y sufijo para que el modelo rellene el cuerpo del test. Útil en entornos sin GPU donde no se quiere depender de servicios en la nube.
- Relleno de funciones incompletas en refactorizaciones: dado un esqueleto con `pass` o `TODO`, el modelo propone la implementación. Apropiado por su formato FIM nativo y su bajo requisito de memoria (7,2 GB de RSS en CPU Linux).
- Asistente local en portátiles Apple Silicon: ejecución en GPU de Mac (M4 Max verificado) con unos 11,3 GB de huella de memoria pico, útil para desarrolladores que trabajan sin conexión.
- Generación de código en pipelines de documentación: completar ejemplos de código en documentación técnica a partir del contexto circundante, aprovechando que el modelo imita el estilo del repositorio.
- Prototipado de herramientas de análisis de código: usar el modelo para proponer líneas candidatas en tareas de detección de errores o sugerencias de parche, siempre con revisión humana posterior.

## Benchmarks y rendimiento

Evaluación realizada por el autor de la conversión sobre 40 problemas de la parte de una sola línea de HumanEval Infilling, con decodificación greedy y recorte en el primer salto de línea:

| Configuracion | Problemas superados |
|---|---|
| Original en PyTorch (bf16, Linux) | 23 / 40 |
| Este archivo, CPU Linux x86-64 | 24 / 40 |
| Este archivo, CPU Apple M4 Max | 24 / 40 |
| Este archivo, GPU Apple M4 Max | 25 / 40 |

El archivo generó la misma línea que el original en 34 problemas en cada CPU y 35 en GPU. El autor advierte que 40 problemas son insuficientes para concluir equivalencia general. El modelo original reporta 66,21 % pass@1 en la parte de una sola línea de HumanEval Infilling según su propia model card.

## Requisitos de hardware

- VRAM/memoria: el archivo pesa 4,12 GB; en CPU Linux el pico de RSS fue de 7,2 GB y se generó una caché de 3,73 GB junto al modelo. En GPU de Mac el pico de memoria fue de aproximadamente 11,3 GB.
- GPU recomendadas: no se especifican GPU dedicadas; se ha verificado en CPU Linux x86-64, CPU Apple M4 Max y GPU Apple M4 Max.
- Cabe en hardware de consumo: sí, en CPU de escritorio o portátil con al menos 8 GB de RAM libre, y en Apple Silicon con GPU integrada.
- Opciones de despliegue: runtime LiteRT-LM (`litert-lm==0.20.1`), con backend `lm.Backend.CPU(thread_count=N)` o `lm.Backend.GPU()`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles; el autor indica que la velocidad sigue en ajuste.
- Límite práctico: prompts de 5.000 líneas cortas fallaron en `run_prefill` con `RuntimeError` en CPU Linux; 1.000 líneas funcionaron.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Mellum-4b-base LiteRT-LM (este) | ~4B | 4.096 (archivo); 8.192 (entrenamiento) | `.litertlm` int8 | Apache-2.0 | Conversión para LiteRT-LM, CPU/GPU Mac |
| JetBrains/Mellum-4b-base | ~4B | 8.192 | safetensors (bf16) | Apache-2.0 | Original en PyTorch; 66,21 % pass@1 en HumanEval Infilling de una línea |
| Otros modelos de código de ~4B | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- Es un modelo base sin ajuste instructivo ni plantilla de chat: no debe usarse como asistente conversacional sin un ajuste adicional.
- La salida puede extenderse más allá del hueco: en 15 de 40 problemas en CPU Linux superó la primera línea, por lo que conviene recortar en el editor.
- Límite de contexto reducido a 4.096 tokens en este archivo (frente a 8.192 del original); archivos largos pueden provocar errores en `run_prefill`.
- Riesgo de código inseguro o con vulnerabilidades: el autor del modelo original advierte que las sugerencias no deben asumirse seguras.
- El modelo tiende a escribir código en el estilo de repositorios open source públicos, lo que puede introducir sesgos de estilo.
- No se ha probado en teléfonos móviles.
- En GPU de Mac es necesario solicitar activaciones de 32 bits; con el valor por defecto de 16 bits la fidelidad frente al original se degrada.
- La evaluación de la conversión se basa en solo 40 problemas, insuficiente para garantizar equivalencia general con el original.
- Licencia Apache-2.0: permite uso comercial con atribución y aviso de licencia, sin restricciones adicionales conocidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlboydaisuke/Mellum-4b-base-LiteRT-LM
- Modelo base: https://huggingface.co/JetBrains/Mellum-4b-base
- Repositorio LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Repositorio LiteRT Torch: https://github.com/google-ai-edge/litert-torch
- Dataset HumanEval Infilling: https://huggingface.co/datasets/loubnabnl/humaneval_infilling
