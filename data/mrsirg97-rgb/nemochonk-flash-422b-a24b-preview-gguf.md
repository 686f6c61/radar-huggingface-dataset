# mrsirg97-rgb/NemoChonk-Flash-422B-A24B-Preview-GGUF

## Resumen

NemoChonk-Flash-422B-A24B-Preview-GGUF es una conversión a GGUF v3 del modelo `mistralai/NemoChonk-Flash-422B-A24B-Preview`, publicada por el usuario mrsirg97-rgb para el runtime `libosmos` (v0.32.1+). Se trata de un modelo Mixture-of-Experts (MoE) de 422,1B parámetros totales con 24,1B activos por token, arquitectura `mistral5`, 52 bloques y 512 expertos enrutados (10 activos más 1 compartido), con contexto nativo de 1M de tokens.

La conversión conserva sin pérdida los pesos originales (expertos enrutados en MXFP4, atención y expertos compartidos en MXFP8, capas densas/GDP/latent/lm_head en BF16) y añade overlays opcionales cuantizados (`Q5_K`/`Q5_KR` y `Q8_0`) para reducir el uso de VRAM, además de un proyector de visión Pixtral de 30 capas y un perfil de residencia de expertos (`osmos-picks.bin`) calibrado para maximizar el hit rate en hardware con memoria limitada.

Su relevancia radica en que permite ejecutar un modelo de 422B con contexto de 1M en un equipo con 128 GB de memoria unificada (AMD Strix Halo) mediante streaming desde NVMe, con decodificación especulativa MTP integrada y calidad casi sin pérdida (KLD 0,0160 con overlay Q5_K).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE, `general.architecture = "mistral5"`, 52 bloques |
| Parametros totales | 422,1B |
| Parametros activos | 24,1B |
| Longitud de contexto | 1.048.576 tokens (1M nativo) |
| Tipos de cuantizacion | MXFP4 (expertos enrutados), MXFP8 (atención/compartidos), BF16 (densas/GDP/latent/lm_head); overlays opcionales Q5_K/Q5_KR y Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | GGUF v3 (8 shards, 237,36 GiB) + overlays GGUF + `osmos-picks.bin` + `mmproj` BF16 |

## Arquitectura y entrenamiento

El modelo base es un transformer Mixture-of-Experts con 52 bloques, 512 expertos enrutados por bloque (10 activos más 1 compartido) y 422,1B parámetros totales de los que 24,1B se activan por token. Incluye un drafter MTP (multi-token prediction) inline para decodificación especulativa, tokenizer Tekken v15 con vocabulario de 262.144 tokens y componentes GDP (gated dense paths) y capas latentes. El contexto nativo es de 1M de tokens con una piscina de KV paginada compartida de 8,86 GiB.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La conversión GGUF preserva los pesos en su precisión original (MXFP4 para expertos enrutados, MXFP8 para atención y expertos compartidos, BF16 para el resto) y ofrece overlays opcionales que cuantizan las capas densas a Q5_K/Q5_KR o Q8_0 con pérdidas medidas (KLD 0,0160 y 0,0041 respectivamente frente a BF16 sin pérdida). El perfil `osmos-picks.bin` (148 KiB) almacena conteos de frecuencia de activación de expertos calibrados sobre 15,6K prompts y 256 tokens de decodificación, permitiendo que con un 43% de residencia en VRAM se cubra el 86,7% de las selecciones del trunk y el 96,7% del MTP.

## Capacidades

- Generación de texto y razonamiento con ventana de contexto nativa de 1M de tokens.
- Capacidad de visión mediante el proyector Pixtral de 30 capas (`mmproj-m5-flash-bf16.gguf`, 3,16 GiB, BF16 sin pérdida).
- Decodificación especulativa mediante drafter MTP inline, con resultados bit-exactos entre decodificación simple y con drafting (0 diferencias de tokens).
- Ejecución determinista (0-ULP) en el runtime `libosmos`.
- Soporte de streaming de pesos desde NVMe con read-ahead de routers para modelos que no caben en memoria.
- Capacidades multilingües: no disponible (no se especifican idiomas).
- Tool calling / function calling: no disponible (no se documenta en la información proporcionada).
- Modo thinking: no disponible.

## Casos de uso

- Análisis de repositorios completos y bases de código extensas: con 1M de tokens de contexto nativo, el modelo puede cargar un proyecto entero en una sola pasada sin troceado, manteniendo coherencia entre archivos y dependencias.
- Asistente de programación en local sobre hardware de consumo de gama alta: en un AMD Strix Halo de 128 GB con overlay Q5_K se obtienen 11,7 tokens/s con drafting en sesiones de código, suficiente para autocompletado y revisión interactiva sin depender de la nube.
- Procesamiento de documentos largos (contratos, informes, expedientes): la ventana de 1M tokens permite razonar sobre documentos completos y responder preguntas que requieren cruzar información entre secciones distantes.
- Análisis de imágenes con contexto textual extenso: el proyector Pixtral permite combinar entrada visual con documentos largos, útil para revisión de capturas, diagramas o documentación escaneada.
- Investigación y experimentación con MoE a gran escala en memoria unificada: el perfil de residencia de expertos y los overlays permiten estudiar el compromiso entre calidad (KLD) y rendimiento en hardware con VRAM limitada.
- Despliegue de agentes de razonamiento multi-paso en entornos air-gapped: el modelo corre íntegramente en local con `libosmos`, sin llamadas externas, y el contexto de 1M facilita mantener estado de tareas largas.
- Evaluación comparativa de cuantizaciones: los tres modos (sin pérdida, Q8_0 y Q5_K) con métricas KLD y dPPL publicadas sirven como referencia para decidir el compromiso calidad/memoria en producción.

