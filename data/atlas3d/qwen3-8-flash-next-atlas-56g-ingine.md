# Atlas3D/Qwen3.8-Flash-Next-atlas-56g-ingine

## Resumen

Qwen3.8-Flash-Next-atlas-56g-ingine es una cuantizacion mixta del modelo Qwen3.8-Flash-Next (177B) publicada por Atlas3D bajo el formato propietario `atlas-ingine`. El checkpoint original pertenece a la familia Qwen3.8 de Alibaba y se distribuye aqui como un artefacto de 87.298.195.328 parametros (88,0 GB en repositorio) pensado exclusivamente para el runtime `Atlas3DSS/atlas-ingine`, no para transformers, vLLM, llama.cpp ni sglang.

La propuesta tecnica consiste en una cuantizacion elastica por capas: las capas MoE de frontera (L0-L1 y L46-L47), los embeddings y la cabeza de salida usan NVFP4; las capas MoE centrales (L2-L45) usan el formato propietario ATLAS3; y las proyecciones densas emplean FP8. Ademas, 81 shards NVFP4 de embeddings posicionales (PLE) quedan solo en host (`28.800.161.228` B). El resultado son `55,15 GiB` (`59,22 GB`) de pesos en GPU mas `26,82 GiB` (`28,80 GB`) en RAM de host.

El modelo es relevante como experimento de compresion agresiva para servir un MoE de 177B en una unica GPU de 32 GB (Tesla V100-PCIE-32GB, `sm_70`) mediante `TieredExpertCache`. No obstante, el propio autor declara explicitamente que la calidad general, la perplexity, el comportamiento en contexto largo y la paridad frente a los pesos sin cuantizar no estan medidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Qwen3.8-Flash-Next, `model_family="qwen4exp"`), cuantizacion elastica por capas |
| Parametros totales | 87.298.195.328 |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 262.144 tokens segun referencia del autor; `--max-ctx 8192` en las pruebas; retencion no medida |
| Tipos de cuantizacion | NVFP4 (L0-L1 y L46-L47 MoE, `token_embd`, `output`, PLE host-only), ATLAS3 (L2-L45 MoE), FP8 (proyecciones densas) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (Qwen Community License 1.0) |
| Formato de pesos | safetensors (49 shards GPU + 81 shards NVFP4 PLE host-only, 130 shards totales) |
| Tamano del repositorio | 88,0 GB (`88.018.056.316` B) |
| Pesos en GPU | `55,15 GiB` / `59,22 GB` (`59.217.895.088` B) |
| Pesos en host (PLE) | `26,82 GiB` / `28,80 GB` (`28.800.161.228` B) |
| Runtime requerido | `Atlas3DSS/atlas-ingine` (rama `main`, sin pin) |
| Modelo base | Qwen/Qwen3.8-Flash-Next (via `unsloth/Qwen3.8-Flash-Next-GGUF` `UD-Q6_K_XL`, rev. `766911a6b7369840a91dbcd95f9f997acaab6cd6`) |
| Descargas en Hugging Face | 58 |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura del Qwen3.8-Flash-Next original: un transformer con mezcla de expertos (MoE) de 48 capas, con identificador de familia `qwen4exp` en el runtime. No se ha reentrenado ni afinado: se trata de una cuantizacion post-entrenamiento derivada de la version GGUF `UD-Q6_K_XL` de Unsloth, no de los pesos FP originales de Qwen. Este detalle es relevante porque el oraculo de paridad declarado es una desquantizacion FP32 de ese GGUF, no el modelo sin cuantizar.

La innovacion principal es la cuantizacion elastica por capas combinada con `TieredExpertCache`: los expertos MoE se paginan entre VRAM y RAM de host, de modo que un modelo de 177B puede ejecutarse en una V100 de 32 GB con `4,43 GiB` de cache densa y `25,28 GiB` de cache de expertos (`9.819` slots). Las capas de frontera y los embeddings usan NVFP4 para reducir el coste de memoria en los extremos de la red, mientras que las capas centrales conservan mayor precision con ATLAS3. No se documentan datos de entrenamiento, tokens vistos, composicion del dataset ni etapas de RLHF o DPO, ya que el modelo base no se ha modificado en ese aspecto.

