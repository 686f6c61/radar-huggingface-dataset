# darwinagent/WIA-9B

## Resumen

WIA-9B es un modelo de lenguaje de 9.197 millones de parametros desarrollado por el proyecto World Intelligence Agent (WIA) y publicado bajo el identificador `darwinagent/WIA-9B` en Hugging Face. No es un asistente conversacional generalista: se trata de un modelo del mundo (*world model*) textual entrenado para predecir observaciones condicionadas por acciones en entornos de agentes digitales como Android, MCP, sistemas operativos de escritorio, busqueda web, ingenieria de software (SWE), terminal y web.

El modelo parte de un backbone Qwen3.5 9B y se entrena en tres fases: preentrenamiento continuado (WIA-CPT), ajuste supervisado solo con observaciones (WIA-SFT) y aprendizaje por refuerzo para modelos del mundo basado en GSPO (WIA-WM). Su proposito es la evaluacion de modelos del mundo, la generacion de datos sinteticos para entrenar agentes y el *lookahead* de acciones en tiempo de inferencia. La model card indica explicitamente que no esta pensado como asistente general.

Su relevancia actual radica en que ofrece, con solo 9B de parametros, resultados competitivos frente a modelos propietarios y open source mucho mayores en el benchmark WIA-Bench (54,49 de media ponderada en OOD y 61,99 en ID), lo que lo convierte en una alternativa ligera para simulacion de entornos de agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (backbone Qwen3.5 9B, tipo `qwen3_5_text`) |
| Parametros totales | 9.197.093.888 |
| Parametros activos | no disponible (no es MoE segun los metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (`en`) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria `transformers`) |
| Tamano del repositorio | 18,4 GB |
| Pipeline | text-generation |
| Modo de razonamiento | No Cot (sin cadena de pensamiento) |

## Arquitectura y entrenamiento

WIA-9B se inicializa a partir de un backbone Qwen3.5 de 9B parametros, por lo que hereda la arquitectura transformer densa de esa familia. Sobre esa base se aplica un pipeline de entrenamiento en tres etapas documentado en la model card: WIA-CPT (preentrenamiento continuado), WIA-SFT (ajuste supervisado solo con observaciones) y WIA-WM (aprendizaje por refuerzo para modelos del mundo basado en GSPO). El modelo opera en modo "No Cot", es decir, sin cadena de pensamiento explicita.

La tarea objetivo es la prediccion de observaciones condicionadas por acciones en siete dominios de agentes digitales: Android, MCP, OS de escritorio, Search, SWE, Terminal y Web. La model card menciona una ablacion por etapas evaluada solo en OOD con el juez `DeepSeek-V4-Pro`, aunque los datos de esa tabla no estan completos en la informacion disponible. No se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas como DPO.

## Capacidades

- Prediccion de observaciones condicionadas por acciones en entornos de agentes digitales (Android, MCP, OS de escritorio, Search, SWE, Terminal, Web).
- Evaluacion de modelos del mundo (*world-model evaluation*).
- Generacion de datos sinteticos para entrenamiento de agentes.
- *Test-time action lookahead*: simulacion de consecuencias de acciones antes de ejecutarlas.
- Generacion de texto en ingles como tarea base (`text-generation`).
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- No incluye modo de razonamiento con cadena de pensamiento (No Cot).
- No se documentan capacidades de vision, audio, tool calling ni function calling en la informacion disponible.

## Casos de uso

