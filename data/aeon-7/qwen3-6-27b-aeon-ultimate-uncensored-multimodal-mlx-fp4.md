# AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-Multimodal-MLX-FP4

## Resumen

Qwen3.6-27B-AEON-Ultimate-Uncensored-Multimodal-MLX-FP4 es una cuantizacion mixta en formato MLX (mxfp4 + islas de 8 bits) del modelo AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-BF16, una variante "abliterated" (refusals eliminados) de la familia Qwen3.6 de 27.000 millones de parametros. El autor, AEON-7, publica esta version optimizada para Apple Silicon con el objetivo de ofrecer un modelo multimodal (texto e imagen) de gran tamano que quepa en un Mac con 24 GB de memoria unificada.

La relevancia de esta ficha radica en su enfoque de cuantizacion selectiva: el grueso del decodificador hibrido se comprime a 4 bits (mxfp4), mientras que las partes sensibles (k/v de GQA, embeddings, cabeza de salida) se mantienen en 8 bits y la dinamica de estado de Gated-DeltaNet, la torre de vision y la cabeza MTP se conservan en bf16. Incluye soporte nativo de decodificacion especulativa mediante un drafter MTP, lo que permite alcanzar 26,5 tok/s en un MacBook Pro M4 Pro (48 GB). El modelo ocupa unos 16,7 GB en disco y declara licencia Apache 2.0.

Cabe senalar que la propia model card indica que esta version ha sido superada por Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-NVFP4-MIXED, por lo que se mantiene principalmente por razones historicas y de compatibilidad con descargas existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: transformer con atencion lineal Gated-DeltaNet + SSM/Mamba, con torre de vision y cabeza MTP para decodificacion especulativa |
| Parametros totales | 27B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la etiqueta "long-context" aparece en los tags, sin cifra concreta) |
| Tipos de cuantizacion | mxfp4 (4 bits) en el grueso del decodificador, 8 bits afines en k/v de GQA, embeddings y cabeza, bf16 en Gated-DeltaNet, torre de vision y cabeza MTP |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria mlx); tamano del repo 16,7 GB |

## Arquitectura y entrenamiento

El modelo base es una variante abliterated de Qwen3.6-27B, con arquitectura hibrida que combina atencion lineal Gated-DeltaNet y componentes SSM/Mamba, ademas de una torre de vision para entrada multimodal imagen-texto. La cuantizacion MLX FP4 aplica mxfp4 al cuerpo principal del decodificador, islas de 8 bits afines a las proyecciones k/v de GQA, embeddings y cabeza de salida, y mantiene en bf16 la dinamica de estado de Gated-DeltaNet, la torre de vision y la cabeza MTP. Esta mezcla busca preservar la fidelidad en las capas mas sensibles a la cuantizacion mientras reduce el peso total a unos 16 GB en disco.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona que el proceso de abliteration (eliminacion de rechazos) se mantiene intacto en esta cuantizacion. La innovacion tecnica destacable es el soporte nativo de decodificacion especulativa mediante un drafter MTP externo (AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-MLX-MTP-Drafter), que acelera la generacion hasta 1,78x de forma sin perdida, ya que cada token especulado se verifica contra el modelo objetivo.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento y modo "thinking" (etiquetas think mencionadas en los tags de reasoning).
- Procesamiento multimodal imagen-texto: soporta entrada de imagenes mediante `image_url` en la API compatible con OpenAI o mediante `mlx_vlm.generate --image`.
- Decodificacion especulativa nativa con drafter MTP (hasta 1,78x de aceleracion sin perdida).
- Capacidad de contexto largo (etiqueta "long-context" en los tags, sin cifra concreta).
- Modelo "uncensored"/"abliterated": se han eliminado los mecanismos de rechazo del modelo base.
- No se menciona soporte explicito de tool calling, function calling ni uso como agente en la informacion disponible.

## Casos de uso

- Asistente conversacional local en Mac: el modelo cabe en 24 GB de memoria unificada y ofrece 15,2 tok/s en flujo unico (26,5 tok/s con MTP), lo que lo hace adecuado para un asistente personal en Apple Silicon sin dependencia de la nube.
- Analisis de imagenes en dispositivo: la torre de vision en bf16 permite describir, clasificar o extraer informacion de imagenes enviadas por la API compatible con OpenAI, con procesamiento completamente local.
- Prototipado de aplicaciones multimodales: los desarrolladores pueden levantar un servidor `mlx_vlm.server` compatible con `/v1/chat/completions` y probar flujos imagen-texto sin infraestructura GPU dedicada.
- Generacion de texto sin restricciones de contenido: al tratarse de una variante abliterated, es util en escenarios de investigacion sobre sesgos y seguridad, o en aplicaciones creativas donde los rechazos del modelo base resultan limitantes.
- Evaluacion de tecnicas de cuantizacion mixta: el modelo sirve como caso de estudio de cuantizacion selectiva (mxfp4 + islas de 8 bits + bf16) para investigadores que comparan fidelidad frente a compresion.
- Despliegue en entornos con privacidad estricta: al ejecutarse en local en un Mac, permite procesar texto e imagenes sin enviar datos a servicios externos.
- Aceleracion de inferencia mediante MTP: util para equipos que quieran integrar decodificacion especulativa en pipelines de generacion de texto en Apple Silicon y medir el impacto de `--draft-block-size 3`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento son de velocidad de inferencia: 15,2 tok/s en flujo unico y 26,5 tok/s con MTP self-speculation (1,78x sin perdida), medidos en un MacBook Pro M4 Pro (48 GB).

