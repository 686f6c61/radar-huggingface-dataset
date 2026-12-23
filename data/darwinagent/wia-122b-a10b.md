# darwinagent/WIA-122B-A10B

## Resumen

WIA-122B-A10B es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por el proyecto World Intelligence Agent (WIA) y publicado bajo el identificador darwinagent/WIA-122B-A10B en Hugging Face. Se trata de una variante "world model" (Cot) disenada para predecir observaciones condicionadas por acciones en entornos digitales como Android, MCP, sistemas operativos de escritorio, busqueda, tareas de ingenieria de software (SWE), terminal y web. No es un asistente conversacional de proposito general, sino una herramienta orientada a la evaluacion e investigacion de modelos del mundo.

El modelo parte de Qwen3.5-122B-A10B como inicializacion y, a diferencia de otras escalas de la familia WIA-WM, es una variante entrenada exclusivamente con refuerzo (RL-only): no emplea WIA-CPT ni SFT de world model. Su ejecucion de RL utiliza un conjunto RL-v1 filtrado y rebalanceado, rollouts en modo think y una recompensa que combina la puntuacion de un juez LLM (0,9) con similitud semantica (0,1).

Con 122 mil millones de parametros totales y 10 mil millones activos, el modelo es relevante ahora porque publica resultados competitivos en WIA-Bench frente a modelos propietarios y de codigo abierto de gran escala, especialmente en los dominios de Search, SWE y Terminal, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_5_moe), variante world-model (Cot) |
| Parametros totales | 122B (segun denominacion del modelo; recuento no verificado) |
| Parametros activos | 10B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos (MoE) heredada de Qwen3.5-122B-A10B, con 122B parametros totales y 10B activos por token. La variante WIA-WM anade la capacidad de predecir observaciones condicionadas por acciones (Cot, chain-of-thought de mundo) en siete dominios: Android, MCP, OS, Search, SWE, Terminal y Web.

El entrenamiento es exclusivamente por refuerzo (RL-only). Se inicializa directamente desde Qwen3.5-122B-A10B sin pasar por WIA-CPT ni por SFT de world model. El proceso de RL usa un conjunto RL-v1 filtrado y rebalanceado, rollouts en modo think (etiquetas think) y una funcion de recompensa compuesta: 0,9 de peso para la puntuacion de un juez LLM y 0,1 para similitud semantica. No se dispone de datos sobre el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Prediccion de observaciones condicionadas por acciones en entornos digitales (world model).
- Evaluacion en siete dominios: Android, MCP, OS, Search, SWE, Terminal y Web.
- Generacion de texto y razonamiento en modo think (etiquetas think).
- Capacidades de ingenieria de software y uso de terminal.
- Capacidades de busqueda y navegacion web.
- Capacidades de agentes digitales multi-paso.
- Capacidades de vision (etiqueta image-text-to-text).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Evaluacion de modelos del mundo en agentes digitales: el modelo permite medir la calidad de predicciones de observaciones condicionadas por acciones en los siete dominios de WIA-Bench, sirviendo como referencia para investigacion en planificacion de agentes.
- Investigacion en agentes de escritorio: se usa para predecir el estado siguiente de un sistema operativo tras una accion, lo que permite estudiar politicas de control sin ejecutar acciones reales.
- Simulacion de interacciones en Android: el modelo predice observaciones en entornos Android, util para entrenar y validar agentes moviles en un entorno seguro antes del despliegue.
- Automatizacion de tareas de ingenieria de software: con 57,74 en SWE (ID) y 60,46 en SWE (OOD), el modelo puede emplearse para predecir el resultado de ediciones de codigo y validar pipelines de desarrollo.
- Investigacion en uso de terminal: con 71,43 en Terminal (ID) y 64,62 en Terminal (OOD), es adecuado para modelar secuencias de comandos y predecir sus efectos antes de ejecutarlos.
- Evaluacion comparativa de agentes: al publicarse resultados en WIA-Bench ID y OOD frente a modelos propietarios y open source, sirve como baseline para comparar nuevos agentes.
- Analisis de busqueda y web: con 86,66 en Search (ID) y 58,18 en Search (OOD), puede usarse para modelar resultados de busqueda y navegacion web en tareas de investigacion.

## Benchmarks y rendimiento

Resultados en WIA-Bench (escala 0-100, juez DeepSeek-V4-Pro; Avg ponderado por muestra, MAvg media macro sobre siete dominios). Los datos provienen del informe tecnico de WIA reproducido en la model card.

### WIA-Bench OOD

