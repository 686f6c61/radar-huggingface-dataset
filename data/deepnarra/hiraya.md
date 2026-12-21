# DeepNarra/Hiraya

## Resumen

DeepNarra/Hiraya es un modelo de generacion de imagenes a partir de texto (text-to-image) desarrollado por DeepNarra. Se trata de un Diffusion Transformer (DiT) hibrido con formulacion de flow-matching, identificado internamente como `hiraya_v2_hybrid_av` en el preset `starter_120m`, con 120,33 millones de parametros densos en FP32. El checkpoint corresponde a un snapshot en `global_step=909036` y se distribuye en formato safetensors bajo licencia Apache 2.0.

El modelo emplea una arquitectura `HirayaDiT` de 12 bloques con un esquema de atencion mixto (9 capas de atencion local/lineal y 3 de atencion global, con `global_attn_every = 4`), dimension interna de 768 y un FFN SwiGLU de 2048. El condicionamiento textual se realiza mediante `google/flan-t5-base` con `caption_channels = 768`. Incorpora caracteristicas tecnicas como atencion con gating, value residual, conexiones skip tipo U-Net, MixFFN convolucional, condicionamiento MeanFlow `dt` y un proyector REPA en la capa 4.

Su relevancia actual radica en ser un modelo pequeno (120M) de codigo abierto para generacion de imagenes con una arquitectura experimental que combina flow-matching, atencion hibrida y proyecciones REPA, lo que lo hace interesante para investigacion en modelos de difusion eficientes y para despliegue en entornos con recursos limitados. El modelo base declarado es `DeepNarra/Hiraya-1-Reasoning`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HirayaDiT (`hiraya_v2_hybrid_av`, preset `starter_120m`), Diffusion Transformer con flow-matching |
| Parametros totales | 120.327.664 (120,33M) densos FP32 (~481 MB) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en FP32 safetensors) |
| Idiomas soportados | No disponible (condicionamiento textual via `google/flan-t5-base`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un Diffusion Transformer hibrido con flow-matching. Consta de 12 bloques `HirayaV2Block` con un patron de atencion mixto: 9 capas de atencion local/lineal y 3 capas de atencion global, aplicadas cada 4 capas (`global_attn_every = 4`). La dimension interna es `inner_dim = 768`, con 12 cabezas de atencion de 64 dimensiones cada una, y un FFN de tipo `SwiGLUMixFFN` con `ffn_hidden_dim = 2048`. La geometria latente usa `latent_channels = 16` y `patch_size = [1, 2, 2]`, lo que da un `patch_dim = 64`.

Entre las innovaciones tecnicas destacan: atencion con gating, value residual, conexiones skip tipo U-Net, MixFFN convolucional, condicionamiento MeanFlow mediante `dt`, y un proyector REPA ubicado en la capa 4 (`repa_layer_idx = 4`). El condicionamiento textual proviene de `google/flan-t5-base` (pesos en `sovereign_text_encoder.safetensors`, `caption_channels = 768`). El componente de audio esta desactivado (`enable_audio = false`, fase Stage-1 visual). El conector `PahamEmbeddingsConnector` (11,82M parametros) esta presente pero sin entrenar ni instanciar en este checkpoint (`paham_coupled = false`). No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de imagenes a partir de texto (pipeline `text-to-image`).
- Condicionamiento textual mediante codificador `google/flan-t5-base`.
- Arquitectura de difusion con flow-matching y condicionamiento MeanFlow `dt`.
- Proyector REPA para representaciones alineadas en la capa 4.
- Atencion hibrida local/global para modelar dependencias de corto y largo alcance.
- No se ha confirmado soporte de tool calling, agentes, vision, audio ni capacidades multilingues explicitas (el campo de idiomas figura como no disponible).
- El componente de audio esta desactivado en este checkpoint.

## Casos de uso

- Investigacion en modelos de difusion eficientes: el modelo, con solo 120,33M de parametros, sirve como banco de pruebas para estudiar el efecto de atencion hibrida (local/global) y flow-matching en generacion de imagenes sin requerir grandes recursos de computo.
- Generacion de imagenes en entornos con recursos limitados: su tamano reducido (~481 MB en FP32) permite ejecutar inferencia en GPUs de consumo, lo que lo hace adecuado para prototipado rapido y demostraciones.
- Experimentacion con proyecciones REPA: el proyector REPA en la capa 4 permite investigar tecnicas de representacion alineada en modelos de difusion.
- Fine-tuning y destilacion: al ser un modelo pequeno y con licencia Apache 2.0, puede usarse como base para ajuste fino en dominios especificos o como estudiante en procesos de destilacion.
- Evaluacion comparativa de arquitecturas DiT: util para comparar variantes de atencion (lineal frente a global) y conexiones U-Net en tareas text-to-image.
- Desarrollo de pipelines de generacion condicionada: el condicionamiento via flan-t5-base permite integrar el modelo en flujos de generacion de imagenes a partir de descripciones textuales en aplicaciones de prototipado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint en FP32 ocupa ~481 MB, por lo que la inferencia cabe holgadamente en GPUs de consumo; el requisito real dependera de la resolucion de imagen y del codificador textual `flan-t5-base` adicional.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM deberia ser suficiente para el modelo en FP32; no se dispone de datos especificos de rendimiento por GPU.
- Cabe en GPU de consumo: si, dado el tamano reducido (120,33M parametros).
- Opciones de despliegue: el modelo usa la libreria `transformers` y pipeline `text-to-image`; no se ha confirmado soporte para vLLM, llama.cpp, Ollama o TGI (orientados a LLM, no a difusion).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, se trata de un DiT de ~120M parametros, un orden de magnitud menor que modelos text-to-image como Stable Diffusion (que superan los 800M en el UNet), pero no se aportan metricas comparativas verificadas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepNarra/Hiraya | 120,33M | No disponible | Apache 2.0 | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El conector `PahamEmbeddingsConnector` esta sin entrenar ni instanciar en este checkpoint (`paham_coupled = false`), por lo que las funcionalidades asociadas a Paham no estan operativas.
- El componente de audio esta desactivado (`enable_audio = false`); es un modelo exclusivamente visual en esta fase.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion visual ni limitaciones de idioma; el campo de idiomas figura como no disponible.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del codificador textual `google/flan-t5-base` (licencia Apache 2.0) y de los datos de entrenamiento no documentados.
- El modelo base declarado es `DeepNarra/Hiraya-1-Reasoning`; no se detalla la relacion exacta ni el proceso de entrenamiento.
- El snapshot corresponde a `global_step=909036`; no se garantiza estabilidad de la API ni del formato entre versiones.
- No hay benchmarks publicados que permitan evaluar la calidad de generacion frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/DeepNarra/Hiraya
- Organizacion DeepNarra: https://huggingface.co/DeepNarra
- Modelo base declarado: https://huggingface.co/DeepNarra/Hiraya-1-Reasoning
- Referencia relacionada: https://huggingface.co/DeepNarra/Paham-Experimental
- Codificador textual: https://huggingface.co/google/flan-t5-base
