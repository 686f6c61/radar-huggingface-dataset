# gradients-io-tournaments/affine-challenge-starting-point

## Resumen

`gradients-io-tournaments/affine-challenge-starting-point` es un modelo de lenguaje de 8.953.803.264 parametros publicado por la organizacion `gradients-io-tournaments` como punto de partida para la tarea Affine GRPO de la subred 56 de Bittensor (Gradients). Los mineros lo entrenan sobre rollouts generados por la subred Affine (subred 120) y sus versiones se evaluan con preguntas reservadas de Affine.

El modelo es el resultado de una cadena de destilacion y fusion de adaptadores: parte de Qwen3.5-9B (Apache 2.0), pasa por la destilacion de XiaomiMiMo (MiMo-V2.6-Distill-Qwen-9B, licencia MIT), y sobre esa base se fusiona el adaptador LoRA coronado en la ronda 5 de la subred Affine (`r000005`), cuyo manifiesto oficial de pesos coincide fichero a fichero. El repositorio publica unicamente la torre de lenguaje como `Qwen3_5ForCausalLM`, sin la torre de vision, manteniendo intactos pesos, tokenizador, plantilla de chat y configuracion de generacion.

Su relevancia es acotada pero clara: sirve como baseline reproducible y verificable para un torneo descentralizado de ajuste fino con RL (GRPO), y como referencia de evaluacion en un entorno de competicion donde la trazabilidad de los pesos es parte del diseno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`Qwen3_5ForCausalLM`, familia Qwen3.5), sin torre de vision |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas en el repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (se incluye el texto de licencia de Qwen upstream) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia Qwen3.5 en su variante de 9B, un transformer decoder-only con atencion causal estandar y soporte de modo de razonamiento mediante la plantilla de chat (`enable_thinking`). El repositorio no documenta detalles adicionales de la arquitectura interna (numero de capas, dimensiones, cabezas de atencion ni mecanismos de atencion concreta), por lo que esos datos quedan como no disponibles.

El entrenamiento es incremental y en cuatro etapas documentadas en la model card: (1) Qwen3.5-9B como base; (2) destilacion de XiaomiMiMo sobre esa base, que constituye el modelo de lanzamiento de Affine; (3) fusion del adaptador LoRA coronado en la ronda 5 de la subred Affine (`r000005`), verificable contra el manifiesto oficial de heads de Affine; y (4) publicacion de la parte de lenguaje como `Qwen3_5ForCausalLM` con la torre de vision eliminada. No se especifican volumen de tokens de entrenamiento, composicion del dataset ni si hubo etapas de RLHF o DPO en la cadena original. El contexto de uso previsto es el ajuste con GRPO sobre rollouts de la subred 120.

## Capacidades

- Generacion de texto conversacional en formato chat, con plantilla de chat incluida en el repositorio.
- Modo de razonamiento ("thinking") activable mediante el parametro `enable_thinking` de la plantilla de chat.
- Capacidad de ajuste fino adicional mediante GRPO sobre rollouts, que es el proposito declarado del repositorio.
- Compatibilidad con `AutoModelForCausalLM` de transformers y despliegue en vLLM como modelo solo de texto.
- Capacidades de codigo, matematicas, tool calling, agentes o vision: no disponibles en la informacion proporcionada (la torre de vision ha sido eliminada explicitamente).
- Capacidades multilingues: no disponibles.

## Casos de uso

