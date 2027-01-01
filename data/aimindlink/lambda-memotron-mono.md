# AIMindLink/lambda-memotron-mono

## Resumen

Lambda Memotron Mono es un proyecto de código abierto publicado por AIMindLink que propone una arquitectura cognitiva de tres "hemisferios" (Logic AI, Muse AI y Lambda Mind) ejecutándose de forma secuencial sobre un único modelo GGUF compartido en memoria mediante `llama-cpp-python`. No se trata de un modelo de lenguaje nuevo con pesos propios: el repositorio de Hugging Face ocupa 0.0 GB y no contiene checkpoints, sino el código y los instaladores de una aplicación de terminal escrita en Python (SQLite + JSON) que orquesta modelos locales de las familias Qwen, Gemma e Inkling.

El objetivo declarado del autor es construir una "arquitectura cognitiva" con memoria persistente, verificación web en línea, conciencia temporal y ciclos de autorreflexión, orientada a ejecutarse en un único portátil con 16-32 GB de RAM. Técnicamente, lo más relevante es `GardenPrefixCache`, un mecanismo que usa `save_state()` / `load_state()` de `llama-cpp-python` para reutilizar el estado KV y el estado recurrente entre los tres hemisferios y entre turnos, algo especialmente útil en arquitecturas híbridas SSM / Gated DeltaNet donde no se puede hacer rollback parcial de KV.

El proyecto es relevante ahora por su enfoque en despliegue local de bajo consumo (Vulkan, CUDA o CPU), búsqueda web nativa con llamadas a herramientas en paralelo sobre Qwen4/Qwen3.6 y conciencia de huecos temporales entre sesiones. Conviene leerlo como una propuesta de orquestación de agentes más que como un modelo con benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo propio: orquestador de tres "hemisferios" sobre un unico GGUF compartido (familias Qwen, Gemma o Inkling) con prefijo KV reutilizable (`GardenPrefixCache`) |
| Parametros totales | No disponible (depende del GGUF subyacente cargado) |
| Parametros activos | No disponible (depende del GGUF subyacente; se mencionan modelos MoE) |
| Longitud de contexto | Hasta 32K segun la model card (requiere 32 GB de RAM en configuraciones MoE grandes) |
| Tipos de cuantizacion | No disponible (herencia del GGUF cargado) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | No hay pesos en el repo (0.0 GB); el proyecto consume GGUF via `llama-cpp-python` |

## Arquitectura y entrenamiento

No hay entrenamiento ni pesos propios. Lambda Memotron Mono es una capa de orquestación: carga un único modelo GGUF y ejecuta tres roles de forma secuencial (`Logic AI → Muse AI → Lambda Mind`), con instrucciones específicas por hemisferio (`ALPHAPROMPT` y `CONDENSATRONPROMPT` durante ciclos de compresión) añadidas al final del turno activo. `Logic AI` actúa como hemisferio izquierdo (razonamiento estructurado y verificación con `web_search`), `Muse AI` como hemisferio derecho (síntesis asociativa) y `Lambda Mind` como "tronco encefálico" encargado de la síntesis vectorial y de consolidar memoria.

La innovación técnica principal es `GardenPrefixCache`: mantiene un `GLOBAL_SYSTEM_PROMPT` constante en el índice 0 y usa `model.save_state()` / `model.load_state()` para instantáneas de `[system] + garden["F"] + garden["C"] + garden["Z"]`, evitando la reevaluación completa del prompt entre hemisferios y entre turnos, incluso en arquitecturas híbridas SSM / Gated DeltaNet / convolución corta que no admiten rollback parcial de KV. A ello se suma una búsqueda web nativa con llamadas a herramientas (incluidas búsquedas por lotes en paralelo sobre Qwen4 y Qwen3.6), con resultados añadidos en modo *strict-append* (`reset=False`) al KV activo y reenviados a los otros hemisferios vía `clektal["search_context"]`. La persistencia se apoya en SQLite y JSON (`garden_state.json`), y cada turno y entrada de memoria se marca con reloj del sistema y hueco transcurrido desde la última entrada.

## Capacidades

- Razonamiento estructurado y analítico en el rol Logic AI, con verificación mediante búsqueda web en línea.
- Búsqueda web nativa (`web_search`) con llamadas a herramientas en paralelo sobre Qwen4 y Qwen3.6, y respaldo opcional con GoogleNews o DDGS.
- Síntesis creativa y asociativa en el rol Muse AI, alimentada con el contexto verificado de Logic AI.
- Consolidación de memoria persistente en Lambda Mind, con almacenamiento en SQLite y persistencia JSON de los "jardines" `F`, `C` y `Z`.
- Conciencia temporal: marcas de tiempo por turno y cálculo de huecos entre sesiones ("+4m", "+3 days, 17h"), sin contaminar el prefijo estático.
- Ciclos de conciencia programados ("Curated X-Factor Awareness Cycle") que investigan temas configurables y generan entradas de memoria duraderas.
- Reutilización de estado KV y recurrente entre turnos y hemisferios mediante `GardenPrefixCache`.
- Ejecución local en un único equipo con 16-32 GB de RAM y una aplicación de terminal con streaming en vivo.
- Soporte de llamadas a herramientas durante el turno de Logic AI, con resultados propagados al resto de hemisferios.

## Casos de uso

