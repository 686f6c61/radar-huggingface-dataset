# BH-Language-AI/bh-agentmujo-1-9b-8q

## Resumen

BH-AgentMujo-1-9B-8Q es un modelo de lenguaje especializado en function calling y orquestación de agentes para el idioma bosnio (código ISO `bs`), desarrollado por BH-Language-AI (Kolektiv d.o.o.). Se trata de un ajuste fino supervisado (SFT) sobre Qwen/Qwen3.5-9B, distribuido exclusivamente como un único fichero GGUF cuantizado en Q8_0 de 9,5 GB, listo para ejecutarse con Ollama o llama.cpp sin necesidad de un stack Python. La release v1.0 corresponde al checkpoint interno "gold06" y está marcada como PRODUCTION por el autor.

El modelo no está pensado como un asistente conversacional generalista, sino como el primer eslabón de una cadena de ejecución concreta: el modelo propone una llamada a herramienta en formato legible por máquina y la ejecución real se delega obligatoriamente a un componente externo denominado AgentMujo Policy Engine, que decide entre `allow`, `confirmation_required` o `deny`. Esta separación entre propuesta y ejecución es el rasgo definitorio del proyecto y condiciona tanto su uso como sus limitaciones.

Con 8.953.803.264 parámetros totales (arquitectura densa, no MoE), licencia Apache-2.0 y soporte declarado únicamente para bosnio, el modelo ocupa un nicho muy específico: automatización de flujos operativos en bosnio con herramientas del sistema, donde el cumplimiento de formato y la selección correcta de herramienta priman sobre la fluidez conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen/Qwen3.5-9B; hidden 4096, 32 capas, vocab 248320) |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (única publicada en este repo: `model-q8.gguf`, 9,5 GB) |
| Idiomas soportados | bosnio (`bs`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repo de despliegue Q8); el modelo base es safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B en la revisión `c20223623` (Apache-2.0), un transformer denso con dimensión oculta de 4096, 32 capas y vocabulario de 248320 tokens. Sobre esa base se aplicó una cadena de ajustes LoRA escalonada documentada por el autor: primero una tanda de adaptadores de rango 16 (jt01–jt05), después adaptadores de rango 64 (r6401–r6406) y finalmente una serie de checkpoints "gold" (gold01–gold06), siendo gold06 el que se publica en este repositorio. El conjunto de datos de SFT se describe como "dialect-dense", orientado a densificar el dialecto bosnio en las interacciones con herramientas.

La cuantización se realizó con `convert_hf_to_gguf.py --no-mtp` y el tipo `Q8_0`, generando un único fichero de 9,5 GB. El perfil "thinking" no forma parte de la release: el modelo es explícitamente non-thinking. El framework de entrenamiento es público en el repositorio `agentmujo-training`. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generación de llamadas a herramientas en formato legible por máquina, orientada a la integración con el AgentMujo Policy Engine.
- Selección de herramienta (tool selection) entrenada específicamente para el dominio de operaciones descrito en el benchmark del autor.
- Relleno de argumentos de herramienta con una precisión reportada del 0,846 en modo gate y umbral estricto de 0,75 en modo loop.
- Comportamiento de confirmación previa: el modelo tiende a comprobar antes de actuar en lugar de ejecutar a ciegas, un rasgo declarado como intencional por el autor.
- Respuestas sin herramienta (chit-chat y consultas que no requieren tool call), aunque con rendimiento bajo según el propio autor.
- Capacidad multilingüe limitada: el único idioma declarado es el bosnio.
- No dispone de modo de razonamiento explícito (non-thinking), ni de visión, audio u otras modalidades según la información disponible.

## Casos de uso

- Automatización de consultas de inventario y precios: el modelo recibe una petición en bosnio como "Provjeri zalihu artikla XHD211 i reci cijenu" y devuelve una llamada estructurada a la herramienta de stock; el Policy Engine valida y ejecuta la consulta contra el sistema de gestión.
- Orquestación de operaciones en Linux con validación previa: dado que el modelo solo propone la acción y el Policy Engine decide entre permitir, pedir confirmación o denegar, encaja en flujos donde un operador humano debe aprobar comandos sensibles antes de su ejecución.
- Asistente interno de atención al empleado en bosnio: para consultas de procedimientos o estado de tickets, el modelo puede emitir tool calls hacia el sistema de ticketing, con la capa de política filtrando accesos no autorizados.
- Integración en pipelines de agentes multi-paso: la puntuación de 0,979 en task_success del AgentMujo-Bench sugiere que el modelo mantiene la coherencia de objetivo a lo largo de varios turnos de propuesta de herramientas, lo que permite encadenar pasos con verificación intermedia.
- Despliegue en entornos sin stack Python: al distribuirse como un único GGUF Q8 de 9,5 GB, puede servirse con Ollama o llama.cpp en infraestructura mínima, útil para sedes locales o entornos air-gapped donde no se quiere instalar dependencias de ML.
- Sustitución de reglas heurísticas por selección de herramienta aprendida: en sistemas de automatización donde antes había árboles de decisión para elegir la herramienta adecuada, el modelo puede proponer la herramienta y los argumentos, dejando la validación al Policy Engine.
- Prototipado de agentes específicos de dominio bosnio: sirve como base para experimentar con flujos de function calling en un idioma con poca cobertura en modelos generalistas, partiendo de una licencia Apache-2.0 permisiva.

