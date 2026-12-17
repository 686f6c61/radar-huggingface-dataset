# EnergyAI-MBZUAI/WellLogLLM-3.7B-GGUF

## Resumen

WellLogLLM-3.7B-GGUF es la distribucion en formato GGUF de WellLogLLM-3.7B, un modelo de lenguaje especializado en interpretacion de registros de pozo (well logs) para petrofisica, desarrollado por EnergyAI-MBZUAI (Mohamed Bin Zayed University of Artificial Intelligence) junto con Inception42. El modelo parte de K2-Horizon-3.7B, del Institute of Foundation Models de la misma universidad, y ha sido post-entrenado para tareas de interpretacion de datos de subsuelo.

La relevancia de esta publicacion radica en que ofrece los pesos cuantizados en GGUF para ejecutar el modelo con Ollama y llama.cpp en cualquier equipo, con o sin GPU, lo que facilita su despliegue en entornos de campo o estaciones de trabajo sin aceleradores dedicados. El modelo esta disenado para operar dentro de PetroHarness, un arnes agentico que lee un pozo con Petrophys y solicita al modelo la interpretacion de los hallazgos.

El modelo incorpora un modo de razonamiento previo a la respuesta, controlable mediante el parametro `reasoning_effort` (high, medium, low), y soporta una ventana de contexto de 65.536 tokens, necesaria para el flujo de trabajo de PetroHarness. Los metadatos del Hub indican 5.058.255.360 parametros en los pesos completos, aunque el nombre comercial del modelo sea 3.7B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base K2-Horizon-3.7B; detalles de arquitectura no especificados en la informacion proporcionada) |
| Parametros totales | 5.058.255.360 segun metadatos del Hub (denominado 3.7B en el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens (contexto requerido por PetroHarness) |
| Tipos de cuantizacion | Q8_0 (por defecto), Q6_K, Q5_K_M, Q4_K_M, BF16 sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | CC BY 4.0 (tokenizer y chat template bajo Apache 2.0, heredados de K2-Horizon) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en la documentacion proporcionada. El modelo base es K2-Horizon-3.7B, del Institute of Foundation Models (MBZUAI), liberado bajo Apache 2.0. WellLogLLM-3.7B es un post-entrenamiento de ese modelo base orientado a la interpretacion de registros de pozo en petrofisica.

Los archivos GGUF se generaron a partir de EnergyAI-MBZUAI/WellLogLLM-3.7B (BF16), verificado archivo por archivo contra su SHA-256, usando el script `convert_hf_to_gguf.py` de llama.cpp (commit `15fcfc7`) para convertir a BF16 y despues `llama-quantize` para cada cuantizacion, sin matriz de importancia. Los pesos no se modifican de otro modo. El modelo incorpora un mecanismo de razonamiento previo a la respuesta, delimitado por etiquetas think, y su plantilla de chat acepta el parametro `reasoning_effort` con valores high (por defecto), medium y low. La generacion recomendada es con temperatura 1.0 y top-p 0.95.

## Capacidades

- Generacion de texto especializada en interpretacion de registros de pozo y petrofisica.
- Modo de razonamiento previo a la respuesta, con nivel de esfuerzo configurable (high, medium, low) mediante `reasoning_effort`.
- Integracion con el arnes agentico PetroHarness, que lee un pozo con Petrophys y solicita al modelo la interpretacion.
- Conversacion multi-turno (tag `conversational` en los metadatos).
- Ventana de contexto de 65.536 tokens, adecuada para documentacion tecnica extensa y datos de pozo.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades multilingues: no disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Vision o audio: no disponible.

## Casos de uso

- Interpretacion de registros de pozo en petrofisica: el modelo se usa dentro de PetroHarness para analizar los datos extraidos por Petrophys y producir interpretaciones de los hallazgos, aprovechando su post-entrenamiento especifico en el dominio.
- Asistencia en estaciones de trabajo de campo sin GPU: al estar en GGUF, puede ejecutarse con Ollama o llama.cpp en equipos sin acelerador dedicado, lo que permite desplegarlo en portatiles o estaciones de campo.
- Analisis de documentacion tecnica extensa: su contexto de 65.536 tokens permite procesar manuales, informes y documentacion de PetroHarness en una sola ventana.
- Flujos agenticos multi-paso: la integracion con PetroHarness y el modo de razonamiento configurable lo hacen adecuado para tareas que requieren descomposicion y verificacion de pasos.
- Evaluacion y benchmarking de dominio: el modelo se publica junto con WellLogBench, un benchmark revisado por expertos, por lo que sirve como referencia para comparar aproximaciones en interpretacion de subsuelo.
- Despliegue en entornos con restricciones de memoria: las cuantizaciones Q4_K_M (3,16 GB) y Q5_K_M (3,64 GB) permiten ejecutar el modelo en equipos con poca VRAM o RAM, a costa de una mayor divergencia respecto al BF16.
- Integracion en pipelines de inferencia locales: mediante `llama-server` con `--jinja` y contexto de 65.536 tokens, puede exponerse como servidor compatible con la API de chat.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una tabla de fidelidad de las cuantizaciones respecto al BF16 GGUF, medida con `llama-perplexity --kl-divergence` sobre 57.344 tokens de documentacion de PetroHarness (chunks de 2.048 tokens):

| Archivo | Cuantizacion | Tamano | Divergencia KL media respecto a BF16 | Mismo token top que BF16 |
|---|---|---|---|---|
| `WellLogLLM-3.7B-Q8_0.gguf` | Q8_0 (por defecto) | 5,39 GB | 0,0045 | 97,1% |
| `WellLogLLM-3.7B-Q6_K.gguf` | Q6_K | 4,16 GB | 0,0150 | 94,3% |
| `WellLogLLM-3.7B-Q5_K_M.gguf` | Q5_K_M | 3,64 GB | 0,0359 | 91,5% |
| `WellLogLLM-3.7B-Q4_K_M.gguf` | Q4_K_M | 3,16 GB | 0,1008 | 85,3% |
| `WellLogLLM-3.7B-BF16.gguf` | BF16 (sin cuantizar) | 10,13 GB | 0 | 100% |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia segun cuantizacion: Q8_0 5,39 GB; Q6_K 4,16 GB; Q5_K_M 3,64 GB; Q4_K_M 3,16 GB; BF16 10,13 GB. A esto hay que anadir la cache de contexto, que consume 147.456 bytes por token: aproximadamente 9,7 GB a 65.536 tokens.
- GPU recomendadas: no disponible en la informacion proporcionada. El modelo puede ejecutarse con o sin GPU.
- Cabe en GPU de consumo: si, en funcion de la cuantizacion y del contexto utilizado; con contexto completo de 65.536 tokens la memoria total requerida supera los 12 GB incluso en Q8_0.
- Opciones de despliegue: Ollama (version 0.40.4 o posterior), llama.cpp (`llama-server`), PetroHarness (`petroharness --launch-ui`).
- En Mac con Apple silicon, Ollama y llama.cpp ejecutan el modelo en GPU mediante Metal.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada. Como referencia estructural:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| WellLogLLM-3.7B-GGUF | 5.058.255.360 (metadatos Hub) | 65.536 tokens | CC BY 4.0 | GGUF en Hugging Face |
| WellLogLLM-3.7B | no disponible | no disponible | CC BY 4.0 | BF16 en Hugging Face |
| K2-Horizon-3.7B | no disponible | no disponible | Apache 2.0 | Hugging Face (IFM) |

No se conocen otros modelos especializados en interpretacion de registros de pozo comparables en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no se documenta explicitamente; como modelo de lenguaje generativo, existe riesgo de generar interpretaciones incorrectas en un dominio tecnico donde los errores pueden tener consecuencias operativas.
- Limitaciones de contexto o idioma: los idiomas soportados no estan disponibles; el contexto maximo documentado es de 65.536 tokens, y la cache de contexto consume 147.456 bytes por token, lo que limita el uso de ventanas completas en equipos con poca memoria.
- Restricciones de licencia: el modelo se distribuye bajo CC BY 4.0, que permite uso comercial con atribucion. El tokenizer y la plantilla de chat son de K2-Horizon y permanecen bajo Apache 2.0; se incluye copia de esa licencia en `LICENSE-APACHE-2.0`. Los creditos de los datos de entrenamiento (GeoLink, bajo Norwegian Licence for Open Government Data) estan en la pagina del modelo base.
- Caveat para produccion: las cuantizaciones Q4_K_M y Q5_K_M presentan una divergencia KL notablemente mayor (0,1008 y 0,0359) y una tasa de coincidencia del token top del 85,3% y 91,5% respectivamente; para tareas sensibles se recomienda Q8_0 o BF16.
- El modelo esta disenado para operar dentro de PetroHarness; su uso fuera de ese arnes puede no aprovechar el post-entrenamiento especifico.
- El modelo base K2-Horizon-3.7B es de MBZUAI, y WellLogLLM-3.7B es un post-entrenamiento sobre el; los detalles de los datos de entrenamiento especificos no estan disponibles en la informacion proporcionada.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/EnergyAI-MBZUAI/WellLogLLM-3.7B-GGUF
- Hugging Face (modelo base): https://huggingface.co/EnergyAI-MBZUAI/WellLogLLM-3.7B
- Hugging Face (K2-Horizon-3.7B): https://huggingface.co/IFM/K2-Horizon-3.7B
- Benchmark WellLogBench: https://huggingface.co/datasets/EnergyAI-MBZUAI/WellLogBench
- PetroHarness: https://welllogbench.com/petroharness/
- Documentacion de instalacion de PetroHarness: https://welllogbench.com/petroharness/docs/install.html
- Ollama: https://ollama.com/download
- Cita: *Expert-Reviewed Benchmark and Domain-Specialized LLM for Subsurface Well-Log Interpretation*, bajo revision, 2026.
