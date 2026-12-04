# addiesam/Qwen4-35B-A3B_qvb8_1e-3

## Resumen

Qwen4-35B-A3B_qvb8_1e-3 es un paquete de pesos comprimidos del modelo Qwen4-35B-A3B de Qwen, publicado por el usuario addiesam bajo el formato propietario QVB8. No se trata de un modelo nuevo entrenado desde cero, sino de una cuantización con garantía de error acotado en norma L-infinito (tau = 0.001) del checkpoint original en bf16. El paquete está pensado exclusivamente para ejecutarse con el motor de inferencia QVB8, que decodifica los pesos comprimidos en la GPU dentro de sus propios kernels CUDA, y no es cargable con `transformers`.

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con atención dispersa e indexador (cada token lee como máximo 2.048 tokens previos), cuatro flujos de residuo con compuertas (gated-residual streams) y una tabla hasheada de n-gramas de 20.000 millones de pesos. El paquete comprimido ocupa 62,5 GB en disco frente a los 113,6 GB del checkpoint bf16, lo que permite ejecutarlo en una sola tarjeta de aproximadamente 64 GB, o de unos 32 GB si la tabla de n-gramas se mantiene en RAM del host.

La relevancia de esta ficha es doble: por un lado, documenta una técnica de compresión con cota de error certificada por tensor, verificada tras el empaquetado y registrada en `manifest.json`; por otro, advierte de que el artefacto depende de un motor de inferencia concreto y de una versión mínima (v1.5.1), lo que condiciona por completo su despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención dispersa e indexador, gated-residual streams, tabla hasheada de n-gramas y drafter MTP |
| Parametros totales | 828.760.723 (según safetensors del repo del paquete); el modelo base se denomina 35B-A3B (35B totales, 3B activos, según nomenclatura) |
| Parametros activos | A3B en la nomenclatura del modelo base; no disponible el desglose exacto en la información proporcionada |
| Longitud de contexto | No disponible de forma explícita; la atención dispersa limita cada token a leer como máximo 2.048 tokens previos |
| Tipos de cuantizacion | QVB8 con tau = 0.001, anchura de bits por fila, media de 8,68 bits por peso en los tensores comprimidos |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | QVB8 (safetensors para los tensores mantenidos exactos en bf16) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es una arquitectura MoE con componentes novedosos: atención dispersa con indexador que restringe la lectura a un máximo de 2.048 tokens pasados por token, cuatro flujos de residuo con compuertas, una tabla hasheada de n-gramas de 20.000 millones de pesos (una tabla empaquetada, un gather por token) y un drafter MTP (multi-token prediction) incluido en el checkpoint. El paquete conserva en bf16 exacto los routers del MoE, los pesos de las gated-residual, las proyecciones `in_proj_a` / `in_proj_b` de la atención lineal, las normas, las compuertas y la torre de visión.

El proceso de compresión QVB8 empaqueta cada matriz de pesos con una anchura de bits por fila y verifica tras el empaquetado el error máximo entre el valor restaurado y el peso bf16 original, registrándolo por tensor en `manifest.json` (`max_err`). Ningún tensor supera tau = 0.001. Se comprimen 21.435 tensores, incluidos los 20.992 matrices de expertos y los 128 fragmentos de la tabla de n-gramas. El empaquetado no usa datos de calibración: depende únicamente de los pesos. No se dispone de información sobre el dataset de entrenamiento del modelo base, el número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y matemáticas: capacidad esperada por el tamaño del modelo base, aunque no se aportan benchmarks en la información disponible.
- Generación de código: no confirmada explícitamente en la información proporcionada.
- Visión: la torre de visión se almacena exacta en bf16 y la entrada de imagen funciona con `--vision on` en el motor v1.5.1.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles; los idiomas no están declarados en el repo.
- Decodificación especulativa mediante el drafter MTP incluido en el paquete, con aproximadamente un 90 % de primeros borradores aceptados.
- Tabla de n-gramas hasheada que puede residir en RAM del host con `QV_NGRAM_DEVICE=cpu`.

## Casos de uso

