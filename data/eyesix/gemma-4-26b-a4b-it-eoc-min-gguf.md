# Eyesix/gemma-4-26B-A4B-it-eoc-min-GGUF

## Resumen

Eyesix/gemma-4-26B-A4B-it-eoc-min-GGUF es una cuantizacion GGUF compacta del modelo Google Gemma 4 26B A4B Instruct, publicada por el usuario Eyesix el 28 de diciembre de 2026. El modelo base es un transformer MoE (Mixture of Experts) de 25.233.142.046 parametros totales con 4B parametros activos por token, disenado para generacion de texto conversacional y tareas de razonamiento general. Esta version EoC-Min busca reducir el peso en disco a 8,23 GB (2,609 bits por peso) manteniendo coherencia multi-dominio en hardware local con memoria unificada limitada.

La relevancia de esta ficha radica en que demuestra que un MoE de 26B puede desplegarse en un Apple M4 de 16 GiB con un pico de 8,93 GB de RSS y 37,80 tokens/s en decodificacion, lo que abre la puerta a inferencia local de modelos de escala media-grande en equipos de consumo. No obstante, la compresion agresiva implica una degradacion notable en tareas complejas: HumanEval cae al 38,41% y MMLU se queda en el 59,82%, cifras muy por debajo de lo esperado en el modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) |
| Parametros totales | 25.233.142.046 |
| Parametros activos | 4B (segun el sufijo A4B del modelo base) |
| Longitud de contexto | 32K evaluada en la cuantizacion (Needle-in-a-Haystack 4K–32K); contexto nativo del modelo base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF EoC-Min con asignacion mixta por capa; 2,609 bits por peso efectivos |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (metadatos), derivada de Gemma 4 License |
| Formato de pesos | GGUF (archivo gemma-4-26B-A4B-it-eoc-min.gguf, 8,23 GB) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer con arquitectura Mixture of Experts de 26B parametros totales y 4B activos, lo que permite un coste computacional por token equivalente a un modelo denso de 4B manteniendo una capacidad de representacion cercana a un 26B denso. La informacion proporcionada no detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. Tampoco se documenta si el modelo base recurre a tecnicas como decodificacion especulativa, atencion lineal o mecanismos de thinking mode.

La innovacion tecnica especifica de esta publicacion reside en la cuantizacion: parte de la conversion BF16 GGUF de Unsloth y aplica una calibracion con matrices de importancia (importance matrix) combinada con asignacion personalizada de precision mixta por capa. El resultado son 2,609 bits por peso efectivos, una reduccion del 83,7% frente a BF16. El autor denomina a la serie "EoC-Min", respondiendo al objetivo explicito de llevar la compresion al minimo tamano viable donde la generacion coherente todavia se sostiene en hardware local restringido.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto largo (hasta 32K evaluados con Needle-in-a-Haystack al 100% en un needle simple).
- Razonamiento general y conocimiento enciclopedico moderado (MMLU 59,82%, ARC-Challenge 84,30%).
- Resolucion de problemas matematicos basicos (GSM8K 62,67%).
- Generacion de codigo limitada (HumanEval 38,41% pass@1).
- Seguimiento de instrucciones con formato y restricciones (IFEval 77,50% estricto en prompt; 83,05% estricto en restricciones).
- Capacidad de responder con cadena de pensamiento (MMLU-Pro CoT mejora ligeramente respecto a Direct: 44,05% vs 39,64%, aunque con intervalo de confianza amplio).
- Compatibilidad con endpoints, llama.cpp y Ollama, lo que implica integracion estandar con APIs de chat.
- Tool calling, agentes y capacidades multimodales: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en portatiles Apple: el modelo cabe en 8,93 GB de memoria unificada en un M4 de 16 GiB, lo que permite ejecutar un 26B MoE en un equipo sin GPU dedicada. Adecuado para asistentes personales que priorizan privacidad y funcionamiento offline.
- Prototipado rapido de aplicaciones de chat con API compatible: al exponerse en Ollama mediante `ollama run hf.co/Eyesix/gemma-4-26B-A4B-it-eoc-min-GGUF`, se puede integrar en un backend local con endpoints compatibles sin infraestructura cloud.
- Analisis de documentos largos en entornos sin conexion: los 32K de contexto y el 100% en Needle-in-a-Haystack permiten resumenes y extraccion sobre documentos extensos, aunque la ventana nativa del modelo base habria que confirmarla.
- Evaluacion y comparacion de tecnicas de cuantizacion: la publicacion incluye pipeline de evaluacion determinista (temperature=0, llama-server, -fa on, KV cache q8_0), lo que la convierte en una referencia util para investigadores que miden trade-offs de compresion.
- Generacion de texto creativo y tareas de redaccion en integraciones de cliente ligero: las cifras de IFEval (77-83%) sugieren que el modelo sigue instrucciones de formato con razonable fiabilidad para workloads no criticos.
- Investigacion sobre despliegue de MoE en hardware de consumo: el modelo documenta throughput (37,80 tok/s decodificacion, 100,32 tok/s prefill) y tiempos de carga (1,22 s) que sirven de referencia empirica para estudios de eficiencia.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos en un Apple M4 Mac mini con 16 GiB de memoria unificada, configuracion determinista (temperature=0, llama-server, -fa on, KV cache q8_0):

