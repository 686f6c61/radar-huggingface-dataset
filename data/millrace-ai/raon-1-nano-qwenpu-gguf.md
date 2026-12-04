# millrace-ai/Raon-1-nano-QwenPU-GGUF

## Resumen

Raon-1-nano-QwenPU-GGUF es un artefacto de investigación publicado por millrace-ai (Tim Osterhus) que modifica el modelo coreano Raon-1 nano de KRAFTON para incrustar un procesador RISC-V de 32 bits con operaciones vectoriales dentro del grafo de predicción multi-token (MTP) del propio modelo. El resultado es un GGUF de 4,2 GB que, ejecutado con un build específico de llama.cpp, es capaz de ejecutar código RISC-V real (el intérprete stories260K de Andrej Karpathy) usando únicamente una GTX 1080 de 8 GiB, frente a los 40 GB de VRAM que requería la demo original de QwenPU.

No se trata de un modelo de lenguaje nuevo ni de un fine-tuning: los pesos del lenguaje de Raon-1 nano se conservan con su cuantización Q4_K_M original, y las 23 tensores del bloque MTP 24 se sustituyen por los pesos compilados del procesador. El interés es fundamentalmente académico: demuestra que es posible embeber un intérprete de CPU dentro de los tensores de un transformer y validar paridad bit a bit contra un intérprete de referencia, con un tiempo de ejecución de más de 14 horas para producir una única línea de texto.

La relevancia actual es la exploración de cómputo heterogéneo dentro de modelos generativos: el grafo del transformer calcula direcciones de invitado, aritmética, saltos condicionales y valores de escritura, y el resultado se inyecta en el contexto de texto ordinario de Raon. Es un experimento de investigación reproducible, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con MTP (multi-token prediction); bloque MTP 24 sustituido por procesador RISC-V RV32 con extensiones vectoriales compilado en tensores |
| Parametros totales | 5.780.879.538 elementos de tensor almacenados (incluye padding a cero y pesos compilados del procesador); el fichero base Q4_K_M_MTP contiene ~3,19 mil millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (conservada del base) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (4.225.760.128 bytes; SHA-256 `175f5d86395febe04ac97baf85d506fc8a53043cea44b8e1381c0bd83ebf5f9f`) |

## Arquitectura y entrenamiento

El modelo parte de KRAFTON Raon-1 nano en su variante Q4_K_M_MTP GGUF. Sobre esa base, el port reemplaza 23 tensores del bloque MTP 24 (originalmente el bloque borrador especulativo preentrenado) por los pesos compilados de un procesador RISC-V de 32 bits con operaciones vectoriales. Los FFN de texto se rellenan con padding hasta 28.672 filas. El grafo del transformer calcula las direcciones del invitado, la aritmética, los saltos y los valores de escritura; el ganador del tied-head y la fila oculta se realimentan, se aplican operaciones de caché y la salida estándar del invitado se entrega al contexto de texto normal de Raon.

No hay entrenamiento nuevo ni RLHF/DPO: es una modificación estructural de pesos existentes. La validación es exhaustiva: el checkpoint completo ejecutó el invitado stories260K de tres tokens en una GTX 1080, alcanzó HALT con código de salida 0 tras 37.080 retiradas del invitado, coincidió con los 150.405 registros canónicos reconstruidos frente al intérprete QwenPU fijado y produjo la línea exacta de 12 bytes `Once upon a\n`. El intervalo de ejecución medido fue de 14 h 21 min 54 s más 4 min 22 s de setup. Además, 37.082 comprobaciones de texto en reposo pasaron, y el estado de texto serializado, la fila oculta y los 259.840 logits coincidieron bit a bit con Raon original en las fronteras registradas. Un checkout limpio en Windows reconstruyó el GGUF y sus sidecars byte a byte.

## Capacidades

- Ejecución de código RISC-V RV32 con operaciones vectoriales embebido en el grafo del transformer (invitado stories260K).
- Generación de texto conversacional heredada de Raon-1 nano (pipeline text-generation, tag conversational).
- Predicción multi-token (MTP) nativa del modelo base.
- Cálculo de direcciones, aritmética, saltos condicionales y valores de escritura dentro del grafo.
- Inyección de la salida estándar del invitado en el contexto de texto de Raon.
- Compatibilidad con endpoints (tag endpoints_compatible).
- No dispone de tool calling, function calling, visión, audio ni modo thinking documentados.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación en cómputo embebido en modelos: reproducir el experimento para estudiar cómo un transformer puede albergar un intérprete de CPU y calcular su estado, usando el runtime fijado de KRAFTON llama.cpp y el launcher de investigación de Windows.
- Validación de paridad bit a bit: servir como banco de pruebas para comparar implementaciones de intérpretes (QwenPU frente al port) verificando los 150.405 registros canónicos y los 259.840 logits.
- Docencia sobre arquitecturas MTP: ilustrar el funcionamiento del bloque de predicción multi-token sustituyéndolo por un componente verificable y determinista.
- Estudio de compilación de programas a tensores: analizar cómo se traducen instrucciones RISC-V a operaciones sobre pesos y estados ocultos.
- Reproducibilidad de artefactos: usar el SHA-256 y el rebuild byte a byte como caso práctico de verificación de integridad en pipelines de investigación.
- Exploración de cómputo heterogéneo en GPUs de gama consumer: ejecutar el workload en una GTX 1080 de 8 GiB como referencia de mínimos de hardware frente a los 40 GB del demo original.
- No es adecuado para atención al cliente, generación de código en producción ni tareas de agente: su latencia (más de 14 horas por una línea) lo descarta para cualquier uso interactivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos de rendimiento son los de la validación del experimento:

