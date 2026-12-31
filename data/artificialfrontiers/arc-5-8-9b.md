# ArtificialFrontiers/Arc-5.8-9B

## Resumen

Arc 5.8 9B es un modelo de lenguaje de 9.000 millones de parametros, de arquitectura transformer causal densa, publicado por ArtificialFrontiers y post-entrenado y ajustado por Brink Intelligence sobre el modelo base `saidutta69/MiMo-V2.6-Distill-Qwen-9B-heretic`. Se distribuye exclusivamente en formato GGUF con cuantizacion Q4_K_M (5,68 GB) y esta orientado a ingenieria de software, auditoria de ciberseguridad autorizada, razonamiento logico, ciencia y scripting 3D (Blender, OpenSCAD, Three.js, GLSL).

El modelo se presenta como un "caballo de batalla" local: busca un equilibrio entre velocidad, profundidad de razonamiento y consumo de memoria para equipos con 16 GB de RAM o GPUs de 8 GB de VRAM. Incorpora niveles de esfuerzo configurables (de `none` a `max`, con presupuestos de 0 a 16.384 tokens) y un formato propio de tool calling estructurado en bloques cercados (`tool:bash`, `tool:list`, `tool:read`, `tool:write`, `tool:search`).

Es relevante ahora porque demuestra el patron de modelos pequenos post-entrenados para uso local con agentes, pero con un caveat importante: parte de un base "heretic" sin alinear, por lo que su uso en produccion abierta requiere evaluacion de seguridad previa. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la model card (el ejemplo de `llama-server` usa `-c 16384`) |
| Tipos de cuantizacion | Q4_K_M (unica publicada en el repo, 5,68 GB / 5,29 GiB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de aproximadamente 9B parametros. El autor indica que el post-entrenamiento consistio en un fine-tuning con LoRA fusionado a BF16 sobre el base `saidutta69/MiMo-V2.6-Distill-Qwen-9B-heretic`, que a su vez es un destilado de la familia Qwen de 9B. No se publican detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion principal declarada no es arquitectonica, sino de comportamiento: el modelo se post-entrena para emitir respuestas tecnicas directas, sin relleno, y para generar bloques de tool calling estructurados en formato de valla de codigo. Ademas, soporta niveles de esfuerzo con presupuestos de razonamiento configurables (0, 512, 2048, 4096, 8192 y 16384 tokens), implementados mediante el mecanismo de reasoning-budget de `llama.cpp` y la CLI de Brink Intelligence. No se documentan tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto tecnico en ingles: respuestas directas y sin relleno, segun el post-entrenamiento declarado.
- Programacion y depuracion de codigo en el contexto de ingenieria de software.
- Razonamiento logico y resolucion de problemas cientificos.
- Ciberseguridad: auditoria autorizada y analisis de seguridad (el autor enfatiza el uso autorizado).
- Scripting 3D: Blender Python, OpenSCAD, Three.js y GLSL.
- Tool calling estructurado mediante bloques cercados: `tool:bash`, `tool:list`, `tool:read`, `tool:write` y `tool:search`.
- Flujos de agente local con ejecucion de comandos de shell, lectura y escritura de ficheros y busquedas.
- Niveles de esfuerzo configurables para equilibrar velocidad y profundidad de razonamiento.
- Capacidad conversacional multi-turno (tag `conversational` en el Hub).
- Etiquetas think para modo de razonamiento, segun la model card.
- No soporta imagenes, audio ni video: es un modelo estrictamente de texto.

## Casos de uso

- Asistente de programacion local: el modelo puede integrarse en un editor o CLI para generar y depurar codigo en ingles, con tool calling nativo para leer y escribir ficheros del proyecto mediante `tool:read` y `tool:write`, sin depender de la nube.
- Agente de shell en equipos de desarrollo: con `tool:bash` y `tool:list` puede ejecutar comandos y explorar directorios en flujos de automatizacion local, controlado por el usuario y con presupuesto de razonamiento ajustable para tareas rapidas o complejas.
- Auditoria de seguridad autorizada: el modelo esta orientado a analisis de seguridad y puede revisar configuraciones, scripts y codigo para detectar problemas, usando el nivel de esfuerzo `high` o `extra` para trazas de razonamiento mas largas.
- Generacion de scripts 3D: para crear scripts de Blender Python, OpenSCAD, Three.js o GLSL, un caso de uso directo que aparece en el ejemplo de inicio rapido de la model card (toroide con biselado metalico).
- Asistente de razonamiento y ciencia en portatil: con 8 GB de VRAM o 16 GB de memoria unificada en Apple Silicon, puede usarse como asistente interactivo para explicaciones, matematica y depuracion de problemas con el nivel `medium` o `high`.
- Automatizacion de busquedas y documentacion: mediante `tool:search` puede ejecutar consultas y sintetizar resultados en pipelines locales de investigacion tecnica.
- Prototipado rapido de agentes: los bloques de tool calling estructurados permiten construir agentes locales sin un framework de function calling complejo, usando `llama-server` con API compatible con OpenAI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6-7 GB con la cuantizacion Q4_K_M (5,68 GB de pesos mas overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM; el autor indica 8 GB de VRAM como requisito minimo.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o superiores (por ejemplo, RTX 3060 Ti, RTX 4060, RTX 4070 y superiores).
- Apple Silicon: el autor indica generacion interactiva fluida en Macs con memoria unificada de 16 GB o mas.
- Memoria del sistema: 16 GB o mas de RAM para uso en CPU.
- Opciones de despliegue: `llama.cpp` (`llama-cli`), `llama-server` con API compatible con OpenAI (ejemplo con `-c 16384`), Ollama mediante `Modelfile`, y la CLI de Brink Intelligence.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Arc 5.8 9B | 9B denso | No disponible | Apache 2.0 | GGUF | Post-entrenado para codigo, seguridad y tool calling local |
| Arc 5.8 1B (Brink Intelligence) | 1B denso | No disponible | Llama 3.2 | GGUF | Mismo lineup, 0,81 GB en Q4_K_M, menos capacidad |
| Arc 5.8 26B-A4B (Brink Intelligence) | 26B (4B activos) MoE | No disponible | Gemma | GGUF | Mismo lineup, multimodal texto y vision, 16,8 GB en Q4_K_M |
| MiMo-V2.6-Distill-Qwen-9B-heretic | 9B | No disponible | Apache 2.0 | No disponible | Modelo base sin el post-entrenamiento de Brink Intelligence |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo parte de un base "heretic" sin alinear; el propio autor lo senala como adecuado para investigacion local y pruebas autorizadas, no como modelo alineado para produccion abierta.
- Solo soporta ingles; no hay capacidades multilingues declaradas.
- Es un modelo de texto: no soporta imagenes, audio ni video.
- Riesgo de alucinacion no cuantificado; no hay benchmarks publicados que permitan estimarlo.
- El tool calling usa un formato propio de bloques cercados, no el esquema estandar de function calling de OpenAI; requiere adaptacion del cliente.
- La longitud de contexto no esta documentada en la model card; el unico dato es el `-c 16384` del ejemplo de `llama-server`.
- La cuantizacion Q4_K_M introduce perdida de precision frente a BF16; el autor no publica comparativas de calidad entre cuantizaciones.
- La licencia Apache 2.0 permite uso comercial, pero el post-entrenamiento sobre un base sin alinear anade riesgo reputacional y de seguridad que debe evaluarse antes de desplegarlo con usuarios finales.
- El modelo tiene muy poca adopcion en el Hub (313 descargas, 1 like), por lo que la validacion comunitaria es escasa.
- El autor del repo en el Hub es ArtificialFrontiers, mientras que la model card atribuye el modelo a Brink Intelligence; conviene verificar la procedencia antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/ArtificialFrontiers/Arc-5.8-9B
- Modelo base: https://huggingface.co/saidutta69/MiMo-V2.6-Distill-Qwen-9B-heretic
- Arc 5.8 1B: https://huggingface.co/BrinkIntelligence/Arc-5.8-1B
- Arc 5.8 9B (Brink Intelligence): https://huggingface.co/BrinkIntelligence/Arc-5.8-9B
- Arc 5.8 26B-A4B: https://huggingface.co/BrinkIntelligence/Arc-5.8-26B-A4B
- Arc 5.8 Ultra 30B: https://huggingface.co/BrinkIntelligence/Arc-5.8-Ultra-30B
