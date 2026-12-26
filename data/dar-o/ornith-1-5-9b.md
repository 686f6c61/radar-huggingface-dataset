# Dar-o/Ornith-1.5-9B

## Resumen

Ornith-1.5-9B es un modelo de lenguaje denso de 9.653 millones de parametros publicado por Dar-o (familia Ornith) bajo licencia MIT, con arquitectura derivada de Qwen3.5 segun los tags del repositorio (`qwen3_5`) y pipeline declarado de generacion de texto. La model card lo presenta como el miembro mas ligero de la familia Ornith-1.5, disenado para despliegue en una sola GPU y con una variante cuantizada Ornith-1.5-9B-Mobile orientada a dispositivos moviles. La familia se construyo sobre Ornith-1.0, a su vez derivado de Qwen3.5 y Gemma4 mediante preentrenamiento continuado, mid-training y post-entrenamiento adicionales.

Su propuesta diferencial es un bucle de auto-mejora de extremo a extremo: en lugar de depender de un conjunto fijo de tareas humanas y de scaffolds disenados a mano, Ornith-1.5 genera continuamente nuevas tareas de entrenamiento, descubre estrategias para resolverlas y optimiza la politica mediante aprendizaje por refuerzo, incluyendo la optimizacion conjunta de generacion de tareas, construccion de scaffold y rollouts de solucion. Es relevante ahora porque compite en la franja de 9B con modelos mucho mayores en tareas de agentes y codigo (SWE-bench Verified 70,6 frente a 52 de Gemma-4-31B segun la tabla del autor), manteniendo un coste de despliegue de un solo acelerador.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta (creado el 26 de diciembre de 2026), un tamano de 19,3 GB y metadatos limitados: no se declaran idiomas soportados ni longitud de contexto en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de la familia Qwen3.5 (tag `qwen3_5`); detalles internos (atencion, capas, cabezas) no disponibles |
| Parametros totales | 9.653.104.368 (9,65 B, segun metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; la model card menciona una variante cuantizada Ornith-1.5-9B-Mobile sin detallar el esquema |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 19,3 GB) |
| Pipeline | text-generation (tambien etiquetado como image-text-to-text en los tags) |
| Libreria | transformers |
| Compatibilidad | endpoints_compatible, region: us |

## Arquitectura y entrenamiento

La model card describe Ornith-1.5 como una extension de Ornith-1.0, que se desarrollo sobre Qwen3.5 y Gemma4 con preentrenamiento continuado, mid-training y post-entrenamiento adicionales. El cambio principal de la version 1.5 es metodologico: se amplia el bucle de auto-mejora desde la optimizacion de scaffold y rollouts hasta la optimizacion conjunta de la generacion de tareas, la construccion del scaffold y los rollouts de solucion. El modelo genera nuevas tareas de entrenamiento de forma continua, descubre estrategias eficaces para resolverlas y mejora su politica mediante aprendizaje por refuerzo, con un diseno especifico de tarea, harness y recompensa de rollout documentado en el blog del proyecto.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, la longitud de contexto nativa, el esquema de atencion ni si se emplearon etapas concretas de RLHF o DPO. El repositorio usa la etiqueta `qwen3_5` y esta catalogado con `transformers` y `safetensors`, lo que indica pesos en precision estandar compatibles con la libreria. El modelo es denso (no MoE), y la model card lo posiciona explicitamente para inferencia en una sola GPU.

## Capacidades

- Generacion de texto conversacional y razonamiento general orientado a tareas.
- Ingenieria de software y uso de terminal: la model card reporta resultados en Terminal-Bench 2.1 (tanto con Terminus-2 como con Claude Code) y en SWE-bench Verified, SWE-bench Pro y SWE-bench Multilingual.
- Resolucion de tareas agénticas multi-paso en entornos de desarrollo, con rollouts de solucion evaluados por recompensa.
- Capacidad multimodal potencial: los tags del repositorio incluyen `image-text-to-text`, aunque la model card no describe modulos de vision ni benchmarks multimodales.
- Compatibilidad con el ecosistema transformers y con endpoints compatibles.
- Variante cuantizada Ornith-1.5-9B-Mobile citada para despliegue en movil.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Cobertura multilingue: no disponible; si existe un benchmark multilingue de codigo (SWE-bench Multilingual) en la tabla del autor.

## Casos de uso

- Reparacion automatica de bugs en repositorios reales: el modelo obtiene 70,6 en SWE-bench Verified y 47,5 en SWE-bench Pro segun la model card, por lo que puede integrarse en un flujo que recibe un issue y un checkout del repositorio, genera un parche y lo valida contra los tests del proyecto. Su tamano de 9,65 B permite ejecutarlo en una unica GPU dedicada a un runner de CI.
- Agentes de terminal y automatizacion de operaciones: con 46,2 en Terminal-Bench 2.1 (Terminus-2) y 47 con Claude Code, puede usarse como cerebro de un agente que ejecuta comandos, interpreta salidas y corrige errores en un entorno de shell, con el scaffold de agente adecuado.
- Asistente de codificacion en multiples lenguajes: el autor reporta resultados en SWE-bench Multilingual, lo que permite plantearlo para tareas de parcheo en repositorios no escritos en Python.
- Despliegue en una sola GPU para inferencia de baja latencia: al ser un denso de 9,65 B, cabe en GPUs de 24 GB con cuantizacion de 8 o 4 bits y en GPUs de 40-80 GB en BF16, lo que lo hace apto para servicios de generacion de texto con requisitos de coste contenidos.
- Prototipado de agentes con aprendizaje por refuerzo: el modelo se entrenó con un bucle de generacion de tareas y optimizacion de policies, por lo que puede servir como punto de partida para experimentos academicos de RL con recompensas verificables.
- Aplicaciones en movil o edge: la model card cita una variante cuantizada Ornith-1.5-9B-Mobile para dispositivos moviles, util en asistentes locales sin conexion.
- Evaluacion comparativa de metodos de auto-mejora: la familia Ornith-1.5 esta documentada en un blog con el diseno de tarea, harness y recompensa, lo que la convierte en una referencia replicable para investigacion sobre self-improvement.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (no verificados de forma independiente):

