# HyperionGrayAI/cybermodels-superuser-os-8b

## Resumen

HyperionGrayAI/cybermodels-superuser-os-8b (v0.4) es un adaptador LoRA de tipo PEFT orientado a administración y resolución de problemas de sistemas operativos (SuperUser OS administration and troubleshooting), desarrollado por HyperionGrayAI sobre el modelo base Qwen/Qwen3-8B. Cubre preguntas y respuestas de alta votación de SuperUser sobre administración avanzada de Linux, Windows y macOS, herramientas de shell, sistemas de ficheros y redes, con un alcance declarado estrictamente defensivo y de ingeniería de sistemas.

El modelo se entrenó sin GPU mediante una técnica propia descrita como "GPUless native averaged MeZO + pTPU VNNI", con una adaptación dispersa de rango 8 sobre `lm_head` y sin fuga de pasajes entre los conjuntos de entrenamiento y evaluación. El repositorio incluye el adaptador en safetensors (`adapter_model.safetensors` y `adapter_config.json`), un índice de referencia SQLite FTS5 offline (`references.sqlite`), los resultados exactos de evaluación (`eval/scores.json`), metadatos de procedencia (`release.json`) y un LoRA en formato GGUF v3 para `llama.cpp` (`adapter.gguf`).

Su relevancia actual es acotada pero concreta: demuestra un flujo de especialización de bajo coste (LoRA de rango 8 entrenado sin GPU) sobre un modelo de 8B con licencia Apache 2.0, e incluye evaluación sobre conjunto retenido con y sin recuperación FTS5, lo que permite medir el efecto combinado de adaptador y RAG en un dominio técnico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3-8B; adaptación dispersa de rango 8 en `lm_head` |
| Parametros totales | Adaptador LoRA sobre modelo base de 8B; el numero exacto de parametros del adaptador no esta disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-8B) |
| Tipos de cuantizacion | No disponible; el repositorio incluye LoRA en GGUF v3 (`adapter.gguf`) para `llama.cpp` |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT safetensors (`adapter_model.safetensors`, `adapter_config.json`) y GGUF v3 LoRA (`adapter.gguf`) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA (biblioteca `peft`) acoplado a Qwen/Qwen3-8B, no de un modelo completo. La adaptación se describe como una modificación dispersa de rango 8 sobre la capa `lm_head`, entrenada con la técnica propia del autor "GPUless native averaged MeZO + pTPU VNNI" (optimización sin memoria de gradientes tipo MeZO promediada y ejecución nativa con instrucciones VNNI sobre pTPU). No se proporcionan datos sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon etapas de RLHF o DPO.

El dominio de entrenamiento es el corpus de preguntas y respuestas de SuperUser sobre administración avanzada de sistemas operativos. La evaluación se realizó sobre un conjunto retenido con garantía declarada de ausencia de fuga de pasajes entre entrenamiento y test, en dos condiciones: sin recuperación (`test-closed`) y con recuperación mediante un índice FTS5 offline incluido en el repositorio (`test-rag`). Esta configuración permite separar la contribución del adaptador de la del sistema de recuperación documental.

## Capacidades

- Generacion de texto tecnico en ingles orientada a administracion de sistemas Linux, Windows y macOS.
- Resolucion de problemas de shell, sistemas de ficheros, redes y herramientas de linea de comandos, con base en conocimiento extraido de SuperUser.
- Uso combinado con recuperacion documental: el repositorio incluye un indice SQLite FTS5 (`references.sqlite`) para RAG offline.
- Alcance declarado estrictamente defensivo y de ingenieria de sistemas (defensive security).
- Capacidades heredadas del modelo base Qwen3-8B (generacion, razonamiento, codigo, etiquetas think) no documentadas ni evaluadas de forma especifica en la model card.
- No disponible: soporte de tool calling, funcion calling, agentes, vision, audio o capacidades multilingues (solo ingles declarado).

## Casos de uso

- Asistencia en administracion de servidores Linux: el modelo responde consultas sobre permisos, systemd, discos y redes, usando el indice FTS5 incluido para fundamentar las respuestas y reducir alucinaciones.
- Resolucion de incidencias de sistemas de ficheros y almacenamiento: para diagnosticar errores de montaje, permisos o cuotas, el adaptador aporta terminologia y procedimientos propios de SuperUser.
- Documentacion tecnica interna: generacion de guias paso a paso para equipos de operaciones a partir de los pasajes recuperados del indice SQLite.
- Triage de soporte de escritorio en Windows y macOS: respuestas sobre herramientas de linea de comandos, shell y configuracion avanzada, en ingles.
- Base para un asistente de seguridad defensiva de bajo coste: el LoRA puede cargarse sobre una instancia de Qwen3-8B ya desplegada, sin necesidad de servir un modelo adicional.
- Evaluacion de tecnicas de entrenamiento sin GPU: el repositorio sirve como referencia reproducible de un pipeline MeZO + pTPU VNNI con adaptador LoRA de rango 8 y evaluacion held-out documentada.
- Integracion en `llama.cpp`: mediante `adapter.gguf`, se puede aplicar el LoRA a una cuantizacion GGUF del modelo base en entornos locales.
- Base para experimentos de RAG hibrido: el par `references.sqlite` + `eval/scores.json` permite replicar la comparativa entre condicion cerrada y condicion con recuperacion.

