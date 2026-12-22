# LuminaryAnalytics/Qwen3-30B-A3B-E8RM13-GGUF

## Resumen

Qwen3-30B-A3B-E8RM13-GGUF es una cuantizacion extrema del modelo Qwen3-30B-A3B-Instruct-2507 (arquitectura MoE de Qwen, 30.532.122.624 parametros totales), publicada por LuminaryAnalytics. El modelo base es un transformer de mezcla de expertos con 128 expertos por capa, y esta version conserva los 128/128 expertos sin podar ("uncarved") mientras comprime los pesos a 1,6875 bits por peso (bpw), reduciendo el repositorio a 7,2 GB (6,7 GB segun la model card).

La compresion se realiza mediante GeoTier E8RM13, una tecnica que combina el reticulado E8 con un codebook estructurado Reed-Muller de 13 bits y cuantizacion Smooth-PGD. El resultado es un modelo conversacional con soporte de tool calling nativo en formato OpenAI, pensado para ejecucion local en hardware de consumo o estaciones de trabajo Apple Silicon, donde el autor reporta 97-102 tok/s sostenidos en decodificacion multi-turno con tool calling sobre un Apple Studio M3 Ultra.

Su relevancia radica en que permite ejecutar un MoE de 30B parametros totales en un espacio de 6,7 GB con todos los expertos activos, algo que normalmente exigiria cuantizaciones de 4 bits o superiores y mucho mas espacio en disco y memoria. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), 128 expertos por capa, sin podar (128/128) |
| Parametros totales | 30.532.122.624 |
| Parametros activos | No disponible (el modelo base es A3B, pero la ficha no detalla el numero exacto de parametros activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GeoTier E8RM13 a 1,6875 bpw (reticulado E8 + codebook Reed-Muller de 13 bits, Smooth-PGD) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (requiere runtime GeoTier-E8G2 v12.2+) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del Qwen3-30B-A3B-Instruct-2507, un transformer de mezcla de expertos con 128 expertos por capa y 30.532.122.624 parametros totales. La model card indica que se conservan los 128/128 expertos sin poda, es decir, no se eliminan expertos durante la compresion. La tecnica de cuantizacion, GeoTier E8RM13, aplica un reticulado E8 combinado con un codebook estructurado Reed-Muller de 13 bits y optimizacion Smooth-PGD, logrando 1,6875 bits por peso y un tamano de 6,7 GB.

No se dispone de informacion sobre el entrenamiento del modelo base en la documentacion proporcionada (numero de tokens, composicion del dataset, uso de RLHF o DPO). Tampoco se detallan innovaciones de inferencia como decodificacion especulativa o atencion lineal. La model card menciona el uso de `ngram-mod` en el runtime para acelerar ediciones de codigo de 128 tokens, pero no se especifica su funcionamiento interno.

## Capacidades

- Generacion de texto conversacional en modo instruct.
- Tool calling nativo en formato OpenAI (`tool_calls`) con las herramientas `bash`, `read_file` y `edit_file`, sin tokens de sintaxis filtrados segun el autor.
- Razonamiento multi-turno con soporte para agentes y flujos de codificacion agentica (Lumi Agentic Coding).
- Edicion de codigo y tareas de programacion asistida.
- Ejecucion local con todos los expertos activos, lo que preserva la capacidad del modelo base.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codificacion local en estacion de trabajo: el modelo puede gestionar ediciones de codigo y llamadas a herramientas (`bash`, `read_file`, `edit_file`) con 97-102 tok/s sostenidos en un Apple Studio M3 Ultra, lo que permite un bucle agente-interfaz sin salir del equipo.
- Agente de edicion de archivos en pipelines de desarrollo: gracias al tool calling nativo en formato OpenAI, puede integrarse en flujos que leen, modifican y ejecutan comandos sobre un repositorio, con 275 tok/s reportados en ediciones de 128 tokens usando `ngram-mod`.
- Prototipado de agentes multi-paso en local: la ventana de contexto no esta documentada, pero el soporte de tool calling y el modo conversacional permiten encadenar pasos de razonamiento y accion en entornos sin conexion.
- Despliegue en hardware con memoria limitada: al ocupar 6,7 GB en disco y 1,6875 bpw, es adecuado para equipos donde un MoE de 30B en 4 bits no cabria, manteniendo los 128 expertos.
- Evaluacion de tecnicas de cuantizacion extrema: util para investigadores que comparan GeoTier E8RM13 frente a otras cuantizaciones GGUF del mismo modelo base.
- Servicio de chat conversacional con `endpoints_compatible`: la etiqueta indica compatibilidad con endpoints, lo que facilita su exposicion tras una API compatible con OpenAI en entornos internos.
- Automatizacion de tareas de refactorizacion asistida: el modelo puede recibir instrucciones y aplicar cambios acotados en archivos mediante las herramientas de edicion, con latencia baja en Apple Silicon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de rendimiento en inferencia sobre Apple Studio M3 Ultra con `-ngl 99` y Metal:

| Metrica | Valor |
|---|---|
| Prefill | 1.436 tok/s (prompt de 2.939 tokens en 2,05 s) |
| Decodificacion multi-turno con tool calling | 97-102 tok/s sostenidos |
| Edicion de codigo de 128 tokens con `ngram-mod` | 275 tok/s |
| Tamano del repositorio | 7,2 GB |
| Tamano del modelo segun la model card | 6,7 GB (1,6875 bpw) |

No hay datos de MMLU, HumanEval, GSM8K ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 6,7 GB de pesos, mas overhead del runtime y de la cache KV (no cuantificada en la informacion disponible).
- GPU recomendadas: Apple Studio M3 Ultra con Metal (configuracion verificada por el autor con `-ngl 99`). No se documentan GPU NVIDIA ni AMD.
- Cabe en GPU de consumo: si, por tamano de pesos (6,7 GB) cabria en GPUs con 8 GB o mas, aunque no hay verificacion publicada para esas configuraciones.
- Opciones de despliegue: runtime GeoTier-E8G2 v12.2+ (obligatorio, con binarios precompilados en GitHub) y Lumi (`lumi geotier start qwen3-30b-a3b-e8rm13`). No se indica compatibilidad con llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput: 1.436 tok/s de prefill y 97-102 tok/s de decodificacion multi-turno con tool calling en Apple Studio M3 Ultra; 275 tok/s en ediciones de 128 tokens con `ngram-mod`.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Cuantizacion / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-30B-A3B-E8RM13-GGUF | 30.532.122.624 | No disponible | GeoTier E8RM13, 1,6875 bpw, 6,7 GB | Apache 2.0 | Hugging Face (LuminaryAnalytics) |
| Qwen3-30B-A3B-Instruct-2507 (modelo base) | 30.532.122.624 | No disponible en la informacion | Pesos originales en BF16/FP16 | Apache 2.0 | Hugging Face (Qwen) |
| Otras cuantizaciones GGUF del mismo base | 30.532.122.624 | No disponible | No disponible | Apache 2.0 | No disponible en la informacion |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada. La diferencia principal de esta ficha frente al modelo base es el tamano (6,7 GB frente a los pesos completos) y la necesidad de un runtime especifico (GeoTier-E8G2).

## Limitaciones y advertencias

- Requiere el runtime GeoTier-E8G2 v12.2+; no es un GGUF estandar y no puede cargarse con llama.cpp, Ollama o vLLM sin soporte especifico.
- La cuantizacion a 1,6875 bpw es extremadamente agresiva; no hay benchmarks publicados que cuantifiquen la perdida de calidad frente al modelo base.
- No se documentan sesgos conocidos del modelo base ni del proceso de cuantizacion.
- Riesgo de alucinacion: no evaluado en la informacion disponible; debe asumirse el comportamiento tipico de un LLM instruct.
- La longitud de contexto no esta documentada en esta ficha; no debe asumirse la del modelo base sin verificacion.
- Los idiomas soportados no estan documentados.
- La licencia Apache 2.0 permite uso comercial, pero el runtime GeoTier-E8G2 tiene su propia licencia y condiciones en GitHub que deben revisarse antes de produccion.
- Las metricas de rendimiento proceden de una unica configuracion (Apple Studio M3 Ultra) y no han sido verificadas de forma independiente.
- El modelo tiene 0 likes y 657 descargas en el momento de la consulta, lo que indica una adopcion limitada y poca validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/LuminaryAnalytics/Qwen3-30B-A3B-E8RM13-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- Runtime GeoTier-E8G2: https://github.com/Luminary-Analytics/GeoTier-E8G2
- Binarios v12.2: https://github.com/Luminary-Analytics/GeoTier-E8G2/releases/tag/v12.2
- Paper tecnico (Zenodo, v12.3): https://doi.org/10.5281/zenodo.25502027
- Todas las versiones del paper: https://doi.org/10.5281/zenodo.25259531
