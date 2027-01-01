# IteraCompute/Sage-NCP-Preview-9B-Agent-NVFP4

## Resumen

Sage-NCP-Preview-9B-Agent-NVFP4 es la cuantización en formato NVFP4 (mediante `compressed-tensors`) del modelo `internlm/Sage-NCP-Preview-9B-Agent`, publicada por IteraCompute. El modelo base es un modelo de lenguaje de 9.000 millones de parámetros orientado a tareas de agente, desarrollado por InternLM, con arquitectura híbrida que combina atención lineal (`A_log`, `dt_bias`, `conv1d`) con codebooks neuronales discretos (`model.codebooks.*`) y soporte para inglés y chino.

El aporte principal de esta variante es la compresión de pesos: reduce el artefacto de 16,57 GiB (BF16) a 7,39 GiB (-55,4%), con 184 matrices lineales cuantizadas a NVFP4 (W4A16, escala de grupo de 16 en FP8 E4M3 y escala global FP32) mientras mantiene 3,80 GiB de módulos sensibles en BF16/FP32 nativo: codebooks neuronales, puertas de estado de atención, embeddings, `lm_head` y capas de normalización, lo que también conserva presumiblemente las rutas de visión/audio/estado del modelo base.

Es relevante porque permite desplegar un modelo de agente de 9B en una única GPU de consumo de 8-12 GB con vLLM, y porque, según el autor, es la primera cuantización NVFP4 con `compressed-tensors` publicada para este modelo base (no existían variantes NVFP4/MXFP4/FP8 previas en Hugging Face).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con atención lineal y codebooks neuronales discretos (`SageNCPForCausalLM`, código personalizado con `trust_remote_code=True`) |
| Parámetros totales | 9B (según nombre del modelo; recuento no verificado) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens (valor usado en el ejemplo de despliegue con `--max-model-len 16384`) |
| Tipos de cuantización | NVFP4 peso-only (W4A16), E2M1 con escala de bloque FP8 E4M3 (grupo 16) y escala global FP32; 184 matrices lineales cuantizadas, módulos sensibles en BF16/FP32 |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors con `compressed-tensors` (2 shards, 7,39 GiB / 7,94 GB); requiere vLLM Marlin/Blackwell para W4A16 |

## Arquitectura y entrenamiento

El modelo base `internlm/Sage-NCP-Preview-9B-Agent` utiliza la clase `SageNCPForCausalLM` de InternLM, que combina mecanismos de atención lineal (parámetros de estado `A_log`, `dt_bias` y convolución `conv1d`) con codebooks neuronales discretos (`model.codebooks.*`). La model card menciona además módulos de visión, audio y puertas de estado, protegidos durante la cuantización en BF16/FP32 nativo, aunque no se detalla su configuración exacta. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF, DPO u otras.

La innovación de esta variante es exclusivamente de cuantización: se aplica NVFP4 de dos niveles (formato E2M1 con escala de bloque FP8 E4M3 en grupos de 16 y escala global FP32) a 184 matrices lineales (3,59 GiB empaquetados), dejando intactos 3,80 GiB de módulos críticos. El autor reporta una SQNR media de reconstrucción de pesos de 20,454 dB (mínimo 20,42 dB, equivalente a RMSE del 9,49%) medida sobre 1.329 tensores de salida frente a la revisión `95298e17` del modelo base, con verificación offline de integridad (`SHA256SUMS`, ausencia de NaN/Inf y divisibilidad de grupos). No hay datos sobre entrenamiento adicional, destilación ni ajuste posterior a la cuantización.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Orientación a tareas de agente: el nombre del modelo y las etiquetas (`agent`) indican soporte para flujos de agente y planificación, aunque la model card no detalla capacidades específicas de tool calling ni de razonamiento multi-paso.
- Posible soporte multimodal (visión y audio) inferido de la mención a módulos de visión/audio protegidos en la cuantización; no confirmado en la información disponible.
- Atención lineal para procesamiento eficiente de secuencias largas dentro de la ventana de contexto.
- No se documentan capacidades de modo "thinking", function calling explícito ni razonamiento matemático o de código en la información proporcionada.

## Casos de uso