## Benchmarks y rendimiento

El repositorio publica resultados de evaluacion held-out (sin fuga de pasajes entre train y test), comparando el modelo base con el adaptador:

| Condicion | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Solo pregunta (`test-closed`) | 1380 | 53,48 % | 53,77 % | 2,881 | 2,867 |
| Con recuperacion FTS5 (`test-rag`) | 1811 | 93,43 % | 93,65 % | 0,632 | 0,571 |

La mejora del adaptador es pequena en Top-1 (0,29 puntos en `test-closed` y 0,22 puntos en `test-rag`) pero consistente en ambos escenarios; la mayor diferencia en NLL se observa en la condicion con recuperacion (0,632 frente a 0,571), lo que sugiere que el LoRA calibra mejor las respuestas cuando hay contexto recuperado. El salto principal de rendimiento (de ~53 % a ~93 % en Top-1) proviene de la recuperacion FTS5, no del adaptador.

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA es ligero y se superpone al modelo base Qwen/Qwen3-8B; el requisito real de VRAM lo determina el modelo base, no el adaptador. El tamano del repo figura como 0,0 GB, por lo que no se puede inferir el peso del adaptador a partir de ese dato.
- VRAM estimada para inferencia: no disponible como cifra publicada. Depende de la cuantizacion elegida para Qwen3-8B (el repositorio no especifica cuantizaciones concretas).
- GPU recomendadas: no disponibles en la informacion proporcionada; el entrenamiento se realizo sin GPU (GPUless), pero la inferencia depende igualmente del modelo base.
- Cabe en GPU de consumo: no disponible de forma explicita; depende de la cuantizacion de GGUF que se cargue en `llama.cpp`.
- Opciones de despliegue: `llama.cpp` con `adapter.gguf` (LoRA sobre GGUF del base); vLLM, TGI u Ollama no estan documentados en el repositorio, aunque el adaptador PEFT puede cargarse con frameworks que soporten LoRA sobre Qwen3-8B.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| HyperionGrayAI/cybermodels-superuser-os-8b | Qwen/Qwen3-8B | LoRA sobre 8B | No disponible | Ingles | Apache 2.0 | Hugging Face (repositorio PEFT + GGUF) |
| Qwen/Qwen3-8B (modelo base) | - | 8B | No disponible en la informacion proporcionada | Multilingue (segun tarjeta del base, no verificada aqui) | Apache 2.0 | Hugging Face |
| Otros cybermodels del mismo autor (v0.4, dataset `HyperionGrayAI/cybermodels-v0.4`) | Qwen/Qwen3-8B | LoRA sobre 8B | No disponible | Ingles | Apache 2.0 | Hugging Face |

No hay datos comparativos de rendimiento con otros adaptadores de seguridad defensiva en la informacion disponible.

## Limitaciones y advertencias

- El adaptador solo mejora marginalmente al modelo base en Top-1 (+0,29 puntos en `test-closed`, +0,22 en `test-rag`); el grueso del rendimiento en `test-rag` proviene del indice FTS5, que no se usa de forma automatica y debe integrarse en el pipeline.
- Solo ingles declarado; el uso en castellano no esta evaluado ni soportado.
- Alcance restringido a administracion de sistemas con enfoque defensivo; fuera de ese dominio el comportamiento es el del modelo base y puede degradarse.
- Riesgo de alucinacion: no hay evaluaciones de robustez fuera de la tarea, y con queries mal formuladas o fuera del dominio del indice, la precision puede caer por debajo de los datos de `test-closed`.
- Licencia Apache 2.0 permite uso comercial, pero las obligaciones incluyen conservar avisos de licencia y atribuir el modelo base.
- El adaptador depende de Qwen/Qwen3-8B: no es un modelo autonómo y no puede desplegarse sin cargar el base.
- El tamaño del repo (0,0 GB) no permite verificar el peso real del adaptador; no asumir cifras de VRAM a partir de el.
- No hay informacion sobre sesgos ni evaluaciones de seguridad adversarial en la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-superuser-os-8b
- Dataset de equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset cybermodels v0.4: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.4
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
