# fakehec/ds41f-gb10-switchless-bench

## Resumen

`fakehec/ds41f-gb10-switchless-bench` no es un modelo de pesos, sino un repositorio de benchmarks y notas de ingeniería publicado en Hugging Face bajo licencia MIT. Documenta los resultados de servicio de un motor de inferencia escrito desde cero en C++/CUDA/ibverbs que ejecuta el checkpoint oficial `deepseek-ai/DeepSeek-V4.1-Flash` en paralelismo tensorial sobre cuatro nodos GB10 (2 unidades ASUS Ascent GX10 y 2 unidades NVIDIA DGX Spark) conectados en un anillo sin switch con ConnectX-7 y RDMA.

El interés del recurso es de infraestructura, no de modelado: el autor elimina dependencias habituales de la pila de servicio (sin switch de red, sin NCCL, sin CUTLASS y sin FlashInfer) y publica cifras de decodificación y prefill comparadas contra una línea base de SGLang sobre el mismo anillo. Las métricas principales son de 77,4 a 153,7 tok/s de decodificación según el tipo de salida (prosa, código, agéntico, JSON) frente a 50,9–107,7 tok/s de la línea base, y un prefill en frío de 8,5k–9,2k tok/s para secuencias de 16k a 57k tokens.

Dado que la ficha corresponde a un artefacto de benchmark y no a un checkpoint publicable, la mayoría de los campos de especificaciones técnicas del modelo (arquitectura, parámetros, contexto, cuantización, idiomas) no están disponibles en la información proporcionada y se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible para este repositorio (evalúa `deepseek-ai/DeepSeek-V4.1-Flash`, con módulo de draft para decodificación especulativa) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible; los benchmarks de prefill cubren entradas de 16k a 57k tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (el repositorio contiene benchmarks y notas de ingeniería; el checkpoint estándar se referencia externamente) |
| Biblioteca | other |
| Descargas | 0 |
| Likes | 0 |
| Fecha de creacion | 2026-12-28 |
| Fecha de actualizacion | 2026-12-28 |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

El repositorio no describe el entrenamiento del modelo subyacente. Su contenido técnico se centra en un motor de inferencia propio implementado en C++ y CUDA sobre ibverbs, que paraleliza el checkpoint `deepseek-ai/DeepSeek-V4.1-Flash` mediante paralelismo tensorial entre cuatro nodos GB10. La topología de interconexión es un anillo físico de ConnectX-7 sin switch, lo que implica que las comunicaciones colectivas de tensor parallel se resuelven por reenvío directo entre nodos en lugar de mediante un switch de red dedicado.

El motor evita de forma deliberada tres componentes convencionales: NCCL como biblioteca de colectivos, CUTLASS y FlashInfer para kernels de atención y GEMM. La decodificación especulativa se activa en ambas configuraciones comparadas, empleando el módulo de draft propio del modelo. El repositorio documenta en su `README.md` (sección "Where it stands") los hashes de cada checkpoint, la metodología de benchmark y el protocolo de comparación.

## Capacidades

- Ejecución de inferencia en paralelo tensorial de DeepSeek-V4.1-Flash en un clúster de cuatro nodos GB10 (2 ASUS Ascent GX10 y 2 NVIDIA DGX Spark).
- Interconexión en anillo sin switch con ConnectX-7 y RDMA (ibverbs).
- Benchmark de generación en streaming único: métricas de decodificación en tok/s para salidas de prosa, código, escenarios agénticos y JSON.
- Medición de prefill en frío para rangos de entrada de 16k a 57k tokens (8,5k–9,2k tok/s).
- Decodificación especulativa con el módulo de draft del propio modelo durante las mediciones.
- Comparación reproducible frente a una línea base de SGLang bajo el mismo anillo (kit de MiaAI-Lab).
- Documentación de metodología, hashes de checkpoint y protocolo comparativo en el repositorio código.

## Casos de uso

- Evaluación de topologías sin switch para servir modelos de gran tamaño: permite replicar la comparación entre anillo ConnectX-7 sin switch y configuración equivalente con SGLang, con cifras concretas de tok/s por tipo de salida.
- Dimensionamiento de clústeres con DGX Spark y Ascent GX10: las cifras de prefill de 8,5k–9,2k tok/s para entradas de 16k–57k tokens sirven para estimar tiempos de primera generación en despliegues con prompts largos.
- Reproducción de benchmarks de inferencia: el repositorio incluye hashes de los checkpoints y el protocolo de comparación, de modo que un equipo puede validar los números en su propio anillo.
- Despliegue de motores de inferencia mínimos en entornos donde no se dispone de switch RDMA dedicado ni de interconexión InfiniBand conmutada.
- Estudio de decodificación especulativa sobre este checkpoint: las métricas por categoría (prosa, código, agéntico, JSON) muestran el impacto relativo de las tasas de aceptación del draft en cada tipo de salida.
- Investigación en servidores de inferencia alternativos a las pilas convencionales: sirve como referencia de implementación de un motor C++/CUDA/ibverbs sin NCCL, CUTLASS ni FlashInfer.
- Base de comparación para equipos que evalúan SGLang frente a motores propios: la tabla publicada ofrece pares de valores directamente contrastables (77,4 vs 50,9 tok/s en prosa, por ejemplo).

