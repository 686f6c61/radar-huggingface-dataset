# 4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo

## Resumen

Muse-Glimmer-1.5-30B-INT4-noesis-halo es una adaptacion del modelo base multimodal `meta-models/Muse-Glimmer-1.5-30B-INT4`, desarrollado por 4ltena (Altena Works), que le incorpora la arquitectura de memoria jerarquica Noesis-Halo (variante O1-Std / TBCR_Base) sin modificar los pesos del backbone. El modelo original es un transformer causal denso de aproximadamente 29,6 mil millones de parametros con un codificador de percepcion ViT-G/14, pensado para tareas de image-text-to-text.

La aportacion principal de esta variante es un mecanismo de atencion con memoria de coste constante (O(1)): en lugar de una cache KV que crece con la longitud del contexto, utiliza un "escritorio" fijo en GPU de 101,2 MiB para las 13 capas globales NoPE y una piramide de memoria en RAM anfitriona de entre 300,4 y 312,9 MiB. Esto permite manejar contextos muy largos (4K, 64K y 1M+ tokens) sin crecimiento de memoria ni desbordamiento a disco, lo que posibilita ejecutar un modelo de 30B en INT4 en una GPU de consumo de 16 GB de VRAM.

Es relevante ahora porque demuestra una via practica para desplegar modelos grandes multimodales de contexto largo en hardware de consumo, manteniendo los pesos upstream bit a bit identicos (0-bit diff verificado por SHA-256) y anadiendo un adaptador auxiliar opcional (`noesis_halo.safetensors`) de 8,21 MiB. La licencia del paquete derivado es MITNC-1.0, mientras que los pesos base siguen bajo Apache-2.0 y una politica de uso adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso + ViT-G/14 (percepcion visual), con atencion hibrida local/global: 39 capas SWA-2048 + 13 capas Global NoPE |
| Parametros totales | Aproximadamente 29,6B (backbone) + adaptador auxiliar opcional de 2.146.305 parametros |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No especificada de forma explicita; el mecanismo Noesis-Halo soporta sin crecimiento de memoria 4K, 64K y 1M+ tokens |
| Tipos de cuantizacion | INT4 fraccional nativo (group_size = 256, escalas y ceros en FP16); GGUF Q4_1 lossless QAT disponible en un repo separado |
| Idiomas soportados | Ingles (en), japones (ja) y multilingue |
| Licencia | MITNC-1.0 (paquete derivado y adiciones Noesis-Halo); Apache-2.0 + USAGE_POLICY.md para los pesos base upstream |
| Formato de pesos | Safetensors (4 shards, 3 de ellos backbone INT4); adaptador auxiliar en safetensors; GGUF en repo separado |

## Arquitectura y entrenamiento

El backbone es un transformer causal denso con 52 capas organizadas en un patron hibrido: 39 capas de atencion local con ventana deslizante de 2048 tokens (SWA-2048) y 13 capas globales NoPE situadas en las capas 3, 7, ..., 51. La atencion usa GQA con 32 cabezas de consulta y 2 cabezas de clave/valor, dimension de cabeza d_h = 128 y dimension de modelo d_model = 6656. Ademas integra un codificador de percepcion visual ViT-G/14 para tareas image-text-to-text. Para la parte multimodal, la cuantizacion nativa es INT4 fraccional con group_size 256 y escalas/ceros en FP16.

La capa Noesis-Halo anade una memoria jerarquica de coste total O(1) en tres niveles. En GPU mantiene un escritorio fijo `[Sink(4) | Recall(512) | RecentRing(1024)]` de 101,2 MiB (97,56 MiB de KV y 3,63 MiB de mascara compartida), lo que supone una compresion de 132 veces frente a los 13,0 GiB de KV global en BF16 a 1M tokens, con 0 bytes de crecimiento de 4K a 1M+. En CPU anfitriona usa una piramide de memoria fija (`Tier-R/M/L/D` + `BoundedIdentifierDict` + `EpisodeGistBank`) de 300,4 a 312,9 MiB, con 0 bytes de crecimiento y 0 bytes de volcado a disco. Las correcciones de masa de multiplicidad (`+log(m_r)`) se inyectan mediante una mascara de atencion compartida aplicada despues del softcapping (`final_logit_softcapping = 20.0`) y antes del softmax, sin editar pesos. No se dispone de informacion sobre volumen de tokens de entrenamiento, composicion del dataset, ni uso de RLHF/DPO para este retrofit; el backbone upstream mantiene sus datos originales, que no se detallan aqui.