- Simulacion de entornos Android para agentes: el modelo predice la observacion resultante de una accion sobre la interfaz, lo que permite entrenar o evaluar politicas de agentes moviles sin ejecutar cada paso en un dispositivo real.
- Generacion de datos sinteticos para entrenar agentes: a partir de trayectorias de acciones, WIA-9B produce observaciones plausibles que amplian los datasets de entrenamiento de agentes en dominios como Terminal o SWE.
- Evaluacion de modelos del mundo: sirve como referencia en WIA-Bench para medir la calidad de la prediccion de observaciones de otros modelos, con puntuaciones de 54,49 (Avg OOD) y 61,99 (Avg ID).
- Lookahead de acciones en tiempo de inferencia: antes de ejecutar una accion en un entorno web o de escritorio, el modelo simula el resultado esperado para descartar acciones con consecuencias indeseadas.
- Simulacion de sesiones de busqueda web: con 84,31 en el dominio Search (ID), el modelo puede predecir resultados de consultas y paginas para entrenar agentes de navegacion.
- Entrenamiento de agentes de ingenieria de software: con 60,87 en SWE (ID) y 60,77 en SWE (OOD), permite generar trayectorias sinteticas de edicion de codigo y ejecucion de pruebas.
- Simulacion de interacciones MCP: con 63,89 en MCP (ID), el modelo predice respuestas de herramientas y servidores MCP para validar flujos de agentes antes del despliegue.
- Evaluacion comparativa de agentes en terminal: con 73,96 en Terminal (ID), se usa para puntuar politicas de agentes que operan en linea de comandos.

## Benchmarks y rendimiento

Resultados de WIA-Bench (escala 0-100, juez `DeepSeek-V4-Pro`; `Avg` ponderada por muestras, `MAvg` media macro de siete dominios). Se muestran los dominios y medias para WIA-WM-9B y modelos comparables.

### WIA-Bench OOD

| Modelo | Android | MCP | OS | Search | SWE | Terminal | Web | Avg | MAvg |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| WIA-WM-9B | 46,82 | 52,12 | 62,70 | 46,06 | 60,77 | 59,38 | 53,43 | 54,49 | 54,47 |
| Qwen3.5-9B | 43,00 | 41,37 | 58,19 | 30,99 | 44,05 | 43,81 | 47,42 | 43,76 | 44,12 |
| Qwen3.5-27B | 47,84 | 42,56 | 64,29 | 33,75 | 48,10 | 55,09 | 52,78 | 49,15 | 49,20 |
| Qwen-AgentWorld | 47,43 | 42,63 | 64,21 | 45,02 | 56,31 | 57,22 | 53,68 | 52,87 | 52,36 |
| GPT-5.6-sol | 49,39 | 45,75 | 59,70 | 39,99 | 58,61 | 63,63 | 55,00 | 53,58 | 53,15 |
| Claude-Opus-4.8 | 48,98 | 53,97 | 63,02 | 39,10 | 58,15 | 57,93 | 55,26 | 53,40 | 53,77 |
| DeepSeek-V4-Pro | 47,87 | 43,92 | 61,93 | 38,77 | 51,14 | 57,77 | 52,63 | 50,73 | 50,57 |

### WIA-Bench ID

| Modelo | Android | MCP | OS | Search | SWE | Terminal | Web | Avg | MAvg |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| WIA-WM-9B | 41,61 | 63,89 | 32,79 | 84,31 | 60,87 | 73,96 | 68,69 | 61,99 | 60,87 |
| Qwen3.5-9B | 36,80 | 55,09 | 31,81 | 38,29 | 37,16 | 38,97 | 60,23 | 42,39 | 42,62 |
| Qwen3.5-27B | 41,24 | 57,26 | 32,09 | 45,92 | 43,77 | 57,37 | 64,72 | 48,91 | 48,91 |
| Qwen-AgentWorld | 39,03 | 56,99 | 32,49 | 63,68 | 45,60 | 61,33 | 64,54 | 52,51 | 51,95 |
| GPT-5.6-sol | 43,62 | 61,02 | 33,08 | 50,66 | 53,11 | 59,96 | 62,38 | 52,04 | 51,98 |
| Claude-Opus-4.8 | 41,59 | 59,08 | 33,00 | 63,50 | 56,46 | 65,91 | 66,21 | 55,76 | 55,11 |
| DeepSeek-V4-Pro | 41,54 | 59,06 | 32,31 | 55,72 | 45,65 | 55,51 | 64,51 | 50,76 | 50,61 |

