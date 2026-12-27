# DeepNarra/Hiraya

## Resumen

DeepNarra/Hiraya es un modelo de generacion de imagen a partir de texto (text-to-image) desarrollado por DeepNarra, construido sobre una arquitectura Diffusion Transformer (DiT) hibrida con formulacion de flow matching. La variante publicada corresponde al preset `starter_120m` (`hiraya_v2_hybrid_av`), con 120,33 millones de parametros densos en FP32, y se distribuye bajo licencia Apache 2.0 en formato safetensors para la libreria transformers.

El checkpoint corresponde a una instantanea de entrenamiento en `global_step=1110286` (tag `v0.4.0-stage4-s1110k`), con un learning rate de 5.0e-06 y `world_size=8`. El modelo base declarado es DeepNarra/Hiraya-1-Reasoning. La condicion textual se delega en un codificador externo, `google/flan-t5-base`, con `caption_channels=768` y un archivo `sovereign_text_encoder.safetensors`.

Es relevante ahora porque propone una arquitectura DiT "clean-room" con innovaciones poco habituales en modelos de este tamano (atencion local/global alternada, MeanFlow `dt` conditioning, proyector REPA y conexiones skip tipo U-Net), y porque su publicacion bajo Apache 2.0 facilita su uso comercial y su estudio como referencia de arquitecturas de difusion eficientes. Conviene senalar que el conector `PahamEmbeddingsConnector` (11,82M) no esta entrenado ni instanciado en este checkpoint (`paham_coupled = false`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `HirayaDiT` (`hiraya_v2_hybrid_av`, preset `starter_120m`), Diffusion Transformer con flow matching |
| Parametros totales | 120.327.664 (120,33M) densos en FP32 (~481 MB) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | No disponible (condicionamiento textual via `google/flan-t5-base`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un Diffusion Transformer hibrido con flow matching, identificado internamente como `HirayaDiT` (`hiraya_v2_hybrid_av`). Consta de 12 bloques `HirayaV2Block` con un esquema de atencion alternado: 9 capas de atencion lineal/local y 3 capas de atencion global (`global_attn_every = 4`). Las dimensiones internas son `inner_dim = 768` (12 cabezas de 64 dimensiones) y `ffn_hidden_dim = 2048` mediante `SwiGLUMixFFN`. La geometria latente usa `latent_channels = 16` y `patch_size = [1, 2, 2]` (`patch_dim = 64`).

Entre las caracteristicas arquitectonicas destacadas figuran atencion con compuerta (gated attention), value residual, conexiones skip tipo U-Net, convolucion en el MixFFN, condicionamiento MeanFlow `dt`, un proyector REPA en la capa 4 (`repa_layer_idx = 4`) y `enable_audio = false` (fase visual Stage-1). El condicionamiento textual se realiza con `google/flan-t5-base` (`caption_channels = 768`). El checkpoint proviene de `global_step=1110286`, commit `cc9c66e23e577a7bb899b3604a9c4a69c91cf59d`, tag `v0.4.0-stage4-s1110k`, rama `stage4-step1110286`, con `lr=5.0e-06`, `world_size=8` y `ema_updates=554885`. No se documentan en la informacion disponible el numero total de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO.

## Capacidades

- Generacion de imagenes a partir de descripciones textuales (pipeline `text-to-image`).
- Condicionamiento textual mediante `google/flan-t5-base` con representaciones de 768 dimensiones.
- Generacion latente con flow matching y condicionamiento temporal MeanFlow (`dt`).
- Soporte de atencion local y global combinada, orientado a eficiencia computacional y coherencia global de la imagen.
- Integracion con la libreria `transformers`.
- Capacidad de audio: desactivada en este checkpoint (`enable_audio = false`).
- Tool calling, function calling, agentes y razonamiento multi-paso: no disponibles (el modelo es generativo de imagen, no de texto conversacional).
- Capacidades multilingues: no documentadas; dependen del codificador `flan-t5-base`, que es multilingue por diseno, pero el autor no especifica idiomas soportados.

## Casos de uso

- Generacion de ilustraciones y conceptos visuales: el modelo recibe una descripcion textual y produce una imagen latente decodificada, adecuado para prototipado rapido de ideas artisticas por su tamano reducido (120M) y licencia permisiva.
- Creacion de assets para videojuegos y prototipos: al ser un modelo pequeno en FP32 (~481 MB), puede ejecutarse en hardware modesto para generar texturas, sprites o fondos de forma iterativa durante el desarrollo.
- Investigacion en arquitecturas DiT: su combinacion de atencion local/global, REPA y MeanFlow lo convierte en una referencia util para estudiar tecnicas de difusion eficiente y comparar variantes de flow matching.
- Fine-tuning sobre dominios especificos: la licencia Apache 2.0 y el tamano contenido permiten adaptar el modelo a estilos o datasets propios (por ejemplo, ilustracion tecnica o diseno de producto) con recursos de entrenamiento limitados.
- Generacion de imagenes en entornos con restricciones de privacidad: al poder desplegarse localmente con `transformers`, encaja en flujos donde no se permite enviar prompts a servicios en la nube.
- Base para experimentos de condicionamiento multimodal: el conector `PahamEmbeddingsConnector` (11,82M) esta presente pero no entrenado, lo que lo convierte en un punto de partida para investigar acoplamiento de embeddings de texto alternativos.
- Evaluacion comparativa de codificadores textuales: al condicionarse con `flan-t5-base`, permite estudiar el impacto del codificador de texto en la calidad de generacion frente a otros modelos que usan CLIP o T5-XXL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en FP32 ocupan aproximadamente 481 MB; con el codificador `flan-t5-base` y los buffers de inferencia, el consumo total es modesto (no se proporciona una cifra oficial de VRAM).
- GPU recomendadas: no disponible; el tamano del modelo sugiere que cualquier GPU consumer moderna es suficiente, pero el autor no publica recomendaciones.
- Cabe en GPU consumer: si, por el tamano de 120,33M de parametros densos; no se especifican modelos concretos.
- Opciones de despliegue: libreria `transformers` (formato safetensors). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas en la informacion disponible. Como referencia de categoria, se trata de un DiT de ~120M de parametros, un orden de magnitud menor que modelos de difusion de gran escala como SDXL o Flux, lo que lo situa en la gama de modelos ligeros para investigacion y despliegue en hardware limitado. No se dispone de datos de rendimiento para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- El conector `PahamEmbeddingsConnector` (11,82M) no esta entrenado ni instanciado en este checkpoint (`paham_coupled = false`), por lo que cualquier funcionalidad dependiente de el no esta operativa.
- La capacidad de audio esta desactivada (`enable_audio = false`, fase visual Stage-1).
- No se documentan idiomas soportados ni evaluaciones de sesgo; al depender de `flan-t5-base`, hereda los sesgos del codificador textual.
- Riesgo de alucinacion visual y de reproducir sesgos presentes en los datos de entrenamiento; no se publica informacion sobre la composicion del dataset.
- El modelo es una instantanea intermedia de entrenamiento (`global_step=1110286`), no necesariamente una version final optimizada.
- No se publican benchmarks ni evaluaciones cuantitativas de calidad, lo que dificulta validar su rendimiento en produccion.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero exige mantener avisos de licencia y atribucion.
- El tamano del repositorio (2038,8 GB) es desproporcionado respecto al tamano del modelo; conviene revisar que artefactos se descargan antes de clonar el repositorio completo.

## Enlaces

- Hugging Face: https://huggingface.co/DeepNarra/Hiraya
- Organizacion DeepNarra: https://huggingface.co/DeepNarra
- Modelo base: https://huggingface.co/DeepNarra/Hiraya-1-Reasoning
- Conector relacionado: https://huggingface.co/DeepNarra/Paham-Experimental
- Codificador textual: https://huggingface.co/google/flan-t5-base