## Requisitos de hardware

- Memoria: el modelo ocupa 16,7 GB en disco y aproximadamente 17 GB de pico en memoria; requiere al menos 24 GB de memoria unificada en Apple Silicon.
- Hardware objetivo: Apple Silicon (M1 o superior); validado en MacBook Pro M4 Pro (48 GB).
- GPU dedicadas: no aplica; el formato MLX esta pensado para Apple Silicon y Metal, no para GPUs NVIDIA o AMD.
- Opciones de despliegue: `mlx-vlm` (servidor `mlx_vlm.server` compatible con OpenAI, o `mlx_vlm.generate` para generacion puntual); requiere la rama `main` de `mlx-vlm` para soporte de vision (`qwen3_5_vision`), no la version 0.6.1.
- Drafter MTP: AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-MLX-MTP-Drafter (821 MB), con `--draft-block-size 3` como valor recomendado.
- Latencia y throughput: 15,2 tok/s en flujo unico; 26,5 tok/s con MTP; la model card indica que esta version es aproximadamente 3,2x mas rapida que la variante MLX-8bit (8,2 tok/s).
- Muestreo recomendado: `temperature: 1.0`, `top_p: 0.95`, `top_k: ~64`; el servidor MLX usa decodificacion greedy por defecto, que puede entrar en bucles con prompts largos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-27B-AEON-Ultimate-Uncensored-Multimodal-MLX-FP4 (este) | 27B (no verificado) | no disponible | 15,2 tok/s (26,5 tok/s con MTP) en M4 Pro | Apache 2.0 | Hugging Face, libreria mlx |
| AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-Multimodal-MLX-8bit | 27B (no verificado) | no disponible | 8,2 tok/s | Apache 2.0 | Hugging Face, libreria mlx |
| AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-BF16 | 27B (no verificado) | no disponible | no disponible | Apache 2.0 | Hugging Face (modelo base) |
| AEON-7/Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-NVFP4-MIXED | 27B (no verificado) | no disponible | no disponible | no disponible | Hugging Face (sucesor recomendado) |

La comparativa se limita a variantes del mismo autor y familia, ya que no se dispone de datos de modelos externos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterated/uncensored: se han eliminado los mecanismos de rechazo, lo que implica mayor riesgo de generar contenido sensible o inapropiado sin filtros; no es adecuado para aplicaciones de cara al publico sin moderacion adicional.
- Solo soporta ingles (`language: en`); el rendimiento en castellano no esta garantizado.
- La cuantizacion a 4 bits puede introducir degradacion de calidad frente al BF16, aunque la model card afirma que se mantiene la coherencia y la abliteration.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad.
- El servidor MLX usa greedy por defecto, lo que puede provocar bucles en prompts largos si no se configura `temperature: 1.0`.
- Requiere `mlx-vlm` en la rama `main` para el soporte de vision; la version 0.6.1 no lo incluye.
- La model card indica que el modelo ha sido superado por Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-NVFP4-MIXED, con mejor metodologia de cuantizacion mixta (NVFP4 + FP8) y mayores capacidades.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos o VRAM a partir de el.
- No se menciona soporte de tool calling ni de agentes, por lo que su uso en pipelines de automatizacion con herramientas no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-Multimodal-MLX-FP4
- Modelo base BF16: https://huggingface.co/AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-BF16
- Variante MLX-8bit: https://huggingface.co/AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-Multimodal-MLX-8bit
- Drafter MTP: https://huggingface.co/AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-MLX-MTP-Drafter
- Sucesor recomendado: https://huggingface.co/AEON-7/Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-NVFP4-MIXED
- Repositorio del sucesor: https://github.com/AEON-7/Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Documentacion de uv: https://docs.astral.sh/uv/
- Contenedor vLLM (Spark/GB10): ghcr.io/aeon-7/aeon-vllm-ultimate:latest
- Contenedor vLLM (RTX): ghcr.io/aeon-7/aeon-vllm-ultimate-rtx:latest
