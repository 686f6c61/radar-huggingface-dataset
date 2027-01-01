# 4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo

## Resumen

Muse-Glimmer-1.5-30B-INT4-noesis-halo es un retrofit del modelo base `meta-models/Muse-Glimmer-1.5-30B-INT4`, desarrollado por 4ltena (Altena Works). Se trata de un transformer denso causal de aproximadamente 29,6B parámetros, con un codificador de percepción ViT-G/14 adicional, presentado originalmente en formato INT4 nativo (cuantización fraccional por grupos de 256 con escalas y ceros en FP16). El pipeline declarado es image-text-to-text, lo que implica capacidades multimodales de entrada de imagen y texto.

La aportación del retrofit es la arquitectura de memoria jerárquica Noesis-Halo (variante Strict Total-O(1), TBCR_Base), que sustituye el caché KV global de los 13 niveles Global NoPE por un escritorio GPU fijo de 101,2 MiB (97,56 MiB de KV más 3,63 MiB de máscara compartida) y una pirámide de memoria en RAM de host de 300,4–312,9 MiB. Los pesos del backbone INT4 permanecen bit a bit idénticos a los del modelo upstream (verificado por SHA-256), y las correcciones de masa de multiplicidad se inyectan mediante una máscara de atención compartida aplicada tras el softcapping (`final_logit_softcapping = 20.0`) y antes del softmax.

La relevancia práctica es que permite ejecutar un modelo de 30B en INT4 con contexto largo en una GPU de consumo de 16 GB (verificado en RTX 5070 Ti), con crecimiento cero de memoria GPU, host y disco al pasar de 4K a 64K tokens. El bundle derivado se distribuye bajo licencia MIT para las adiciones de Noesis-Halo, mientras que los pesos base upstream permanecen bajo Apache-2.0 y una política de uso adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso + codificador ViT-G/14; patrón híbrido local/global con 52 capas (39 SWA-2048 locales + 13 Global NoPE en capas 3, 7, ..., 51) |
| Parametros totales | ~29,6B (backbone) + 2.146.305 parámetros del adaptador auxiliar opcional `noesis_halo.safetensors` |
| Parametros activos | No aplica (modelo denso; no es MoE) |
| Longitud de contexto | Contexto largo declarado; memoria Total-O(1) validada de 4K a 64K y con crecimiento cero hasta 1M+ según la model card |
| Tipos de cuantizacion | INT4 fraccional nativo (group_size = 256, escalas y ceros FP16); GGUF Q4_1 sin pérdida (QAT) disponible en repo separado |
| Idiomas soportados | Inglés (en), japonés (ja), multilingüe |
| Licencia | MIT para adiciones y bundle derivado; pesos base upstream bajo Apache-2.0 y `USAGE_POLICY.md` |
| Formato de pesos | safetensors (4 shards, 3 upstream + adaptador); GGUF Q4_1 en repositorio aparte |

## Arquitectura y entrenamiento

El modelo sigue un patrón de atención híbrido local/global: 52 capas en total, de las cuales 39 usan atención local con ventana deslizante de 2048 (SWA-2048) y 13 son capas Global NoPE ubicadas en las posiciones 3, 7, ..., 51. La dimensión oculta es `d_model = 6656` con atención GQA de 32 cabezas de consulta y 2 cabezas de clave/valor (`d_h = 128`). El backbone está cuantizado en INT4 fraccional con `group_size = 256` y escalas/ceros en FP16, y todas las shards upstream son bit-cambiantes respecto al modelo base (verificado mediante `noesis_halo_verification.json`).

El retrofit Noesis-Halo añade una arquitectura de memoria jerárquica Total-O(1). En la GPU, un escritorio de trabajo fijo de 101,2 MiB (97,56 MiB de KV más 3,63 MiB de máscara compartida) cubre las 13 capas Global NoPE, lo que supone una compresión de 132x frente a 13,0 GiB de KV global en BF16 a 1M de contexto. En RAM de host, una pirámide de niveles Tier-R/M/L/D con `N_tot = 2.048` bloques, un diccionario `BoundedIdentifierDict` de 16.384 claves y un `EpisodeGistBank` de 256 episodios ocupa 300,4–312,9 MiB fijos (323,0 MiB en la copia de seguridad v2.1), sin crecimiento ni volcado a disco. El adaptador auxiliar de gist (`d_gist = 256`) es opcional. Las correcciones de masa de multiplicidad (`+log(m_r)`) se aplican sin editar pesos, mediante una máscara de atención compartida tras el softcapping de logits finales fijado en 20,0.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni sobre el uso de RLHF o DPO en la documentación proporcionada.

## Capacidades

- Generación de texto conversacional con contexto largo y memoria jerárquica de coste constante.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text) mediante el codificador ViT-G/14.
- Memoria episódica persistente en RAM de host con niveles Tier-R/M/L/D, diccionario acotado de identificadores y banco de resúmenes episódicos.
- Causalidad estricta sin lookahead: verificado con `diff_bits = 0` y delta futuro de 18,594.
- Abstención ante consultas señuelo y cero fugas de memoria revocada (según las invariantes declaradas en la model card).
- Soporte multilingüe con foco en inglés y japonés.
- Capacidad de ejecución híbrida fuera de núcleo (OOC) en GPU de consumo.
- No se ha documentado en la información proporcionada soporte de tool calling, function calling, agentes o modos de razonamiento extendido.

