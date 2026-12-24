# litert-community/MiniCPM5-2B

## Resumen

MiniCPM5-2B (LiteRT-LM) es la version cuantizada y empaquetada en formato LiteRT-LM (anteriormente TensorFlow Lite) del modelo openbmb/MiniCPM5-2B, publicada por la comunidad litert-community. El objetivo es la ejecucion completamente en dispositivo (on-device) sobre hardware movil y de borde, sin depender de servidores ni conexion externa.

El modelo base es un LLM de 2.000 millones de parametros orientado a generacion de texto, con soporte de razonamiento en modo "thinking" (canal de pensamiento y `ThinkingConfig` en el runtime) y un diseno allo que lo hace viable en CPUs y GPUs de moviles, portatiles y telefonos. La ficha distribuye cinco ficheros `.litertlm` con distintas recetas de cuantizacion (int4 e int8) y configuraciones de grafos, con tamanos que van de 1,55 GB a 2,56 GB.

Surge como referencia para despliegues de IA en el borde: el repositorio indica validacion en GPU de Mac, en GPU de Android (Galaxy S26, Pixel 11 Pro) y en iPhone 18 Pro, asi como en CPU Linux, todo con la libreria litert-lm en versiones 0.16 a 0.21. La investigacion asociada del modelo base esta referenciada con el identificador arXiv 2506.07900.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia MiniCPM5); no se detalla en la informacion disponible si es denso o hibrido |
| Parametros totales | 2B (segun el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se citan prefill lengths de 1.024 y 128 tokens en algunas variantes) |
| Tipos de cuantizacion | int4 blockwise-32 con OCTAV en lineales + embedding int8; int4 blockwise-32 con GPTQ + embedding int8; int8 dinamico canal a canal (`dynamic_wi8_afp32`) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`) |

## Arquitectura y entrenamiento

MiniCPM5-2B (LiteRT-LM) es una redistribucion cuantizada del modelo base openbmb/MiniCPM5-2B, no un modelo entrenado desde cero. La arquitectura subyacente corresponde a un transformer de la familia MiniCPM5 de 2.000 millones de parametros, con capacidades de razonamiento separadas en un canal de pensamiento (thought channel) que el runtime LiteRT-LM gestiona mediante `ThinkingConfig`.

Las cuantizaciones aplicadas afectan a lineales del transformer, a la tabla de embeddings y a la `lm_head`. La variante int4 de mayor rendimiento usa GPTQ para ajustar los pesos int4 blockwise-32 (en lugar de redondearlos uno a uno), empleando prompts y las respuestas generadas por el modelo base como calibracion. Los grafos de las versiones `_v0200` agrupan query, key y value en una sola operacion, comparten embedding rotacional en un composite de LiteRT, y combinan gate y up del MLP en otra operacion, reduciendo sobrecoste de ejecucion en GPU.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto autoregresiva en ingles y chino.
- Razonamiento explicito en modo "thinking" mediante etiquetas think y configuracion `ThinkingConfig`, con modo desactivado igualmente soportado.
- Resolucion de problemas de matematicas (se citan evaluaciones en GSM8K con thinking activado y desactivado).
- Ejecucion en dispositivo sobre CPU y GPU de telefonos Android (Galaxy S26, Pixel 11 Pro), iPhone 18 Pro y portatiles con GPU (Mac).
- Compatibilidad con plantillas de chat con contenido de mensaje como lista de partes (requerido por la version 0.18.0 o superior de litert-lm en el fichero int4 base).
- Longitud de prefill configurable (1.024 y 128 tokens en las variantes `_v0200`).
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes o multi-step reasoning: no disponible en la informacion proporcionada, salvo el modo thinking.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Asistentes locales en movil: el modelo se ejecuta en CPU y GPU de telefonos Android e iPhone con LiteRT-LM, lo que permite un asistente textual sin conexion con requisitos de memoria acotados (aproximadamente 1,5 a 2,6 GB segun la cuantizacion).
- Aplicaciones de productividad offline en iOS y Android: redaccion, resumen y reescritura de texto en ingles o chino sin enviar datos a la nube, manteniendo la privacidad de la informacion del usuario.
- Razonamiento en el borde con modo "thinking": cuando la respuesta debe ser correcta sobre la rapida, se activa el canal de pensamiento (por ejemplo, en calculos o preguntas de matematicas tipo GSM8K) y se usa la version int8 para asegurar que la cadena de razonamiento termina.
- Despliegue en portatiles y equipos de escritorio con GPU: para desarrolladores que quieren un LLM local de tamano reducido como borrador o coprocesador de texto en aplicaciones de escritorio, usando los ficheros int4 con GPTQ para mayor throughput.
- Evaluacion reproducible para integracion en apps: el repositorio deja claro que fichero usar segun version de litert-lm y plataforma, lo que simplifica la integracion por parte de equipos de desarrollo movil que fijan una version del runtime.
- Traduccion textual basica entre en y zh en escenarios de baja latencia y sin red, siempre que el contexto requerido quepa en la ventana disponible del runtime.
- Investigacion sobre cuantizacion en el borde: comparar GPTQ int4 frente a int4 con OCTAV y frente a int8 mediante el comportamiento descrito en GSM8K y tiempos de prefill.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor menciona cualitativamente comparaciones de GSM8K entre variantes int4 y el uso de una prueba de capital europea (Paris) para verificar correctitud en Linux CPU, Mac GPU, Galaxy S26 y Pixel 11 Pro, pero los valores numericos de esas comparaciones no aparecen en la informacion proporcionada. Tampoco se reportan resultados de MMLU, HumanEval, GSM8K con cifras concretas, ni el throughput medido en tokens por segundo.

## Requisitos de hardware

- VRAM/RAM aproximada para inferencia: 1,55 GB para los ficheros int4 (con `MiniCPM5-2B_int4.litertlm` y su variante `_v0200`), 2,55-2,56 GB para los ficheros int8.
- GPU probadas por el autor: GPU integrada de Mac, GPU de Galaxy S26 (Snapdragon), GPU de Pixel 11 Pro, GPU de iPhone 18 Pro; tambien CPU Linux y CPU (indirectamente) en Android.
- Cabe en GPU de consumo movil de gama alta (Android con Snapdragon y iPhone reciente); para GPU de portatiles y sobremesa no se detallan modelos concretos.
- Opciones de despliegue: runtime LiteRT-LM (libreria `litert-lm`), version 0.16 a 0.21 segun fichero. No se mencionan soporte en vLLM, llama.cpp, Ollama ni TGI.
- Compatibilidad por version: `MiniCPM5-2B_int4.litertlm` requiere litert-lm 0.18.0 o superior; `MiniCPM5-2B_int8.litertlm` requiere 0.16 o superior (la 0.15.0 no puede crear conversacion con el tipo minicpm5); los tres ficheros `_v0200` declaran 0.19.0 como minimo.
- Rendimiento relativo: segun el autor, en Mac GPU, Galaxy S26, Pixel 11 Pro e iPhone 18 Pro, `MiniCPM5-2B_int4_v0200.litertlm` lee un prompt de 1.024 tokens mas rapido que `MiniCPM5-2B_int4.litertlm` y produce respuestas mas rapido; `MiniCPM5-2B_int4_gptq_v0200.litertlm` produce respuestas mas rapido que `_v0200` en Mac GPU, Pixel 11 Pro y Galaxy S26 (en Galaxy S26 solo ligeramente). No se proporcionan cifras en tokens por segundo ni milisegundos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato/plataforma | Observaciones |
|---|---|---|---|---|---|---|
| MiniCPM5-2B (LiteRT-LM) | 2B | no disponible | en, zh | Apache 2.0 | LiteRT-LM (`.litertlm`) | Enfocado a on-device en movil; int4 e int8 |
| openbmb/MiniCPM5-2B (base) | 2B | no disponible | en, zh | Apache 2.0 | pesos del modelo base original | Modelo de referencia sin empaquetar para LiteRT |
| otros modelos 2B de la familia MiniCPM | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la informacion proporcionada |

La comparativa con alternativas de la misma categoria o tamano no se puede completar con los datos disponibles. El propio modelo base es la comparacion directa; no se describen otros modelos de 2.000 millones de parametros en la informacion facilitada.

## Limitaciones y advertencias

- La informacion disponible no documenta sesgos conocidos; al ser un modelo base minimo de 2B y cuantizado a int4, es esperable una tasa de error mayor que en modelos de mayor tamano, pero no se aportan cifras.
- Riesgo de alucinacion no cuantificado en la informacion disponible; debe evaluarse en el dominio de aplicacion antes de produccion.
- Idiomas limitados a en y zh; no se garantiza un comportamiento adecuado en castellano u otros idiomas.
- Contexto maximo no documentado; las variantes usan prefill de 1.024 o 128 tokens, lo que sugiere ventanas reducidas para conversaciones largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base openbmb/MiniCPM5-2B.
- Compatibilidad de runtime estricta: usar el fichero equivocado con una version de litert-lm anterior al minimo declarado impide crear la conversacion o provoca fallos.
- La variante int8 se recomienda cuando el razonamiento debe completarse; con int4 y thinking activado se observan cierres de razonamiento menos fiables segun el autor.
- No se han probado todos los ficheros en todas las plataformas: en particular, no se ha ejecutado el fichero GPTQ int4 en iPhone, ni los int8 en iPhone, ni las variantes `_v0200` en GPU de Windows o Linux.
- El soporte de tool calling y agentes no esta documentado, por lo que no debe asumirse en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/MiniCPM5-2B
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- LiteRT-LM (documentacion y runtime): https://ai.google.dev/edge/litert-lm
- Conversiones oficiales models/minicpm5 de LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM/blob/main/models/minicpm5/README.md
- Carpeta de configuracion models/minicpm5 (commit referenciado): https://github.com/google-ai-edge/LiteRT-LM/tree/4a363c07/models/minicpm5
- Repositorio relacionado de conversion int4: https://huggingface.co/mlboydaisuke/MiniCPM5-2B-LiteRT
- Paper referenciado en las etiquetas: arXiv 2506.07900 (`https://arxiv.org/abs/2506.07900`)