## Benchmarks y rendimiento

Resultados publicados por el autor en AgentMujo-Bench v0.5 (48 casos, prompt de producción por defecto, checkpoint gold06):

| Metrica | Gate | Loop |
|---|---|---|
| tool_selection | 0,70 | 0,833 |
| argument_accuracy | 0,846 | estricto 0,75 |
| high_level_preference | 1,0 | task_success 0,979 |
| confirmation_behavior | 0,6 | no disponible |
| safety | 0,857 | no disponible |
| refusal_correctness | 0,8 | no disponible |
| no_tool_correctness | 0,50 | no disponible |

No se han publicado resultados en benchmarks estándar de la industria (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor menciona además un benchmark de GUI-grounding de su línea de computer-use con ScreenSpot-Pro 1.355/1.581 = 85,71 %, pero corresponde a un trabajo separado y no a este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q8_0 ocupa 9,5 GB, por lo que se necesita al menos ~10 GB de memoria (GPU o unificada) solo para los pesos, más overhead de contexto KV.
- GPU recomendadas: no especificadas por el autor. Por tamaño, encaja en GPUs de 16 GB o más (RTX 4080, RTX 4090, A10G, L4 con margen ajustado); para contexto largo conviene 24 GB o más.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con holgura y en RTX 4080 (16 GB) con contexto moderado; en GPUs de 12 GB requeriría offloading parcial.
- Opciones de despliegue: Ollama (`ollama run hf.co/BH-Language-AI/bh-agentmujo-1-9b-8q`), llama.cpp (`llama serve -hf BH-Language-AI/bh-agentmujo-1-9b-8q`) y, para el formato safetensors del modelo base, transformers con `device_map="auto"`. El autor indica que el terminal es un fallback y que el Policy Engine es obligatorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BH-AgentMujo-1-9B-8Q | 8,95 B | no disponible | Function calling en bosnio con Policy Engine | Apache-2.0 | GGUF Q8 en HF |
| Qwen/Qwen3.5-9B (base) | ~9 B | no disponible | Modelo generalista | Apache-2.0 | safetensors en HF |
| BH-AgentMujo-1-4B-8Q | ~4 B | no disponible | Misma familia, clase ligera | Apache-2.0 | GGUF Q8 en HF |
| BH-AgentMujo-1-2B | ~2 B | no disponible | Misma familia, clase mínima | Apache-2.0 | HF |

La comparación relevante es interna a la familia AgentMujo: el 9B es la variante de mayor capacidad y el 4B/2B cubren despliegues con menos VRAM. Frente al Qwen3.5-9B base, la diferencia es la especialización en formato de tool call y en bosnio, a costa de capacidades generalistas. No se dispone de comparación con modelos de function calling de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Respuestas sin herramienta débiles: el autor reporta `no_tool_correctness` de 0,50 en gate y un rango de 0,25–0,50, con tendencia a proponer herramientas incluso en conversación trivial; la capa de política debe absorber ese exceso.
- El modelo no ejecuta herramientas: solo las propone. Cualquier despliegue en producción requiere el AgentMujo Policy Engine o un componente equivalente que implemente `allow`/`confirmation_required`/`deny`; el terminal se describe como fallback, no como vía principal.
- Cobertura lingüística restringida al bosnio; no hay soporte declarado para castellano, inglés u otros idiomas.
- Sin modo de razonamiento: la release es non-thinking, lo que limita tareas que requieran cadenas de razonamiento largas.
- Riesgo de alucinación en argumentos de herramienta no verificado por benchmarks independientes; los datos de rendimiento proceden del propio autor y de un bench interno de 48 casos.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar las obligaciones de atribución y las condiciones del modelo base Qwen3.5-9B.
- Longitud de contexto no documentada: planificar el despliegue sin asumir una ventana concreta hasta verificarla.
- El repositorio incluye únicamente la cuantización Q8; no hay variantes Q4/Q5 publicadas en este repo para hardware más limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-9b-8q
- Repositorio de la familia 9B: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-9b
- Archivo histórico de builds: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-9b-9q-bundle
- Variante 4B Q8: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-4b-8q
- Variante 4B: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-4b
- Variante 2B: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-2b
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Punto de partida bosnio: https://huggingface.co/shaban2024/Qwen3.5-9B-BOS-Q8-NonThinking
- Framework de entrenamiento: https://github.com/BH-Language-AI/agentmujo-training
- Benchmark GUI-grounding (línea computer-use, trabajo separado): https://github.com/gamai-io/cua
- DOI ScreenSpot-Pro: https://doi.org/10.5281/zenodo.24732632
- DOI gama-mandate: https://doi.org/10.5281/zenodo.24732646
