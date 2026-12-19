# bannert/mammoth-1-w4a16

## Resumen

`bannert/mammoth-1-w4a16` es una cuantización W4A16 (pesos en int4, activaciones en bf16) del modelo de decisión `baselabs/mammoth-1`, un modelo de 27B parámetros post-entrenado a partir de Qwen3.5-27B. El modelo original toma un estado (texto y, opcionalmente, imágenes) junto con un conjunto de preguntas y devuelve una probabilidad calibrada para cada opción en un único prefill de prefijo compartido. La cuantización reduce el checkpoint de 50,98 GiB en BF16 a 17,33 GiB, lo que permite servirlo en una única GPU de consumo de 32 GB (RTX 5090) con vLLM v0.35.0.

El trabajo lo publica el usuario `bannert` y se apoya en `llm-compressor` 0.16.0 con PTQ sin datos de calibración y cuantización round-to-nearest (RTN), en lugar de GPTQ. El resultado es un artefacto de 1.984 tensores en formato `compressed-tensors` pack-quantized, con licencia combinada MIT y Apache-2.0.

Su relevancia radica en hacer viable en hardware de consumo un modelo de decisión de 27B con ventana de contexto de 32.768 tokens, manteniendo en BF16 las capas críticas para la calidad (cabeza de salida, embeddings, torre de visión y proyecciones del bloque Gated DeltaNet).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido derivado de Qwen3.5-27B (`Qwen3_5ForConditionalGeneration` con `modeling_overrides`; vLLM resuelve `Qwen3_5ForSlotDecision`), atención completa bidireccional por bloques + atención lineal causal (Gated DeltaNet), torre de visión de 27 bloques |
| Parametros totales | 27B (modelo base `baselabs/mammoth-1`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (configurado en el ejemplo de servicio con `--max-model-len 32768`) |
| Tipos de cuantizacion | W4A16: pesos int4 simétricos con group size 128, activaciones bf16; `pack-quantized` (compressed-tensors); RTN con observadores min-max (`memoryless_minmax`) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT (modificaciones de Baseten) y Apache-2.0 (base Qwen3.5-27B) |
| Formato de pesos | safetensors (2 shards, 17,33 GiB, 1.984 tensores) |

## Arquitectura y entrenamiento

El modelo base es un modelo de decisión de 27B parámetros post-entrenado a partir de Qwen3.5-27B. Su arquitectura combina atención completa con `block_bidirectional` y atención lineal causal (Gated DeltaNet), con `readout: slot_lm`, `head_dim: 256` y `n_slots: 256` declarados en `modeling_overrides`. La cuantización no altera la arquitectura: `config.json` conserva los campos del modelo fuente y vLLM resuelve la clase `Qwen3_5ForSlotDecision` a partir de ellos.

La cuantización se realizó con `llm-compressor` 0.16.0 mediante PTQ sin modelo ni datos de calibración, con cuantización round-to-nearest y observadores min-max (`memoryless_minmax`), group size 128 y esquema simétrico. Se descartó GPTQ porque el onloading secuencial en CPU completó 10 de 65 etapas en 104 minutos (unas 11 horas estimadas para el modelo completo), mientras que el camino sin modelo terminó en 430 segundos en CPU. Se mantuvieron en BF16 `lm_head`, `embed_tokens`, la torre de visión de 27 bloques y las proyecciones `in_proj_a`, `in_proj_b` y `conv1d` del bloque Gated DeltaNet: 784 de los 1.984 tensores (los otros 400 tensores BF16 son los `weight_scale` de las capas cuantizadas). No se han medido puntuaciones bajo GPTQ.

## Capacidades

- Clasificación de texto y decisión: devuelve una probabilidad calibrada por opción para un conjunto de preguntas dado un estado.
- Procesamiento multimodal de entrada: acepta texto y, opcionalmente, imágenes (torre de visión de 27 bloques mantenida en BF16).
- Prefill de prefijo compartido: evalúa múltiples preguntas sobre el mismo estado en una sola pasada, lo que reduce el coste frente a consultas independientes.
- Preguntas de tipo `noul`, `choice` y `score` expuestas mediante el endpoint `/v1/systemone` de System One, accesible a través de `/v1/decisions` del proveedor de decisiones de LiteLLM.
- Razonamiento multi-etapa sobre el estado proporcionado, con hasta 256 slots de lectura.
- Capacidad multilingüe limitada al inglés según la model card.
- No se documentan capacidades de tool calling, generación libre de texto ni modo de razonamiento explícito.

## Casos de uso

- Triaje automatizado de incidencias: el modelo evalúa un estado textual y responde a preguntas de activación o parada con probabilidad calibrada; en las pruebas del autor, el conjunto alemán de triaje obtuvo resultado "activate" y el Noise Gate "stop" en 1 de 1 casos largos.
- Detección de contenido sensible: en el conjunto alemán de detección de sensibilidad, el modelo activó correctamente 16 de 16 casos cortos y 1 de 1 largo en cada una de sus tres familias.
- Búsqueda de herramientas (tool-search): con 36 preguntas de predicado en una sola llamada, el modelo respondió en 5,75 s con concurrencia 1, 11,16 s con 2 y 22,32 s con 4, lo que lo hace apto para enrutar consultas hacia herramientas concretas.
- Enrutamiento de decisiones en pipelines de agentes: al devolver probabilidades calibradas por opción, puede integrarse como capa de decisión antes de invocar herramientas o acciones, con umbrales ajustables por caso.
- Evaluación de políticas y reglas de negocio: el modelo puede puntuar si un estado cumple una condición (preguntas `choice` o `score`) en lugar de generar texto libre, lo que simplifica la integración con sistemas deterministas.
- Clasificación de tickets con contexto largo: con 32.768 tokens de ventana y KV cache de 36.111 tokens en una RTX 5090, puede procesar conversaciones o documentos extensos completos en una sola petición.
- Verificación visual de estados: al conservar la torre de visión en BF16, puede responder preguntas sobre capturas o imágenes junto con el texto del estado.

## Benchmarks y rendimiento

| Conjunto | Resultado | Notas |
|---|---|---|
| JevBench público (231 ítems) | 220/231 correctos (0,952) | El más alto de las tres variantes candidatas probadas |
| Conjunto alemán held-out | 110/114 correctos | Medido con jevbench y adaptador `typesafe` |
| Triaje alemán | activate | Resultado cualitativo del autor |
| Detección de sensibilidad | activate | 16/16 cortos y 1/1 largos en cada una de tres familias |
| Noise Gate | stop en 1 corto, stop en 1/1 largo | En `noise-hold-03`, P(yes) 0,231 frente a umbral 0,511 |
| Tool-search (36 preguntas en una llamada) | 5,75 s (conc. 1), 11,16 s (conc. 2), 22,32 s (conc. 4) | El autor atribuye el límite al KV cache del 27B en la RTX 5090 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las puntuaciones bajo GPTQ no se han medido.

## Requisitos de hardware

- VRAM estimada para inferencia: checkpoint de 17,33 GiB (la carga ocupó 17,59 GiB); pico de VRAM de 28.656 MiB en una RTX 5090 con `--gpu-memory-utilization 0.92` y contexto de 32.768 tokens.
- GPU recomendadas: RTX 5090 (32 GB) como objetivo principal; cualquier GPU con al menos 32 GB de VRAM (A100 40 GB, H100 80 GB) puede servirlo con margen para mayor concurrencia o contexto.
- ¿Cabe en GPU de consumo? Sí, en RTX 5090 de 32 GB; no en GPUs de 24 GB (RTX 4090, 3090) con el contexto completo de 32.768 tokens según los datos del autor.
- Opciones de despliegue: vLLM v0.35.0 (imagen `vllm/vllm-openai:v0.35.0`, x86_64, CUDA 13.2.1) es la vía documentada y probada; el formato `compressed-tensors` pack-quantized es compatible con vLLM. No se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: 5,75 s para 36 preguntas de predicado en una llamada con concurrencia 1; 11,16 s con concurrencia 2; 22,32 s con concurrencia 4. KV cache de 36.111 tokens a 32.768 de contexto (1,10× una petición de 32.768 tokens).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bannert/mammoth-1-w4a16 | 27B (int4 pesos, bf16 activaciones) | 32.768 | W4A16 RTN | MIT + Apache-2.0 | Hugging Face, vLLM v0.35.0 |
| baselabs/mammoth-1 | 27B (BF16, 50,98 GiB) | 32.768 (según config del fuente) | BF16 | MIT + Apache-2.0 | Hugging Face |
| Qwen3.5-27B | 27B | no disponible | BF16 | Apache-2.0 | Hugging Face |

El modelo fuente `baselabs/mammoth-1` es la referencia directa: misma arquitectura y capacidades, pero con checkpoint de 50,98 GiB que no cabe en una GPU de 32 GB. Frente a Qwen3.5-27B, del que deriva, mammoth-1 está especializado como modelo de decisión con salida de probabilidades calibradas y slots de lectura, en lugar de generación libre. No se dispone de comparativas con otros modelos de decisión cuantizados en la información proporcionada.

## Limitaciones y advertencias

- Idiomas: la model card declara únicamente inglés, aunque el autor reporta evaluaciones en alemán con buenos resultados; no hay garantía de cobertura multilingüe general.
- Riesgo de alucinación: al tratarse de un modelo de decisión con salida probabilística, las probabilidades pueden estar mal calibradas fuera de la distribución de entrenamiento; el caso `noise-hold-03` (P(yes) 0,231 frente a umbral 0,511) muestra sensibilidad al umbral en casos límite.
- Cuantización RTN sin calibración: no se han medido las puntuaciones bajo GPTQ ni comparado directamente la degradación frente al modelo BF16 en todos los conjuntos; la calidad fuera de los conjuntos evaluados no está verificada.
- Restricciones de licencia: licencia combinada MIT y Apache-2.0; es necesario revisar `LICENSE` y `NOTICE` copiados del modelo fuente para obligaciones de atribución y redistribución.
- Dependencia de vLLM: el artefacto está pensado para vLLM v0.35.0 y el formato `compressed-tensors`; no se documenta funcionamiento en otros motores de inferencia.
- Artefactos no incluidos: el `serve.patch`, `engine.py`, `setup.sh`, `constraints.txt`, `assets/` y `SHA256SUMS` del publicador pertenecen a su runtime OneJev y no se incluyen en este repositorio.
- Concurrencia limitada por KV cache: en la RTX 5090 el límite de concurrencia lo marca el KV cache del modelo de 27B, no la capacidad de cómputo.
- Sesgos: no se documentan análisis de sesgos en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/bannert/mammoth-1-w4a16
- Modelo base: https://huggingface.co/baselabs/mammoth-1
- Repositorio de procedencia: `gruuna/k8s-cluster`, rutas `docs/research/sovereign-decisions-german/qualification-batched/quantize.py` y `docs/research/sovereign-decisions-german/qualification-batched/mammoth-1-w4a16/`
- Imagen de servicio: `vllm/vllm-openai:v0.35.0` (sha256 `2bc6605febd23ee04e059289f098f85346c403fb43c674df16279ed1aeb7d9ff`)
- Licencia y aviso: `LICENSE` y `NOTICE` en el repositorio de Hugging Face
