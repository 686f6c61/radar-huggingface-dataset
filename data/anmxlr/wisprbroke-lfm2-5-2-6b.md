# anmxlr/wisprbroke-lfm2.5-2.6b

## Resumen

`wisprbroke-lfm2.5-2.6b` es un modelo de generacion de texto derivado de `LiquidAI/LFM2.5-2.6B`, publicado por el usuario `anmxlr` en Hugging Face y optimizado especificamente para la aplicacion WisprBroke. Su proposito es limpiar y corregir texto transcrito (por ejemplo, salida de un sistema de reconocimiento automatico del habla) sin necesidad de instrucciones de sistema, algo que el autor presenta como mas rapido que emplear un LLM de proposito general con system prompt y ejecutable integramente en local.

El modelo conserva la arquitectura y el tamano del LFM2.5-2.6B original: 2.697.198.592 parametros totales segun los metadatos del Hub, con pesos distribuidos en un repositorio de 2,9 GB. Se distribuye en formato GGUF, lo que facilita su despliegue con motores de inferencia orientados a CPU y GPU de consumo (llama.cpp, Ollama y compatibles).

Su relevancia practica es acotada pero clara: es un ejemplo de ajuste de un modelo pequeno de LiquidAI para una tarea de post-procesado de voz, con licencia Apache 2.0 y soporte declarado unicamente de ingles. La informacion publicada por el autor es escasa (sin detalles de dataset, hiperparametros de ajuste ni benchmarks), por lo que muchas especificaciones deben tratarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base: LiquidAI/LFM2.5-2.6B, familia LFM2) |
| Parametros totales | 2.697.198.592 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (variantes concretas no disponibles) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se han publicado detalles de arquitectura en la informacion disponible. El modelo es una derivacion del base `LiquidAI/LFM2.5-2.6B`, de la familia LFM2 de LiquidAI, y el autor lo describe como un ajuste orientado a limpiar y corregir texto transcrito sin system prompt. No se especifica si el ajuste se realizo mediante fine-tuning supervisado, preferencias (DPO/RLHF) u otro metodo, ni se detallan el numero de tokens de entrenamiento, la composicion del dataset o las tecnicas de optimizacion aplicadas.

Tampoco hay informacion sobre innovaciones tecnicas especificas del ajuste (decodificacion especulativa, atencion lineal, destilacion, etc.). Los unicos datos verificables son los metadatos del Hub: 2.697.198.592 parametros, repo de 2,9 GB, pipeline `text-generation`, tag `conversational` y compatibilidad con endpoints.

## Capacidades

- Generacion de texto en ingles orientada a conversacion (`conversational`).
- Limpieza y correccion de texto transcrito: eliminacion de muletillas, correccion de puntuacion y normalizacion de la salida de ASR, segun la descripcion del autor.
- Funcionamiento sin system prompt: la tarea esta integrada en el modelo, lo que reduce el coste de preprocesado en cada llamada.
- Ejecucion local en dispositivo (el autor indica que corre integramente en local).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Post-procesado de dictado por voz en aplicaciones de escritorio: el modelo recibe la transcripcion bruta de un ASR y devuelve texto limpio y puntuado sin necesidad de system prompt, lo que simplifica la integracion en la app WisprBroke.
- Correccion de notas de reunion transcritas: se puede encadenar un motor ASR con este modelo para obtener actas legibles en local, evitando enviar audio o texto a servicios en la nube.
- Edicion de subtitulos y transcripciones de video: normalizacion de puntuacion y eliminacion de repeticiones en ficheros generados por Whisper u otros motores, con inferencia en CPU o GPU de consumo.
- Asistentes de escritura offline: integracion en editores o clientes de correo para pulir texto dictado antes de enviarlo, aprovechando que no requiere instrucciones de sistema.
- Prototipado de pipelines de voz en local: al estar en GGUF, permite probar el flujo ASR + limpieza en portatiles sin GPU dedicada mediante llama.cpp u Ollama.
- Evaluacion de ajustes especificos de tarea: sirve como referencia para comparar el coste y la calidad de un modelo pequeno especializado frente a un LLM general con system prompt en tareas de limpieza de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia por tamano, un modelo de 2,7 mil millones de parametros en GGUF ocupa aproximadamente entre 1,5 y 2 GB en cuantizacion de 4 bits y en torno a 2,7 GB en 8 bits, mas la memoria de contexto.
- GPU recomendadas: no especificadas por el autor. Por tamano, cabe en GPU de consumo como RTX 3060, RTX 4060, RTX 4070 o superiores, y tambien en A100/H100 si se despliega en servidor.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con 4 GB o mas de VRAM en cuantizacion de 4 bits, aunque el autor no publica requisitos oficiales.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia del Hub.
- Latencia y throughput estimados: no disponibles. El autor afirma que es "significativamente mas rapido" que un LLM general con system prompt, pero no aporta cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| anmxlr/wisprbroke-lfm2.5-2.6b | 2,70 B | No disponible | Apache 2.0 | GGUF | Ajuste para limpieza de transcripciones, solo ingles |
| LiquidAI/LFM2.5-2.6B (base) | 2,70 B | No disponible | No disponible en la informacion | No disponible | Modelo base sin ajuste de tarea |
| Modelos ASR-postproceso genericos (p. ej. Whisper + LLM) | Variable | Variable | Variable | Variable | Requieren system prompt y mayor coste por llamada |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de calidad en castellano u otros idiomas.
- No se publican datos de entrenamiento, evaluacion ni benchmarks, por lo que la calidad del ajuste no es verificable mas alla de la descripcion del autor.
- Riesgo de alucinacion inherente a los modelos generativos: en tareas de limpieza de texto puede introducir o alterar contenido si la transcripcion es ambigua.
- Longitud de contexto no documentada: no se puede garantizar el comportamiento con transcripciones largas.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base `LiquidAI/LFM2.5-2.6B`, cuya licencia no aparece en la informacion disponible.
- El modelo esta orientado a una tarea muy concreta; usarlo como asistente general probablemente degrade la calidad frente a modelos no especializados.
- Repositorio con muy poca traccion (544 descargas, 1 like) y sin mantenimiento documentado; para produccion conviene fijar una revision concreta del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/anmxlr/wisprbroke-lfm2.5-2.6b
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-2.6B
- Aplicacion WisprBroke: https://www.anmxlr.dev/wisprbroke
