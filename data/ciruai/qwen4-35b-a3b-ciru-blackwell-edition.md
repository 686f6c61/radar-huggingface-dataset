# ciruai/Qwen4-35B-A3B-CIRU-Blackwell-Edition

## Resumen

Qwen4-35B-A3B-CIRU-Blackwell-Edition es una variante optimizada del checkpoint base Qwen/Qwen4-35B-A3B, publicada por el usuario ciruai. No se trata de un nuevo modelo entrenado desde cero, sino de una edición de despliegue que combina pesos cuantizados con una configuración de inferencia afinada para GPUs NVIDIA Blackwell (arquitectura SM120, como la RTX 5090). El repositorio aloja principalmente la tarjeta de benchmarks, las mediciones y material gráfico, no los pesos completos (el tamaño del repo es de 0,0 GB).

La propuesta del autor es demostrar que el modelo base de 35B parámetros totales con 3B activos (MoE) puede servirse en una única RTX 5090 de 32 GB alcanzando 654,6 tok/s en generación sobre JSON tabular y 540,5 tok/s en un prompt de código Python de 400 tokens. Además, documenta un perfil de contexto largo capaz de recuperar un dato exacto dentro de una entrada de 990.555 tokens.

Su relevancia radica en la combinación de un modelo MoE de gran tamaño con cuantización agresiva (17,85 GB de pesos cargados), decodificación especulativa MTP-3 y perfiles de contexto configurables de 512K y 1M de tokens, todo sobre hardware de consumo. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer con mezcla de expertos (MoE), segun el modelo base Qwen4-35B-A3B |
| Parametros totales | 35B (derivados del nombre del modelo base) |
| Parametros activos | 3B (derivados del sufijo A3B del modelo base) |
| Longitud de contexto | 524.288 tokens (perfil 512K) y 1.048.576 tokens (perfil 1M); KV cache asignada de 540.672 y 1.052.672 tokens respectivamente |
| Tipos de cuantizacion | pesos cuantizados de 17,85 GB cargados por SGLang (formato exacto no disponible); pesos draft adicionales de 0,43 GB |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (el repo de 0,0 GB no contiene pesos; se referencia el checkpoint base) |

## Arquitectura y entrenamiento

El modelo se apoya en el checkpoint Qwen/Qwen4-35B-A3B, un transformer con mezcla de expertos de 35B parámetros totales y 3B activos por token. La edición Ciru no documenta un reentrenamiento: la model card describe una optimización de despliegue sobre ese checkpoint, con cuantización de pesos (17,85 GB cargados por SGLang frente a 23,48 GB de la alternativa RadixArk NVFP4) y decodificación especulativa mediante MTP-3 (multi-token prediction con 3 tokens draft, 0,43 GB adicionales).

La configuración de serving emplea SGLang con chunks de prefill de 2.048 tokens y perfiles de concurrencia diferenciados: 32 slots simultáneos en el perfil de 512K y 8 slots en el de 1M. La model card no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO; esos datos corresponden al modelo base y no se reproducen en la información disponible.

## Capacidades

- Generación de texto y razonamiento, heredados del modelo base Qwen4-35B-A3B.
- Generación de código: medida sobre un prompt Python de 400 tokens a 540,5 tok/s.
- Generación de JSON tabular estructurado: medida a 654,6 tok/s sobre 512 tokens.
- Contexto largo extremo: recuperación de un dato exacto dentro de 990.555 tokens de entrada.
- Procesamiento por lotes concurrente: 32 peticiones en caliente a 2.292,4 tok/s de salida agregada.
- La model card menciona comprobaciones de herramientas (tool), razonamiento y visión en el informe detallado, aunque no se aportan resultados numéricos de esas pruebas en la información disponible.
- Capacidades multilingües: no disponibles en la documentación proporcionada.

## Casos de uso

- Extracción de datos estructurados a alta velocidad: el modelo genera JSON tabular a 654,6 tok/s, lo que lo hace adecuado para pipelines de parsing y normalización de documentos a gran escala donde el coste por token de salida es crítico.
- Asistencia de código en IDE o CI/CD: con 540,5 tok/s en prompts Python y soporte de tool calling heredado del base, puede integrarse en revisión automática de parches, generación de tests o autocompletado de fragmentos de 400 tokens.
- Análisis de repositorios y documentación extensa: el perfil de 1M tokens permite cargar bases de código o manuales completos y responder preguntas con recuperación exacta de datos, como demuestra la prueba sobre 990.555 tokens.
- Servicio de chat multi-turno con alta concurrencia: el perfil de 512K admite 32 slots simultáneos y un lote en caliente de 32 peticiones a 2.292,4 tok/s, útil para atención al cliente o asistentes internos con muchos usuarios concurrentes.
- Auditoría y búsqueda sobre corpus regulatorios o legales: la ventana de 1M tokens y la capacidad de recuperar fechas exactas en contextos largos encajan con revisión de contratos y expedientes completos.
- Despliegue en estación de trabajo con GPU de consumo: al caber en una RTX 5090 de 32 GB con 17,85 GB de pesos, permite prototipar y servir cargas medias sin clúster dedicado ni GPUs de centro de datos.
- Evaluación comparativa de stacks de inferencia: sirve como referencia reproducible para medir cuantización, decodificación especulativa y configuración de KV cache frente a alternativas como RadixArk NVFP4.

## Benchmarks y rendimiento