- Despliegue en hardware de una sola tarjeta: el paquete de 62,5 GB permite ejecutar el modelo en una GPU de unos 64 GB (por ejemplo, una DGX Spark GB10) sin necesidad del checkpoint bf16 de 113,6 GB, lo que reduce el coste de infraestructura.
- Inferencia con memoria limitada: con `QV_NGRAM_DEVICE=cpu`, la tabla de n-gramas de 20.000 millones de pesos pasa a RAM del host y el modelo cabe en unos 32 GB de VRAM, habilitando tarjetas de gama alta de consumo o profesionales.
- Servicio de chat conversacional: el motor reporta 31-38 tok/s en una petición con 3 borradores MTP y 15-20 tok/s por petición con dos concurrentes, suficiente para asistentes interactivos de baja concurrencia.
- Procesamiento por lotes con prefill rápido: el prefill de aproximadamente 1.200 tok/s permite ingerir documentos largos antes de generar respuestas, útil en resumen y extracción de información.
- Aplicaciones multimodales ligeras: con `--vision on` se puede pasar imagen al modelo, adecuado para descripción de imágenes o preguntas sobre capturas, siempre que el caso tolere la fidelidad reducida frente al original.
- Investigación en compresión de modelos: el paquete sirve como referencia reproducible de compresión con cota L-infinito certificada, con `max_err` por tensor auditable en `manifest.json`.
- Evaluación de motores de inferencia alternativos: útil para comparar la fidelidad (KL 0,080, acuerdo top-1 del 90,8 % frente a la referencia bf16 en GPU) con otras estrategias de cuantización.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Fidelidad vs original bf16 (referencia `transformers` en GPU, texto de 3.232 tokens) | KL 0,080; acuerdo top-1 90,8 % |
| Misma referencia CPU vs GPU (solo redondeo bf16) | KL 0,070; top-1 91,6 % |
| Una petición, MTP 3 borradores | 31-38 tok/s |
| Dos peticiones simultáneas | 15-20 tok/s cada una |
| Prefill | ~1.200 tok/s |
| Tabla de n-gramas en RAM del host | 30,7 GB en la tarjeta, ~36 tok/s |
| Primeros borradores MTP aceptados | ~90 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: unos 64 GB para el paquete completo en la GPU; unos 32 GB con `QV_NGRAM_DEVICE=cpu` (tabla de n-gramas en RAM del host, que consume 30,7 GB en la tarjeta en el modo por defecto).
- GPU recomendadas: DGX Spark (GB10) es la plataforma medida; se requieren tarjetas con al menos 64 GB de VRAM (A100 80 GB, H100, etc.) o de unos 32 GB en modo CPU-offload de la tabla de n-gramas.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en tarjetas de 16 GB; el modo con tabla en RAM requiere unos 32 GB, fuera del alcance de la mayoría de GPU de consumo actuales.
- Opciones de despliegue: exclusivamente el motor QVB8 v1.5.1 o posterior (repositorio GitHub del autor); no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Paralelismo: tensor parallel (`QV_TP_DEVICES=cuda:0,cuda:1`) y layer split (`--pipeline cuda:0,cuda:1`) están implementados en el motor, pero solo se han probado en simulación, no en dos tarjetas reales.
- Caché KV: `--kv-cache qvb8` activado por defecto en el script de servidor.
- Latencia y throughput: ver tabla de benchmarks (31-38 tok/s en una petición, 15-20 tok/s con dos concurrentes, ~1.200 tok/s de prefill).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Despliegue |
|---|---|---|---|---|---|
| Qwen4-35B-A3B_qvb8_1e-3 (este paquete) | 35B-A3B (base) | Atención dispersa, máx. 2.048 tokens previos por token | QVB8, 62,5 GB | Apache 2.0 | Solo motor QVB8 v1.5.1+ |
| Qwen/Qwen4-35B-A3B (original bf16) | 35B-A3B | No disponible | Safetensors bf16, 113,6 GB | Apache 2.0 | `transformers`, vLLM, TGI, etc. |
| Otras cuantizaciones del mismo modelo base | 35B-A3B | No disponible | GGUF, AWQ, GPTQ (no confirmadas) | Apache 2.0 | llama.cpp, vLLM, etc. |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Dependencia total del motor QVB8: el paquete no carga en `transformers` ni en otros motores; requiere la versión v1.5.1 o posterior del motor, lo que limita la portabilidad y ata el despliegue al proyecto de un único autor.
- La cota L-infinito cubre solo los pesos almacenados, no garantiza que las respuestas sean idénticas a las del original ni correctas; diferencias de motor, tamaño de lote u orden de operaciones en coma flotante producen salidas distintas.
- El modelo es sensible al redondeo bf16: dos ejecuciones bf16 correctas ya difieren en KL 0,070, y el paquete añade aproximadamente 0,01 adicional (KL 0,080, top-1 90,8 %).
- Riesgo de alucinación: no evaluado en la información disponible; aplicable el riesgo habitual de los modelos generativos.
- Sesgos conocidos: no documentados en la información proporcionada.
- Idiomas soportados: no declarados en el repo; no se puede confirmar cobertura multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y del motor QVB8 por separado.
- Paralelismo multi-GPU no validado en hardware real (solo simulación); no recomendable para producción multi-tarjeta sin pruebas propias.
- Repo con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria ni histórico de uso.
- El tamaño real de parámetros reportado por safetensors (828.760.723) no coincide con la nomenclatura 35B-A3B del modelo base; conviene auditar el contenido del repo antes de asumir capacidades.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/addiesam/Qwen4-35B-A3B_qvb8_1e-3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor QVB8 (GitHub): https://github.com/addiesam/qvb8
- Release v1.5.1 del motor: https://github.com/addiesam/qvb8/releases/tag/v1.5.1