| Benchmark | Particion / protocolo | Resultado | IC 95% Wilson |
|---|---|---|---|
| MMLU | 570 estratificado (10 por asignatura) | 59,82% (341/570) | 55,8% – 63,8% |
| ARC-Challenge | Test completo (1.172 items) | 84,30% (988/1.172) | 82,1% – 86,3% |
| TruthfulQA MC1 | Test completo (817 items) | 65,73% (537/817) | 62,4% – 68,9% |
| MMLU-Pro (Direct) | 280 estratificado (20 por categoria) | 39,64% (111/280) | 34,1% – 45,5% |
| MMLU-Pro (CoT) | 84 estratificado (6 por categoria) | 44,05% (37/84) | 33,9% – 54,7% |
| GSM8K | 150 items | 62,67% (94/150) | 54,7% – 70,0% |
| HumanEval | Test completo (164 items, pass@1) | 38,41% (63/164) | 31,3% – 46,0% |
| IFEval | 120 items (prompt strict / loose) | 77,50% / 81,67% | 69,2% – 84,0% (strict) |
| IFEval (Instruction) | 177 restricciones (strict / loose) | 83,05% / 85,88% | — |
| Needle-in-a-Haystack | Un needle, 4K–32K (KV q8_0) | 100,0% (9/9) | — |

Metricas de rendimiento en Apple M4 (16 GiB):

| Metrica | Valor |
|---|---|
| Bits por peso efectivos | 2,609 bpw (83,7% menor que BF16 16-bit) |
| Decodificacion single-stream (4K ctx) | 37,80 tok/s |
| Prefill de prompt (4K ctx) | 100,32 tok/s |
| Decodificacion agregada 4 streams (4K ctx) | 51,86 tok/s |
| Pico RSS (4K throughput / 32K NIAH con KV q8_0) | 8,93 GB / 8,88 GB |
| Tiempo de carga del modelo | 1,22 s |

## Requisitos de hardware