| Benchmark | Ornith-1.5-9B | Ornith-1.0-9B | Qwen3.5-9B | Qwen3.6-35B-A3B | Gemma-4-31B |
|---|---|---|---|---|---|
| Terminal-Bench 2.1 (Terminus-2) | 46,2 | 43,1 | 21,3 | 52,5 | 42,1 |
| Terminal-Bench 2.1 (Claude Code) | 47 | 40,6 | 18,9 | 49,2 | - |
| SWE-bench Verified | 70,6 | 69,4 | 53,2 | 73,4 | 52 |
| SWE-bench Pro | 47,5 | 42,9 | 31,3 | 49,5 | 35,7 |
| SWE-bench Multilingual | dato truncado en la informacion disponible | - | - | - | - |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de benchmarks de vision.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 19,3 GB de pesos, por lo que se necesita una GPU de 24 GB o mas para dejar espacio a la cache KV y al overhead del runtime; el contexto real dependera de la longitud de contexto, que no esta disponible.
- Cuantizacion de 8 bits: alrededor de 10-11 GB de pesos, factible en GPUs de 16 GB como RTX 4080 o RTX 4060 Ti 16 GB, con margen reducido.
- Cuantizacion de 4 bits: alrededor de 5-6 GB de pesos, factible en GPUs consumer de 8-12 GB (RTX 3060 12 GB, RTX 4070) y en Apple Silicon con memoria unificada de 16 GB o mas.
- GPUs recomendadas para produccion: A100 40/80 GB, H100, L40S o RTX 4090 para el modelo en BF16 o FP8; A10G/L4 para cuantizaciones de 8 bits.
- Despliegue: compatible con transformers y con endpoints compatibles; no se confirma en la informacion disponible el soporte verificado de vLLM, llama.cpp, Ollama o TGI, ni existen pesos GGUF publicados en este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SWE-bench Verified | Terminal-Bench 2.1 (Terminus-2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ornith-1.5-9B | 9,65 B denso | No disponible | 70,6 | 46,2 | MIT | Hugging Face (0 descargas) |
| Ornith-1.0-9B | 9 B denso (no confirmado) | No disponible | 69,4 | 43,1 | No disponible | No disponible en la informacion proporcionada |
| Qwen3.5-9B | 9 B denso (no confirmado) | No disponible | 53,2 | 21,3 | No disponible | No disponible en la informacion proporcionada |
| Qwen3.6-35B-A3B | 35 B totales, 3 B activos (MoE, inferido del nombre) | No disponible | 73,4 | 52,5 | No disponible | No disponible en la informacion proporcionada |
| Gemma-4-31B | 31 B (no confirmado) | No disponible | 52 | 42,1 | No disponible | No disponible en la informacion proporcionada |

La comparativa se limita a los valores de la tabla del autor; no se dispone de datos de contexto, licencia ni disponibilidad de los modelos de referencia en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes y fue creado el 26 de diciembre de 2026: no hay validacion independiente de los resultados ni de la calidad de los pesos.
- Los benchmarks son auto-reportados por el autor y no se acompanan de detalles de protocolo, versiones de harness ni semillas; deben tratarse con cautela.
- No se declara la longitud de contexto, lo que impide planificar tareas que requieran ventanas largas de repositorio o conversacion.
- No se declaran los idiomas soportados; el comportamiento fuera del ingles no esta garantizado.
- Riesgo de alucinacion inherente a un modelo de 9,65 B en tareas de generacion de codigo y parcheo: los parches deben validarse siempre con tests en CI antes de fusionarse.
- La licencia MIT permite uso comercial sin restricciones conocidas, pero el autor enlaza el fichero LICENSE a una ruta del repositorio `ornith-ai/Ornith-1.5-9B` distinta de la del modelo `Dar-o/Ornith-1.5-9B`, por lo que conviene verificar el texto exacto de la licencia antes de desplegar.
- La card menciona derivacion de Qwen3.5 y Gemma4; las obligaciones de atribucion de las licencias de origen podrian no estar reflejadas en el MIT declarado, y no se dispone de informacion para confirmarlo.
- No hay informacion sobre cuantizaciones oficiales, pesos GGUF ni soporte de motores de inferencia de alto rendimiento.
- El tag `image-text-to-text` sugiere capacidades de vision, pero la model card no documenta modulo visual ni evaluaciones multimodales: no debe asumirse soporte de imagenes en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Dar-o/Ornith-1.5-9B
- Blog del proyecto Ornith-1.5: https://ornith.ai/ornith_1_5.html
- Licencia enlazada en la model card: https://huggingface.co/ornith-ai/Ornith-1.5-9B/blob/main/LICENSE
