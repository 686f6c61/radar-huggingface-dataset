# empero-ai/OpenFrontier-15B-A2.5B-MiniCPM5-GRPO-GGUF

## Resumen

OpenFrontier-15B-A2.5B-MiniCPM5-GRPO-GGUF es la version cuantizada en formato GGUF de un modelo derivado de MiniCPM5-15B-A2.5B (OpenBMB), desarrollado por Empero. El checkpoint base fue afinado con SFT, DPO y GRPO offline sobre el dataset OpenFrontier-10K, con el objetivo de medir el efecto de una liberacion viral de datos en el rendimiento final del modelo. Los pesos originales suman 15.002.556.640 parametros y la arquitectura es de tipo MoE con unos 2.500 millones de parametros activos, segun la nomenclatura A2.5B del checkpoint.

El modelo se distribuye en cuatro cuantizaciones (Q2_K, Q4_K_M, Q8_0 y BF16) para su uso con llama.cpp, con plantilla de chat embebida y soporte de etiquetas think. La evaluacion publicada en la model card sobre 128 problemas de MATH-500 muestra 82 aciertos frente a los 101 del modelo fuente (p = 0,007), lo que indica un deterioro medible en matemáticas tras la receta de entrenamiento.

La relevancia actual es metodologica y de investigacion: el proyecto evalua experimentalmente el impacto de un dataset concreto sobre el rendimiento y libera los artefactos en abierto bajo una licencia de investigacion no comercial. El modelo fuente esta abliterated (sin rechazos) y no se anadio entrenamiento de seguridad, por lo que no debe desplegarse sin evaluacion y salvaguardas propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (no detallada en la model card; MoE segun nomenclatura A2.5B y pesos totales de 15B) |
| Parametros totales | 15.002.556.640 |
| Parametros activos | No disponible (la nomenclatura "A2.5B" del checkpoint sugiere ~2.5B) |
| Longitud de contexto | No disponible (el ejemplo de uso de llama.cpp emplea -c 16384) |
| Tipos de cuantizacion | Q2_K, Q4_K_M, Q8_0, BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | empero-research-license-1.0 (uso no comercial; comercial requiere licencia separada de Empero) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura concreta no se describe en la model card. Por los metadatos y la nomenclatura, el modelo deriva de MiniCPM5-15B-A2.5B de OpenBMB y, segun el autor del checkpoint fuente, es una variante abliterated (master-is-six/MiniCPM5-15B-A2.5B-Uncensored-Abliterated). Los parametros totales son 15.002.556.640 y el prefijo A2.5B indica un modelo de mezcla de expertos con activacion parcial, aunque no se publica el numero de expertos.

El entrenamiento consistio en SFT, DPO y GRPO offline sobre el dataset OpenFrontier-10K (aimar00). No se detallan el numero de tokens, la composicion del dataset ni hiperparametros en la model card disponible. La receta se aplico sobre un modelo fuente sin entrenamiento de seguridad adicional. Los archivos GGUF Q4_K_M y Q2_K se generaron con importance matrix construida a partir de texto de Wikipedia y ejemplos del dataset. Los resultados y detalles completos de entrenamiento remiten a la model card del checkpoint base.

## Capacidades

- Generacion de texto conversacional en ingles.
- Modo de razonamiento activado: cada respuesta comienza con un bloque de etiquetas think y la card indica que debe eliminarse antes de mostrar al usuario final.
- Razonamiento y resolucion de problemas matematicos: 82 de 128 aciertos en MATH-500 (rendimiento inferior al modelo fuente, segun la propia model card).
- Soporte de tool calling: no disponible (no se documenta).
- Soporte de agentes y razonamiento multietapa: no disponible (no se documenta).
- Capacidades multilingues: solo ingles declarado en metadatos.
- Capacidad de vision o audio: no disponible (pipeline de text-generation).

## Casos de uso

- Investigacion sobre efecto de datasets: el modelo permite replicar la comparativa entre el checkpoint fuente y el afinado para estudiar como OpenFrontier-10K afecta al rendimiento medido. Es adecuado porque tanto los pesos GGUF como el dataset y las evaluaciones de referencia estan publicados.
- Evaluacion de cuantizacion y degradacion: con cuatro cuantizaciones y perplexidad publicada (10,97 BF16; 11,01 Q8_0; 11,46 Q4_K_M; 15,33 Q2_K) se puede medir el impacto de la cuantizacion en un modelo de 15B en escenarios de investigacion reproducibles.
- Servidores de inferencia en investigacion con llama.cpp: `llama-server` con `--jinja -c 16384` permite pasar el modelo a endpoints compatibles con el protocolo de chat para experimentos controlados, siempre bajo la licencia de investigacion.
- Analisis de comportamiento sin filtros: el checkpoint abliterated sirve para estudiar tasas de rechazo y sesgos en tareas de investigacion, con la advertencia de que no existe una capa de seguridad entrenada.
- Experimentos de decodificacion sensible al razonamiento: la card compara configuraciones (`temperature=1.0, top_p=0.95` sin top-k frente a `temperature=0.6, top_p=0.95, top-k 50`), lo que lo hace util para estudiar la sensibilidad de no menos de 15B parametros a los parametros de muestreo.
- Evaluacion local en entornos con memoria limitada: Q2_K ocupa 5,584 GB y Q4_K_M 9,116 GB, lo que permite ejecutar un experimento sobre un modelo hibrido/MoE de 15B inicia en GPUs de consumo o en CPU con llama.cpp, aceptando la perdida de calidad documentada.