## Benchmarks y rendimiento

Los resultados publicados corresponden al checkpoint oficial `deepseek-ai/DeepSeek-V4.1-Flash` con decodificación greedy, 512 tokens de salida, streaming único y el mismo anillo de cuatro nodos. La decodificación especulativa estaba activa en ambas configuraciones.

| Metrica | Este motor | SGLang (linea base, mismo anillo) |
|---|---|---|
| Decode tok/s — prosa | 77,4 | 50,9 |
| Decode tok/s — codigo | 115,4 | 85,6 |
| Decode tok/s — agentico | 102,9 | 76,3 |
| Decode tok/s — JSON | 153,7 | 107,7 |
| Prefill en frio, 16k–57k tokens | 8,5k–9,2k tok/s | 4,3k tok/s |

No se han publicado resultados de benchmarks estandar de calidad del modelo (MMLU, HumanEval, GSM8K, etc.) en la información disponible; las cifras anteriores miden rendimiento del motor de servicio, no calidad de las respuestas del modelo.

## Requisitos de hardware

- Hardware mínimo para reproducir las pruebas: cuatro nodos GB10 (2 ASUS Ascent GX10 y 2 NVIDIA DGX Spark) interconectados en anillo con ConnectX-7 y RDMA.
- Consumo de VRAM por nodo: no disponible.
- GPU recomendadas: exclusivamente la configuración de referencia; no se documentan alternativas.
- Compatibilidad con GPU de consumo: no disponible; el despliegue documentado es multinodo y no entra en el perfil de una GPU de consumo individual.
- Opciones de despliegue: motor propio en C++/CUDA/ibverbs del repositorio; la línea base comparativa usa SGLang. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decodificación de 77,4 a 153,7 tok/s según categoría de salida; prefill de 8,5k a 9,2k tok/s en el rango de 16k a 57k tokens.

## Comparativa con modelos similares

La comparación disponible en el repositorio es entre motores de servicio sobre la misma topología, no entre modelos.

| Alternativa | Topologia | Decode prosa (tok/s) | Decode JSON (tok/s) | Prefill 16k–57k (tok/s) | Licencia |
|---|---|---|---|---|---|
| Motor del repositorio (ds41f-gb10-switchless-bench) | 4× GB10, anillo ConnectX-7 sin switch | 77,4 | 153,7 | 8,5k–9,2k | MIT |
| SGLang (kit MiaAI-Lab) | 4× GB10, mismo anillo | 50,9 | 107,7 | 4,3k | Segun el componente, no disponible en la informacion |

No se han documentado comparaciones frente a otros motores (vLLM, TensorRT-LLM, TGI) ni frente a otros modelos con el mismo hardware en la información disponible.

## Limitaciones y advertencias

- El repositorio no contiene pesos: es un conjunto de benchmarks y notas, por lo que no debe tratarse como un modelo descargable ni como una tarjeta de modelo al uso.
- Métricas de decodificación obtenidas con 512 tokens de salida, streaming único y decodificación greedy; no representan cargas concurrentes ni escenarios por lotes.
- Las cifras de prefill están medidas en frío y en un rango concreto de longitud de entrada (16k–57k tokens); no extrapolables fuera de ese rango.
- La decodificación especulativa estaba activa en ambas configuraciones; los números no son comparables con despliegues sin draft.
- El diseño del anillo sin switch depende de hardware específico (ConnectX-7, RDMA) y de cuatro GB10; no hay datos sobre portabilidad a otras topologías.
- Licencia MIT del repositorio: cubre el código e infraestructura, no el checkpoint `deepseek-ai/DeepSeek-V4.1-Flash`, cuya licencia debe consultarse por separado.
- No hay resultados de calidad del modelo ni alias de evaluación por idioma; el autor no publica información sobre sesgos o alucinaciones.
- El repositorio tiene 0 descargas y 0 likes en el momento de la captura (actualizado el 2026-12-28), por lo que existe poca validación externa de los resultados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fakehec/ds41f-gb10-switchless-bench
- Código, documentación de diseño y metodología: https://github.com/fakehec/ds41f-4xgx10-switchless
- Checkpoint referenciado en los benchmarks: `deepseek-ai/DeepSeek-V4.1-Flash` (identificador mencionado en la tarjeta; no se proporciona URL directa).
