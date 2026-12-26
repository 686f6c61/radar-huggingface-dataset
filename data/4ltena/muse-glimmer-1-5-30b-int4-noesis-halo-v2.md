# 4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo-v2

## Resumen

Muse-Glimmer-1.5-30B-INT4-noesis-halo-v2 es un retrofit del modelo base `meta-models/Muse-Glimmer-1.5-30B-INT4` de Meta Superintelligence Labs, publicado por Altena Works bajo el identificador `4ltena`. Se trata de un transformer causal denso de unos 29.600 millones de parámetros con codificador de percepción ViT-G/14, orientado a tareas image-text-to-text (multimodal), al que se le acopla la arquitectura de memoria jerárquica Noesis-Halo v2 (`O1-Std` / `TBCR_Base` + `EpisodeGist`). Los pesos troncales INT4 del backbone se mantienen bit a bit idénticos al upstream (SHA-256 verificado, `all_shards_0bit_verified = true`), mientras que el adaptador adicional `noesis_halo.safetensors` (8,21 MiB, 2.146.305 parámetros) añade la capa de gestión de memoria.

El problema que resuelve es el coste cuadrático en memoria KV de modelos de contexto largo: sobre las 13 capas Global NoPE del backbone fija un "Working Desk" en GPU de 101,20 MiB (97,56 MiB de KV + 3,63 MiB de máscara compartida) con 0 B de crecimiento de 4K a 64K y más allá, lo que supone una compresión de 132× frente a los 13,0 GiB de KV global en BF16 a 1M de tokens. En host fija una pirámide de 301,46 MiB (Tier-R/M/L/D + `BoundedIdentifierDict` + `EpisodeGistBank`), también con 0 B de crecimiento y 0 B de derrame a disco.

Es relevante porque permite ejecutar ventanas de contexto extensas en una única GPU de consumo: la verificación v2.4 se realizó de extremo a extremo en una RTX 5070 Ti de 16 GB, con un pico de VRAM híbrida de 12,528 GiB repartiendo 34 de las 52 capas en GPU. El modelo está etiquetado como multilingüe con soporte declarado de inglés y japonés, y su licencia combinada es MITNC-1.0 para las adiciones de Noesis-Halo junto con Apache-2.0 y una política de uso (`USAGE_POLICY.md`) para los pesos base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso + codificador de percepcion ViT-G/14; 52 capas (39 locales SWA-2048 + 13 globales NoPE en las capas 3, 7, ..., 51); atencion GQA 32Q / 2KV (`d_h = 128`), `d_model = 6656` |
| Parametros totales | ~29,6B (backbone) + 2.146.305 del adaptador `neural_topic_gist` |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Entrenamiento/operacion verificada hasta 1M+ tokens mediante la pila Noesis-Halo (ventana nativa del backbone no disponible) |
| Tipos de cuantizacion | INT4 fraccional nativo (`group_size = 256`, escalas y ceros FP16), 4-bit con QAT; KV del piramide en INT8 asimetrico estilo KIVI (Key por canal, Value por token) |
| Idiomas soportados | Ingles, japones y multilingue (segun la model card) |
| Licencia | MITNC-1.0 (`LicenseRef-MITNC-1.0`) para las adiciones Noesis-Halo y el paquete derivado; pesos base bajo Apache-2.0 mas `USAGE_POLICY.md` |
| Formato de pesos | `safetensors` (4 shards en el repo base: `model-00001` a `model-00004`); `noesis_halo.safetensors` (8,21 MiB) para el adaptador; peso total del repo 14,4 GB |

## Arquitectura y entrenamiento

El backbone es un transformer causal denso con patron hibrido de atencion local/global: 39 capas con sliding window attention de 2048 tokens y 13 capas globales con atencion NoPE (sin codificacion posicional rotatoria) intercaladas a razon de una cada cuatro capas. La atencion usa GQA con 32 cabezas de consulta y 2 de clave/valor (dimension de cabeza 128) y una dimension oculta de 6656. Encima se apoya un codificador de vision ViT-G/14 propio de la pipeline image-text-to-text del modelo base.

Sobre ese backbone se añade Noesis-Halo v2: una arquitectura de memoria jerarquica desacoplada. En la GPU mantiene un desk fijo `[Sink(4) | Recall(512) | RecentRing(1024)]` de 101,20 MiB que consume el espacio de las 13 capas globales; en host mantiene una piramide Tier-R/M/L/D de `N_tot = 2.048` bloques, un diccionario RAM de 16.384 claves y 256 episodios. Los KV almacenados se cuantizan en INT8 asimetrico con esquema KIVI (Key por canal, Value por token), se aplica un coarsening de RoPE alineado por fase en FP32 y se preserva la multiplicidad exacta mediante `+log(m_r)` posterior al softcap.