## Benchmarks y rendimiento

| Evaluacion | OpenFrontier-15B | Modelo fuente | Diferencia |
|---|---:|---:|---|
| MATH-500, 128 problemas (ajustes del card) | 82/128 | 101/128 | p = 0,007 |
| MATH-500, ajustes recomendados por los autores del modelo original | 74/128 (checkpoint SFT) | 99/128 | - |

Perplexidad por fichero GGUF sobre una muestra corta de Wikipedia (menor es mejor, comparable solo con BF16):

| Cuantizacion | Tamano | Perplexidad | Preguntas acertadas |
|---|---:|---:|---:|
| Q2_K | 5,584 GB | 15,33 | 4 de 4 |
| Q4_K_M | 9,116 GB | 11,46 | 4 de 4 |
| Q8_0 | 15,972 GB | 11,01 | 4 de 4 |
| BF16 | 30,028 GB | 10,97 | 4 de 4 |

Los resultados de MATH-500 se midieron sobre el checkpoint bf16, no sobre los ficheros GGUF. El resto de benchmarks (MMLU, HumanEval, GSM8K, etc.) no se publica en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 5,6 GB (Q2_K), 9,1 GB (Q4_K_M), 16,0 GB (Q8_0) y 30,0 GB (BF16) de pesos, mas el espacio de contexto y la cache KV en funcion de la longitud de secuencia.
- GPU recomendadas: BF16 requiere GPU de 32-40 GB o superior (A100 40/80 GB, H100, dos RTX 4090); Q8_0 cabe en una RTX 4090/L40S de 24 GB con contexto corto; Q4_K_M cabe en GPUs de 12-16 GB.
- Cabe en GPU de consumo: Q4_K_M y Q2_K en GPUs de 8-16 GB; Q8_0 con memoria justa en 24 GB.
- Opciones de despliegue: llama.cpp (commit `358311e5` probado por los autores con `llama-server --jinja -c 16384`); la card menciona Ollama y LM Studio como runtimes capaces de cargar el fichero, aunque solo se ha probado llama.cpp. No se documenta vLLM ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenFrontier-15B-A2.5B-MiniCPM5-GRPO | 15,0B totales | no disponible | MATH-500: 82/128 | Empero Research License 1.0 (no comercial) | GGUF en Hugging Face |
| empero-ai/OpenFrontier-15B-A2.5B-MiniCPM5-GRPO | 15,0B totales | no disponible | MATH-500: 82/128 | Empero Research License 1.0 (no comercial) | Checkpoint bf16 en Hugging Face |
| master-is-six/MiniCPM5-15B-A2.5B-Uncensored-Abliterated | ~15B (segun nomenclatura) | no disponible | no disponible | Apache-2.0 | Hugging Face |
| openbmb/MiniCPM5-15B-A2.5B | ~15B (segun nomenclatura) | no disponible | MATH-500: 101/128 (medido en el card de Empero) | no disponible | Hugging Face |

## Limitaciones y advertencias

- Modelo de investigacion: la licencia Empero Research License v1.0 limita el uso a investigacion no comercial; cualquier uso comercial requiere una licencia separada de Empero (hello@empero.org).
- Modelo abliterated sin entrenamiento de seguridad: el checkpoint fuente tiene los rechazos eliminados y no se han anadido salvaguardas, por lo que puede generar contenido indeseado; no debe desplegarse sin evaluacion y controles propios.
- Riesgo de alucinacion: no se ha evaluado ni documentado; la ausencia de entrenamiento de seguridad y el rendimiento inferior en matematicas aumentan la precaucion.
- Rendimiento degradado frente al modelo fuente: en MATH-500 pasa de 101 a 82 aciertos con los ajustes de muestreo de la card, y de 99 a 74 (checkpoint SFT) con los ajustes recomendados por los autores del modelo original.
- Idiomas: solo ingles declarado; no hay garantia de calidad en castellano u otros idiomas.
- Etiquetas think: cada respuesta comienza con un bloque think; debe ajustarse el presupuesto de tokens y eliminar ese contenido antes de exponerlo a usuarios finales.
- Compatibilidad limitada a llama.cpp: los autores solo han probado el commit `358311e5`; otras runtimes no estan verificadas.
- Q2_K empeora claramente la calidad (perplexidad 15,33 frente a 10,97 en BF16) y solo debe usarse con memoria muy restringida.
- Contexto maximo: no se especifica la longitud maxima real en la model card; el ejemplo usa 16384 tokens.

## Enlaces

- Modelo cuantizado GGUF: https://huggingface.co/empero-ai/OpenFrontier-15B-A2.5B-MiniCPM5-GRPO-GGUF
- Modelo base: https://huggingface.co/empero-ai/OpenFrontier-15B-A2.5B-MiniCPM5-GRPO
- Dataset OpenFrontier-10K: https://huggingface.co/datasets/aimar00/OpenFrontier-10K
- Modelo original MiniCPM5-15B-A2.5B: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Modelo fuente abliterated: https://huggingface.co/master-is-six/MiniCPM5-15B-A2.5B-Uncensored-Abliterated
- Empero: https://empero.org
- llama.cpp: https://github.com/ggml-org/llama.cpp
