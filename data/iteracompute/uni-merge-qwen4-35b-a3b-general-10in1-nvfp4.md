# IteraCompute/Uni-Merge-Qwen4-35B-A3B-General-10in1-NVFP4

## Resumen

Uni-Merge-Qwen4-35B-A3B-General-10in1-NVFP4 es una cuantizacion de un modelo de mezcla de expertos (MoE) de tipo Qwen4 fusionado por el equipo inclusionAI y reempaquetado por IteraCompute. El modelo base es el resultado de un "merge 10 en 1" de diez variantes generalistas de Qwen4-35B-A3B, una arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos por token, orientada a tareas generalistas de texto e imagen (pipeline image-text-to-text).

La relevancia de esta publicacion radica en su estrategia de compresion: se aplica cuantizacion NVFP4 con formato `compressed-tensors` en modo W4A16 (grupo de 16) a las matrices del bloque MoE y del LLM, mientras que las tablas PLE (embedding posicional) se comprimen a FP8-E4M3. El resultado reduce el artefacto completo de 105,84 GiB a 41,93 GiB, con tan solo 22,86 GiB en pesos de GPU y 19,07 GiB en la tabla PLE fuera de las GPU, permitiendo ejecutar el modelo en una sola GPU consumer de 32 GB.

Un dato importante es que la evaluacion publicada se limita a la fidelidad de reconstruccion de pesos (SQNR medio de 20,477 dB), por lo que no hay metricas de calidad aguas abajo en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (transformer con mezcla de expertos, DeltaNet state gates, vision encoder y modulo MTP) |
| Parametros totales | 35B (segun nomenclatura del modelo base; no verificado en el repo) |
| Parametros activos | 3B (A3B, segun nomenclatura; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A16, group 16) + FP8-E4M3 para PLE; BF16 en modulos sensibles |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), 10 shards, 41,93 GiB |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Qwen4 MoE: un transformer con mezcla de expertos dispersa, gates de estado DeltaNet, un encoder visual (`model.visual.*`) y una cabeza de prediccion multi-token (`mtp.*`). El modelo proviene de la fusion ("Uni-Merge", merge 10 en 1) de diez variantes generalistas del modelo Qwen4-35B-A3B de inclusionAI, un procedimiento de model merging del que no se detallan los hiperparametros ni la composicion de los datasets en la informacion disponible.

Sobre esa base, IteraCompute aplica una cuantizacion selectiva: cuantiza a NVFP4 W4A16 20.610 matrices del LLM y del MoE (17,55 GiB empaquetados) y deja en BF16 nativo 24,39 GiB correspondientes a 333 tensores de vision, 31 de MTP, routers MoE, gates de expertos compartidos, gates DeltaNet, embeddings, `lm_head` y normalizaciones. La tabla PLE se cuantiza a FP8-E4M3 con escala escalar global (19,07 GiB). La reconstruccion de pesos presenta un SQNR medio medido de 20,477 dB (minimo 20,41 dB, RMSE equivalente del 9,47%) sobre 1.887 tensores de salida frente a la revision `9b5786bb` del modelo original.

## Capacidades

- Generacion de texto multilingue en ingles y chino.
- Comprension imagen-texto (pipeline image-text-to-text), con encoder visual preservado en BF16.
- Prediccion multi-token (MTP) para decodificacion especulativa y mayor throughput.
- Razonamiento y generacion de codigo (capacidad esperable del modelo base Qwen4 MoE, pero no validada en la publicacion).
- Routers MoE y gates DeltaNet intactos en BF16, lo que preserva la logica de enrutamiento y de estado del modelo original.
- Compatible con `compressed-tensors` y despliegue en vLLM / SGLang (segun tags del repo).
- Soporte de tool calling y agentes: no disponible en la informacion del repo.

## Casos de uso