El adaptador `NeuralTopicGistEncoder` tiene `d_gist = 256` y se entrena sobre estados ocultos al 70 % de profundidad con whitening isotropico descontaminado y residuo de bajo rango, usando exclusivamente texto general (`WikiText-2` + `OpenFrontier-10K` sin Claude), sin datos de dialogos ni de benchmarks QA. Las novedades de v2 frente a v1 son la abstencion ante contradicciones expresadas en lenguaje natural (`nl_counterfactual_swap` / `nl_majority_absent_swap`), el `Superseded-Code Shield` para codigo obsoleto, y mayor durabilidad en dialogos multi-turno y de mas de 100 MiB. No se indica informacion sobre numero total de tokens de preentrenamiento, composicion completa del dataset ni sobre RLHF/DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno con memoria persistente entre sesiones.
- Procesamiento multimodal image-text-to-text: entrada de imagenes via ViT-G/14 y descripcion o razonamiento sobre ellas.
- Recuperacion de informacion en contexto extenso (hasta 1M+ tokens) con coste de memoria constante gracias a la pila Noesis-Halo.
- Razonamiento de contexto largo y tareas que requieren recuperar hechos del inicio de la conversacion.
- Multilinguismo declarado con foco en ingles y japones.
- Abstencion ante contradicciones expresadas en lenguaje natural y proteccion ante codigo reemplazado (`Superseded-Code Shield`).
- Compatible con endpoints (tag `endpoints_compatible`) y con la libreria `transformers`.
- No se informa de soporte explicito de tool calling, function calling ni de modo de razonamiento con etiquetas think; no disponible.

## Casos de uso

- Atencion al cliente multi-turno con memoria persistente: el modelo mantiene un desk fijo de 101,20 MiB para KV y una piramide de 301,46 MiB en host, lo que permite conservar el historial de clientes en conversaciones de cientos de turnos sin aumentar la VRAM con la longitud.
- Analisis de documentos largos (contratos, informes, expedientes) en un unico pase: al operar con contexto de hasta 1M+ tokens y 0 B de crecimiento de memoria, se pueden analizar documentos extensos sin truncar ni recurrir a chunking agresivo.
- Revision de repositorios de codigo completos con `Superseded-Code Shield`: la proteccion contra codigo obsoleto permite incorporar commits, parches y versiones nuevas sin que el modelo responda con APIs eliminadas.
- Servicio multimodal de diagnostico visual o descripcion de imagenes con historial: al combinar el codificador ViT-G/14 con la memoria jerarquica, se pueden encadenar consultas sobre la misma imagen y sesiones previas.
- Asistentes conversacionales en produccion sobre una unica GPU de consumo: con 12,528 GiB de pico en una RTX 5070 Ti de 16 GB, es viable levantar el servicio sin infraestructura de centro de datos.
- Investigacion en mecanismos de memoria y contexto largo: el repo incluye `noesis_halo_verification.json` y un informe tecnico con benchmarks, util para reproducir y auditar el comportamiento del retrofit frente al backbone original.
- Evaluacion comparativa de cuantizacion INT4 con QAT: el backbone es bit a bit identico al upstream, lo que permite aislar el efecto del retrofit frente a otras cuantizaciones del mismo modelo base.

## Benchmarks y rendimiento

| Medida | Valor |
|---|---|
| Verificacion de integridad del backbone | `all_shards_0bit_verified = true` (SHA-256 identico a `meta-models/Muse-Glimmer-1.5-30B-INT4`) |
| Pico de VRAM hibrida en RTX 5070 Ti 16 GB | 12,528 GiB (34 de 52 capas en GPU) |
| Working Desk GPU fijo (Tier-0) | 101,20 MiB (97,56 MiB KV + 3,63 MiB mascara compartida) |
| Crecimiento del Working Desk de 4K a 1M+ | 0 B |
| Compresion frente a KV global BF16 a 1M | 132x (frente a 13,0 GiB) |
| Piramide host (Tier-R/M/L/D + dict + EpisodeGistBank) | 301,46 MiB fijos, 0 B de crecimiento, 0 B de derrame a disco |

