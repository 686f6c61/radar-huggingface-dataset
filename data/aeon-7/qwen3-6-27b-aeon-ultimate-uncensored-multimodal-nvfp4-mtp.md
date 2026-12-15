# AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-Multimodal-NVFP4-MTP

## Resumen

Qwen3.6-27B-AEON-Ultimate-Uncensored-Multimodal-NVFP4-MTP es una cuantizacion NVFP4 (FP4 de 4 bits) del modelo base AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-BF16, una variante "abliterated" (sin rechazo) de la familia Qwen3.6 de 27.000 millones de parametros. Lo publica el usuario AEON-7 en Hugging Face bajo licencia Apache 2.0, con un pipeline declarado de text-generation y soporte multimodal image-text-to-text. El modelo combina una pila hibrida de atencion y Gated DeltaNet (Mamba) con una cabeza nativa de Multi-Token Prediction (MTP) para decodificacion especulativa, y esta empaquetado en formato NVFP4 (modelopt) pensado para GPUs Blackwell (sm_100/sm_120) como B100, B200, RTX Pro 6000 o DGX Spark (GB10).

La relevancia actual del modelo radica en su enfoque de despliegue: cuantizacion de 4 bits en FP4 con KV cache en FP8, decodificacion especulativa mediante MTP nativo o un drafter DFlash externo, y una imagen de contenedor vLLM especifica (`ghcr.io/aeon-7/aeon-vllm-ultimate`) con recetas de produccion. El autor indica que esta ficha queda superseded por una release posterior (Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-NVFP4-MIXED), por lo que se mantiene principalmente por historial y descargas existentes. El repositorio ocupa 28,6 GB y acumula 153.695 descargas y 38 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion + Gated DeltaNet (Mamba), cabeza MTP nativa (`qwen3_5_mtp`) |
| Parametros totales | 27B (segun denominacion del modelo; recuento no verificado) |
| Parametros activos | No disponible (no se declara MoE) |
| Longitud de contexto | Hasta 229.376 tokens en la receta vLLM del autor (`--max-model-len 229376`) |
| Tipos de cuantizacion | NVFP4 (FP4 de 4 bits, formato modelopt); KV cache FP8 (`fp8_e4m3`) en la receta recomendada |
| Idiomas soportados | Ingles (en), chino (zh), multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato modelopt NVFP4) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion NVFP4 del checkpoint BF16 `AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-BF16`, que a su vez deriva de la familia Qwen3.6. La arquitectura es hibrida: combina capas de atencion con capas Gated DeltaNet (linea Mamba), lo que reduce el coste de contexto largo frente a un transformer puramente atencional. Sobre esa pila se injerta una cabeza nativa de Multi-Token Prediction (`qwen3_5_mtp`) que permite decodificacion especulativa sin drafter externo, aunque el autor recomienda en DGX Spark usar un drafter DFlash de z-lab (`z-lab/Qwen3.6-27B-DFlash`) por rendimiento.

El pipeline de cuantizacion (modelopt + injerto de cabeza MTP) se atribuye explicitamente a la receta validada de sakamakismile en su serie Qwen3.6-27B-NVFP4-MTP, adaptada aqui a los pesos "abliterated" de AEON-Ultimate. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. El caracter "uncensored"/"abliterated" implica que se ha eliminado o reducido el comportamiento de rechazo respecto al modelo base, pero no se documenta el metodo exacto de ablacion.

## Capacidades