## Casos de uso

- Atención al cliente con memoria de largo plazo: el escritorio GPU fijo de 101,2 MiB y la pirámide de host de ~300 MiB permiten mantener conversaciones multi-turno largas sin crecimiento de memoria, adecuado para sesiones extendidas en GPUs de 16 GB.
- Asistentes sobre documentación extensa: la combinación de contexto largo y memoria jerárquica sin volcado a disco permite indexar y consultar corpus de más de 64K tokens manteniendo latencia estable.
- Análisis de imágenes con historial: el pipeline image-text-to-text con ViT-G/14 permite incorporar imágenes a un flujo conversacional con memoria episódica de sesiones anteriores.
- Despliegue en hardware de consumo: la ejecución OOC pura capa por capa ocupa 4,31 GiB de VRAM, lo que habilita inferencia de un 30B en GPUs domésticas de gama media.
- Investigación sobre arquitecturas de memoria: las invariantes verificables (SHA-256 bit a bit, causalidad nula, crecimiento cero) sirven como banco de pruebas reproducible para estudiar sustitución de KV cache.
- Servicio multilingüe inglés-japonés: el soporte en y ja lo hace adecuado para productos con usuarios en esos idiomas sin requerir modelos específicos por locale.

## Benchmarks y rendimiento

| Comprobación | Resultado | Medición |
|---|---|---|
| Integridad de pesos del backbone | PASS | diff de 0 bits en las 3 shards upstream (verificado por SHA-256) |
| Identidad en contexto corto (T = 1024) | PASS | `diff_bits = 0`, `max_abs = 0.0` |
| Causalidad sin lookahead | PASS | `diff_bits = 0`, `max_abs = 0.0` (delta futuro 18,594) |
| Crecimiento de memoria (4K → 64K) | PASS | 0 B en GPU, 0 B en host, 0 B en disco |
| Fuga de memoria revocada y abstención señuelo | PASS | `revoked_zero_leak = true` (entrada truncada en la fuente) |

No se han publicado resultados de benchmarks de tareas estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las métricas anteriores son invariantes de arranque, no evaluaciones de calidad de tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: 12,55 GiB en modo híbrido con 34 de 52 capas empaquetadas en GPU (medido en RTX 5070 Ti); 4,31 GiB en modo OOC puro capa por capa.
- GPU recomendadas: RTX 5070 Ti (verificado). No se documentan pruebas en A100, H100 u otras GPUs de centro de datos.
- Compatibilidad con GPU de consumo: sí, en 16 GB de VRAM con el modo híbrido; con 4,31 GiB de VRAM también cabe en GPUs de 8 GB o menos en OOC puro.
- Opciones de despliegue: `transformers` con safetensors; GGUF Q4_1 mediante `llama.cpp-noesis` (runtime propio en C++17/CUDA); no se documenta vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.
- Tamaño del repositorio: 14,4 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-INT4-noesis-halo | ~29,6B (INT4) | Largo, con memoria Total-O(1) verificada hasta 1M+ | MIT (adiciones) / Apache-2.0 (base) | Hugging Face (4ltena) |
| meta-models/Muse-Glimmer-1.5-30B-INT4 | ~29,6B (INT4) | Largo; KV global O(T) de 13,0 GiB a 1M en BF16 | Apache-2.0 + USAGE_POLICY | Hugging Face (meta-models) |
| No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables de otros fabricantes en la documentación proporcionada.

## Limitaciones y advertencias

- La model card aparece truncada en la sección de invariantes (`foil_a...`), por lo que no se puede confirmar el detalle completo de las pruebas de abstención.
- No hay benchmarks de tarea estándar publicados: no es posible comparar calidad de generación con modelos similares a partir de los datos disponibles.
- El modelo base está bajo Apache-2.0 y una `USAGE_POLICY.md` que puede imponer restricciones adicionales al uso comercial; la licencia MIT solo cubre las adiciones de Noesis-Halo.
- El adaptador de gist (`noesis_halo.safetensors`) es opcional; su omisión puede degradar la memoria episódica de largo plazo aunque el backbone funcione con normalidad.
- El soporte de herramientas, agentes y modos de razonamiento no está documentado, por lo que no debe asumirse su funcionamiento en producción.
- Existe riesgo de alucinación estándar en modelos generativos; no se han publicado evaluaciones de factibilidad ni tasas de error.
- La verificación de hardware se limita a una RTX 5070 Ti; el comportamiento en GPUs de centro de datos no está validado.
- Los sesgos conocidos no están documentados en la información proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Implementación Noesis-Halo: https://github.com/Altena-Works/Noesis-Halo
- Informe técnico: https://github.com/Altena-Works/Noesis-Halo/blob/main/docs/technical_report.md
- GGUF Q4_1 sin pérdida: https://huggingface.co/4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo-GGUF
- Runtime `llama.cpp-noesis`: https://github.com/Altena-Works/llama.cpp-noesis
- Licencia MIT: https://huggingface.co/4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo/blob/main/LICENSE
- Licencia Apache-2.0: https://huggingface.co/4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo/blob/main/LICENSE-APACHE-2.0
- Política de uso: https://huggingface.co/4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo/blob/main/USAGE_POLICY.md
- Verificación de integridad: https://huggingface.co/4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo/blob/main/noesis_halo_verification.json
