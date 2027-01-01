# IteraCompute/Uni-Merge-Qwen3.5-2B-DomainMix-16in1-MXFP4

## Resumen

Uni-Merge-Qwen3.5-2B-DomainMix-16in1-MXFP4 es una cuantización en formato MXFP4 (`compressed-tensors`) del checkpoint multimodal inclusionAI/Uni-Merge-Qwen3.5-2B-DomainMix-16in1, publicada por IteraCompute. El modelo base es un `Qwen3_5ForConditionalGeneration` de aproximadamente 2B de parámetros que fusiona 16 expertos especializados por dominio e incluye codificador visual y cabeza MTP especulativa. Esta edición reduce el peso de los pesos de 4,24 GiB a 2,36 GiB (-44,3%) pasando 150 matrices lineales a MXFP4 (E2M1, grupo 32, escala de exponente E8M0) y manteniendo en BF16/FP32 los módulos sensibles (encoder visual, MTP, puertas DeltaNet, embeddings y normas).

El objetivo declarado es desplegar un modelo multimodal de 2B en una única GPU de borde o portátil de 2-4 GB, usando el formato estándar `compressed-tensors` compatible con vLLM (W4A4 en Blackwell, W4A16 Marlin en Ampere/Hopper y ROCm en AMD). La licencia heredada es Apache-2.0. No se declaran resultados de benchmarks a nivel de tarea; la validación publicada se limita a la reconstrucción de pesos (SQNR medio de 18,873 dB) y a comprobaciones de integridad estructural.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal `Qwen3_5ForConditionalGeneration` con DeltaNet gates, encoder visual y cabeza MTP especulativa (mecla de 16 expertos por dominio) |
| Parametros totales | 2B (según el nombre del checkpoint); recuento no verificado |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 16 384 tokens (valor usado en el ejemplo de despliegue con vLLM); no confirmado como máximo oficial |
| Tipos de cuantizacion | MXFP4 (OCP MXFP4, E2M1, group size 32, escala E8M0); 150 matrices lineales cuantizadas, resto en BF16/FP32 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`compressed-tensors`), 1 shard, 2,36 GiB |

## Arquitectura y entrenamiento

El checkpoint base es un modelo multimodal de 2B de la familia Qwen3.5 con arquitectura condicional (`Qwen3_5ForConditionalGeneration`) que incorpora encoder visual, puertas DeltaNet (in_proj_a/b, conv1d, A_log), embeddings y una cabeza MTP (multi-token prediction) para decodificación especulativa. El nombre indica una fusión (model merging) de 16 especialistas de dominio en un único checkpoint.

IteraCompute no ha reentrenado el modelo: ha aplicado una cuantización weight-only MXFP4 con `compressed-tensors`, protegiendo en BF16/FP32 1,68 GiB de módulos sensibles (encoder visual, MTP, puertas DeltaNet, embeddings y normas) y cuantizando solo las 150 matrices lineales (0,68 GiB empaquetados). La reconstrucción de pesos sobre 782 tensores frente a la revisión `783a2e09` da una SQNR media de 18,873 dB (mínima 17,61 dB, RMSE equivalente del 11,38%). No se publican detalles sobre la composición del dataset ni sobre procesos de RLHF/DPO del modelo original en la información disponible.

## Capacidades

- Generación de texto e imagen-a-texto (pipeline `image-text-to-text`), con soporte multimodal de entrada.
- Razonamiento multi-turno y conversacional.
- Cabeza MTP para decodificación especulativa (aceleración de inferencia).
- Capacidades multilingües en inglés y chino.
- Compatible con funciones de cuantización MXFP4 vía `compressed-tensors` y vLLM.
- No se documentan capacidades específicas de tool calling, function calling, agentes o audio en la información disponible.

## Casos de uso

- Atención al cliente multimodal en inglés o chino: el modelo acepta imágenes y texto con ventana de hasta 16 384 tokens, adecuado para conversaciones con historial largo en un portátil con 2-4 GB de VRAM.
- Asistentes de escritorio (IteraBot Desktop): al ocupar 2,36 GiB, cabe en GPUs de borde integradas sin necesidad de servidor dedicado.
- Automatización de soporte visual en producción ligera: descripción de capturas, clasificación de imágenes de entrada y respuestas conversacionales integradas en aplicaciones de cliente.
- Despliegue en edge AI y dispositivos con restricciones de memoria: disponibles vLLM con backend MXFP4 (Blackwell W4A4, Ampere/Hopper Marlin, ROCm AMD).
- Prototipado rápido de pipelines multimodal: la reducción del 44,3% del peso facilita cargar y experimentar con el modelo en notebooks y contenedores de bajo coste.
- Investigación sobre cuantización MXFP4: referencia práctica para evaluar calidad de reconstrucción SQNR frente a BF16 empleando `compressed-tensors`.
- Evaluación de destilación de 16 dominios en un solo 2B: útil para comparar comportamiento por dominio en tareas internas antes de escalar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La `model-index` del autor está vacía y la model card declara explícitamente que no se reclama ninguna métrica de precisión a nivel de tarea más allá de la SQNR de reconstrucción de pesos (media 18,873 dB, mínima 17,61 dB, RMSE 11,38% sobre 782 tensores).