## Benchmarks y rendimiento

Resultados medidos en AMD Strix Halo 128 GB (`gfx1151`, `libosmos v0.32.1`), streaming sobre NVMe con contexto de 1M tokens y 108 GiB de auto-fit:

| Variante | KLD vs BF16 | RAM mínima (1M ctx) | Residente @ 108 GiB | Sesión de código (drafted / plain) | TTFT 5.980 tok (plain) | Decode 2K S=1/2/4 drafted | Decode 2K S=1/2/4 plain |
|---|---:|---:|---:|---:|---:|---:|---:|
| Sin pérdida + Q5_K (Q5_KR) | 0,0160 (dPPL -0,006) | 40,9 GiB | 42,4% (86,7% hit) | 11,7 / 10,0 tok/s (171,2 s) | 188,1 tok/s (31,79 s) | 9,6 / 11,0 / 11,6 tok/s | 8,6 / 11,3 / 12,7 tok/s |
| Sin pérdida + Q8_0 | 0,0041 (dPPL -0,001) | 45,9 GiB | 39,8% (84,4% hit) | 9,9 / 8,2 tok/s (188,5 s) | 184,3 tok/s (32,45 s) | 9,0 / 10,2 / 11,3 tok/s | 7,7 / 10,1 / 12,5 tok/s |
| Sin pérdida | 0,0000 | 58,9 GiB | 33,2% (78,4% hit) | 6,8 / 5,5 tok/s (232,2 s) | 163,9 tok/s (36,48 s) | 6,1 / 7,4 / 7,6 tok/s | 5,1 / 7,2 / 8,1 tok/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/RAM mínima para contexto de 1M: 40,9 GiB con overlay Q5_K, 45,9 GiB con Q8_0 y 58,9 GiB sin pérdida (según las mediciones del autor).
- Hardware de referencia: AMD Strix Halo con 128 GB de memoria unificada y configuración `--fill 8` (108 GiB de auto-fit).
- GPU recomendadas: no disponible (las mediciones publicadas son sobre Strix Halo; no se documentan resultados en A100, H100 ni RTX 4090).
- Cabe en GPU de consumo: no disponible para GPUs discretas; en memoria unificada de 128 GB funciona con streaming desde NVMe.
- Opciones de despliegue: `libosmos v0.32.1+` (runtime específico con `osmos_install.py`); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 5.980 tokens entre 31,79 y 36,48 s (163,9–188,1 tok/s de prefill); decodificación entre 5,1 y 12,7 tok/s según variante y número de pasos especulativos.
- Almacenamiento: el repositorio ocupa 284,5 GB; se requiere NVMe para el streaming de pesos.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables de la misma categoría (MoE de ~400B con contexto de 1M) en la información proporcionada. El único punto de comparación interno son las tres variantes de cuantización del propio modelo (sin pérdida, Q5_K y Q8_0), cuyas diferencias de KLD, memoria y velocidad se detallan en la tabla de benchmarks.

## Limitaciones y advertencias

- Licencia `mistral-5-ecosystem-open-weight-license` (etiquetada como `other`): es necesario revisar `LICENSE.md` antes de cualquier uso comercial; no se detallan aquí sus restricciones.
- El recuento de parámetros (422,1B totales / 24,1B activos) procede de la model card y no está verificado de forma independiente.
- El rendimiento publicado se midió exclusivamente en AMD Strix Halo con `libosmos`; no hay datos de latencia ni throughput en GPUs discretas ni en otros runtimes.
- La ejecución depende de un runtime concreto (`libosmos v0.32.1+`) y de streaming desde NVMe; no se documenta compatibilidad con ecosistemas estándar como llama.cpp u Ollama.
- Los overlays Q5_K y Q8_0 introducen pérdida de calidad medible (KLD 0,0160 y 0,0041 frente a BF16); el modo sin pérdida requiere 58,9 GiB de RAM mínima para 1M de contexto.
- Idiomas soportados no disponibles: no se puede garantizar el comportamiento multilingüe.
- Riesgo de alucinación y sesgos: no disponible (no se documentan evaluaciones de seguridad ni de sesgo).
- El repositorio es una conversión de terceros (mrsirg97-rgb), no una publicación oficial de Mistral AI; los pesos y la licencia originales pertenecen a Mistral AI.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mrsirg97-rgb/NemoChonk-Flash-422B-A24B-Preview-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Runtime libosmos: https://github.com/mrsirg97-rgb/libosmos
- Script de conversión: https://github.com/mrsirg97-rgb/libosmos/blob/main/tools/convert/m5_gguf.py
- Licencia: LICENSE.md (en el repositorio de Hugging Face)