## Capacidades

- Generacion de texto conversacional y multimodal image-text-to-text.
- Razonamiento de contexto largo (long-context) con memoria de coste O(1) verificada hasta 1M+ tokens sin crecimiento de memoria.
- Procesamiento de imagenes mediante el codificador ViT-G/14 (percepcion visual).
- Soporte multilingue, con enfasis en ingles y japones.
- Compatibilidad con `endpoints_compatible` y la libreria `transformers`.
- Soporte de inferencia hibrida fuera de nucleo (out-of-core) en GPU de consumo, con reparto de capas entre GPU y RAM.
- Compatibilidad con atencion softcap sin edicion de pesos.
- No se dispone de informacion explicita sobre soporte de tool calling, function calling, agentes o modo de razonamiento (thinking) en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos y multilingues (en/ja): el modelo mantiene un contexto de 1M+ tokens con 0 bytes de crecimiento de memoria, lo que permite procesar contratos, informes o libros completos en una sola pasada sin truncar ni degradar la latencia por acumulacion de cache.
- Preguntas y respuestas sobre imagenes con contexto largo: combinando el codificador ViT-G/14 con la memoria fija, se pueden realizar consultas sobre colecciones de imagenes acompanadas de texto extenso (por ejemplo, catalogos tecnicos con descripciones) sin que la memoria crezca con el numero de turnos.
- Despliegue de un modelo de 30B en estaciones de trabajo con GPU de consumo: al caber en 16 GB de VRAM con reparto hibrido (12,55 GiB de pico verificado en RTX 5070 Ti) o 4,31 GiB en modo out-of-core, es adecuado para prototipado local y entornos sin acceso a GPUs de centro de datos.
- Asistentes conversacionales de sesiones largas: la memoria piramidal en RAM (300-313 MiB fijos) conserva episodios y resumenes sin volcar a disco, util para conversaciones multi-turno prolongadas con requisitos de memoria acotados.
- Procesamiento de imagenes medicas o tecnicas con historial textual: el modelo puede recibir una imagen y un historial de notas extenso, manteniendo el coste de memoria constante en cada turno.
- Evaluacion de investigacion en atencion de coste constante: el repositorio incluye verificaciones de invariantes (identidad en contexto corto, causalidad sin lookahead, cero fugas de memoria revocada), lo que lo convierte en una base reproducible para experimentos sobre memoria jerarquica.

## Benchmarks y rendimiento

Se han publicado resultados de invariantes y comparativas base frente a Noesis-Halo en el informe tecnico del proyecto. En la model card solo se detallan parcialmente los invariantes:

| Comprobacion de invariante | Resultado | Medicion |
|---|---|---|
| Integridad de pesos del backbone | PASS | Diferencia 0-bit en los 3 shards upstream (SHA-256 verificado) |
| Identidad en contexto corto (T = 1024) | PASS | diff_bits = 0, max_abs = 0.0 |
| Causalidad sin lookahead | PASS | diff_bits = 0, max_abs = 0.0 (delta futuro 18.594) |
| Crecimiento en GPU / Host / Disco (4K a 64K) | PASS | 0 B GPU / 0 B Host / 0 B Disco |