- Asistente conversacional local en GPU de consumo: con 7,39 GiB de pesos NVFP4 y contexto de 16.384 tokens, cabe en una GPU de 8-12 GB y permite conversaciones multi-turno en inglés o chino sin depender de la nube.
- Agente de automatización de tareas: su orientación a agente y ventana de contexto permiten encadenar pasos de planificación y ejecución en flujos de trabajo locales, siempre que se valide el soporte real de tool calling en evaluación propia.
- Despliegue en servidores con vLLM: el formato `compressed-tensors` NVFP4 es compatible con vLLM ≥ 0.8.5 (W4A16 Marlin/Blackwell), lo que facilita servir múltiples peticiones concurrentes con menor huella de memoria que la versión BF16.
- Prototipado de aplicaciones en chino e inglés: cobertura bilingüe para chatbots, resúmenes y generación de contenido en entornos con recursos limitados.
- Evaluación de cuantización NVFP4 en producción: útil como referencia para medir el impacto de W4A16 en un modelo de agente de 9B antes de adoptar la técnica en otros modelos.
- Investigación sobre arquitecturas híbridas con atención lineal y codebooks: el modelo conserva sin comprimir los módulos de estado y codebooks, lo que lo hace adecuado para estudiar el comportamiento de estas arquitecturas bajo cuantización agresiva de las matrices lineales.
- Inferencia en estaciones de trabajo con una sola GPU para demostraciones y pruebas internas, gracias a la reducción del 55,4% en el tamaño de los pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El `model-index` del autor declara una entrada sin resultados (`results: []`), y la model card indica explícitamente que no se afirma ninguna precisión a nivel de tarea más allá del modelo base `internlm/Sage-NCP-Preview-9B-Agent`. El único dato cuantitativo de calidad es la SQNR de reconstrucción de pesos de 20,454 dB (mínimo 20,42 dB, RMSE equivalente del 9,49%) medida sobre 1.329 tensores.

## Requisitos de hardware

- VRAM estimada para inferencia: 7,39 GiB de pesos NVFP4 (7,94 GB), más overhead de activaciones y caché KV; el autor recomienda como objetivo mínimo una única GPU de consumo de 8-12 GB.
- GPUs recomendadas: Blackwell (por el soporte nativo de NVFP4) y GPUs con kernels Marlin para W4A16; no se especifican modelos concretos como A100, H100 o RTX 4090 en la documentación.
- GPU de consumo: cabe en GPUs de 8-12 GB según el autor, aunque no se enumeran modelos verificados.
- Opciones de despliegue: vLLM ≥ 0.8.5 con `transformers` ≥ 4.53.0 y `compressed-tensors`; ejemplo oficial con `--dtype bfloat16 --max-model-len 16384 --gpu-memory-utilization 0.90`. Requiere código de modelado del upstream (`trust_remote_code=True`). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización / formato | Licencia | Rendimiento |
|---|---|---|---|---|---|
| IteraCompute/Sage-NCP-Preview-9B-Agent-NVFP4 | 9B (no verificado) | 16.384 | NVFP4 (`compressed-tensors`), 7,39 GiB | Apache-2.0 | Sin benchmarks; SQNR de reconstrucción 20,454 dB |
| internlm/Sage-NCP-Preview-9B-Agent (base) | 9B (no verificado) | No disponible | BF16 nativo, 16,57 GiB | Apache-2.0 | Referencia upstream; sin resultados en la información disponible |
| IteraCompute/Sage-NCP-Preview-9B-Agent-MXFP4 | 9B (no verificado) | No disponible | MXFP4 | Apache-2.0 | No disponible |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- No existen benchmarks de precisión a nivel de tarea para esta variante; el autor recomienda evaluar en el hardware y la carga de trabajo objetivo antes de desplegar en producción.
- La cuantización NVFP4 es peso-only (W4A16) y puede degradar la precisión en tareas sensibles; la SQNR de 20,454 dB indica una reconstrucción con error apreciable (RMSE del 9,49%).
- Requiere código de modelado personalizado del upstream (`trust_remote_code=True`), lo que implica revisar y confiar en el código remoto antes de ejecutarlo.
- Soporte idiomático limitado a inglés y chino; no se documentan otros idiomas.
- Riesgo de alucinación y sesgos no evaluado en la información disponible; al ser un modelo de agente en vista previa ("Preview"), su fiabilidad en flujos multi-paso no está garantizada.
- Es una vista previa temprana con 0 descargas y 0 likes en Hugging Face; el ecosistema de validación comunitaria es inexistente por el momento.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los módulos con código personalizado.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos o VRAM a partir de él.
- Los servicios de pago mencionados en la model card (API de IteraCompute con recargo del 8% en la pasarela de pago) son externos al modelo y no afectan a su licencia, pero conviene tenerlos en cuenta si se evalúa esa vía.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/Sage-NCP-Preview-9B-Agent-NVFP4
- Modelo base: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Agent
- Variante MXFP4: https://huggingface.co/IteraCompute/Sage-NCP-Preview-9B-Agent-MXFP4
- Colección de IteraCompute: https://huggingface.co/IteraCompute/collections
- Perfil de IteraCompute en Hugging Face: https://huggingface.co/IteraCompute
- Repositorio de `compressed-tensors`: https://github.com/vllm-project/compressed-tensors
- Web de IteraCompute (modelos): https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
- IteraBot en Microsoft Store: https://apps.microsoft.com/detail/9MT45W3LQC6N