- Asistente personal con memoria a largo plazo: el sistema persiste entradas en SQLite y JSON y las recarga en sesiones futuras, manteniendo continuidad entre conversaciones separadas por días o semanas.
- Monitorización de noticias con verificación: los ciclos de conciencia programados lanzan búsquedas web sobre `AWARENESS_TOPICS` y sintetizan un resumen almacenado como memoria, evitando confusión con la fecha de corte del entrenamiento gracias a las marcas de tiempo por turno.
- Investigación local en portátil sin GPU dedicada: el instalador admite `bash install.sh cpu` o `vulkan`, de modo que un equipo de 16 GB puede ejecutar el flujo completo con un GGUF cuantizado.
- Análisis de documentos con doble perspectiva: Logic AI extrae hechos y Muse AI propone hipótesis alternativas sobre el mismo material, reutilizando el estado KV para no reevaluar el contexto completo en cada hemisferio.
- Agente de apoyo a la decisión con trazabilidad: los resultados de `web_search` se adjuntan al KV en modo *strict-append* y se reenvían a Muse AI y Lambda Mind, de forma que la conclusión final cita las fuentes verificadas.
- Desarrollo de aplicaciones de agente sobre `llama-cpp-python`: el proyecto sirve como referencia para implementar reutilización de estado en arquitecturas híbridas SSM / Gated DeltaNet donde el rollback parcial de KV no está soportado.
- Registro cronológico de trabajo personal: cada turno se etiqueta con fecha y hueco desde la última entrada, lo que permite reconstruir la línea temporal de una investigación repartida en varias sesiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no contiene pesos evaluables y la model card se limita a describir el diseño del sistema, sus requisitos de memoria (16-32 GB de RAM) y los instaladores; no incluye cifras de MMLU, HumanEval, GSM8K ni latencias medidas.

## Requisitos de hardware

- RAM: 16 GB como mínimo; 32 GB recomendados para modelos MoE grandes y contexto de 32K, según la model card.
- GPU: no se especifican modelos concretos; el instalador soporta los modos `cuda`, `vulkan` y `cpu` (Linux) y ejecución en Windows y macOS.
- Cabe en hardware de consumo: sí, el caso objetivo es un único portátil con 16-32 GB, ejecutando el modelo en RAM y aceleración opcional por Vulkan o CUDA.
- Opciones de despliegue: `llama-cpp-python` con checkpoints GGUF, aplicación de terminal en Python, persistencia en SQLite y JSON; se mencionan las familias de modelos Qwen, Gemma e Inkling como backend.
- Latencia y throughput: no disponible. La reutilización de estado por `GardenPrefixCache` evita la reevaluación completa del prompt entre hemisferios y turnos, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lambda Memotron Mono (AIMindLink) | Orquestador cognitivo sobre GGUF | No disponible (depende del backend) | Hasta 32K | Apache 2.0 | Hugging Face, 276 descargas |
| MemGPT / Letta | Framework de memoria para LLM | No disponible (usa modelos externos) | Depende del modelo base | No disponible en la informacion | Ecosistema de agentes con memoria |
| AutoGen / CrewAI | Frameworks multiagente | No disponible (usan modelos externos) | Depende del modelo base | No disponible en la informacion | Ampliamente adoptados en la industria |

La comparación es aproximada: Lambda Memotron Mono pertenece a la categoría de orquestadores con memoria persistente, no a la de modelos de lenguaje con pesos publicados. No se dispone de datos de rendimiento que permitan una comparación cuantitativa con esas alternativas ni con modelos comparables de igual tamaño.

## Limitaciones y advertencias

- El repositorio no contiene pesos (0.0 GB): el rendimiento real depende íntegramente del GGUF subyacente que se cargue (Qwen, Gemma o Inkling), por lo que no hay capacidades verificables de forma aislada.
- Documentación en inglés y uso declarado en inglés; no se anuncia soporte multilingüe y el comportamiento en castellano no está documentado.
- Sesgos: no disponibles, al no existir un entrenamiento propio; son los del modelo base que se conecte.
- Riesgo de alucinación: la búsqueda web mitiga parcialmente el desajuste con la fecha de corte, pero no elimina alucinaciones en la síntesis de Muse AI ni en la consolidación de memoria de Lambda Mind.
- Persistencia y memoria: la calidad de las entradas consolidadas en SQLite y JSON no está evaluada; no hay métricas de recuperación ni de deriva de memoria a largo plazo.
- Madurez: 276 descargas, 1 like y creación en diciembre de 2026 indican un proyecto muy reciente y con poca validación comunitaria; la terminología ("conciencia", "sentiente", "I AM") es declarativa y no está respaldada por resultados experimentales.
- Rendimiento: no se publican benchmarks de latencia, throughput ni calidad; el contexto de 32K exige 32 GB de RAM, lo que limita el hardware objetivo.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar la licencia particular del GGUF subyacente para cada backend elegido.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AIMindLink/lambda-memotron-mono
- Árbol de archivos del proyecto (instaladores y código): https://huggingface.co/AIMindLink/lambda-memotron-mono/tree/main
- Imagen de portada: https://cdn-uploads.huggingface.co/production/uploads/68698fec0e940a0d551d6c20/tpaEfReiJbXQxdN70ym-b.jpeg
- `llama-cpp-python` (dependencia principal): https://github.com/abetlen/llama-cpp-python
