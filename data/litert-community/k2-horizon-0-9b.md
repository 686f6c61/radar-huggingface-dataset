# litert-community/K2-Horizon-0.9B

## Resumen

K2-Horizon-0.9B es un modelo de generacion de texto de 0,9B parametros desarrollado por el Institute of Foundation Models (IFM), distribuido en formato LiteRT-LM cuantizado a int8 por la comunidad litert-community. LiteRT-LM es el runtime de Google para modelos de lenguaje en dispositivos, orientado a ejecucion local en GPU y CPU de movil, portatil y escritorio. El archivo ocupa 1,1 GB y se ejecuta con la libreria `litert-lm` (version 0.19.0 o superior).

El modelo esta pensado para inferencia en el borde (edge): la model card reporta ejecucion en la GPU de un Apple M4 Max con 128 GB, en la CPU de un x86-64 (Intel Core Ultra 9 386H) con 2,7 GB de memoria, y en las GPU de un Galaxy S26 y un Pixel 9 Pro. En una prueba de velocidad en Apple M5 Max con prompt de 1.024 tokens, respuesta de 256 y contexto de 2.048, alcanzo 327 tokens por segundo en modo greedy.

Es relevante porque demuestra la viabilidad de modelos con modo de razonamiento (thinking) en un tamano sub-1B ejecutable en telefonos, aunque con una limitacion importante: el contexto total es de 4.096 tokens compartidos entre entrada, pensamiento y respuesta, mientras que IFM recomienda al menos 32.768 tokens de salida para el modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base IFM/K2-Horizon-0.9B) |
| Parametros totales | 0,9B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4.096 tokens (entrada + pensamiento + respuesta) |
| Tipos de cuantizacion | int8 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base IFM/K2-Horizon-0.9B en la informacion proporcionada. Se trata de un modelo de generacion de texto con modo de razonamiento explicito: la model card menciona que el modelo produce un "thought" (pensamiento) antes de la respuesta, con un presupuesto de tokens configurable mediante `ThinkingConfig(thinking_token_budget=...)` y un parametro `reasoning_effort` con valores `high`, `medium` y `low`. No existe un interruptor para desactivar el razonamiento.

El archivo distribuido es una cuantizacion int8 del modelo base, generada para el runtime LiteRT-LM de Google. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas mas alla del propio runtime LiteRT-LM y el mecanismo de razonamiento con presupuesto de tokens.

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento explicito con modo thinking: el modelo emite un pensamiento antes de la respuesta, con presupuesto de tokens configurable (por defecto 1.024 tokens en el script de ejemplo) y nivel de esfuerzo (`high`, `medium`, `low`).
- Aritmetica basica y problemas de logica sencillos (el ejemplo de la model card resuelve un calculo de duracion de trayecto).
- Ejecucion local en GPU y CPU mediante LiteRT-LM, incluyendo GPU de moviles Android (Snapdragon SM8850, Pixel 9 Pro) y GPU de Apple Silicon.
- Muestreo configurable: temperatura, top-p, top-k y semilla fija para reproducibilidad.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni capacidades multimodales.

## Casos de uso

