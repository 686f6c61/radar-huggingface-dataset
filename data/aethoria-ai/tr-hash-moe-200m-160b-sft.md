# AETHORIA-AI/TR-HASH-MoE-200M-160B-SFT

## Resumen

TR-HASH MoE 200M Full SFT es un modelo de lenguaje de 201,2 millones de parametros desarrollado por AETHORIA-AI, orientado a generacion de texto en ingles y frances. Su particularidad es el mecanismo de enrutamiento: en lugar de un router aprendido, emplea tablas multi-hash deterministas que asignan cada ID de token a dos de cuatro expertos por capa, complementados por un experto compartido con activacion SwiGLU. Esta release aplica un ajuste fino supervisado de parametros completos sobre el checkpoint de refinamiento TR-HASH-MoE-200M-160B-Refinement.

El modelo parte de un entrenamiento sobre una fuente de 160.000 millones de tokens y se ha afinado con el dataset AETHORIA-AI/TR-HASH-MoE-200M-SFT-v2-300K, de aproximadamente 300.000 ejemplos conversacionales. Con 2.048 tokens de contexto y un vocabulario de 32.000 tokens, esta pensado para despliegues ligeros en CPU y entornos con recursos limitados: la exportacion ONNX INT4 ocupa solo 138 MB, lo que lo hace viable en dispositivos de borde y navegador.

La relevancia actual reside en su enfoque de enrutamiento por hash, que elimina el coste y la inestabilidad del router aprendido en modelos MoE pequenos, y en la disponibilidad de pesos en safetensors, ONNX y codigo custom para transformers. La licencia CC-BY-NC-4.0 restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con enrutamiento multi-hash determinista, top-2 de 4 expertos por capa mas experto compartido SwiGLU, atencion GQA |
| Parametros totales | 202.731.072 (201,2M) |
| Parametros activos | No disponible (top-2 de 4 expertos enrutados mas experto compartido; el autor no publica el computo activo exacto) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | INT4 (q4f16, q4), UINT8, INT8 dinamica, NF4 (bnb4), FP16, FP32 |
| Idiomas soportados | Ingles (en), frances (fr) |
| Licencia | CC-BY-NC-4.0 (no comercial) |
| Formato de pesos | safetensors (F32), ONNX (q4f16, q4, uint8, int8, quantized, bnb4, fp16, fp32) |
| Vocabulario | 32.000 tokens |
| Enrutamiento | Top-2 de 4 expertos por capa, tablas multi-hash deterministas (16 tablas enteras) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con atencion de consultas agrupadas (GQA) y capas de mezcla de expertos. Cada capa dispone de cuatro expertos enrutados y un experto compartido; el enrutamiento no se aprende mediante un router denso, sino que se resuelve con tablas multi-hash deterministas que mapean el ID de token a dos expertos. Esto reduce la varianza del enrutamiento en modelos pequenos y simplifica la exportacion a ONNX, ya que las tablas son enteros fijos. El experto compartido, con activacion SwiGLU, procesa todos los tokens y aporta capacidad de representacion comun.

El entrenamiento parte de una fuente de 160.000 millones de tokens (de ahi el sufijo 160B del checkpoint base) y culmina en un ajuste fino supervisado de parametros completos sobre 300.000 ejemplos conversacionales del dataset SFT-v2-300K. La model card no detalla la composicion del dataset de preentrenamiento ni si hubo etapas de RLHF o DPO; solo se documenta el SFT supervisado. El checkpoint evaluado corresponde a la epoca 3 nativa para PIQA y a una conversion FP16 MLX de los mismos pesos F32 para ARC y HellaSwag.

## Capacidades

- Generacion de texto conversacional en ingles y frances, con plantilla de chat (`apply_chat_template`).
- Razonamiento basico de sentido comun y continuacion causal evaluada en PIQA, ARC y HellaSwag.
- Soporte de inferencia cuantizada en CPU mediante ONNX Runtime (INT4, INT8, UINT8, NF4, FP16, FP32).
- Compatibilidad con transformers mediante codigo custom (`trust_remote_code=True`).
- Capacidad de ejecucion en navegador pendiente de verificacion (compatibilidad con Transformers.js no confirmada).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- No se documenta modo thinking, vision ni audio.
- Capacidades multilingues limitadas a en y fr.

## Casos de uso

- Asistentes conversacionales ligeros en dispositivos de borde: la exportacion ONNX INT4 de 138 MB permite ejecutar el modelo en CPU de portatiles, Raspberry Pi o moviles con ONNX Runtime, gestionando dialogos de hasta 2.048 tokens de contexto.
- Clasificacion y puntuacion de texto por verosimilitud: el modelo se evalua con log-likelihood de continuacion causal, por lo que es adecuado para tareas de eleccion multiple, filtrado de respuestas y ranking de candidatos en pipelines de evaluacion.
- Prototipado rapido de chatbots en frances e ingles: con transformers y `trust_remote_code`, un equipo puede desplegar un asistente bilingue en minutos sin infraestructura GPU.
- Educacion e investigacion sobre MoE: el enrutamiento por hash determinista lo convierte en un banco de pruebas reproducible para estudiar el comportamiento de mezclas de expertos sin la variabilidad de un router aprendido.
- Generacion de texto asistida en aplicaciones web offline: la exportacion ONNX permite servir el modelo desde el navegador o en entornos sin conectividad, con latencias de CPU aceptables para respuestas cortas.
- Filtrado y moderacion de contenido en produccion de bajo coste: su tamano permite ejecutarlo junto a otros servicios en la misma maquina, puntuando continuaciones para detectar texto anomalo o fuera de dominio.
- Investigacion academica sobre cuantizacion: la disponibilidad de siete grafos ONNX distintos (INT4, INT8, UINT8, NF4, FP16, FP32) facilita estudios comparativos de precision y rendimiento en hardware modesto.

