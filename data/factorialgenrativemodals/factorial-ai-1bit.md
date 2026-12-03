# FactorialGenrativeModals/factorial-ai-1bit

## Resumen

`factorial-ai-1bit` es un experimento de cuantizacion extrema publicado por FactorialGenrativeModals sobre el modelo base Qwen/Qwen3-4B (4.022.468.096 parametros, transformer denso). El repositorio contiene dos ficheros GGUF de aproximadamente 2 bits por peso (TQ1_0 ternario e IQ1_S), de en torno a 1 GB cada uno, generados con `llama-quantize` de llama.cpp a partir de una fuente Q8_0 y una imatrix de unsloth. No es un modelo utilizable: el propio autor lo declara como una prueba de reproducibilidad para documentar que la cuantizacion post-entrenamiento a 1-2 bits de un modelo denso de 4B no funciona.

La relevancia es metodologica, no practica. El autor demuestra de forma empirica que un modelo denso no entrenado en ternario (estilo BitNet b1.58) pierde por completo la coherencia al bajar a ~2 BPW: el fichero TQ1_0 produce texto multilingue sin sentido y el IQ1_S no genera nada. Sirve como referencia negativa frente a la literatura de modelos nativamente de 1 bit y como aviso para quien intente reducir drasticamente el peso de un modelo denso convencional.

La licencia es Apache 2.0, heredada del modelo base, y los pesos se distribuyen en formato GGUF. El repositorio ocupa 2,1 GB e incluye tambien el modelo original en Q4_K_M, que es la version que el autor recomienda para uso real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-4B), cuantizado post-entrenamiento |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen3-4B soporta contexto largo, pero el autor no lo especifica para estos ficheros) |
| Tipos de cuantizacion | TQ1_0 (ternario, 2,16 BPW) e IQ1_S (2,09 BPW); fuente Q8_0; referencia Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-4B, un transformer denso de 4.022 millones de parametros. Los ficheros de este repositorio no incluyen entrenamiento adicional: son conversiones de cuantizacion post-entrenamiento (PTQ) realizadas con `llama-quantize` de llama.cpp b12887. El flujo documentado parte de `Qwen/Qwen3-4B-GGUF` en Q8_0, aplica `--allow-requantize` (necesario porque llama.cpp rechaza por defecto fuentes q8_0) y genera dos variantes: TQ1_0 sin imatrix (unos 24 segundos) e IQ1_S con imatrix de `unsloth/Qwen3-4B-GGUF` (unos 4,3 minutos). El host de conversion fue una Quadro P2000 de 4 GB con un i9-8950HK bajo Windows.

La innovacion tecnica del repositorio no esta en el modelo, sino en la documentacion del fallo: el autor explica que a ~2 BPW no quedan bits suficientes para representar pesos que no fueron entrenados en ternario, y que el error de cuantizacion domina la senal. La conclusion es que la calidad real de 1 bit requiere entrenamiento ternario desde cero (estilo BitNet b1.58), no PTQ sobre un denso de 4B. No se documentan datos de entrenamiento, RLHF ni DPO porque no se realizo ningun ajuste.

## Capacidades

- Generacion de texto: en la practica, no viable con estos ficheros. TQ1_0 produce texto incoherente y IQ1_S no genera salida.
- Razonamiento y codigo: el modelo base Qwen3-4B los soporta, pero la cuantizacion a 1-2 bits los destruye; el autor lo verifica con un prompt de generacion de un juego Snake en HTML.
- Tool calling / function calling: no disponible en estos ficheros (el modelo base lo soporta, pero la cuantizacion extrema lo invalida).
- Agentes y razonamiento multi-paso: no disponible por la perdida de coherencia.
- Capacidades multilingues: el unico comportamiento observable es la generacion de gibberish multilingue en TQ1_0, no una capacidad funcional.
- Capacidad especial: ninguna utilizable; el interes es exclusivamente como referencia de reproducibilidad de un fallo de cuantizacion.

## Casos de uso

