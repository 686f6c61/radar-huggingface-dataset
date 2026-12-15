# kutup-project/Qwen4-35B-A3B-Uncensored-Quark-MXFP4

## Resumen

Qwen4-35B-A3B-Uncensored-Quark-MXFP4 es una cuantizacion hibrida publicada por kutup-project sobre el modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, a su vez una derivada "abliterated" (eliminacion de rechazos mediante ablacion direccional de 78 tensores) del Qwen/Qwen4-35B-A3B original de Alibaba Qwen. El modelo conserva la arquitectura MoE de Qwen4 con 40 capas, 256 expertos enrutados mas un experto compartido por capa, y un total de 40.654.219.923 parametros en pesos segun los metadatos del Hub, con aproximadamente 3B de parametros activos por token segun la nomenclatura A3B.

La particularidad de esta variante es su esquema de cuantizacion mixto: los expertos MoE se comprimen a OCP MXFP4 (formato fp4 con escala e8m0 y group_size=32), mientras que las proyecciones de atencion (30 capas GatedDeltaNet y 10 capas Qwen Sparse Attention), los embeddings n-gram por capa (PLE, 128 shards descargados a CPU) y otros modulos criticos se mantienen en BF16 exacto. El resultado ocupa unos 25,1 GB de VRAM en pesos y 66,2 GB en disco, pensado para servir contexto largo en GPUs AMD RDNA4 (gfx1201, Radeon AI PRO R9700) mediante el motor kutup-inference.

Es relevante porque combina tres tendencias actuales: cuantizacion de precision muy baja (FP4) solo en los modulos tolerantes a ruido, atencion hibrida lineal+dispersa para contexto largo, y una variante sin censura orientada a investigacion y despliegues que requieren control propio de moderacion. La licencia Apache 2.0 facilita el uso comercial, aunque el propio autor advierte de que se deben anadir capas de seguridad en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: 30 capas GatedDeltaNet (atencion lineal) + 10 capas Qwen Sparse Attention, con Per-Layer N-gram Embeddings (PLE) y HyperConnection mixers |
| Parametros totales | 40.654.219.923 (pesos completos segun metadatos del Hub) |
| Parametros activos | ~3B (denominacion A3B; no se detalla el reparto exacto en la model card) |
| Longitud de contexto | no disponible (la model card menciona "long-context serving" y un ejemplo con KV_MEM=15.500.000.000 y CHUNK=4096, sin cifra oficial de tokens) |
| Tipos de cuantizacion | OCP MXFP4 (fp4, per_group, group_size=32, scale_format=e8m0) en expertos MoE; BF16 exacto en atencion, PLE, gates, router, vision tower, lm_head y embeddings |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen4 MoE con un diseno hibrido de atencion: 30 capas usan GatedDeltaNet (una variante de atencion lineal con estado recurrente y puertas de decaimiento/beta) y 10 capas usan Qwen Sparse Attention (atencion dispersa con indexador `index_qk_proj`). Cada capa MoE contiene 256 expertos enrutados mas un experto compartido, con router y puertas del experto compartido mantenidos en BF16. Ademas incorpora Per-Layer N-gram Embeddings (PLE) repartidos en 128 shards descargados a CPU, HyperConnection mixers, una torre de vision (`model.visual.*`) para entrada image-text-to-text y cabezas `mtp.*` (multi-token prediction) en BF16.

La cuantizacion aplicada por kutup-project es selectiva: solo los expertos MoE se llevan a MXFP4, mientras que todas las proyecciones de atencion (`*self_attn.*`, `*linear_attn.*`), las puertas GDN (`in_proj_a`, `in_proj_b`, `conv1d`), el indexador QSA, los mixers HyperConnection, el router, la torre de vision, `mtp.*`, `lm_head` y `embed_tokens` permanecen en BF16 exacto. Los PLE se mantienen tambien en BF16 con descarga a CPU (unos 41,0 GB de RAM de host) para evitar perdida de calidad en los n-gramas. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, composicion ni si hubo RLHF o DPO; la model card no lo detalla. La derivada "Uncensored" se obtuvo mediante ablacion direccional de 78 tensores sobre el modelo base Qwen4-35B-A3B.

## Capacidades

