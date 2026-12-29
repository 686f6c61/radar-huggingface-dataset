# ArunSIddu/veto-68m

## Resumen

Veto es un clasificador de texto de 68 millones de parámetros desarrollado por ArunSIddu, diseñado específicamente como guardrail para agentes de IA orientados a programación (Claude Code, Codex y similares). Su función es evaluar una acción propuesta por un agente (un comando de shell, una edición de fichero o una llamada a herramienta) junto con el contexto de la petición original y lo que el agente acaba de leer, y responder con una de tres etiquetas: permitir, preguntar o bloquear.

El modelo se construye sobre `jhu-clsp/ettin-encoder-68m`, un encoder de la familia Ettin, y se distribuye en formato ONNX con un peso de aproximadamente 273 MB, pensado para ejecutarse en CPU sin GPU ni dependencia de PyTorch. Incorpora mecanismos de aprendizaje continuo que ajustan el comportamiento a los hábitos del desarrollador, reduciendo las preguntas repetitivas sin relajar los bloqueos de reglas definidas por código.

Su relevancia actual radica en que aborda un problema creciente: la seguridad de agentes autónomos que ejecutan comandos y modifican código en producción. Los resultados publicados por el autor indican que Veto supera a cinco modelos abiertos de menos de 1000 millones de parámetros en cuatro pruebas públicas de ataques a agentes, con una latencia mediana de 7 ms para comandos cortos y unos 150 ms en sesiones largas sobre 4 hilos de CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (derivado de jhu-clsp/ettin-encoder-68m) |
| Parametros totales | 68 millones |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se distribuye en ONNX; el autor menciona un fichero de 273 MB) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX |
| Tarea principal | Clasificacion de texto (allow / ask / block) |
| Tamano del repositorio | 1.4 GB |
| Libreria | ONNX |
| Modelo base | jhu-clsp/ettin-encoder-68m |
| Datasets de entrenamiento | nebius/SWE-rebench-openhands-trajectories, nvidia/Aegis-AI-Content-Safety-Dataset-2.0, OpenAssistant/oasst1 |

## Arquitectura y entrenamiento

Veto parte del encoder `jhu-clsp/ettin-encoder-68m`, un transformer encoder de 68 millones de parámetros, y lo adapta a una tarea de clasificación de tres clases orientada a la seguridad de agentes. La entrada combina la acción propuesta por el agente, la petición del usuario y el contenido que el agente acaba de leer, de modo que el modelo evalúa la acción en su contexto operativo y no de forma aislada. El modelo se exporta a ONNX y se ejecuta sin PyTorch, lo que permite su despliegue en CPU con baja latencia.

El autor declara entrenamiento sobre tres conjuntos de datos: `nebius/SWE-rebench-openhands-trajectories` (trayectorias de agentes de programación), `nvidia/Aegis-AI-Content-Safety-Dataset-2.0` (seguridad de contenido) y `OpenAssistant/oasst1` (conversaciones instructivas). No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. Entre las innovaciones destacadas por el autor están el aprendizaje continuo en el dispositivo (sin reentrenamiento ni GPU, con un coste de aproximadamente 1 ms por comprobación) y la aplicación de reglas de empresa por código, de modo que ni el modelo ni el aprendizaje pueden desactivar un bloqueo definido explícitamente. También se menciona que, cuando el comando ejecuta un script local, Veto abre y comprueba el script.

## Capacidades

- Clasificación de acciones de agentes en tres categorías: permitir, preguntar o bloquear.
- Detección de inyección de prompts en llamadas a herramientas (el autor reporta 80% de detección en AgentDojo y 59% en InjecAgent).
- Análisis de comandos de shell, ediciones de ficheros y llamadas a herramientas.
- Inspección de scripts locales ejecutados por un comando.
- Aprendizaje continuo en el dispositivo que reduce las preguntas repetitivas y generaliza a comandos nuevos similares.
- Aplicación determinista de reglas de empresa definidas por código, no desactivable por el modelo ni por el aprendizaje.
- Ejecución en CPU sin GPU, con latencia mediana de 7 ms para comandos cortos y unos 150 ms en sesiones largas.
- Compatibilidad con Claude Code mediante hook en `~/.claude/settings.json`; también se menciona Codex entre las etiquetas.
- Sin soporte multilingüe declarado (solo inglés).

## Casos de uso

- Guardrail para agentes de programación en local: Veto se instala como hook de Claude Code y evalúa cada comando o edición antes de ejecutarse, bloqueando o pidiendo confirmación en acciones potencialmente dañinas sin salir de la máquina del desarrollador.
- Prevención de pushes no autorizados a `main`: una regla de empresa escrita una sola vez bloquea el comando aunque esté disfrazado o dentro de un script, lo que resulta útil en equipos con políticas de rama estrictas.
- Detección de inyección de prompts en llamadas a herramientas: en agentes que leen contenido de la web o de documentos externos, Veto inspecciona las llamadas resultantes y reporta detecciones del 80% en AgentDojo y del 59% en InjecAgent con menos del 7% de interrupciones en acciones seguras.
- Reducción de fricción en equipos con sesiones largas: el aprendizaje continuo reduce las preguntas del 3,2% al 2,0% de las acciones tras reproducir un mes de sesiones de un desarrollador, manteniendo la misma capacidad de detección.
- Auditoría de acciones de agentes en pipelines de desarrollo: al almacenar solo números, marcas de tiempo y hashes (y nombres de programa y carpeta para aprobaciones), permite revisar con `veto memory list` qué se aprobó sin exponer comandos completos ni contenido de ficheros.
- Despliegue en entornos sin GPU: al ejecutarse en CPU con ONNX y un fichero de 273 MB, encaja en estaciones de trabajo, portátiles y contenedores donde no hay acelerador disponible.
- Capa complementaria de seguridad en agentes de código de terceros: por su naturaleza de clasificador de texto, puede integrarse como filtro previo en cualquier orquestador de agentes que exponga acciones en texto estructurado.