La model card referencia imagenes de benchmarks (comparativa Standard frente a Noesis-Halo en RTX 5070 Ti) y un informe tecnico con resultados completos de 1.5B, 3B y 30B, pero los valores numericos de MMLU, HumanEval, GSM8K u otros no estan transcritos en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: el backbone INT4 ocupa aproximadamente 14,4 GB en el repositorio (4 shards); en modo hibrido se ha verificado un pico de 12,55 GiB en una RTX 5070 Ti con 34 de 52 capas empaquetadas en GPU; en modo out-of-core puro, 4,31 GiB.
- GPU recomendadas: RTX 5070 Ti (16 GB) verificada; por el tamano del backbone son razonables GPUs de 16-24 GB (RTX 4080/4090, 5070 Ti) en modo hibrido, y GPUs de centro de datos (A100/H100) para cargar el modelo completo sin reparto.
- Cabe en GPU de consumo: si, en GPUs de 16 GB en modo hibrido o out-of-core.
- Opciones de despliegue: `transformers`, `llama.cpp-noesis` (motor C++17/CUDA/GGUF opcional), GGUF Q4_1 en repositorio separado (`4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo-GGUF`); no se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Memoria | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-INT4 (base) | ~29,6B | No especificado (KV en BF16: 13,0 GiB a 1M) | Crece con el contexto (O(T)) | Apache-2.0 + USAGE_POLICY | Hugging Face |
| Muse-Glimmer-1.5-30B-INT4-noesis-halo (este) | ~29,6B + 2,1M adaptador | 1M+ sin crecimiento | 101,2 MiB GPU + 300,4-312,9 MiB RAM fijos | MITNC-1.0 (derivado) / Apache-2.0 (base) | Hugging Face |
| 4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo-GGUF | Mismo backbone, formato GGUF Q4_1 | 1M+ segun Noesis-Halo | Igual, formato llama.cpp | No especificada en la informacion | Hugging Face |

No se dispone en la informacion proporcionada de modelos comparables de otros fabricantes con el mismo tamano o la misma tarea para ampliar la tabla.

## Limitaciones y advertencias

- El modelo hereda los sesgos y riesgos de alucinacion del backbone upstream `meta-models/Muse-Glimmer-1.5-30B-INT4`, que no se detallan en la informacion.
- La longitud de contexto maxima oficial no esta documentada; los 1M+ tokens se refieren a la ausencia de crecimiento de memoria, no a un limite de calidad verificado.
- La cobertura multilingue anunciada se centra en ingles y japones; el rendimiento en castellano no esta documentado.
- Licencia dual y potencialmente restrictiva: las adiciones van bajo MITNC-1.0 y los pesos base bajo Apache-2.0 con `USAGE_POLICY.md`; conviene revisar ambas antes de uso comercial.
- Los benchmarks numericos de calidad (MMLU y similares) no estan disponibles en la ficha; solo se publican invariantes de memoria y causalidad.
- El adaptador auxiliar `noesis_halo.safetensors` es opcional, pero su omision puede alterar el comportamiento esperado de la memoria piramidal.
- No hay datos publicados de latencia, throughput ni degradacion de calidad a contextos muy largos (1M+).
- El despliegue en GPUs de consumo requiere modos hibrido u out-of-core especificos del runtime `llama.cpp-noesis`; en `transformers` puro el consumo de memoria puede ser mayor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Repositorio Noesis-Halo: https://github.com/Altena-Works/Noesis-Halo
- Informe tecnico: https://github.com/Altena-Works/Noesis-Halo/blob/main/docs/technical_report.md
- Motor de inferencia llama.cpp-noesis: https://github.com/Altena-Works/llama.cpp-noesis
- GGUF Q4_1: https://huggingface.co/4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo-GGUF
- Licencia MITNC-1.0: https://huggingface.co/4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo/blob/main/LICENSE
- Licencia Apache-2.0 base: https://huggingface.co/4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo/blob/main/LICENSE-APACHE-2.0
- Politica de uso: https://huggingface.co/4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo/blob/main/USAGE_POLICY.md
- Verificacion de invariantes: https://huggingface.co/4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo/blob/main/noesis_halo_verification.json