- Generacion de texto y razonamiento multi-turno con arquitectura MoE de ~3B parametros activos.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`) gracias a la torre de vision incluida en BF16.
- Atencion hibrida lineal + dispersa orientada a contexto largo con coste reducido en KV cache.
- Soporte de decodificacion multi-token prediction (`mtp.*`) para acelerar la generacion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Modo "thinking" o etiquetas think: no disponible en la informacion proporcionada.
- Comportamiento sin rechazos (abliterated): el modelo no aplica las negativas por defecto del Qwen4 original, lo que permite controlar la moderacion desde capas externas.

## Casos de uso

- Servicio de inferencia en GPUs AMD RDNA4: el modelo esta calibrado para Radeon AI PRO R9700 (gfx1201) con el motor kutup-inference, aprovechando el formato MXFP4 nativo de esas GPUs para servir en 1x o 2x R9700 con tensor parallelism (TP=2).
- Procesamiento de documentos largos con imagenes: al combinar torre de vision y atencion hibrida lineal+dispersa, es adecuado para analizar informes escaneados, capturas o diagramas junto a texto extenso sin disparar el coste de atencion cuadratica.
- Investigacion sobre cuantizacion FP4 en MoE: sirve como referencia reproducible para estudiar el impacto de MXFP4 solo en expertos manteniendo atencion y PLE en BF16, comparando con las variantes FP8Attn del mismo autor.
- Despliegues que requieren moderacion propia: al ser una variante abliterated, encaja en pipelines donde el equipo quiere definir sus propias politicas de seguridad mediante filtros externos en lugar de depender de los rechazos del modelo base.
- Generacion asistida con multi-token prediction: las cabezas `mtp.*` permiten acelerar la decodificacion en escenarios de chat o resumen donde la latencia por token es critica.
- Evaluacion comparativa de variantes de cuantizacion: el autor publica tres variantes (BF16PLE, FP8Attn-BF16PLE, FP8Attn-FP8PLE) que permiten medir el compromiso entre huella de memoria (23,9 GB frente a 25,1 GB de VRAM) y fidelidad factual/codigo.
- Backend de agentes con contexto largo: la combinacion de atencion lineal GatedDeltaNet y atencion dispersa reduce el coste de KV cache, lo que facilita mantener sesiones largas en memoria (el ejemplo de la model card usa KV_MEM=15,5 GB con CHUNK=4096).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para pesos: ~25,1 GB segun la tabla de variantes del autor (la variante FP8Attn baja a ~23,9 GB).
- RAM de host: ~41,0 GB para los 128 shards PLE en BF16 descargados a CPU; disco total del repo: 66,2 GB.
- GPU recomendadas: AMD Radeon AI PRO R9700 (gfx1201, RDNA4), en configuracion 1x o 2x con TP=2 segun la model card.
- Compatibilidad con GPU consumer: no disponible en la informacion proporcionada; el motor kutup-inference esta orientado a RDNA4 y no se mencionan otras GPUs.
- Opciones de despliegue: kutup-inference (repositorio del autor, con `serve.sh` y variables MODEL, KV_MEM y CHUNK); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card solo indica que esta "tuned for fast long-context serving" sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kutup-project/Qwen4-35B-A3B-Uncensored-Quark-MXFP4 | 40,65B totales / ~3B activos | no disponible | MXFP4 en MoE + BF16 en atencion y PLE | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| kutup-project/Qwen4-35B-A3B-Uncensored-Quark-MXFP4-FP8Attn-BF16PLE | 40,65B totales / ~3B activos | no disponible | MXFP4 en MoE + FP8 en atencion + BF16 en PLE | Apache 2.0 | Hugging Face (~23,9 GB VRAM, 64,9 GB disco) |
| kutup-project/Qwen4-35B-A3B-Uncensored-Quark-MXFP4-FP8Attn-FP8PLE | 40,65B totales / ~3B activos | no disponible | MXFP4 en MoE + FP8 en atencion y PLE | Apache 2.0 | Hugging Face (~23,9 GB VRAM, 44,4 GB disco) |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | no disponible | no disponible | BF16 (modelo base sin cuantizar) | Apache 2.0 (heredada) | Hugging Face |
| Qwen/Qwen4-35B-A3B | no disponible | no disponible | BF16 (modelo original) | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El modelo es una derivada abliterated: no aplica rechazos por defecto, por lo que puede generar contenido sensible o inapropiado. El propio autor recomienda anadir capas de moderacion y seguridad en cualquier despliegue en produccion.
- La cuantizacion MXFP4 en los expertos MoE introduce perdida de precision respecto al BF16 original; no hay benchmarks publicados que cuantifiquen esa degradacion en este repositorio.
- Los PLE en BF16 descargados a CPU requieren ~41 GB de RAM de host, lo que limita el despliegue a maquinas con al menos 64 GB de RAM.
- El motor de inferencia recomendado (kutup-inference) esta orientado a AMD RDNA4; no se documenta soporte para NVIDIA ni para GPUs consumer.
- No se dispone de informacion sobre idiomas soportados, longitud de contexto oficial, tool calling ni modo de razonamiento explicito.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion comunitaria.
- La licencia Apache 2.0 permite uso comercial, pero se heredan los terminos de seguridad y descargo de responsabilidad del modelo base OpenUncensored/Qwen4-35B-A3B-Uncensored.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual para esta variante cuantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kutup-project/Qwen4-35B-A3B-Uncensored-Quark-MXFP4
- Modelo base sin cuantizar: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante FP8Attn-BF16PLE: https://huggingface.co/kutup-project/Qwen4-35B-A3B-Uncensored-Quark-MXFP4-FP8Attn-BF16PLE
- Variante FP8Attn-FP8PLE: https://huggingface.co/kutup-project/Qwen4-35B-A3B-Uncensored-Quark-MXFP4-FP8Attn-FP8PLE
- Motor de inferencia kutup-inference: https://github.com/kutup-project/kutup-inference