## Capacidades

- Generacion de texto autoregresiva y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y codigo: capacidades heredadas del modelo base Qwen3.8-Flash-Next, si bien no se han medido en este checkpoint.
- Tool calling y function calling: no verificado; el autor declara explicitamente que la calidad de tool-calling no esta medida.
- Razonamiento multi-paso y uso como agente: no verificado en este checkpoint.
- Capacidades multilingues: no disponibles; el modelo base probablemente las soporta, pero no hay evaluacion en esta cuantizacion.
- Vision: excluida; el autor no incluye el `mmproj` y publica un checkpoint solo de texto.
- Modo thinking: no confirmado para este checkpoint; el modelo base de la familia Qwen3.8 podria incluirlo, pero no hay evidencia en la informacion disponible.
- Contexto largo: teoricamente hasta 262.144 tokens, aunque la retencion en contextos largos no esta medida y las pruebas se hicieron con `--max-ctx 8192`.

## Casos de uso

- Investigacion en cuantizacion extrema: el checkpoint sirve como banco de pruebas para estudiar el impacto de NVFP4, ATLAS3 y FP8 por capas en un MoE de 177B, comparando logits contra un oraculo FP32 fijado.
- Despliegue en hardware legacy: ejecutar un modelo de 177B en una unica Tesla V100-PCIE-32GB (`sm_70`) mediante `TieredExpertCache`, util en entornos con GPUs antiguas y sin acceso a A100/H100.
- Validacion de pipelines de compresion: verificar la consistencia de manifiestos (`atlas_elastic_manifest.json`, `hf_quant_config.json`, `model.safetensors.index.json`, `SHA256SUMS`) y digests de 130 shards como parte de un proceso de publicacion reproducible.
- Prototipos de inferencia con presupuesto de VRAM ajustado: servir un MoE grande con `55,15 GiB` en GPU y `26,82 GiB` en host, adecuado para experimentos donde el throughput no es critico (6,06-6,12 tok/s en decodificacion greedy caliente).
- Pruebas de paridad numerica: usar el protocolo del autor (cosine `0,97220816`, top-1 `11751 = ' Paris'`, `max_abs = 2,9486`, `rmse = 0,5951`) como referencia para validar futuras cuantizaciones o cambios en el runtime.
- Evaluacion de riesgos de cuantizacion: medir degradacion en benchmarks y contexto largo frente a los pesos sin cuantizar, tarea que el autor deja explicitamente pendiente.
- Despliegue experimental de chat de texto: `ingine-serve` devuelve respuestas validas con `finish_reason="stop"` en pruebas de humo HTTP, suficiente para demos controladas no criticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta metricas de paridad y velocidad en su hardware de prueba:

| Metrica | Valor | Condiciones |
|---|---|---|
| Cosine vs oraculo FP32 `UD-Q6_K_XL` | 0,97220816 | V100-PCIE-32GB, `sm_70`, `TieredExpertCache` |
| Top-1 token | `11751 = ' Paris'` | mismo setup |
| `max_abs` | 2,9486 | mismo setup |
| `rmse` | 0,5951 | mismo setup |
| Decodificacion greedy caliente (8 tokens) | 6,12 tok/s / 6,06 tok/s | V100, warm cache |
| Tiempo de carga | 3,10 s | V100 |
| Prefill (5 tokens) | 1,31 s | V100 |
| Prueba HTTP `ingine-serve` | "The capital of France is Paris." | `finish_reason="stop"` |

El autor advierte que estas cifras no establecen precision en benchmarks, perplexity, calidad multi-turno, tool-calling, comportamiento de seguridad ni retencion en contexto largo.

## Requisitos de hardware