- VRAM o memoria unificada estimada: aproximadamente 9 GB en la configuracion evaluada (8,93 GB de pico RSS con KV cache q8_0 a 4K; 8,88 GB a 32K). El archivo GGUF ocupa 8,23 GB.
- GPU probada: Apple M4 Mac mini con 16 GiB de memoria unificada (configuracion de referencia del autor).
- Cabida en consumer GPU: no cabe en GPUs de 8 GB; encaja en GPUs con 12 GB o mas de VRAM dedicada, y en Apple Silicon con 16 GiB o mas de memoria unificada. Para GPU NVIDIA concreta (RTX 4090, 3090, etc.) no se han publicado mediciones.
- Opciones de despliegue: llama.cpp (llama-cli / llama-server con `-ngl 99 -fa on`) y Ollama (`ollama run hf.co/Eyesix/gemma-4-26B-A4B-it-eoc-min-GGUF`). Compatible con endpoints.
- Latencia y throughput estimados: 37,80 tok/s en decodificacion single-stream a 4K de contexto en Apple M4; 51,86 tok/s agregados con 4 streams; prefill de 100,32 tok/s; carga del modelo en 1,22 s. No hay mediciones en GPU NVIDIA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | HumanEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Eyesix/gemma-4-26B-A4B-it-eoc-min-GGUF | 26B totales / 4B activos | 32K evaluados (base no disponible) | 59,82% | 38,41% | apache-2.0 / Gemma 4 License | GGUF en HF |
| google/gemma-4-26B-A4B-it (base) | 26B totales / 4B activos | no disponible en la sesion | no disponible en la sesion | no disponible en la sesion | Gemma 4 License | HF oficial |
| Eyesix/gemma-4-26B-A4B-it-eoc-GGUF (balanceado) | 26B totales / 4B activos | no disponible | no disponible | no disponible | apache-2.0 / Gemma 4 License | GGUF en HF |
| unsloth/gemma-4-26B-A4B-it-GGUF | 26B totales / 4B activos | no disponible | no disponible | no disponible | Apache-2.0 (conversion) | GGUF en HF |

No se han proporcionado datos de benchmarks de los modelos comparables en la informacion disponible, por lo que los valores de la tabla para las filas distintas de este modelo quedan como "no disponible".

## Limitaciones y advertencias

- Degradacion por compresion agresiva: los 2,609 bpw efectivos implican perdida notable de calidad frente al BF16 original; HumanEval (38,41%) y MMLU (59,82%) son cifras bajas para un 26B MoE, lo que sugiere que esta variante no es apropiada para tareas de codigo o razonamiento experto sin validacion previa.
- Riesgo de alucinacion: TruthfulQA MC1 del 65,73% indica una tasa no despreciable de respuestas imprecisas; el modelo puede inventar hechos en tareas que exigen precision factual.
- Idiomas soportados no disponibles: no se documenta el multilingue del modelo ni el impacto de la cuantizacion en idiomas distintos del ingles.
- Intervalos de confianza amplios en varios benchmarks: MMLU-Pro CoT (33,9% – 54,7%) y GSM8K (54,7% – 70,0%) tienen muestras pequenas (84 y 150 items respectivamente), por lo que los resultados deben interpretarse con cautela.
- Restricciones de licencia: los metadatos indican apache-2.0, pero el propio autor remarca que la redistribucion deriva de Gemma 4 License; conviene revisar los terminos de uso comercial de dicha licencia antes de desplegar en produccion.
- Sin soporte documentado de tool calling, agentes ni vision: la informacion disponible no confirma estas capacidades, por lo que no deben asumirse.
- Rendimiento medido solo en Apple M4: el throughput reportado (37,80 tok/s) no es trasladable a otras plataformas; hasta no tener mediciones en GPU NVIDIA/AMD, la planificacion de capacidad debe considerarse orientativa.
- Version EoC-Min frente a EoC balanceado: el propio autor remite a la variante `eoc-GGUF` para casos que requieran mayor fidelidad, lo que confirma que esta build esta orientada a un extremo de compresion y no a un equilibrio de calidad.

## Enlaces

- Repositorio Hugging Face del modelo: https://huggingface.co/Eyesix/gemma-4-26B-A4B-it-eoc-min-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Repositorio acompanante (variante EoC balanceada): https://huggingface.co/Eyesix/gemma-4-26B-A4B-it-eoc-GGUF
- Conversion BF16 GGUF de referencia: https://huggingface.co/unsloth/gemma-4-26B-A4B-it-GGUF
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