- Baseline para torneos de RL descentralizados: el modelo actua como punto de partida verificable para mineros que entrenan con GRPO sobre rollouts de la subred Affine; su valor es que los pesos son auditables contra el manifiesto oficial de heads.
- Evaluacion comparativa de adaptadores: permite medir la ganancia de cada adaptador LoRA fusionado frente a la ronda anterior sobre preguntas reservadas de Affine, con una linea base fija.
- Servicio de inferencia solo texto en vLLM: al cargarse como `Qwen3_5ForCausalLM` sin torre de vision, reduce el consumo de memoria respecto al modelo multimodal original y simplifica el despliegue en endpoints compatibles.
- Generacion conversacional con razonamiento controlado: el parametro `enable_thinking` permite alternar entre respuestas directas y cadenas de razonamiento segun el coste de latencia aceptable.
- Investigacion en destilacion y fusion de adaptadores: la cadena Qwen3.5-9B -> MiMo-V2.6-Distill-Qwen-9B -> fusion LoRA documentada permite estudiar el efecto acumulado de cada etapa.
- Reproduccion de resultados de la subred 56: cualquier equipo puede reconstruir el estado exacto del head `r000005` y comparar sus propios entrenamientos contra el mismo punto de partida.
- Prototipado de pipelines de evaluacion con preguntas reservadas: util para validar arneses de evaluacion antes de someter modelos al torneo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia de orden de magnitud, un modelo de 8.953.803.264 parametros en FP16 requiere aproximadamente 17,9 GB solo para pesos, mas memoria para KV cache y activaciones; en cuantizacion de 8 bits rondaria 9 GB y en 4 bits unos 4,5 GB, pero el repositorio no publica cuantizaciones.
- GPU recomendadas: no disponibles. El repositorio no indica hardware objetivo ni configuraciones probadas.
- Compatibilidad con GPU de consumo: no confirmada; por tamano de pesos, cabria en GPUs de consumo con 24 GB en FP16 y en GPUs de 8-12 GB solo con cuantizacion, pero no hay datos publicados que lo respalden.
- Opciones de despliegue: vLLM (mencionado explicitamente en la model card como servidor de texto) y transformers via `AutoModelForCausalLM`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Tamano del repositorio: 54,7 GB, lo que sugiere la presencia de multiples ficheros de pesos ademas del formato principal.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `gradients-io-tournaments/affine-challenge-starting-point` | 8.953.803.264 | no disponible | Apache 2.0 | Hugging Face, 886 descargas | Solo texto, torre de vision eliminada, head `r000005` fusionado |
| Qwen/Qwen3.5-9B | 9B (aproximado) | no disponible | Apache 2.0 | Hugging Face | Base original de la cadena |
| XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B | 9B (aproximado) | no disponible | MIT | Hugging Face | Destilacion de Qwen3.5-9B; modelo de lanzamiento de Affine |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo solo texto: la torre de vision ha sido eliminada, por lo que no procesa imagenes aunque el modelo base pudiera hacerlo.
- Sin datos de benchmarks publicados: no hay evidencia cuantitativa de calidad en MMLU, HumanEval, GSM8K ni tareas similares.
- Idiomas soportados no documentados: no se puede asumir cobertura multilingue mas alla de lo que herede de Qwen3.5.
- Longitud de contexto no documentada: limita la planificacion de despliegues con conversaciones largas.
- Riesgo de alucinacion no evaluado: al ser un modelo de 9B ajustado con GRPO sobre un dominio especifico (preguntas de Affine), el ajuste puede degradar el rendimiento fuera de ese dominio.
- Licencia Apache 2.0 con texto de Qwen upstream incluido; la cadena intermedia MiMo-V2.6-Distill-Qwen-9B se distribuye bajo MIT, por lo que conviene revisar la compatibilidad de obligaciones de atribucion en uso comercial.
- Proposito de competicion: el modelo esta pensado como punto de partida para mineros; no hay garantia de calidad para uso en produccion general.
- Tamano del repositorio de 54,7 GB frente a un modelo de 8,95B parametros: conviene verificar que ficheros se descargan antes de desplegar.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/gradients-io-tournaments/affine-challenge-starting-point
- Modelo base inmediato: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Modelo original de la cadena: https://huggingface.co/Qwen/Qwen3.5-9B
- Manifiesto oficial de heads de Affine (head `r000005`): https://affine.io/public/heads/a86976fec1118dc8f515b082c1edbff660204b921fbe5ad52a663cd91a60bf56.json