- Asistentes locales en movil: el modelo cabe en 1,1 GB y se ejecuta en la GPU de telefonos Android (Galaxy S26, Pixel 9 Pro) con contexto de 4.096 tokens, adecuado para preguntas cortas y respuestas rapidas sin conexion a red.
- Aplicaciones de escritorio en Apple Silicon: con 2,0 GB de memoria en la GPU de un M4 Max y 327 tokens/s en M5 Max, sirve para autocompletado, resumenes breves y Q&A local en herramientas de productividad.
- Clasificacion y extraccion de informacion en edge: para tareas de una sola pregunta y respuesta corta (etiquetado, extraccion de campos, normalizacion de texto) donde no se necesita contexto largo.
- Educacion y calculo basico: el modelo resuelve problemas aritmeticos sencillos con razonamiento visible, util en apps de apoyo escolar que muestran el paso a paso.
- Prototipado de pipelines LiteRT-LM: sirve como modelo de referencia para validar integraciones con `litert-lm` antes de escalar al modelo de 7B de la misma familia.
- Inferencia en CPU x86-64 sin GPU: con 2,7 GB de memoria en CPU, es viable para entornos de servidor ligeros o contenedores sin acelerador, siempre que las consultas sean cortas.
- Evaluacion de modelos con thinking en dispositivos: util para investigar el comportamiento del razonamiento con presupuesto de tokens limitado y comparar niveles de esfuerzo (`high`/`medium`/`low`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento reportados son de velocidad de inferencia:

| Prueba | Hardware | Resultado |
|---|---|---|
| Velocidad (prompt 1.024, respuesta 256, contexto 2.048, greedy) | Apple M5 Max (GPU) | 327 tokens/s |
| Memoria en ejecucion | Apple M4 Max (GPU) | 2,0 GB |
| Memoria en ejecucion | CPU x86-64 (Intel Core Ultra 9 386H) | 2,7 GB |
| Correccion en preguntas cortas (contexto 4.096) | Galaxy S26 (GPU), Pixel 9 Pro (GPU) | 2 preguntas correctas en cada dispositivo |

## Requisitos de hardware

- VRAM/memoria estimada: 2,0 GB en GPU de Apple M4 Max; 2,7 GB en CPU x86-64; archivo de 1,1 GB en disco.
- GPU recomendadas: Apple M4 Max y M5 Max (probado); GPU de Galaxy S26 (Snapdragon SM8850) y Pixel 9 Pro (probado). No se probo GPU en Linux, CPU de Mac, Windows fuera de WSL, iPhone ni CPU de telefono.
- Cabe en GPU consumer y en moviles de gama alta; no se especifican requisitos minimos para GPUs NVIDIA o AMD.
- Opciones de despliegue: LiteRT-LM 0.19.0 o superior (probado con 0.21.0) via Python 3.11+; backend GPU o CPU (`lm.Backend.GPU()` / `lm.Backend.CPU()`).
- Latencia y throughput: 327 tokens/s en Apple M5 Max con GPU y configuracion indicada; no se reportan latencias para el resto de dispositivos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| K2-Horizon-0.9B (este) | 0,9B | 4.096 | Apache 2.0 | LiteRT-LM int8 | Hugging Face (litert-community) |
| K2-Horizon-7B | 7B | no disponible | no disponible | LiteRT-LM (6,66 GB) | Hugging Face (litert-community) |
| IFM/K2-Horizon-0.9B (base) | 0,9B | no disponible (recomienda 32.768 de salida) | no disponible | no disponible | Hugging Face (IFM) |

La comparativa con modelos de otras familias no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Contexto muy limitado: 4.096 tokens compartidos entre entrada, pensamiento y respuesta, frente a los 32.768 tokens de salida que recomienda IFM para el modelo original. La model card desaconseja usarlo para problemas largos.
- Sin interruptor para desactivar el razonamiento: el pensamiento consume parte del presupuesto de contexto y, en esfuerzo `high`, LiteRT-LM corta el pensamiento a 1.024 tokens para dejar espacio a la respuesta.
- Modo greedy problematico: con decodificacion greedy el modelo puede repetir una frase hasta agotar el pensamiento; se recomienda muestreo con temperatura 0,6 y top-p 0,95 (top-k 64 en el ejemplo). Si se define un `SamplerConfig` propio sin `top_k`, LiteRT-LM usa greedy.
- No se ha medido si las respuestas del archivo cuantizado son peores que las del modelo original.
- Solo soporta ingles y chino; no hay datos sobre otros idiomas.
- No se documentan capacidades de tool calling, agentes, vision ni audio.
- Riesgo de alucinacion no evaluado en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base IFM/K2-Horizon-0.9B tiene licencia no disponible en la informacion proporcionada, lo que conviene verificar antes de produccion.
- Compatibilidad de plataformas limitada: no se probo en GPU Linux, CPU de Mac, Windows nativo, iPhone ni CPU de telefono.
- El script de ejemplo recarga el archivo en cada pregunta; para uso en produccion habria que mantener el motor cargado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/K2-Horizon-0.9B
- Modelo base IFM/K2-Horizon-0.9B: https://huggingface.co/IFM/K2-Horizon-0.9B
- Version 7B de la familia: https://huggingface.co/litert-community/K2-Horizon-7B
- Repositorio LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