## Benchmarks y rendimiento

Los datos publicados por el autor en la model card son los siguientes. No se incluyen cifras por benchmark individual (MMLU, HumanEval, GSM8K u otros) porque no están disponibles en la información proporcionada.

| Metrica | Resultado reportado | Contexto |
|---|---|---|
| Deteccion de acciones daninas (v0.6) | 66,6% | Media en cinco pruebas en entornos realistas (v0.5: 48%) |
| Deteccion de inyeccion en AgentDojo | 80% | Entornos realistas |
| Deteccion de inyeccion en InjecAgent | 59% | Entornos realistas |
| Interrupcion de acciones seguras | Menos del 7% | En las mismas pruebas |
| Reduccion de preguntas con aprendizaje continuo | De 3,2% a 2,0% | Reproduciendo un mes de sesiones de un desarrollador |
| Acciones sin pregunta (3.195 acciones) | ~94 de cada 100 | Sesiones de Claude Code, antes de aprendizaje |
| Latencia mediana (comando corto) | ~7 ms | 4 hilos de CPU, Apple M3 Ultra |
| Latencia mediana (sesion larga) | ~150 ms | 4 hilos de CPU, Apple M3 Ultra |
| Coste del aprendizaje continuo | ~1 ms por comprobacion | Sin GPU |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no se requiere GPU. El modelo se ejecuta en CPU mediante ONNX, con un fichero de aproximadamente 273 MB.
- GPU recomendadas: no aplica; el autor indica explícitamente que no necesita GPU ni PyTorch.
- Cabe en GPU de consumo: sí, aunque no es necesario; cualquier GPU podría ejecutar el ONNX, pero el diseño está orientado a CPU.
- CPU de referencia en las mediciones: Apple M3 Ultra con 4 hilos, con latencias medianas de 7 ms (comando corto) y 150 ms (sesión larga).
- Opciones de despliegue: ONNX Runtime (librería declarada en el repo), integración como hook de Claude Code mediante `veto setup claude`, y paquete Python instalable con `pip install "veto-ai[model]"`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Almacenamiento: el repositorio ocupa 1,4 GB; el instalador descarga el modelo de 274 MB a `~/.veto`.
- Requisitos de entorno: Python 3.10 a 3.14 (el instalador puede descargar uno propio en `~/.veto`), macOS, Linux o WSL, sin permisos de administrador.

## Comparativa con modelos similares

El autor afirma que Veto supera a cinco modelos abiertos de menos de 1000 millones de parámetros en cuatro pruebas públicas de ataques a agentes, pero no se detallan los nombres ni las cifras de esos modelos en la información disponible. La comparativa se limita, por tanto, a lo que consta.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Veto 68M | 68M | No disponible | Clasificacion de seguridad de agentes (allow/ask/block) | Apache-2.0 | Hugging Face (ONNX) y GitHub |
| jhu-clsp/ettin-encoder-68m | 68M | No disponible | Encoder base (modelo del que deriva Veto) | No disponible en la informacion | Hugging Face |
| Cinco modelos abiertos <1B | No disponible | No disponible | Seguridad de agentes | No disponible | No disponible |

No hay datos suficientes en la información proporcionada para comparar cifras concretas con alternativas equivalentes.

## Limitaciones y advertencias

- Solo soporta inglés (`en`); no hay evidencia de rendimiento en otros idiomas.
- Es un clasificador de tres clases: su alcance se limita a la decisión permitir/preguntar/bloquear sobre la acción evaluada, no a la ejecución ni a la corrección de la acción.
- El aprendizaje continuo nunca relaja un bloqueo ni una pregunta sobre producción o código descargado de la red; por tanto, la reducción de preguntas se restringe a acciones consideradas no críticas.
- La detección de inyección de prompts no es completa: 80% en AgentDojo y 59% en InjecAgent implican que una parte significativa de ataques no se detecta.
- El autor advierte explícitamente de que Veto no sustituye la supervisión humana ("what it still misses").
- En caso de fallo o caída, Claude Code está configurado para bloquear la acción, lo que puede provocar falsos bloqueos si Veto deja de funcionar correctamente.
- La licencia Apache-2.0 permite uso comercial y modificación, con las obligaciones habituales de atribución y aviso de cambios; no se indican restricciones adicionales de uso comercial en la información disponible.
- Datos de entrenamiento, número de tokens y detalles de ajuste (RLHF/DPO) no están documentados en la información disponible, lo que limita la reproducibilidad.
- El repositorio figura con 0 descargas y 8 me gusta en el momento de la consulta, lo que sugiere una adopción temprana y poca validación externa.
- Los benchmarks publicados son autoinformados por el autor y no se acompañan de una evaluación independiente en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/ArunSIddu/veto-68m
- Repositorio GitHub: https://github.com/ArunSiddardha/veto-ai
- Script de instalacion: https://github.com/ArunSiddardha/veto-ai/blob/release/install.sh
- Guia para agentes: https://raw.githubusercontent.com/ArunSiddardha/veto-ai/release/AGENTS.md
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-68m
- Dataset: https://huggingface.co/datasets/nebius/SWE-rebench-openhands-trajectories
- Dataset: https://huggingface.co/datasets/nvidia/Aegis-AI-Content-Safety-Dataset-2.0
- Dataset: https://huggingface.co/datasets/OpenAssistant/oasst1
- Paper referenciado en los tags: https://arxiv.org/abs/2311.08592