- **Asistencia multimodal en local**: el encoder visual se conserva en BF16 y el modelo soporta input de imagen y texto, por lo que puede usarse en una estacion de trabajo con GPU de 32 GB para analisis de capturas, documentos escaneados o imagenes tecnicas sin enviar datos a la nube.
- **Generacion de codigo en produccion con vLLM**: al empaquetarse en `compressed-tensors` y declararse compatible con vLLM, encaja en pipelines de servicio OpenAI-compatible; los routers MoE en BF16 mantienen el comportamiento de enrutamiento del modelo fusionado.
- **Agentes multi-paso con MTP**: la preservacion del modulo `mtp.*` permite decodificacion especulativa, reduciendo latencia en agente conversacional de varios turnos.
- **Chat multilingue en/publicacion bilingue**: cubre ingles y chino, adecuado para productos con base de usuarios en esos dos idiomas.
- **Prototipado rapido en consumer GPU**: con 22,86 GiB de pesos en GPU (más PLE offload de 19,07 GiB) cabe en una RTX 5090 de 32 GB o en GPU de 48 GB, lo que permite pruebas locales sin cluster.
- **Evaluacion comparativa de tecnicas de cuantizacion**: al publicarse junto a una edicion MXFP4 del mismo modelo base, sirve para medir el impacto de NVFP4 vs MXFP4 en tareas aguas abajo.

## Benchmarks y rendimiento

El model-index del autor declara una lista de resultados vacia (`results: []`). No se han publicado resultados de benchmarks en la informacion disponible.

La unica metrica cuantitativa publicada es la fidelidad de reconstruccion de pesos: SQNR medio de 20,477 dB (minimo 20,41 dB, RMSE equivalente 9,47%).

## Requisitos de hardware

- **VRAM estimada**: 22,86 GiB de pesos en GPU si la tabla PLE se mantiene en host; aproximadamente 41,93 GiB si toda la tabla PLE se carga en GPU.
- **GPU recomendadas**: una RTX 5090 (32 GB) o GPU de estacion de trabajo de 48 GB; opcion adicional con 24 GB + offload de PLE a RAM de host.
- **Cabe en consumer GPU**: si, en RTX 5090 / RTX PRO de 48 GB, siempre que se permita el offload de PLE. El modelo BF16 original requeria como minimo 2 GPU de 80 GB.
- **Opciones de despliegue**: vLLM y SGLang (segun los tags del repositorio); compatibilidad con GGUF, llama.cpp u Ollama no disponible.
- **Latencia y throughput estimados**: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Uni-Merge-Qwen4-35B-A3B-General-10in1 (BF16) | 35B / 3B activos | no disponible | no disponible | Apache-2.0 | HF (inclusionAI) |
| Uni-Merge-Qwen4-35B-A3B-General-10in1-MXFP4 | 35B / 3B activos | no disponible | no disponible | Apache-2.0 | HF (IteraCompute) |
| Uni-Merge-Qwen4-35B-A3B-General-10in1-NVFP4 (este) | 35B / 3B activos | no disponible | SQNR 20,477 dB | Apache-2.0 | HF (IteraCompute) |

## Limitaciones y advertencias

- No se publican resultados de calidad aguas abajo: el SQNR de 20,48 dB mide reconstruccion de pesos, no rendimiento en razonamiento, codigo ni multimodalidad.
- La validacion de tareas recomienda verificar el modelo dentro de vLLM o SGLang antes de llevar a produccion.
- Solo se declaran ingles y chino; el rendimiento en otros idiomas es desconocido y previsiblemente espanol sera marginal.
- Tamaño del repositorio de 45 GB: requiere gestion de almacenamiento y de Shards.
- El offload de PLE (19,07 GiB fuera de GPU) introduce dependencia del ancho de banda de host y puede afectar a la latencia.
- No se ha publicado informacion sobre sesgos, alucinacion ni comportamiento en produccion; el licenciamiento Apache-2.0 permite uso comercial, pero conviene revisar la trazabilidad del merge upstream.
- La model card incluye advertencia sobre una comision del 8% en la plataforma API propia; es una nota comercial, no una restriccion de la licencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/IteraCompute/Uni-Merge-Qwen4-35B-A3B-General-10in1-NVFP4
- Modelo base: https://huggingface.co/inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1
- Edicion MXFP4: https://huggingface.co/IteraCompute/Uni-Merge-Qwen4-35B-A3B-General-10in1-MXFP4
- Documentacion de compressed-tensors: https://github.com/vllm-project/compressed-tensors
- Plataforma IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
- Ficha de IteraBot en Microsoft Store: https://apps.microsoft.com/detail/9MT45W3LQC6N
