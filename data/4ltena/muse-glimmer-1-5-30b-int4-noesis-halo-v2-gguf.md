# 4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo-v2-GGUF

## Resumen

Muse-Glimmer-1.5-30B-INT4-noesis-halo-v2-GGUF es la conversión a formato GGUF del modelo Muse-Glimmer-1.5-30B-INT4-noesis-halo-v2, publicado por el usuario 4ltena (Altena Works) sobre el modelo base meta-models/Muse-Glimmer-1.5-30B-INT4 y su variante cuantizada con Noesis-Halo v2. Se trata de un modelo de lenguaje de 30.000 millones de parámetros (27.854.794.240 según los metadatos del Hub) entrenado con cuantización consciente del entrenamiento (QAT) a 4 bits, y empaquetado en `Q4_1` de GGML sin recuantización.

El problema que resuelve es técnico: el modelo original almacena los pesos lineales cuantizados en formato asimétrico `fractional_q4` con `group_size = 256`; dequantizar a BF16 y recuantizar a GGUF introduce entre un +3,1 % y un +3,7 % de degradación en perplejidad. Esta conversión reempaqueta directamente la rejilla QAT entrenada en bloques `Q4_1` de `group_size = 32` replicando `d` y `m` por subbloque, de forma que los códigos de 4 bits se conservan íntegros.

Es relevante ahora porque el repositorio incluye metadatos KV propios de Noesis-Halo v2 (16 entradas `noesis_halo.*`), un adaptador companion `noesis_halo.safetensors` de 8,21 MiB con un `NeuralTopicGistEncoder` de dimensión 256, y un motor de inferencia C++17/CUDA compatible (`Altena-Works/llama.cpp-noesis`). El modelo soporta inglés, japonés y multilingüe, y declara contexto largo con caché KV híbrida SWA-2048 + Global NoPE y metadatos de 1M de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Muse-Glimmer) con caché KV híbrida SWA-2048 + Global NoPE; backbone de lenguaje en 3 shards (el shard opcional de visión queda excluido) |
| Parametros totales | 27.854.794.240 (metadatos del Hub; el nombre comercial indica 30B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Metadatos de 1M de contexto; ventana híbrida SWA-2048 + Global NoPE; `noesis_halo.window_size = 1024`, `sink_size = 4`, `recall_slots = 512` |
| Tipos de cuantizacion | `Q4_1` (INT4, `group_size = 32`) empaquetado desde QAT `fractional_q4` (`group_size = 256`) sin recuantización; 418 tensores `Q4_1` + 313 tensores `F32` |
| Idiomas soportados | Inglés (en), japonés (ja), multilingüe |
| Licencia | `mitnc-1.0` (`LicenseRef-MITNC-1.0`, licencia "other" en el Hub) para la conversión GGUF y añadidos Noesis-Halo v2; los pesos base upstream permanecen bajo Apache-2.0 y `USAGE_POLICY.md` |
| Formato de pesos | GGUF (`Muse-Glimmer-1.5-30B-INT4-noesis-halo-v2-Q4_1.gguf`, 16,23 GiB / 17.427.111.584 bytes, 731 tensores) + `noesis_halo.safetensors` (8,21 MiB, 5 tensores, 2.146.305 parámetros) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Muse-Glimmer, en su variante 1.5-30B, entrenado con cuantización consciente del entrenamiento (QAT) a 4 bits. Los pesos lineales cuantizados se almacenan upstream en formato asimétrico `fractional_q4` con `group_size = 256`, con regla de dequantización `w = (q + offset) * scale` para `q` en `[0..15]`. La conversión a GGUF no recuantiza: cada código entero de 4 bits se reempaqueta desde `low_nibble_even_col` a los nibbles split-half de `Q4_1`, y los parámetros `d = float16(scale)` y `m = float16(offset * scale)` de cada grupo de 256 se replican en sus 8 subbloques `Q4_1` de 32 pesos.

Las conversiones estándar de `muse-glimmer` se aplican de forma consistente: despermutación de filas RoPE en `q_proj`/`k_proj` (`rotate_half` → `ggml` interleaved), plegado `+1.0` en LayerNorm, síntesis de pesos QK-norm (`qk_scale_factor` / `1.0`), tokenizador completo (`gpt2` / `llama4`), `eot_token_id = 200008` y plantilla de chat Jinja embebida con soporte de esfuerzo de razonamiento. La capa Noesis-Halo v2 añade 16 entradas KV `noesis_halo.*` con `version = "2.0.0"`, `memory_backend = "strict_o1_pyramid_tbcr"`, `typed_dict_6plus1 = true`, `always_on_abstention = true` y el adaptador `gist_adapter_file = "noesis_halo.safetensors"` de dimensión 256. No se detallan en la información disponible el número de tokens de entrenamiento ni la composición del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline `text-generation`, etiqueta `conversational`, plantilla Jinja con soporte de esfuerzo de razonamiento).
- Contexto largo (metadatos de 1M de contexto con caché KV híbrida SWA-2048 + Global NoPE).
- Memoria de largo plazo mediante Noesis-Halo v2: backend `strict_o1_pyramid_tbcr`, `recall_slots = 512`, `sink_size = 4`, con absorción automática (`always_on_abstention = true`).
- Codificador de gist temático (`NeuralTopicGistEncoder`, `d_gist = 256`) para recuperación de contexto a coste O(1) estricto.
- Capacidades multilingües en inglés, japonés y otros idiomas (etiqueta `multilingual`).
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- Pensamiento con etiquetas think gestionado mediante la plantilla de chat embebida.
- No se confirman en la información disponible tool calling, function calling, agentes multi-paso, visión (el shard 4 de visión está excluido de este repo) ni audio.