| Medicion (RTX 5090, 32 GB) | Ciru Blackwell 512K | Ciru Blackwell 1M | RadixArk NVFP4 |
|---|---:|---:|---:|
| Pesos cargados (GB) | 17,85 | 17,85 | 23,48 |
| Pesos draft adicionales (GB) | 0,43 | 0,43 | sin drafting |
| Slots de peticion concurrentes | 32 | 8 | 4 |
| Contexto configurado entrada + salida | 524.288 | 1.048.576 | 262.144 |
| KV cache asignada (tokens) | 540.672 | 1.052.672 | 170.176 |
| PP con 69.407 tokens de entrada sin caché (tok/s) | 20.253,6 | no medido | 16.780,0 |
| TG con 69.407 tokens de entrada sin caché (tok/s) | 563,93 | no medido | 169,92 |

| Prueba de fidelidad frente al checkpoint | Blackwell v2.5 | Oráculo BF16 |
|---|---:|---:|
| Perplejidad | 7,0418 | 7,0791 |
| Acuerdo top-1 | 93,49% (359/384) | 100% |
| Primera opción BF16 dentro del top cinco de candidatos | 99,48% | 100% |
| Divergencia KL media / mediana | 0,06709 / 0,00413 | 0 / 0 |

Datos adicionales reportados por el autor: 16.693 tok/s de prompt a 485.401 tokens y 12.994 tok/s a 990.555 tokens en el barrido de recuperación; entre 430,4 y 584,4 tok/s en cinco peticiones de 400 tokens con el perfil de 512K; pico de servidor de 2.611,7 tok/s durante el lote de 32 peticiones. RadixArk reporta por su parte 197/200 en GSM8K, 53/60 en AIME 2025 y 60/89 en Terminal-Bench 2.1 usando dos GB300. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para la edición Ciru en la información disponible.

## Requisitos de hardware

- VRAM estimada: 17,85 GB de pesos más 0,43 GB de pesos draft, con KV cache dimensionada para 540.672 tokens (perfil 512K) o 1.052.672 tokens (perfil 1M); el total encaja en los 32 GB de una RTX 5090 según las mediciones del autor.
- GPU recomendadas: NVIDIA RTX 5090 (SM120, Blackwell) como plataforma de referencia validada; el modelo base puede servirse en otras GPUs con VRAM suficiente, aunque no se documentan mediciones.
- GPU de consumo: sí, cabe en una RTX 5090 de 32 GB con el perfil de 512K y 32 slots concurrentes; el perfil de 1M reduce la concurrencia a 8 slots.
- Opciones de despliegue: SGLang es el motor utilizado en las mediciones, con decodificación especulativa MTP-3 y chunks de prefill de 2.048 tokens; otros motores (vLLM, llama.cpp, Ollama, TGI) no están documentados para esta edición.
- Latencia y throughput: 20.253,6 tok/s de prefill y 563,93 tok/s de generación con 69.407 tokens de entrada sin caché; 654,6 tok/s en JSON de 512 tokens y 540,5 tok/s en Python de 400 tokens; 2.292,4 tok/s agregados en un lote de 32 peticiones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ciru Blackwell (este) | 35B totales / 3B activos | 512K y 1M | 20.253,6 tok/s PP, 563,93 tok/s TG (69.407 tokens); 654,6 tok/s en JSON | Apache 2.0 | Tarjeta de benchmarks y mediciones; pesos no alojados en el repo |
| RadixArk Qwen4-35B-A3B-NVFP4 | 35B totales / 3B activos | 262.144 | 16.780 tok/s PP, 169,92 tok/s TG; 197/200 GSM8K, 53/60 AIME 2025, 60/89 Terminal-Bench 2.1 | Apache 2.0 (heredada) | Checkpoint NVFP4 publicado en Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible en esta ficha | Referencia BF16: perplejidad 7,0791 y acuerdo top-1 del 100% en el corpus de fidelidad | Apache 2.0 | Checkpoint público en Hugging Face |

## Limitaciones y advertencias

- El repositorio no contiene pesos (0,0 GB); es una tarjeta de benchmarks con material gráfico y mediciones, por lo que no puede desplegarse directamente desde este ID.
- Las comparaciones de rendimiento no son estrictamente equivalentes: los perfiles Ciru y RadixArk difieren un 20,7% en prefill y un factor de 3,32 en generación, y usaron prompts distintos con la misma longitud de entrada.
- La fidelidad frente al checkpoint BF16 no es exacta: 93,49% de acuerdo top-1 y divergencia KL media de 0,06709, lo que implica desviaciones en la distribución de salida respecto al modelo original.
- Las mediciones de contexto largo emplearon relleno sintético y pudieron reutilizar prefijos en caché, lo que puede sobreestimar el rendimiento en cargas reales sin prefijos compartidos.
- No hay datos publicados de sesgos, tasas de alucinación ni evaluación multilingüe para esta edición.
- El rendimiento está validado únicamente en una RTX 5090 con SGLang; no se documenta comportamiento en otras GPUs ni motores de inferencia.
- La licencia Apache 2.0 permite uso comercial, pero las garantías y condiciones del modelo base deben verificarse en el repositorio original de Qwen.

## Enlaces

- [Hugging Face: ciruai/Qwen4-35B-A3B-CIRU-Blackwell-Edition](https://huggingface.co/ciruai/Qwen4-35B-A3B-CIRU-Blackwell-Edition)
- [Benchmark completo Blackwell](https://llm.ciru.ai/research/qwen4-35b-blackwell/)
- [Datos medidos (results.json)](https://huggingface.co/ciruai/Qwen4-35B-A3B-CIRU-Blackwell-Edition/blob/main/results.json)
- [Checkpoint base Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c06f0c19d9411aba77f8d5948f69ae825c7161cb)
- [Checkpoint y evaluación RadixArk NVFP4](https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4/blob/7d83fac3c8f038eebf69d6373e332853fb5001a7/README.md)