No se han publicado en la informacion disponible resultados numericos de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). La model card remite al informe tecnico de `Altena-Works/Noesis-Halo` para los benchmarks completos multi-modelo (1.5B / 3B / 30B) y los limites conocidos, pero los valores no aparecen en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: 12,528 GiB en modo hibrido out-of-core con 34 de 52 capas en GPU segun la verificacion oficial; el backbone completo en INT4 tiene un repo de 14,4 GB, por lo que cargado integramente en GPU excede los 16 GB.
- GPU recomendadas: la verificacion end-to-end se hizo en una RTX 5070 Ti de 16 GB en modo hibrido; con el modelo completo en GPU se requiere una gama profesional (A100/H100 de 40-80 GB) para margen amplio, aunque no se documentan cifras concretas para esas tarjetas.
- Cabe en GPU de consumo: si, en modelo de ejecucion hibrido OOC sobre una GPU de 16 GB (RTX 5070 Ti). Para tarjetas de 8-12 GB no hay datos verificados.
- Opciones de despliegue: libreria `transformers`, tag `endpoints_compatible` de Hugging Face, y un motor opcional nativo C++17 / CUDA / GGUF en `Altena-Works/llama.cpp-noesis`. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponible en la informacion proporcionada.
- Memoria de sistema: ~301,46 MiB de piramide host fijos, mas el espacio para stages de las capas fuera de GPU y el adaptador de 8,21 MiB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque de memoria | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-INT4-noesis-halo-v2 | ~29,6B (backbone) + 2,15M adaptador | 1M+ verificados | Desk GPU fijo 101,20 MiB + piramide host 301,46 MiB, 0 B de crecimiento | MITNC-1.0 + Apache-2.0 base | HF `4ltena`, 0 descargas por el momento |
| Muse-Glimmer-1.5-30B-INT4-noesis-halo (v1) | ~29,6B | 1M+ | Desk fijo y piramide de v1, sin las novedades de v2 (abstencion NL, superseded-code shield, KIVI INT8 del piramide) | MITNC-1.0 sobre version previa | HF `4ltena`, disponible |
| meta-models/Muse-Glimmer-1.5-30B-INT4 (base) | ~29,6B | No disponible | KV convencional; en BF16 a 1M consume 13,0 GiB solo en las 13 capas globales | Apache-2.0 + USAGE_POLICY.md | HF `meta-models`, disponible |

No se han proporcionado otros modelos comparables de la misma categoria en la informacion disponible. Las cifras de v1 frente a v2 son mejoras cualitativas descritas por el autor; no se aportan resultados numericos comparativos entre las dos versiones en el material disponible.

## Limitaciones y advertencias

- El adaptador `NeuralTopicGistEncoder` se entrena solo con texto general (`WikiText-2` y `OpenFrontier-10K` sin Claude), sin datos de dialogos ni de benchmarks; su dominio de aplicacion es acotado y las mejoras en QA conversacional no estan verificadas externamente.
- La verificacion oficial es autoinformada por el autor (Altena Works); no hay evaluacion independiente publicada en la informacion disponible.
- El repo lleva licencia MITNC-1.0 (no es MIT estandar) para las adiciones de Noesis-Halo y el paquete derivado; las condiciones comerciales exactas deben consultarse en el fichero de licencia y en `USAGE_POLICY.md`, ya que el upstream adicionalmente aplica una politica de uso.
- La informacion disponible declara soporte para ingles, japones y multilingue, pero no detalla el comportamiento en castellano ni su evaluacion.
- Los benchmarks numericos de calidad (MMLU, HumanEval, GSM8K, etc.) no figuran en el material proporcionado, por lo que no hay evidencia publicada de rendimiento frente al base ni frente a otros modelos de 30B.
- La operacion hibrida out-of-core en 16 GB requiere un runtime especifico (transformers con el adaptador Noesis-Halo o el motor `llama.cpp-noesis`); no se ha verificado con los runners habituales (vLLM, TGI, Ollama).
- El contexto de 1M+ se soporta mediante la capa de memoria jerarquica, no por la ventana nativa del backbone, que no se especifica; conviene validar en el caso de uso concreto la fidelidad de la recuperacion.
- El repo no registra descargas ni likes en la fecha de los metadatos, por lo que es un modelo reciente y poco validado por la comunidad.
- Riesgo de alucinacion: no se aportan mediciones, pero como modelo generativo con cuantizacion INT4, el riesgo existe y recomienda validacion sistematica en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo-v2
- Version anterior (v1): https://huggingface.co/4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Repositorio Noesis-Halo: https://github.com/Altena-Works/Noesis-Halo
- Informe tecnico (japones): https://github.com/Altena-Works/Noesis-Halo/blob/main/docs/technical_report.md
- Motor C++17 / CUDA / GGUF: https://github.com/Altena-Works/llama.cpp-noesis
- Verificacion de integridad: https://huggingface.co/4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo-v2/blob/main/noesis_halo_verification.json
- Licencia MITNC-1.0: https://huggingface.co/4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo-v2/blob/main/LICENSE
- Licencia Apache-2.0 de los pesos base: https://huggingface.co/4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo-v2/blob/main/LICENSE-APACHE-2.0
- Politica de uso: https://huggingface.co/4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo-v2/blob/main/USAGE_POLICY.md