| Modelo | Android | MCP | OS | Search | SWE | Terminal | Web | Avg | MAvg |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| WIA-122B-A10B* | 50,59 | 40,00 | 64,71 | 58,18 | 60,46 | 64,62 | 53,59 | 57,35 | 56,02 |
| WIA-WM-35B-A3B | 48,76 | 43,72 | 63,86 | 51,33 | 59,19 | 62,52 | 54,95 | 55,72 | 54,90 |
| WIA-WM-27B | 50,51 | 52,53 | 63,42 | 46,36 | 59,92 | 60,73 | 54,52 | 55,45 | 55,43 |
| Claude-Opus-4.8 | 48,98 | 53,97 | 63,02 | 39,10 | 58,15 | 57,93 | 55,26 | 53,40 | 53,77 |
| GPT-5.6-sol | 49,39 | 45,75 | 59,70 | 39,99 | 58,61 | 63,63 | 55,00 | 53,58 | 53,15 |
| Qwen-AgentWorld | 47,43 | 42,63 | 64,21 | 45,02 | 56,31 | 57,22 | 53,68 | 52,87 | 52,36 |
| Qwen3.5-122B-A10B* | 43,92 | 32,43 | 41,86 | 34,93 | 48,65 | 55,70 | 44,15 | 44,07 | 43,09 |

### WIA-Bench ID

| Modelo | Android | MCP | OS | Search | SWE | Terminal | Web | Avg | MAvg |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| WIA-122B-A10B* | 41,44 | 64,33 | 33,01 | 86,66 | 57,74 | 71,43 | 66,21 | 61,16 | 60,12 |
| WIA-WM-27B | 43,21 | 67,74 | 35,28 | 88,54 | 66,24 | 80,85 | 73,84 | 66,41 | 65,10 |
| WIA-WM-35B-A3B | 43,49 | 67,45 | 34,39 | 89,30 | 64,18 | 76,36 | 71,86 | 65,04 | 63,86 |
| Claude-Opus-4.8 | 41,59 | 59,08 | 33,00 | 63,50 | 56,46 | 65,91 | 66,21 | 55,76 | 55,11 |
| GPT-5.6-sol | 43,62 | 61,02 | 33,08 | 50,66 | 53,11 | 59,96 | 62,38 | 52,04 | 51,98 |
| Qwen-AgentWorld | 39,03 | 56,99 | 32,49 | 63,68 | 45,60 | 61,33 | 64,54 | 52,51 | 51,95 |

## Requisitos de hardware

No se han publicado requisitos de hardware en la informacion disponible. Como orientacion general basada en el tamano del repositorio (255,2 GB en safetensors), la inferencia en precision nativa requiere multiples GPU de alta capacidad; no se dispone de datos especificos de VRAM, GPU recomendadas, latencia ni throughput. Tampoco se confirman opciones de despliegue concretas (vLLM, llama.cpp, Ollama, TGI) en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WIA-Bench ID Avg | WIA-Bench OOD Avg | Licencia |
|---|---|---|---|---|---|
| WIA-122B-A10B | 122B (10B activos) | no disponible | 61,16 | 57,35 | Apache 2.0 |
| WIA-WM-27B | no disponible | no disponible | 66,41 | 55,45 | no disponible |
| WIA-WM-35B-A3B | no disponible | no disponible | 65,04 | 55,72 | no disponible |
| Qwen-AgentWorld | no disponible | no disponible | 52,51 | 52,87 | no disponible |
| Claude-Opus-4.8 | no disponible | no disponible | 55,76 | 53,40 | propietaria |
| GPT-5.6-sol | no disponible | no disponible | 52,04 | 53,58 | propietaria |

## Limitaciones y advertencias

- El modelo esta disenado para evaluacion e investigacion de world models; no es un asistente conversacional de proposito general.
- Idiomas: solo ingles segun la model card; no se garantiza rendimiento en castellano u otros idiomas.
- Longitud de contexto no disponible; no se puede asumir una ventana concreta.
- El recuento de parametros (122B totales, 10B activos) no esta verificado y no debe inferirse tamano de pesos ni VRAM a partir de el.
- En WIA-Bench ID, el modelo queda por debajo de otras escalas WIA-WM (27B y 35B-A3B) en el promedio global, aunque supera a modelos propietarios y open source de gran escala.
- El rendimiento en MCP OOD (40,00) es notablemente inferior al de otras variantes WIA-WM.
- Riesgo de alucinacion: no se han publicado datos especificos sobre tasas de alucinacion.
- Licencia Apache 2.0: permite uso comercial, pero el modelo esta orientado a investigacion y evaluacion.
- El modelo depende de un juez LLM (DeepSeek-V4-Pro) para la evaluacion publicada, lo que introduce dependencia del juez en la comparabilidad de resultados.

## Enlaces

- Hugging Face: https://huggingface.co/darwinagent/WIA-122B-A10B