| Metrica | Valor |
|---|---|
| Retiradas del invitado hasta HALT | 37.080 |
| Registros canónicos reconstruidos | 150.405 |
| Comprobaciones de texto en reposo superadas | 37.082 |
| Logits verificados bit a bit | 259.840 |
| Salida producida | `Once upon a\n` (12 bytes) |
| Tiempo de ejecución del invitado | 14 h 21 min 54 s |
| Tiempo de setup y seeding | 4 min 22 s |
| Hardware de captura | Windows 10 Pro, GTX 1080 8 GiB, CUDA 12.4 |

## Requisitos de hardware

- VRAM estimada: 8 GiB suficientes para el checkpoint completo en GTX 1080 (validado). El demo original de QwenPU requería 40 GB para modelo y procesador juntos; el demo solo-procesador cabía en 24 GB.
- GPU recomendadas: NVIDIA GTX 1080 (mínimo validado); cualquier GPU con al menos 8 GiB y soporte CUDA 12.4 debería poder cargarlo, aunque no está validado.
- Cabe en GPU consumer: sí, en GTX 1080 de 8 GiB.
- Despliegue: exclusivamente con el build fijado de KRAFTON llama.cpp (`b6626358828007d0140d42399705b73bb7a6444b`) y el launcher de investigación de Windows del repositorio `tim-osterhus/qwenpu-raon`. No es compatible con vLLM, Ollama, TGI ni llama.cpp estándar.
- Latencia y throughput: 14 h 21 min 54 s para 37.080 retiradas del invitado en GTX 1080; no aplica throughput de generación de texto convencional.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Raon-1-nano-QwenPU-GGUF (este) | 5,78 mil M elementos almacenados | no disponible | LLM + procesador RISC-V embebido | Apache-2.0 | Hugging Face |
| KRAFTON/Raon-1-nano-gguf (base) | ~3,19 mil M (Q4_K_M_MTP) | no disponible | LLM con MTP | Apache-2.0 | Hugging Face |
| QwenPU (original) | no disponible | no disponible | Procesador embebido en modelo | no disponible | GitHub divagr18/QwenPU |
| stories260K (Karpathy) | ~260 K | no disponible | Modelo de juguete para cuentos | no disponible | Hugging Face karpathy/tinyllamas |

La comparación directa con LLMs convencionales de tamaño similar no es significativa: este artefacto no compite en calidad de generación, sino que demuestra una técnica de cómputo embebido sobre un LLM base.

## Limitaciones y advertencias

- No es un modelo para producción: la latencia de más de 14 horas para una línea de 12 bytes lo inhabilita para cualquier uso interactivo.
- Dependencia estricta de un build concreto de llama.cpp y del launcher de Windows; no funciona con runtimes estándar.
- El conteo de 5,78 mil millones de parámetros incluye padding a cero y pesos compilados del procesador; el modelo lingüístico subyacente tiene ~3,19 mil millones.
- Solo se ha validado en Windows 10 Pro con GTX 1080 y CUDA 12.4; no hay validación en Linux, macOS ni otras GPU.
- El invitado validado es únicamente stories260K de tres tokens; no se documenta soporte para otros programas RISC-V.
- Riesgo de alucinación: heredado de Raon-1 nano, no evaluado en esta distribución.
- Sesgos: no documentados en la información disponible.
- Idiomas soportados: no disponibles.
- Uso comercial: la licencia Apache-2.0 lo permite, pero el artefacto es un experimento de investigación sin garantías de corrección fuera del workload validado.
- Requiere seguir el guide de reproducción y verificar el SHA-256 antes de ejecutar; modificaciones del GGUF invalidan la paridad bit a bit.

## Enlaces

- Hugging Face: https://huggingface.co/millrace-ai/Raon-1-nano-QwenPU-GGUF
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano-gguf
- GGUF oficial del base: https://huggingface.co/KRAFTON/Raon-1-nano-gguf/tree/67d566c2064079b67d0623c5a4acb981e13475cb
- Runtime fijado de KRAFTON llama.cpp: https://github.com/krafton-ai/llama.cpp/tree/b6626358828007d0140d42399705b73bb7a6444b
- Repositorio del port: https://github.com/tim-osterhus/qwenpu-raon
- Guía de reproducción en Windows: https://github.com/tim-osterhus/qwenpu-raon/blob/main/docs/REPRODUCE-WINDOWS.md
- Índice de evidencias: https://github.com/tim-osterhus/qwenpu-raon/tree/main/evidence
- Recibo de terminal: https://github.com/tim-osterhus/qwenpu-raon/blob/main/evidence/story-cuda-terminal.json
- Recibo de paridad de texto: https://github.com/tim-osterhus/qwenpu-raon/blob/main/evidence/story-cuda-text-parity.json
- Recibo de build limpio en Windows: https://github.com/tim-osterhus/qwenpu-raon/blob/main/evidence/clean-windows-build.json
- QwenPU original: https://github.com/divagr18/QwenPU/tree/6e2767aaa59b69ea03300c0a5199d7b36debbe50
- Requisitos de hardware de QwenPU: https://github.com/divagr18/QwenPU/blob/6e2767aaa59b69ea03300c0a5199d7b36debbe50/README.md
- stories260K (Karpathy): https://huggingface.co/karpathy/tinyllamas/tree/0bd21da7698eaf29a0d7de3992de8a46ef624add/stories260K
- Licencia Apache-2.0: https://huggingface.co/millrace-ai/Raon-1-nano-QwenPU-GGUF/blob/main/LICENSE
- Aviso de modificación: https://huggingface.co/millrace-ai/Raon-1-nano-QwenPU-GGUF/blob/main/NOTICE
