# Dikshant448/trace-triage-qwen3.5-2b

## Resumen

trace-triage-qwen3.5-2b (TraceTriage) es un adaptador LoRA de PEFT desarrollado por Dikshant Gupta sobre el modelo base Qwen/Qwen3.5-2B, un transformer de 2.000 millones de parametros. Su proposito es convertir errores de linea de comandos, trazas de pila y metadatos de entorno en tarjetas JSON de diagnostico estructuradas, con causa raiz, comando de correccion y paso de verificacion.

El modelo resuelve un problema concreto de los flujos de desarrollo y DevOps: la salida de errores de terminal es verbosa y poco accionable, y los asistentes generalistas tienden a ofrecer consejos genericos. TraceTriage fuerza una salida JSON con tres campos (root_cause, fix, verify) orientada a la remediacion automatica en pipelines de CI/CD y en tareas de triaje de incidentes.

Es relevante porque demuestra que un adaptador LoRA de bajo coste sobre un modelo de 2B puede especializarse en una tarea de dominio estrecho con una ventaja medible: segun la model card, obtuvo una tasa de victoria del 64 % frente al 36 % del modelo base en tareas de remediacion de CLI. El repositorio ocupa 0,2 GB y se distribuye en formato safetensors con libreria peft.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen 3.5) con adaptador LoRA (PEFT) |
| Parametros totales | 2B en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponibles (los pesos se distribuyen en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles (en); logs de shell y JSON |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |
| Modelo base | Qwen/Qwen3.5-2B |
| Tamano del repositorio | 0,2 GB |
| Hiperparametros LoRA | r=32, alpha=64, 5 epocas |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (Low-Rank Adaptation) acoplado a Qwen/Qwen3.5-2B mediante la libreria PEFT. La arquitectura subyacente es un transformer decoder-only de 2B parametros; el adaptador se entrena con rango r=32 y alpha=64 durante 5 epocas. No se especifica en la informacion disponible si el modelo base emplea atencion lineal, decodificacion especulativa u otras innovaciones tecnicas.

El entrenamiento se realizo en la plataforma Adaption sobre un conjunto de datos sintetico de 9.400 ejemplos que mapean salidas de error de CLI a correcciones, cubriendo fallos comunes y casos limite de terminal. No se documenta el numero total de tokens, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La evaluacion comparativa reportada es una tasa de victoria del 64 % frente al 36 % del modelo base en tareas de remediacion de CLI.

## Capacidades

- Generacion de texto especializada en diagnostico de errores de CLI y trazas de pila.
- Salida estructurada en JSON con los campos root_cause, fix y verify.
- Procesamiento de contexto de plataforma (Windows, Linux, macOS) y familia de herramienta (wsl, docker, python, git, node).
- Generacion de comandos de correccion y comandos de verificacion.
- Soporte de conversacion en ingles (pipeline text-generation, tag conversational).
- Capacidad multilingue limitada al ingles; no se documentan otros idiomas.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Triaje de errores en terminal para desarrolladores: el modelo recibe la salida de error, la plataforma y la familia de herramienta, y devuelve una tarjeta JSON con causa raiz, comando de correccion y comando de verificacion, reduciendo el tiempo de diagnostico manual.
- Automatizacion de pipelines de CI/CD: integrado como paso de post-procesado de logs de build o despliegue fallidos, convierte la salida del fallo en pasos de remediacion estructurados que pueden mostrarse en la interfaz del pipeline o alimentar un bot de incidencias.
- Estandarizacion de notas de incidentes en DevOps: los campos root_cause, fix y verify permiten registrar incidentes con un esquema consistente y comparable entre equipos.
- Asistente de soporte interno para entornos de desarrollo: un bot que recibe el error pegado por el usuario y responde con la tarjeta de diagnostico, adecuado porque el modelo esta optimizado para ese formato y no para conversacion general.
- Analisis de fallos de entorno en maquinas de desarrollo: errores como ModuleNotFoundError o fallos de WSL y Docker se diagnostican con contexto de plataforma explicito, lo que ayuda a distinguir problemas de instalacion de problemas de configuracion.
- Generacion de documentacion de runbooks: a partir de errores historicos, el modelo produce pasos de correccion y verificacion que pueden incorporarse a guias operativas.
- Pre-procesado de logs para sistemas de observabilidad: la salida JSON facilita la ingesta en bases de datos o dashboards sin necesidad de parseo adicional.

## Benchmarks y rendimiento

| Evaluacion | trace-triage-qwen3.5-2b | Qwen/Qwen3.5-2B (base) |
|---|---|---|
| Tasa de victoria en remediacion de CLI | 64 % | 36 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica metrica reportada es la evaluacion comparativa frente al modelo base en tareas de remediacion de CLI.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 2B en fp16 requiere aproximadamente 4-5 GB de VRAM; el adaptador LoRA anade una cantidad marginal (el repositorio completo ocupa 0,2 GB). En cuantizacion de 4 bits el modelo base puede caber en torno a 1,5-2 GB, aunque la cuantizacion no esta documentada en la ficha.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente en fp16; para despliegue de alto rendimiento, A100 o H100 son validas pero sobredimensionadas para un modelo de 2B.
- Cabe en GPU consumer: si, en la mayoria de GPU consumer modernas con al menos 6 GB de VRAM.
- Opciones de despliegue: la model card muestra carga con transformers, peft y accelerate. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; al ser un adaptador LoRA PEFT, el despliegue con esos motores requeriria fusionar el adaptador con el modelo base.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| trace-triage-qwen3.5-2b | 2B (base) + LoRA | No disponible | Diagnostico de errores CLI en JSON | No disponible | Hugging Face (peft) |
| Qwen/Qwen3.5-2B | 2B | No disponible | Modelo base generalista | No disponible | Hugging Face |
| Alternativas de triaje de errores CLI | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion documentada es frente al modelo base Qwen/Qwen3.5-2B, con una tasa de victoria del 64 % frente al 36 % en remediacion de CLI. No se dispone de informacion sobre otros modelos comparables en la misma categoria.

## Limitaciones y advertencias

- Especializacion de dominio: el modelo esta optimizado para remediacion de errores de CLI y salida JSON estructurada; no esta pensado para chat general ni escritura creativa.
- Riesgo de alucinacion: los comandos de correccion y verificacion generados deben revisarse siempre antes de ejecutarse, especialmente los que implican privilegios elevados (sudo, PowerShell como administrador), cambios en el registro o operaciones destructivas.
- Deriva de entorno: los flags de CLI y el comportamiento de los gestores de paquetes varian entre versiones de sistema operativo; las correcciones deben verificarse en el entorno local.
- Idioma: solo se documenta soporte de ingles; no hay informacion sobre rendimiento en castellano u otros idiomas.
- Licencia: no disponible, lo que impide confirmar si se permite el uso comercial del adaptador y del modelo base.
- Contexto: la longitud de contexto no esta documentada, lo que limita la planificacion de entradas con logs muy extensos.
- Datos sinteticos: el entrenamiento se realizo con 9.400 ejemplos sinteticos, lo que puede reducir la cobertura de errores reales poco frecuentes.
- Sin benchmarks estandar: no hay resultados publicados en MMLU, HumanEval u otras evaluaciones que permitan comparar con otros modelos de forma objetiva.

## Enlaces

- Hugging Face: https://huggingface.co/Dikshant448/trace-triage-qwen3.5-2b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