En ambos conjuntos WIA-WM-9B supera a su backbone Qwen3.5-9B por 10,73 puntos en Avg OOD y 19,60 puntos en Avg ID, y queda por encima de modelos propietarios como GPT-5.6-sol o Claude-Opus-4.8 en las medias ponderadas. La model card incluye tambien resultados de WIA-WM-4B, WIA-WM-27B, WIA-WM-35B-A3B y WIA-WM-122B-A10B (este ultimo con configuracion RL-only y distinto setup de datos y recompensas).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 9.197 millones de parametros y pesos en safetensors de aproximadamente 18,4 GB en el repositorio, la inferencia en precision completa (fp16/bf16) rondaria los 18-19 GB de VRAM, y en cuantizacion de 8 bits aproximadamente 9-10 GB (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, encajaria en GPUs con 24 GB o mas (RTX 4090, A100 40/80 GB, H100) en bf16, y en GPUs consumer de 12-16 GB con cuantizacion de 8 o 4 bits.
- Opciones de despliegue: el modelo usa la libreria `transformers` y los tags indican `endpoints_compatible`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WIA-Bench OOD Avg | WIA-Bench ID Avg | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| WIA-WM-9B | 9,2B | no disponible | 54,49 | 61,99 | no disponible | Hugging Face (`darwinagent/WIA-9B`) |
| Qwen3.5-9B (backbone) | 9B (no disponible exacto) | no disponible | 43,76 | 42,39 | no disponible | Hugging Face |
| Qwen3.5-27B | 27B (no disponible exacto) | no disponible | 49,15 | 48,91 | no disponible | Hugging Face |
| Qwen-AgentWorld | no disponible | no disponible | 52,87 | 52,51 | no disponible | Hugging Face |
| DeepSeek-V4-Pro | no disponible | no disponible | 50,73 | 50,76 | no disponible | open source segun la tabla |
| Claude-Opus-4.8 | no disponible | no disponible | 53,40 | 55,76 | propietario | API propietaria |

WIA-WM-9B es el modelo mas pequeno de la comparativa con mejor media ponderada en OOD (54,49), por delante de propietarios como Claude-Opus-4.8 (53,40) y GPT-5.6-sol (53,58). En ID, Claude-Opus-4.8 mantiene ventaja (55,76 frente a 61,99 de WIA-WM-9B en Avg, aunque con MAvg de 55,11 frente a 60,87). Los datos de contexto y licencia de los modelos comparables no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no es un asistente conversacional generalista; la model card indica explicitamente que esta pensado para evaluacion de modelos del mundo, datos sinteticos y lookahead de acciones.
- Solo soporta ingles (`en`); no hay soporte multilingue documentado.
- Opera en modo No Cot, sin cadena de pensamiento, lo que limita tareas que requieran razonamiento explicito paso a paso.
- La licencia no esta disponible, por lo que no se puede confirmar si permite uso comercial; es imprescindible verificar este punto antes de cualquier despliegue en produccion.
- Los resultados de benchmarks se evaluan con un juez automatico (`DeepSeek-V4-Pro`), lo que introduce dependencia del juez y posibles sesgos de evaluacion.
- El rendimiento en el dominio Android es notablemente inferior al resto (46,82 OOD y 41,61 ID), por lo que no es adecuado para simulacion de interfaces Android de alta fidelidad.
- No se documentan datos sobre alucinacion, sesgos, longitud de contexto ni cuantizaciones soportadas; estos aspectos deben validarse empiricamente antes de usar el modelo en produccion.
- El modelo tiene un uso muy limitado en el Hub (25 descargas, 1 like), por lo que la comunidad y el soporte son escasos.

## Enlaces

- Hugging Face: https://huggingface.co/darwinagent/WIA-9B
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios o demos del proyecto WIA.