## Benchmarks y rendimiento

| Benchmark | Split | Ejemplos | Precision | Precision normalizada por longitud | Backend |
|---|---|---:|---:|---:|---|
| PIQA | validation | 1.838 | 68,01% | 69,10% | PyTorch FP16, Triton custom |
| ARC-Easy | test | 2.376 | 57,24% | 52,86% | MLX FP16 |
| ARC-Challenge | test | 1.172 | 27,13% | 29,01% | MLX FP16 |
| ARC combinado (micro) | test | 3.548 | 47,29% | 44,98% | Derivado de ambos splits |
| HellaSwag | validation | 10.042 | 33,21% | 38,74% | MLX FP16 |

Comparativa publicada por el autor con modelos compactos:

| Modelo | Parametros | PIQA acc | ARC-Easy acc | ARC-Challenge acc | ARC combinado acc | HellaSwag acc |
|---|---:|---:|---:|---:|---:|---:|
| TR-HASH MoE 200M Full SFT | 201,2M | 68,01% | 57,24% | 27,13% | 47,29% | 33,21% |
| GPT-2 Large | 774M | — | 53,11% | 21,76% | No disponible | No disponible |

Las evaluaciones usan continuacion causal zero-shot, sin plantilla de chat y con longitud maxima de 2.048 tokens. Los informes legibles por maquina estan en `reports/sft-v2-300k/`.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en FP16 (pesos de 411 MB en ONNX FP16) y aproximadamente 140-250 MB en cuantizaciones INT4/INT8; el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; RTX 3060, RTX 4090, A100 y H100 son sobredimensionadas para este modelo, que esta optimizado para CPU.
- Cabe en GPU consumer: si, en todas las GPU modernas e incluso en iGPU y dispositivos de borde.
- Opciones de despliegue: ONNX Runtime (>= 1.31.1) con CPU execution provider, transformers con `trust_remote_code=True`, y conversion a MLX para Apple Silicon. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras concretas; las pruebas de generacion con KV cache se realizaron en Apple Silicon con el CPU execution provider de ONNX Runtime.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PIQA | ARC-Easy | ARC-Challenge | HellaSwag | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---:|---:|---|---|
| TR-HASH MoE 200M Full SFT | 201,2M | 2.048 | 68,01% | 57,24% | 27,13% | 33,21% | CC-BY-NC-4.0 | Hugging Face (safetensors, ONNX) |
| GPT-2 Large | 774M | 1.024 | No disponible | 53,11% | 21,76% | No disponible | MIT | Hugging Face, ampliamente soportado |
| GPT-2 Small | 124M | 1.024 | No disponible | No disponible | No disponible | No disponible | MIT | Hugging Face |

La comparativa publicada por el autor solo incluye GPT-2 Large. No se dispone de datos de otros modelos MoE compactos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia CC-BY-NC-4.0: prohibido el uso comercial sin autorizacion expresa del autor.
- Contexto limitado a 2.048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Solo soporta ingles y frances; el rendimiento en otros idiomas no esta documentado.
- Riesgo elevado de alucinacion y respuestas incoherentes: HellaSwag del 33,21% y ARC-Challenge del 27,13% indican capacidades de razonamiento limitadas, propias de un modelo de 200M.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor; auditar antes de usar en produccion.
- La compatibilidad con Transformers.js y las puntuaciones de benchmark en ONNX estan pendientes de verificacion segun el autor.
- El enrutamiento por hash determinista puede producir desequilibrios de carga entre expertos no documentados.
- No se documentan sesgos especificos ni evaluaciones de seguridad; el dataset SFT no esta descrito en detalle en la model card.
- El repositorio ocupa 20,1 GB, principalmente por las multiples exportaciones ONNX y los pesos F32; conviene descargar solo los ficheros necesarios.

## Enlaces

- Hugging Face: https://huggingface.co/AETHORIA-AI/TR-HASH-MoE-200M-160B-SFT
- Checkpoint base (refinamiento): https://huggingface.co/AETHORIA-AI/TR-HASH-MoE-200M-160B-Refinement
- Dataset SFT: https://huggingface.co/datasets/AETHORIA-AI/TR-HASH-MoE-200M-SFT-v2-300K
- Preprint: https://doi.org/10.21203/rs.3.rs-10788774/v1
- Framework: https://github.com/Complexity-ML/complexity-framework
- Ficheros ONNX: https://huggingface.co/AETHORIA-AI/TR-HASH-MoE-200M-160B-SFT/tree/main/onnx
- Informes de evaluacion: https://huggingface.co/AETHORIA-AI/TR-HASH-MoE-200M-160B-SFT/tree/main/reports/sft-v2-300k