- VRAM estimada: `55,15 GiB` (`59,22 GB`) para los pesos en GPU, mas KV cache y buffers del runtime. Los pesos PLE (`26,82 GiB`) residen en RAM de host.
- GPU validadas: una unica NVIDIA Tesla V100-PCIE-32GB (`sm_70`) con `TieredExpertCache`.
- GPU no validadas: SM120a Blackwell, GPUs de 80-96 GB con `AllResident`, SM86/SM89/SM90, y configuraciones de 24 GB con `TieredExpertCache` estan declaradas como no medidas o no soportadas.
- No cabe en GPUs de consumo tipo RTX 4090 (24 GB) en modo `AllResident`; el modo `TieredExpertCache` en 24 GB esta sin probar.
- Despliegue: exclusivamente mediante `Atlas3DSS/atlas-ingine` (`ingine-serve`). No soporta transformers, vLLM, llama.cpp ni sglang.
- Multi-GPU: `INGINE_TP_SIZE > 1` no esta medido ni soportado.
- Throughput: 6,06-6,12 tok/s en decodificacion greedy caliente sobre V100; latencia de prefill con prompts largos no medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Runtime |
|---|---|---|---|---|---|
| Atlas3D/Qwen3.8-Flash-Next-atlas-56g-ingine | 87,3B (177B base) | hasta 262.144 (no verificado) | safetensors + atlas-ingine | qwen-community-1.0 | atlas-ingine |
| Qwen/Qwen3.8-Flash-Next | no disponible | no disponible | safetensors | qwen-community-1.0 | transformers, vLLM, etc. |
| unsloth/Qwen3.8-Flash-Next-GGUF (`UD-Q6_K_XL`) | no disponible | no disponible | GGUF | qwen-community-1.0 | llama.cpp |
| Atlas3D `atlas-70g` (referencia interna) | no disponible | no disponible | atlas-ingine | qwen-community-1.0 | atlas-ingine |

No hay datos publicos de benchmarks que permitan comparar rendimiento entre estas variantes. La comparativa se limita a parametros, formato, licencia y runtime.

## Limitaciones y advertencias

- Calidad no medida: perplexity, benchmarks multi-dominio, calidad multi-turno, tool-calling y retencion en contexto largo (hasta 262.144 tokens) no se han evaluado.
- Distancia al modelo original no medida: la cuantizacion parte de un GGUF `UD-Q6_K_XL` de Unsloth, no de los pesos FP de Qwen, y el oraculo de paridad es una desquantizacion FP32 de ese mismo GGUF.
- Acoplamiento al runtime: solo funciona con `Atlas3DSS/atlas-ingine` clonado desde `main` sin pin, por lo que cambios futuros pueden romper la carga o alterar las salidas.
- Hardware muy restringido: solo validado en V100-PCIE-32GB; Blackwell SM120a, GPUs de 80-96 GB con `AllResident`, SM86/SM89/SM90 y 24 GB con `TieredExpertCache` no estan medidos.
- Sin vision: el `mmproj` esta excluido; es un checkpoint solo de texto.
- Sin soporte multi-GPU: `INGINE_TP_SIZE > 1` no esta soportado.
- Riesgo de alucinacion y sesgos: no evaluados en esta cuantizacion; deben asumirse los del modelo base, agravados potencialmente por la compresion NVFP4/ATLAS3.
- Licencia: Qwen Community License 1.0 con posibles restricciones para uso comercial; revisar `LICENSE` antes de desplegar en produccion.
- Throughput bajo: 6 tok/s en V100 lo hace inadecuado para servicios interactivos de alta concurrencia.
- Trazas de evaluacion no incluidas: el repositorio no incluye las trazas crudas de las pruebas de paridad.
- El autor declara `certifies_zero_unknowns: false`; no hay certificacion de ausencia de incognitas.

## Enlaces

- Hugging Face: https://huggingface.co/Atlas3D/Qwen3.8-Flash-Next-atlas-56g-ingine
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- GGUF de origen: https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF (revision `766911a6b7369840a91dbcd95f9f997acaab6cd6`)
- Runtime: https://github.com/Atlas3DSS/atlas-ingine (rama `main`, sin pin)
- Licencia: `LICENSE` en el repositorio de Hugging Face (Qwen Community License 1.0)
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