## Requisitos de hardware

- VRAM mínima: aproximadamente 2,36 GiB de pesos más activaciones; objetivo declarado de 1 GPU de 2-4 GB (edge GPU o portátil).
- GPU objetivo: GPUs de borde y portátiles de 2-4 GB, además de Ampere/Hopper con Marlin, Blackwell con W4A4 nativo y AMD ROCm.
- Comportamiento en GPU de consumo: sí cabe en tarjetas de consumo con 4 GB o más; no se especifica configuración concreta.
- Opciones de despliegue: `vllm>=0.8.5` con `transformers>=4.53.0` y `compressed-tensors`; ejemplo oficial en vLLM con `--dtype bfloat16 --max-model-len 16384 --gpu-memory-utilization 0.90`. No se documentan soporte oficial en llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Repo: 1 shard, 2,5 GB en disco.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| IteraCompute/Uni-Merge-Qwen3.5-2B-DomainMix-16in1-MXFP4 | 2B | 16 384 (según uso en vLLM) | MXFP4 (compressed-tensors) | Apache-2.0 | 2,36 GiB, multimodal y MTP |
| IteraCompute/Uni-Merge-Qwen3.5-2B-DomainMix-16in1-NVFP4 | 2B | no disponible | NVFP4 | Apache-2.0 | Edición NVFP4 del mismo modelo base |
| inclusionAI/Uni-Merge-Qwen3.5-2B-DomainMix-16in1 | 2B | no disponible | BF16 | Apache-2.0 | Modelo base sin cuantizar, 4,24 GiB |

No se han encontrado otras alternativas publicadas comparables en la información disponible.

## Limitaciones y advertencias

- No hay evaluación de precisión en tareas downstream: la validación se limita a SQNR de reconstrucción de pesos y comprobaciones de integridad; hay que evaluar el modelo en el dominio propio antes de producción.
- La cuantización MXFP4 introduce pérdida de calidad (RMSE 11,38% en pesos); la SQNR media es 18,873 dB, por lo que conviene validar tareas sensibles.
- Idioma limitado a inglés y chino según la model card; no hay soporte declarado de castellano.
- No se documentan capacidades de tool calling ni de agentes.
- Sesgos y riesgos de alucinación: no se especifican en la información proporcionada, pero aplican los correspondientes a un modelo de 2B multimodal sin benchmarking público.
- Licencia Apache-2.0 permite uso comercial; verificar compatibilidad con el modelo base upstream.
- Creado en 2027-01-01, sin descargas ni likes: disponibilidad y soporte a largo plazo sin verificar.
- Requiere versiones de `vllm`, `transformers` y `compressed-tensors` específicas; entornos anteriores no son compatibles.
- El contexto de 16 384 tokens solo aparece en el ejemplo de despliegue; confirmar en tests antes de asumir el máximo.

## Enlaces

- [Hugging Face: IteraCompute/Uni-Merge-Qwen3.5-2B-DomainMix-16in1-MXFP4](https://huggingface.co/IteraCompute/Uni-Merge-Qwen3.5-2B-DomainMix-16in1-MXFP4)
- [Modelo base: inclusionAI/Uni-Merge-Qwen3.5-2B-DomainMix-16in1](https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-2B-DomainMix-16in1)
- [Edición NVFP4](https://huggingface.co/IteraCompute/Uni-Merge-Qwen3.5-2B-DomainMix-16in1-NVFP4)
- [IteraCompute Hub](https://huggingface.co/IteraCompute)
- [IteraCompute colecciones FP4/FP8](https://huggingface.co/IteraCompute/collections)
- [IteraCompute API](https://iteracompute.com/models/)
- [IteraBot Desktop](https://iteracompute.com/harness/)
- [compressed-tensors (vLLM project)](https://github.com/vllm-project/compressed-tensors)
