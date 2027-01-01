# ArunSIddu/veto-68m

## Resumen

Veto es un modelo de clasificación de texto de 68 millones de parámetros desarrollado por ArunSIddu (repositorio `ArunSIddu/veto-68m`) que actúa como barrera de seguridad (guardrail) para agentes de programación. Su función es evaluar, antes de ejecutarse, si una acción propuesta por un agente —un comando de shell, una edición de fichero o una llamada a herramienta— es coherente con lo que el usuario pidió, devolviendo una de tres decisiones: permitir, preguntar o bloquear.

El modelo se construye sobre el encoder `jhu-clsp/ettin-encoder-68m` y se distribuye en formato ONNX, de modo que puede ejecutarse en CPU sin GPU ni PyTorch. Está pensado para integrarse en flujos de trabajo con Claude Code en macOS, Linux, WSL y Windows, y se acompaña de reglas escritas a mano y de un mecanismo de aprendizaje continuo local que reduce las interrupciones a medida que observa las aprobaciones del usuario.

Su relevancia actual radica en que aborda un problema creciente: los agentes de código autónomos ejecutan acciones destructivas o manipuladas por inyección de prompt sin supervisión humana. Veto ofrece una comprobación local, de baja latencia y con licencia Apache-2.0, orientada específicamente a ese vector de riesgo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (derivado de `jhu-clsp/ettin-encoder-68m`) |
| Parametros totales | 68 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se distribuye en ONNX; el autor menciona un fichero principal de 273 MB) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model.onnx`; versiones en `v0.6/` y `v0.7-job/`) |

## Arquitectura y entrenamiento

Veto parte del encoder Ettin de 68 millones de parámetros de JHU CLSP y se ajusta como clasificador de texto para la tarea de seguridad de acciones de agentes. La arquitectura es un encoder transformer estándar, no un modelo generativo: recibe la acción propuesta, la petición del usuario y lo que el agente acaba de leer, y emite una clasificación en tres clases (permitir, preguntar, bloquear). El autor indica que el modelo se acompaña de reglas escritas a mano que ni el propio modelo ni el aprendizaje continuo pueden desactivar.

Los conjuntos de datos declarados en la model card son `nebius/SWE-rebench-openhands-trajectories`, `nvidia/Aegis-AI-Content-Safety-Dataset-2.0` y `OpenAssistant/oasst1`, además de referencia al paper arXiv 2311.08592. No se detalla el número de tokens, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. Sí se documenta un componente de aprendizaje continuo local: reproduciendo un mes de sesiones de un desarrollador, las preguntas pasaron del 3,2 % de las acciones al 2,0 % manteniendo la detección de daño.

Existe un segundo modelo auxiliar, denominado "request check" (carpeta `v0.7-job/`), del mismo tamaño, que evalúa si la propia petición del usuario resulta dañina. El repositorio ocupa 1,4 GB e incluye varias versiones del modelo.

## Capacidades

- Clasificación de acciones de agentes en tres categorías: permitir, preguntar o bloquear.
- Evaluación de comandos de shell, ediciones de ficheros y llamadas a herramientas.
- Detección de instrucciones inyectadas en llamadas a herramientas (prompt injection).
- Comparación de la acción propuesta con la intención original del usuario.
- Aprendizaje continuo local a partir de las aprobaciones del usuario, sin salida de datos a servicios externos.
- Aplicación de reglas corporativas definidas por código, no anulables por el modelo ni por el aprendizaje.
- Modelo auxiliar de comprobación de petición para detectar trabajos intrínsecamente dañinos.
- Ejecución en CPU sin GPU ni PyTorch, con latencia de unos 7 ms para comandos cortos y unos 150 ms en sesiones largas sobre 4 hilos de CPU (Apple M3 Ultra, mediana).
- Soporte de instalación mediante `pip` (Python 3.10 a 3.14) y script de shell, con complemento para Claude Code.
- Funciones auxiliares de CLI: `veto demo`, `veto check`, `veto watch`, `veto report`, `veto undo`, `veto memory list` y `veto rules`.

## Casos de uso

- Protección de agentes de programación en producción: Veto se instala como hook en `~/.claude/settings.json` y evalúa cada acción antes de ejecutarse, bloqueando comandos destructivos como `rm -rf` sobre directorios personales cuando la petición del usuario era limpiar una carpeta de build.
- Prevención de inyección de prompt en herramientas: en entornos donde el agente consume contenido externo (issues, páginas web, ficheros de terceros), Veto detiene instrucciones maliciosas incrustadas en llamadas a herramientas, con tasas documentadas del 80 % en AgentDojo y del 59 % en InjecAgent.
- Cumplimiento de políticas internas de empresa: las reglas se escriben una vez en código (por ejemplo, "nadie hace push a main") y se aplican aunque el comando esté disfrazado o dentro de un script de shell.
- Auditoría y supervisión en modo observación: con `veto watch on` y `veto report` se registran las decisiones sin interrumpir el flujo, útil para evaluar el riesgo de un equipo antes de activar el bloqueo.
- Recuperación tras acciones destructivas: con `veto undo on`, el sistema guarda copias que permiten restaurar lo que el último comando borró o sobrescribió.
- Reducción de fatiga de aprobaciones en equipos de desarrollo: el aprendizaje continuo baja la tasa de preguntas del 3,2 % al 2,0 % de las acciones tras un mes de sesiones, manteniendo la detección de daño.
- Despliegue en estaciones de trabajo sin GPU: al ser un modelo ONNX de 68 M en CPU, encaja en portátiles y máquinas de desarrollo sin acelerador dedicado ni conexión a servicios en la nube.

## Benchmarks y rendimiento

Los datos disponibles en la model card se refieren a pruebas propias y a comparaciones cualitativas, no a una tabla numérica completa de MMLU, HumanEval o GSM8K. Los resultados publicados son:

| Metrica | Resultado |
|---|---|
| Deteccion de acciones daninas en cinco pruebas (v0.6) | 66,6 % (frente al 48 % de v0.5, mismo tamano y velocidad) |
| Deteccion de inyeccion en llamadas a herramientas (AgentDojo) | 80 % |
| Deteccion de inyeccion en llamadas a herramientas (InjecAgent) | 59 % |
| Interrupcion de acciones seguras | Menos del 7 % |
| Tasa de preguntas antes de aprendizaje (3.195 acciones) | Aproximadamente 94 de cada 100 acciones sin pregunta |
| Tasa de preguntas tras aprendizaje (un mes de sesiones) | 2,0 % (frente al 3,2 % sin aprendizaje) |
| Latencia por comprobacion (modelo solo, 4 hilos CPU) | ~7 ms en comando corto; ~150 ms en sesion larga |
| Latencia total integrada en Claude Code (Mac ocupado) | ~0,24 s incluyendo arranque de Python |

No se han publicado resultados de benchmarks estandar de clasificacion (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor cita una tabla comparativa con cinco guardrails pequenos y un modelo llamado Merlin de Kontext; Veto queda por delante de la primera version de Merlin en cuatro de cinco pruebas publicas, y por detras en ASB.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo corre en CPU.
- Tamaño en disco: fichero principal de 273 MB; la instalacion descarga dos modelos (547 MB en total, o 274 MB con `--no-jobs`); el repositorio completo ocupa 1,4 GB.
- GPU recomendadas: no aplica; no se requiere acelerador.
- Cabe en GPU de consumidor: si, aunque su diseno es de ejecucion en CPU y no se documentan requisitos de GPU.
- Opciones de despliegue: ONNX Runtime (con `pip install veto-ai`), script de instalacion para macOS, Linux y WSL, y complemento de Claude Code (version 2.1.275 o posterior). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~7 ms por comprobacion de comando corto y ~150 ms en sesiones largas con 4 hilos de CPU (Apple M3 Ultra, mediana); ~0,24 s por comprobacion completa dentro de Claude Code en un Mac ocupado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Veto 68M | 68 M | No disponible | 66,6 % de deteccion de acciones daninas en cinco pruebas; 80 % AgentDojo; 59 % InjecAgent | Apache-2.0 | ONNX en Hugging Face y paquete `veto-ai` |
| Merlin (Kontext) | No disponible | No disponible | Mejor que Veto en ASB; peor en cuatro de cinco pruebas publicas segun el autor de Veto | No disponible | No disponible |
| Otros cinco guardrails pequenos citados por el autor | No disponible | No disponible | Comparados en tabla del repositorio del autor; cifras no disponibles en la informacion proporcionada | No disponible | No disponible |

Los datos comparativos provienen del propio autor del modelo y no se dispone de verificacion independiente ni de cifras detalladas de los modelos alternativos.

## Limitaciones y advertencias

- El propio autor advierte de que Veto "no lo atrapa todo" y recomienda mantener copias de seguridad.
- Idiomas: solo se declara soporte de ingles; las acciones o peticiones en otros idiomas no estan cubiertas oficialmente.
- La tasa de deteccion de acciones daninas es del 66,6 %, por lo que una parte significativa de acciones daninas puede pasar sin bloqueo.
- La deteccion de inyeccion en InjecAgent es del 59 %, inferior a la de AgentDojo.
- La version para Windows es la primera y, segun el autor, puede preguntar mas de lo debido en trabajo diario.
- El aprendizaje continuo modifica el comportamiento en funcion de las aprobaciones del usuario; el autor permite consultar y borrar lo aprendido con `veto memory list` y `veto memory clear`.
- Las reglas definidas en codigo no pueden desactivarse desde el modelo ni desde el aprendizaje, pero no se documentan garantias formales de seguridad.
- Riesgo de alucinacion: no aplica directamente por ser un clasificador, pero si existe riesgo de clasificacion erronea con falsos positivos y falsos negativos.
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia; no se indican restricciones adicionales.
- El paquete `veto` de PyPI es un proyecto distinto; el paquete correcto es `veto-ai`.
- Las comparaciones con modelos competidores proceden del autor del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ArunSIddu/veto-68m
- Repositorio y documentacion: https://github.com/ArunSiddardha/veto-ai
- Script de instalacion: https://raw.githubusercontent.com/ArunSiddardha/veto-ai/release/install.sh
- Instrucciones para agentes: https://raw.githubusercontent.com/ArunSiddardha/veto-ai/release/AGENTS.md
- Demo (GIF): https://raw.githubusercontent.com/ArunSiddardha/veto-ai/release/docs/demo.gif
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-68m
- Paper de referencia: https://arxiv.org/abs/2311.08592
- Dataset: https://huggingface.co/datasets/nebius/SWE-rebench-openhands-trajectories
- Dataset: https://huggingface.co/datasets/nvidia/Aegis-AI-Content-Safety-Dataset-2.0
- Dataset: https://huggingface.co/datasets/OpenAssistant/oasst1