## Casos de uso

- Conversación de largo recorrido con memoria persistente: el modelo mantiene el hilo entre turnos gracias a la caché KV híbrida SWA-2048 + Global NoPE y a la capa Noesis-Halo v2, que conserva hasta 512 slots de recuerdo y 4 tokens sink, adecuado para asistentes de sesiones extensas en CPU/GPU.
- Asistente técnico bilingüe inglés-japonés: el soporte directo de ambos idiomas y la etiqueta multilingüe permiten atender documentación, tickets y consultas en japonés sin pipelines de traducción intermedios.
- Procesamiento de documentos extensos: el respaldo de contexto de 1M declarado en metadatos y el encoder de gist (8,21 MiB, 2,1 M de parámetros) permiten resumir y recuperar información de corpus largos con recuperación O(1) en lugar de atención cuadrática completa.
- Despliegue en hardware de consumo: al ser un GGUF `Q4_1` de 16,23 GiB, el modelo cabe en GPUs de 24 GB (RTX 4090, RTX 3090) y en servidores con CPU y memoria RAM suficiente mediante `llama.cpp`, abaratando la inferencia de un 30B cuantizado respecto a un espacio BF16.
- Razonamiento con presupuesto ajustable: la plantilla Jinja embebida admite esfuerzo de razonamiento, útil para pipelines donde se alterna entre respuestas rápidas y cadenas de pensamiento largas según la consulta.
- Investigación en cuantización QAT: el repositorio sirve como referencia reproducible de empaquetado `fractional_q4` (gs=256) a `ggml Q4_1` (gs=32) sin pérdida, útil para validar técnicas de compresión de modelos.
- Integración en servicios C++17/CUDA: el motor `Altena-Works/llama.cpp-noesis` permite desplegar el modelo en entornos nativos sin dependencias de Python, con carga del adaptador companion mediante `llama_noesis_halo_load_gist_safetensors`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 16,23 GiB solo de pesos `Q4_1`; con caché KV y sobrecarga de contexto, se recomiendan 20–24 GB de VRAM para ventanas largas.
- GPU recomendadas: RTX 3090, RTX 4090, A6000 (24+ GB) para uso local; A100 40/80 GB, H100 80 GB para mayor contexto y paralelismo.
- Compatible con GPU de consumo: sí, en tarjetas de 24 GB o superiores; en 12 GB no cabe en VRAM completa, aunque puede repartirse entre GPU y RAM con offload parcial.
- Opciones de despliegue: `llama-cli` y `llama-server` de `Altena-Works/llama.cpp-noesis` o `llama.cpp` compatible; también formatos `gguf` en runtimes que soporten `Q4_1`. No se confirman vLLM ni TGI por no haber safetensors completos publicados en este repo (solo el companion Noesis-Halo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-INT4-noesis-halo-v2-GGUF (este) | 27,85 B | 1M (metadatos) | Q4_1 (gs=32) sin recuantizar | mitnc-1.0 + Apache-2.0 aguas arriba | GGUF + safetensors companion |
| Muse-Glimmer-1.5-30B-INT4-noesis-halo-GGUF (v1) | ~30 B | no disponible | Q4_1 (presumiblemente) | no disponible | GGUF en Hub |
| Muse-Glimmer-1.5-30B-INT4-noesis-halo-v2 (safetensors) | 27,85 B | no disponible | INT4 QAT (safetensors) | mitnc-1.0 + Apache-2.0 | safetensors completos |
| Muse-Glimmer-1.5-30B-INT4 (upstream) | ~30 B | no disponible | INT4 QAT (BF16 dequant) | Apache-2.0 | safetensors |

No se dispone de datos de benchmarks ni de otras familias comparables (Llama, Qwen, Mistral) en la información proporcionada, por lo que no se puede establecer comparativa de rendimiento.

## Limitaciones y advertencias

- Licencia no estándar: `mitnc-1.0` (`LicenseRef-MITNC-1.0`) aplicada a la conversión GGUF y añadidos Noesis-Halo v2; los pesos base upstream mantienen Apache-2.0 y un `USAGE_POLICY.md`. Es obligatorio revisar ambos textos antes de uso comercial, ya que la licencia "mitnc" no está detallada en la información disponible.
- El shard de visión (shard 4) está excluido del repositorio, por lo que esta conversión GGUF no ofrece capacidades de visión.
- El empaquetado `Q4_1` requiere un runtime compatible con `llama.cpp-noesis` o `llama.cpp` que respete los metadatos `noesis_halo.*`; motores genéricos pueden ignorar la capa Noesis-Halo v2 y perder sus ventajas de memoria O(1).
- El adaptador `noesis_halo.safetensors` (8,21 MiB) debe cargarse explícitamente; sin él, las métricas `always_on_abstention` y `recall_slots` no operan.
- No se confirman datos de entrenamiento (tokens, dataset, alineación RLHF/DPO), tampoco evaluación de sesgos, ni benchmarks de alucinación.
- El contexto declarado como 1M está en metadatos; su funcionalidad efectiva depende del motor y de la memoria disponible, y no hay evidencia publicada de evaluación en esa longitud.
- Se recomienda validar en producción la degradación real de perplejidad, dado que la afirmación de "lossless" proviene del autor y no hay benchmarks independientes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo-v2-GGUF
- Modelo base safetensors: https://huggingface.co/4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo-v2
- Upstream original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Repositorio Noesis-Halo v2: https://github.com/Altena-Works/Noesis-Halo
- Motor llama.cpp-noesis: https://github.com/Altena-Works/llama.cpp-noesis
- Versión GGUF anterior (v1): https://huggingface.co/4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo-GGUF
- Licencia MITNC-1.0: https://huggingface.co/4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo-v2-GGUF/blob/main/LICENSE
- Licencia Apache-2.0 upstream: https://huggingface.co/4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo-v2-GGUF/blob/main/LICENSE-APACHE-2.0
- Política de uso: https://huggingface.co/4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo-v2-GGUF/blob/main/USAGE_POLICY.md
- Manifiesto de verificación GGUF: https://huggingface.co/4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo-v2-GGUF/blob/main/gguf_verification.json
- Verificación Noesis-Halo: https://huggingface.co/4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo-v2-GGUF/blob/main/noesis_halo_verification.json
