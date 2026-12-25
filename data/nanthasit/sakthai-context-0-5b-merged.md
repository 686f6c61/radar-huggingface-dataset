# Nanthasit/sakthai-context-0.5b-merged

## Resumen

SakThai Context 0.5B Merged es un modelo de generacion de texto de 0,5 mil millones de parametros (494.032.768 segun los metadatos del Hub) desarrollado por Nanthasit, derivado del modelo base Qwen/Qwen2.5-0.5B-Instruct mediante un proceso de fusion (merge) de pesos ajustados para tareas de tool calling y function calling. Forma parte de la familia SakThai, un conjunto de modelos orientados a invocacion de herramientas con resultados de evaluacion publicados y comparables entre versiones.

El modelo resuelve el problema de ejecutar agentes ligeros con llamadas a funciones en entornos con recursos muy limitados: el autor lo etiqueta explicitamente como modelo de borde para Raspberry Pi, inferencia en CPU y dispositivos on-device. Su relevancia actual radica en que combina un tamano de 0,5B con un 91,2% de precision en seleccion de herramienta declarada sobre el conjunto de evaluacion propio sakthai-bench-v2, lo que permite desplegar agentes de herramientas en hardware sin GPU dedicada.

La ficha se apoya en los datos publicados en el Hub y en la model card del autor; los aspectos no documentados se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen2, derivado de Qwen2.5-0.5B-Instruct) |
| Parametros totales | 494.032.768 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (formato publicado en el repo); otros tipos no disponibles |
| Idiomas soportados | Ingles (segun metadatos del Hub y model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors y GGUF |
| Biblioteca | transformers |
| Tamano del repositorio | 2,4 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-0.5B-Instruct, referenciado con el identificador arXiv 2412.15115 en los metadatos. Segun la informacion disponible, se trata de una arquitectura transformer densa de la familia Qwen2.5 con aproximadamente 494 millones de parametros. No se han publicado en la informacion disponible detalles sobre numero de capas, dimensiones del modelo, cabezas de atencion ni mecanismos de atencion especificos.

El proceso de obtencion descrito por el autor es una fusion (merge) de pesos, ya que el modelo aparece etiquetado como "merged" y la model card indica que los modelos fusionados comparten la puntuacion del adaptador del que se fusionaron. El entrenamiento se realizo sobre los conjuntos de datos Nanthasit/sakthai-combined-v7 (entrenamiento) y se evaluo con Nanthasit/sakthai-bench-v2. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni la tecnica exacta de fusion empleada.

## Capacidades

- Generacion de texto conversacional en ingles.
- Tool calling y function calling: capacidad principal del modelo, con un 91,2% de precision en seleccion de herramienta en el benchmark del autor.
- Soporte de agentes: los tags incluyen "agent", orientado a flujos de invocacion de herramientas.
- Capacidades multilingues: solo ingles segun los metadatos; el nombre "sakthai" no implica soporte de tailandes en la documentacion disponible.
- Ejecucion en CPU y dispositivos de borde mediante GGUF, llama.cpp y Ollama.

## Casos de uso

- Agentes de herramientas en dispositivos de borde: el modelo se integra con llama.cpp u Ollama en Raspberry Pi para decidir que funcion invocar en asistentes domesticos o automatizacion local, aprovechando su huella de alrededor de 1 GB en cuantizacion (dato declarado por el autor para un modelo 0.5B de la familia).
- Enrutamiento de funciones en microservicios: usar el modelo como clasificador ligero que selecciona la API o herramienta correcta en un pipeline de llamadas, con 91,2% de precision declarada en sakthai-bench-v2.
- Asistentes conversacionales embebidos en aplicaciones de escritorio o moviles en ingles, donde no hay acceso a GPU y se prioriza la inferencia local en CPU.
- Prototipado rapido de agentes: permite validar flujos de function calling en transformado y GGUF antes de escalar a modelos mayores de la familia SakThai (1.5B o 3B).
- Automatizacion de tareas de soporte tecnico con catalogo reducido de herramientas, ejecutada on-premise en equipos de bajo consumo.
- Evaluacion comparativa de tecnicas de merge: al compartir puntuacion con su adaptador de origen y publicar series de versiones, sirve como referencia para reproducir experimentos de fusion de LoRA.

## Benchmarks y rendimiento

| Modelo | Tarea | Dataset | Metrica | Valor | Verificado |
|---|---|---|---|---|---|
| SakThai Context 0.5B Merged | text-generation | Nanthasit/sakthai-bench-v2 | Tool Selection Accuracy | 0,912 | No (metadatos del Hub); si en la model card |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El dato de 91,2% corresponde al conjunto de evaluacion propio del autor (sakthai-bench-v2) y no es directamente comparable con benchmarks externos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 494 millones de parametros, en cuantizacion de 4 bits el peso ronda los 0,3 GB y en FP16 alrededor de 1 GB, datos derivados del tamano, no publicados por el autor.
- GPU recomendadas: no disponibles; el modelo esta orientado a CPU y dispositivos de borde segun sus etiquetas.
- Cabe en GPU de consumo: si, por su tamano de 0,5B; no se detallan modelos concretos en la informacion disponible.
- Opciones de despliegue: transformers, llama.cpp, Ollama, text-generation-inference y endpoints compatibles, segun los tags del repositorio.
- Latencia y throughput estimados: no disponibles. El autor indica que la variante de 0.5B del modelo recomendado "runs in about 1 GB" y etiqueta el modelo como apto para Raspberry Pi y cpu-inference.

## Comparativa con modelos similares

| Modelo | Tamano | Tipo | BFCL v3 AST | bench-v2 selection | bench-v2 strict | Licencia |
|---|---|---|---|---|---|---|
| SakThai Context 0.5B Merged (este) | 0.5B | Pesos completos fusionados | no disponible | 91,2% | no disponible | Apache 2.0 |
| SakThai Context 0.5B Merged v8 | 0.5B | Pesos completos | 47,6% | 84,4% | 32,0% | Apache 2.0 |
| SakThai Context 0.5B Tools SFT v8 | 0.5B | Adaptador LoRA | 47,6% | 84,4% | 32,0% | Apache 2.0 |
| SakThai Context 1.5B Tools SFT v7 | 1.5B | Adaptador LoRA | 65,6% | 90,6% | 32,3% | Apache 2.0 |
| SakThai Context 3B Merged v8.1 | 3B | Pesos completos | 86,5% | no ejecutado | no ejecutado | Apache 2.0 |

Nota: la model card indica que los modelos fusionados comparten la puntuacion del adaptador del que se fusionaron; no se dispone en la informacion proporcionada del adaptador de origen concreto de la version evaluada con 91,2%. No se comparan modelos de otras familias por no disponer de datos en la informacion suministrada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; hereda los posibles sesgos del corpus de Qwen2.5-0.5B-Instruct y del dataset Nanthasit/sakthai-combined-v7, no documentados.
- Riesgo de alucinacion: no se publican tasas; el modelo evalua seleccion de herramienta, no verdacidad factual de las respuestas generadas.
- Limitaciones de contexto o idioma: solo ingles segun los metadatos; la longitud de contexto no esta documentada en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial; no se documentan restricciones adicionales del autor.
- Caveat de evaluacion: el 91,2% procede de un benchmark propio (sakthai-bench-v2) y no verificado de forma externa; la model card marca el resultado como verificado solo en sus propios metadatos, mientras que el Hub lo registra como no verificado.
- Caveat de version: la model card describe el modelo como "merged-v8.1" y muestra una tabla de familia donde aparece "0.5b-merged-v8" como mejor 0.5B; no se aclara en la informacion disponible la correspondencia exacta entre la version de este repositorio y la fila de la tabla.
- Al ser un modelo fusionado, la trazabilidad del adaptador de origen no esta documentada en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v7
- Dataset de evaluacion: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
- Leaderboard de la familia SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Modelo insignia de la familia: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
- Modelo recomendado de 1.5B: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
- Modelo recomendado de 0.5B: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Paper de Qwen2.5 (arXiv 2412.15115): https://arxiv.org/abs/2412.15115
