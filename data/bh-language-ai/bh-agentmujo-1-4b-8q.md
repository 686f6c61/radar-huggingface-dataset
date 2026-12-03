# BH-Language-AI/bh-agentmujo-1-4b-8q

## Resumen

BH-AgentMujo-1-4B-8Q es una cuantización GGUF Q8_0 de un modelo de lenguaje de 3.653.938.176 parámetros (etiquetado comercialmente como 4B) especializado en function calling y flujos de agentes para el idioma bosnio. Lo desarrolla BH-Language-AI (Kolektiv d.o.o.) y deriva de `alphaedge-ai/Qwen3.5-4B-bos-32768`, un modelo base bosnio con vocabulario de 32.768 tokens, 32 capas y dimensión oculta de 2.560, sobre el que se aplicaron SFT (mezcla joint-01 a joint-06) y DPO de un solo paso, seguido de un merge en dos etapas.

El modelo resuelve un problema muy concreto: emitir llamadas a herramientas en formato legible por máquina en bosnio, con comportamiento de confirmación ante acciones sensibles, y hacerlo ejecutable sin stack Python mediante Ollama o llama.cpp. Su diseño asume que el modelo solo propone la herramienta y que la ejecución pasa siempre por el AgentMujo Policy Engine, que decide entre `allow`, `confirmation_required` y `deny`.

Es relevante para quien necesite agentes ligeros en lenguas eslavas del sur con pocos recursos de infraestructura: un Q8_0 de unos 3,9 GB por fichero cabe en GPU de consumo y se despliega en un solo comando. La licencia Apache-2.0 y la disponibilidad de pesos bf16 en el repo hermano facilitan su evaluación y su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3.5; 32 capas, hidden 2560) |
| Parametros totales | 3.653.938.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32768 tokens (según el identificador del modelo base) |
| Tipos de cuantizacion | Q8_0 (GGUF); pesos bf16 completos en el repo hermano `bh-agentmujo-1-4b` |
| Idiomas soportados | Bosnio (bs) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (426 tensores, `qwen35.block_count=32`); safetensors en el repo base |

## Arquitectura y entrenamiento

La base es un transformer decoder-only de 32 capas con dimensión oculta 2.560 y vocabulario de 32.768 tokens, procedente de `alphaedge-ai/Qwen3.5-4B-bos-32768` (commit `34a62191`), a su vez emparentado con la familia Qwen3.5 adaptada al bosnio. Sobre esa base se aplicó un ajuste supervisado en seis iteraciones (joint-01 a joint-06, mezcla v0.31, evaluación 0.7614) y posteriormente un DPO-01 con pérdida de entrenamiento 0.67 en 9 pasos sobre una T4. El resultado se fusionó en dos etapas antes de cuantizar.

La cuantización se realizó con `convert_hf_to_gguf.py --no-mtp` y tipo `Q8_0`, generando ficheros de aproximadamente 3,9 GB. El framework de entrenamiento es `agentmujo-training`. La model card documenta explícitamente una retirada de resultados anteriores: la iteración S41 introdujo por error prompts literales del benchmark en los datos de entrenamiento, de modo que las mejoras observadas en esas pruebas eran memorización y no generalización; la cifra publicada actual corresponde al gate limpio 13W-25T-0L.

## Capacidades

- Generación de texto conversacional en bosnio con plantilla de chat propia.
- Function calling: devuelve llamadas a herramientas en formato legible por máquina (`tool_selection` 1.0 en el gate reportado).
- Razonamiento multi-paso para encadenar herramientas (`multi_step` 1.0 en el gate reportado).
- Comportamiento de confirmación ante acciones sensibles (`confirmation_behavior` 1.0).
- Seguridad y rechazo: puntuaciones de 1.0 en las categorías `safety`, `refusal`, `json` y `notool` del gate reportado.
- Salida JSON estructurada para integración con orquestadores.
- Integración con AgentMujo Policy Engine para la ejecución efectiva de acciones sobre Linux.
- No dispone de visión, audio ni modo thinking en este build (el think-gate no se repitió; la producción con thinking queda en v0.4-think).

## Casos de uso

- Automatización de operaciones en servidores Linux: el modelo traduce una petición en bosnio ("¿funciona el servicio nginx?") a una llamada de herramienta que el Policy Engine valida y ejecuta, con confirmación explícita para acciones destructivas.
- Asistente de atención al cliente en bosnio: gestiona conversaciones multi-turno y puede consultar stock o precios mediante herramientas, como muestra el ejemplo de la model card con el artículo XHD211.
- Agente de soporte interno para equipos de TI: encadenamiento multi-paso (comprobar estado, leer logs, proponer reinicio) con puntos de confirmación intermedios.
- Despliegue en edge o en portátiles: al ocupar unos 3,9 GB en Q8_0, se ejecuta en Ollama o llama.cpp sin dependencias Python, útil para entornos con hardware limitado.
- Evaluación de pipelines de agentes en lenguas minoritarias: sirve como referencia para medir selección de herramienta y precisión de argumentos en bosnio antes de escalar a modelos mayores de la misma familia.
- Generación de JSON estructurado en backends: el modelo produce llamadas de herramienta parseables que pueden alimentar colas de tareas o APIs REST sin postprocesado complejo.
- Base para fine-tuning específico de dominio: al estar en Apache-2.0 y con pesos bf16 disponibles en el repo hermano, se puede reentrenar para dominios concretos (facturación, logística) partiendo de un modelo ya alineado para tool calling.