- Referencia negativa en investigacion de cuantizacion: usar estos ficheros como caso control para demostrar que la PTQ a ~2 BPW sobre un denso de 4B no preserva la funcionalidad, comparando con modelos nativamente ternarios.
- Reproducibilidad de experimentos: el autor publica los comandos exactos, la imatrix y los tiempos para que otros puedan repetir el proceso sin gastar el mismo esfuerzo.
- Docencia sobre limites de la cuantizacion: ilustrar en un curso o taller la diferencia entre BPW, calidad y coherencia, con un ejemplo medido (2,9 t/s coherente en Q8_0 frente a 11,9 t/s incoherente en TQ1_0).
- Validacion de pipelines de cuantizacion: comprobar que una herramienta de cuantizacion y una imatrix producen los ficheros esperados antes de aplicarlas a modelos mayores.
- Pruebas de robustez de harness de evaluacion: verificar que un sistema de evaluacion detecta correctamente salidas vacias (IQ1_S) o gibberish (TQ1_0) en lugar de puntuarlas como validas.
- Benchmark de velocidad en hardware modesto: medir throughput de llama.cpp en una Quadro P2000 de 4 GB con ficheros de ~1 GB, aunque los resultados no sean utiles como modelo.
- Uso real recomendado por el autor: para trabajo de codigo, emplear el Q4_K_M original (`ollama run hf.co/FactorialGenrativeModals/factorial-ai:Q4_K_M`), no estos ficheros.

## Benchmarks y rendimiento

El autor publica una comparacion cualitativa y de throughput con un prompt de generacion de un juego Snake en HTML (temp 0,3, seed 42, contexto 2048, `llama-cli -st`):

| Modelo | Generacion (t/s) | Resultado |
|---|---|---|
| Q8_0 (referencia, CPU) | 2,9 | Plan paso a paso coherente; se queda sin tokens a mitad de razonamiento pero entiende la tarea |
| TQ1_0 | 11,9 | Gibberish multilingue (`跳跃วน道项目别 百uberhouanium仙项目…`) |
| IQ1_S | 0,0 | No genera nada |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en torno a 1 GB para los pesos (1,02 GB TQ1_0, 0,98 GB IQ1_S) mas overhead de contexto KV.
- GPU recomendadas: cualquier GPU con 2 GB o mas; el autor uso una Quadro P2000 de 4 GB.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-quantize`); compatible con endpoints (tag `endpoints_compatible`) y con el ecosistema GGUF.
- Latencia y throughput: 11,9 t/s en TQ1_0 y 0,0 t/s en IQ1_S sobre Quadro P2000 con i9-8950HK; la referencia Q8_0 en CPU rinde 2,9 t/s. El rendimiento superior de TQ1_0 no es aprovechable por la perdida de coherencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Utilizable |
|---|---|---|---|---|---|
| factorial-ai-1bit (TQ1_0) | 4,02B | no disponible | GGUF ~1 GB | Apache 2.0 | No (gibberish) |
| factorial-ai-1bit (IQ1_S) | 4,02B | no disponible | GGUF ~1 GB | Apache 2.0 | No (salida vacia) |
| factorial-ai Q4_K_M (original) | 4,02B | no disponible | GGUF | Apache 2.0 | Si, recomendado por el autor |
| Qwen/Qwen3-4B (base) | 4,02B | contexto largo segun model card de Qwen (no detallado aqui) | safetensors / GGUF | Apache 2.0 | Si |

La comparativa relevante no es frente a otros modelos de 1 bit, sino frente al propio modelo base y su version Q4_K_M: los ficheros de 1 bit son mas pequenos y rapidos, pero dejan de ser el modelo.

## Limitaciones y advertencias

- No es un modelo utilizable: el autor lo declara explicitamente como experimento, no como modelo de produccion.
- Perdida total de coherencia: TQ1_0 genera gibberish multilingue e IQ1_S no produce salida; cualquier uso en produccion daria resultados invalidos.
- Sesgos conocidos: no documentados; al no generar texto coherente, no son evaluables.
- Riesgo de alucinacion: total en TQ1_0, ya que la salida no tiene relacion con el prompt.
- Limitaciones de contexto e idioma: no disponibles; el comportamiento observado es multilingue sin sentido.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo no es funcional, por lo que la licencia es irrelevante en la practica.
- Caveat de produccion: no desplegar estos ficheros; usar el Q4_K_M original o el modelo base Qwen3-4B.
- Leccion tecnica: la cuantizacion a ~2 BPW de un denso de 4B no es viable; se requiere entrenamiento ternario desde cero (BitNet b1.58) para calidad real a 1 bit.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FactorialGenrativeModals/factorial-ai-1bit
- Modelo original Q4_K_M: https://huggingface.co/FactorialGenrativeModals/factorial-ai
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- GGUF del modelo base: https://huggingface.co/Qwen/Qwen3-4B-GGUF
- Imatrix de unsloth: https://huggingface.co/unsloth/Qwen3-4B-GGUF
- Herramienta de cuantizacion: llama.cpp (https://github.com/ggml-org/llama.cpp)