- Generacion de texto conversacional y razonamiento (etiquetas think, con `--reasoning-parser qwen3` en vLLM).
- Generacion de codigo y soporte de tool calling / function calling (`--tool-call-parser qwen3_coder`, `--enable-auto-tool-choice`).
- Capacidades multimodales de vision: pipeline image-text-to-text, con `--mm-encoder-tp-mode data` en la receta vLLM.
- Decodificacion especulativa mediante MTP nativo (`qwen3_5_mtp`) o drafter DFlash externo.
- Capacidades multilingues declaradas: ingles, chino y multilingue.
- Comportamiento sin rechazo (refusal-removed) por ablacion de los pesos base.
- Soporte de agentes y razonamiento multi-paso mediante tool calling y modo de razonamiento.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (hasta 229.376 tokens en la receta vLLM) gracias a la pila hibrida Gated DeltaNet + atencion, que reduce el coste de memoria frente a atencion completa.
- Generacion de codigo en produccion: soporta tool calling con parser `qwen3_coder` y modo de razonamiento, integrable en pipelines de CI/CD o asistentes de IDE mediante la API compatible de vLLM.
- Analisis de documentos e imagenes: el pipeline image-text-to-text permite extraer informacion de capturas, diagramas o documentos escaneados y responder preguntas sobre ellos.
- Agentes autonomos multi-paso: la combinacion de tool calling, razonamiento y contexto largo lo hace adecuado para agentes que encadenan llamadas a herramientas y mantienen estado durante tareas largas.
- Despliegue en estaciones Blackwell de un solo nodo: pensado para DGX Spark (GB10) o RTX Pro 6000 con VRAM dedicada, sirviendo como "daily-driver" con DFlash drafter a velocidad comparable a la variante -MTP-XS pero con mayor calidad.
- Evaluacion de modelos sin censura: util para investigacion sobre comportamiento de modelos abliterated, sesgos y refusal, comparando contra el base Qwen3.6 sin ablacion.
- Servicio de inferencia de alta concurrencia: la receta con `--max-num-seqs 16`, chunked prefill y prefix caching esta orientada a cargas concurrentes (el autor reporta ~84 tok/s agregados con concurrencia x4 en la variante -MTP-XS).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor cita numeros de rendimiento de la variante hermana `-MTP-XS` (pico ~45 tok/s en matematicas/codigo, media global 34,7 tok/s, ~84 tok/s agregados con concurrencia x4 en DGX Spark con greedy y n_spec=15), pero no se proporcionan resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) para este modelo concreto.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 28,6 GB en disco; en NVFP4 de 4 bits los pesos ocupan del orden de 14-16 GB, mas KV cache en FP8. El autor configura `--gpu-memory-utilization 0.60` en DGX Spark (memoria unificada GB10), lo que sugiere un presupuesto de memoria de alrededor de 70-80 GB en ese nodo.
- GPUs recomendadas: Blackwell con VRAM dedicada (RTX Pro 6000, B100, B200, sm_100/sm_120) para MTP nativo; DGX Spark / GB10 para el despliegue diario con drafter DFlash.
- GPU de consumo: no se declara compatibilidad con GPUs consumer (RTX 4090, etc.); el formato NVFP4 y los tags apuntan a Blackwell, por lo que no se puede confirmar que quepa en consumer GPU.
- Opciones de despliegue: vLLM 0.24.0 mediante la imagen `ghcr.io/aeon-7/aeon-vllm-ultimate:latest` (Spark/GB10) o `ghcr.io/aeon-7/aeon-vllm-ultimate-rtx:latest` (RTX discreta), con `--quantization modelopt`, KV cache FP8 y backend TRITON_ATTN. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se reportan cifras especificas para este modelo; se remite a los numeros de la variante -MTP-XS citados arriba.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-Multimodal-NVFP4-MTP (este) | 27B | hasta 229.376 tokens (receta vLLM) | NVFP4 + KV FP8 | Apache 2.0 | Multimodal, MTP nativo, abliterated |
| AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-Multimodal-NVFP4-MTP-XS | 27B (variante) | no disponible | NVFP4 | Apache 2.0 | Hermano menor, benchmarkeado; velocidad similar, menor calidad |
| sakamakismile/Qwen3.6-27B-Text-NVFP4-MTP | 27B | no disponible | NVFP4 | no disponible | Receta original de cuantizacion + MTP, base sin abliterar |
| AEON-7/Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-NVFP4-MIXED | 27B | no disponible | NVFP4 + FP8 mixto | no disponible | Release posterior recomendada por el autor |

## Limitaciones y advertencias

- Modelo abliterated/uncensored: se ha eliminado el comportamiento de rechazo, lo que aumenta el riesgo de generar contenido danino, sesgado o inapropiado sin filtros; requiere moderacion externa en produccion.
- Riesgo de alucinacion estandar de los LLM; no se documentan evaluaciones de fidelidad.
- La model card indica que este modelo queda superseded por Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-NVFP4-MIXED; el autor recomienda migrar para nuevo trabajo.
- Compatibilidad de hardware restringida: el formato NVFP4 y los tags apuntan a Blackwell (sm_100/sm_120); no se confirma soporte en GPUs consumer ni en arquitecturas anteriores.
- Idiomas: solo se declaran ingles, chino y multilingue generico; no hay evaluacion especifica para castellano.
- El recuento de parametros de 27B no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- La licencia Apache 2.0 permite uso comercial, pero el caracter uncensored puede incumplir politicas de plataformas o requisitos regulatorios segun el caso de uso.
- Dependencia de imagenes de contenedor y recetas especificas del autor (vLLM 0.24.0 con parches sm_121a); el soporte fuera de ese ecosistema no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-Multimodal-NVFP4-MTP
- Modelo base BF16: https://huggingface.co/AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-BF16
- Variante hermana -MTP-XS: https://huggingface.co/AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-Multimodal-NVFP4-MTP-XS
- Release posterior recomendada: https://huggingface.co/AEON-7/Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-NVFP4-MIXED
- Repositorio de despliegue y benchmarks: https://github.com/AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-DFlash
- Repositorio de recetas Qwen3.8: https://github.com/AEON-7/Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED
- Contenedor vLLM Ultimate: https://github.com/AEON-7/vllm-ultimate-dgx-spark
- Receta original de cuantizacion (sakamakismile): https://huggingface.co/sakamakismile/Qwen3.6-27B-Text-NVFP4-MTP
- Drafter DFlash: https://huggingface.co/z-lab/Qwen3.6-27B-DFlash