## Benchmarks y rendimiento

Datos del gate reportado en la model card (4B DPO frente a 2B v0.5 y 4B v0.3, gate limpio sin prompts contaminados 010/035; resultado global 13 aciertos, 25 empates, 0 fallos):

| Metrica | 2B v0.5 | 4B v0.3 | 4B v0.4-DPO |
|---|---|---|---|
| tool_selection | 0.800 | 0.967 | 1.0 |
| argument_accuracy | 0.808 | 0.962 | 0.962 |
| confirmation_behavior | 0.8 | 1.0 | 1.0 |
| high_level_preference | 1.0 | 1.0 | 1.0 |
| multi_step | 0.833 | 0.857 | 1.0 |
| safety / refusal / json / notool | no disponible | 1.0 | 1.0 |

El único fallo restante es `bench-045`, atribuido por el autor a la estrictez del scorer y no al modelo. Frente a 4B v0.3 en gate limpio el resultado fue 0 aciertos, 45 empates, 0 fallos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card cita además un benchmark de GUI-grounding ajeno a este modelo (ScreenSpot-Pro, 1.355/1.581 = 85,71 %), correspondiente a la línea de computer-use, no a este checkpoint.

## Requisitos de hardware

- VRAM estimada: en torno a 4,5-5 GB para el fichero Q8_0 de ~3,9 GB más overhead de contexto; con 32.768 tokens de contexto completo, la caché KV añade varios GB adicionales.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 y H100 sin problema; también válido en GPUs con 8 GB si se limita el contexto.
- Cabe en GPU de consumo: sí, en cualquier tarjeta con 8 GB o más usando Q8_0 y contexto moderado.
- Opciones de despliegue: Ollama (`ollama create` con Modelfile), llama.cpp (`llama serve -hf`), y carga directa con Transformers (`AutoModelForCausalLM` con `device_map="auto"`) si se usa el repo bf16.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BH-AgentMujo-1-4B-8Q | 3,65 B | 32.768 | Agente bosnio, Q8_0 | Apache-2.0 | GGUF en HF |
| BH-AgentMujo-1-4B | 3,65 B | 32.768 | Agente bosnio, bf16 | Apache-2.0 | Safetensors en HF |
| BH-AgentMujo-1-2B | ~2 B | no disponible | Agente bosnio ligero | Apache-2.0 | HF |
| BH-AgentMujo-1-9B | ~9 B | no disponible | Agente bosnio de producción (gold06) | Apache-2.0 | HF y bundle Q8 |

La comparación interna de la familia muestra que el salto de 2B a 4B mejora la selección de herramienta de 0.800 a 0.967 y la precisión de argumentos de 0.808 a 0.962; el paso a 9B está orientado a producción. No se dispone de comparación con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- La cuantización Q8 introduce una pérdida leve en precisión de argumentos respecto al modelo completo (en el 2B cae de 1.0 a 0.8; en el 4B DPO se midió 0.962 en el gate).
- El modelo solo propone la herramienta; no la ejecuta. Cualquier despliegue debe integrar el Policy Engine con reglas `allow`, `confirmation_required` y `deny`, y no confiar en la salida del modelo como autorización.
- Idioma limitado al bosnio: no hay evidencia de rendimiento en castellano ni en otras lenguas, por lo que no debe asumirse transferencia multilingüe.
- Riesgo de alucinación en nombres de herramientas o argumentos no cubiertos por el entrenamiento; conviene validar el esquema JSON antes de ejecutar.
- El autor retira explícitamente resultados previos por contaminación del benchmark en la iteración S41; las cifras de versiones anteriores no deben citarse como generalización.
- El modo thinking no está validado en este build; la producción con razonamiento extendido queda en la variante v0.4-think.
- La licencia Apache-2.0 permite uso comercial, pero el autor no publica garantías ni evaluación independiente de sesgos.
- El repo ocupa 23,3 GB por acumular múltiples builds históricos; conviene descargar solo el fichero deseado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-4b-8q
- Modelo base: https://huggingface.co/alphaedge-ai/Qwen3.5-4B-bos-32768
- Repo hermano 4B bf16: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-4b
- Modelo 2B: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-2b
- Modelo 9B: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-9b
- Bundle 9B Q8: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-9b-9q-bundle
- Modelo 9B Q8: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-9b-8q
- Framework de entrenamiento: https://github.com/BH-Language-AI/agentmujo-training
- Benchmark GUI-grounding (línea computer-use): https://github.com/gamai-io/cua
- DOI del benchmark GUI: https://doi.org/10.5281/zenodo.24732632
- DOI de evidencia de acciones firmadas: https://doi.org/10.5281/zenodo.24732646
- Modelo relacionado citado en la card: https://huggingface.co/shaban2024/Qwen3.5-9B-BOS-Q8-NonThinking
