# Lottolabs/NemoChonk-Nano-95B-A7B-Preview-TT-Mixed-BFP4-BFP8-QB2-tt-model

## Resumen
NemoChonk-Nano-95B-A7B-Preview-TT-Mixed-BFP4-BFP8-QB2-tt-model es un bundle de despliegue publicado por Lottolabs que empaqueta el modelo multimodal MoE mistralai/NemoChonk-Nano-95B-A7B-Preview (95,2 B parámetros totales, 6,7 B activos) junto a un motor de inferencia en C++20 bare-metal para Tenstorrent Blackhole QuietBox 2 (2× p300c, 4 chips). El repositorio no redistribuye pesos: descarga los safetensors originales de Mistral y los convierte en cachés `.ttq` cuantizadas (BFP4/BFP8/QB2) en el primer arranque.

El objetivo es servir el modelo con latencia baja y contexto de hasta 1.048.576 tokens sin Python, PyTorch, TT-Metal ni Docker, aprovechando decodificación especulativa MTP-3 integrada y el encoder de visión Pixtral ViT. Es relevante ahora para evaluar despliegues de inferencia sobre silicio Tenstorrent y para comparar alternativas de cuantización específicas de hardware frente a stacks GPU convencionales.

Tal como está publicado, el repositorio tiene 0 descargas y 0 likes, y no incluye idiomas declarados ni resultados de benchmarks propios; los datos de rendimiento proceden de la model card del bundle.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: 32 capas GDP + 8 capas DSA Sparse MQA + MoE Latent Shortcut de 512 expertos, con drafter MTP-3 secuencial acoplado y encoder de visión Pixtral ViT de 30 capas |
| Parámetros totales | 95,2 B |
| Parámetros activos | 6,7 B |
| Longitud de contexto | 1.048.576 tokens (máximo de prompt observado: 1.572.095 tokens); pool KV paged BFP8 de 1,57 M tokens |
| Tipos de cuantización | BFP4/BFP8 mixto (QB2) en las cachés `.ttq`; modo Accuracy Mode todo BFP8; draft LM head en BFP4 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiqueta HF: other) |
| Formato de pesos | Safetensors originales en Mistral más caché `.ttq` generada por `tt-lab convert`; el repositorio pesa 0,0 GB y no contiene pesos |

## Arquitectura y entrenamiento
La model card describe un modelo híbrido de 95,2 B parámetros totales con 6,7 B activos, compuesto por 32 capas GDP más 8 capas DSA Sparse MQA, una capa MoE Latent Shortcut con 512 expertos, un drafter MTP-3 secuencial de 1 capa integrado en el bundle y un encoder de visión Pixtral ViT de 30 capas. La inferencia se ejecuta sobre 32 firmware ELFs embebidos para los núcleos Blackhole RISC-V (BRISC, NCRISC, TRISC0-2, ERISC1), con prefill por atención dispersa Ulysses SP=4 G=8, sharding cíclico de 128 tokens, split-KV LPT adaptativo de 120c y planificación con `prefill_quantum=4096`.

El repositorio es un bundle v6 de `tt-model-manager` con código C++20 y firmware inspeccionable en `extra_code/nemochonk_nano_95b_regen/`. El primer arranque descarga los safetensors de `mistralai/NemoChonk-Nano-95B-A7B-Preview` y ejecuta una conversión nativa de ~90-150 s con archivos temporales atómicos y bloqueo `flock`; los arranques posteriores cargan las cachés `.ttq` en ~13-14 s a ~5,1 GiB/s sobre BAR4 WC paralelo. No se informa de datos de entrenamiento, composición del dataset ni de RLHF/DPO en la información disponible.

## Capacidades
- Generación de texto y de conversaciones multi-turno con ventana de hasta 1.048.576 tokens.
- Procesamiento de imagen y texto (`image-text-to-text`) mediante Pixtral ViT de 30 capas con prefill `SP=4`.
- Razonamiento multi-paso y agentes, con soporte de tool calling verificado por el propio bundle (`tt-model check --tools`).
- Decodificación especulativa MTP-3 con propuestas Top-64 sin pérdida y lectura de banda dividida de 64 B.
- Atención dispersa (DSA) con indexación y enmascarado mediante 5 RISC (`QSELECT` y `subbin256`).
- Servidor compatible con OpenAI en el puerto 20000 por defecto.
- Idiomas y otras capacidades multimodales (audio, vídeo) no disponibles en la información proporcionada.

## Casos de uso
- Atención al cliente automatizada: conversaciones multi-turno con contexto de 1 M de tokens permiten mantener historial extenso de tickets sin resumir; el servidor OpenAI-compatible facilita la integración.
- Análisis de documentos extensos con imágenes: el encoder Pixtral ViT procesa capturas o páginas escaneadas y el contexto de 1.048.576 tokens permite incluir informes completos junto a las imágenes.
- Asistentes de código con tool calling: las pruebas `tt-model check --tools` y `--no-tools` avalan integrar el modelo en flujos con llamadas a funciones sobre un endpoint local.
- Inferencia en borde con silicio Tenstorrent: el bundle arranca sin Python ni Docker, lo que simplifica despliegues bare-metal en QuietBox 2 con 128 GiB GDDR6.
- Evaluación de decodificación especulativa MTP-3: el drafter integrado alcanza `tau=2,437` con `R=4` en `B=1`, útil para medir el impacto de técnicas especulativas en producción.
- Servicio por lotes con alto throughput: con `B=8` y `R=2` se miden 1.520,0 t/s agregados (190,0 t/s por usuario), adecuado para cargas de generación masiva.
- Despliegue con requisitos de latencia estricta: el TTFT medido va de 105,5 ms en prompts de 1K a 13,282 s en 128K, permitiendo dimensionar tiempos de primera respuesta por caso.

## Benchmarks y rendimiento

| Escenario | Medición |
|---|---|
| Decode `B=1`, MTP-3 `R=1` | 195,5 t/s |
| Decode `B=1`, MTP-3 `R=2` | 262,9 t/s (`tau=1,763`) |
| Decode `B=1`, MTP-3 `R=3` | 292,1 t/s (`tau=2,291`) |
| Decode `B=1`, MTP-3 `R=4` | 301,6 t/s (`tau=2,437`) |
| Decode `B=8`, MTP-3 `R=1` | 1.211,2 t/s agg (151,4 t/s/usuario) |
| Decode `B=8`, MTP-3 `R=2` | 1.520,0 t/s agg (190,0 t/s/usuario, `tau=1,778`) |
| Decode `B=8`, MTP-3 `R=3` | 1.394,4 t/s agg (174,3 t/s/usuario) |
| Decode raw `nc-bench` 1K | B1R1 200,3 t/s; B1R4 609,7 t/s; B8R4 2.249,9 t/s |
| Decode raw `nc-bench` 128K | B1R1 174,7 t/s; B1R4 524,9 t/s; B8R4 1.383,1 t/s |
| Prefill TTFT 1K | 105,5 ms (9.706 t/s) |
| Prefill TTFT 4K | 291,7 ms (14.042 t/s) |
| Prefill TTFT 16K | 1,347 s (12.163 t/s) |
| Prefill TTFT 128K | 13,282 s (9.868 t/s) |
| Resumen de la tarjeta | 569 t/s a 8K B=8; 314 t/s B=1 a 1K |

No se han publicado resultados de benchmarks de calidad de modelo (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- Hardware objetivo: Tenstorrent Blackhole QuietBox 2 con 2× p300c, 4 chips, 480 núcleos Tensix, 128 GiB GDDR6 y KMD >= 2.11.0.
- Utilización de memoria medida: 25,92 GiB / 31,00 GiB de GDDR6 por chip, con `pswpout_delta = 0`.
- Disco: ~125 GiB libres (~59 GiB de safetensors de Mistral y ~57 GiB de caché `.ttq`); el modo Accuracy Mode todo BFP8 requiere ~100 GiB adicionales de caché.
- No cabe en GPU de consumo: el bundle depende de silicio Tenstorrent y no describe despliegue en A100, H100 ni RTX 4090.
- Opciones de despliegue: `tt-model pull`/`tt-model serve` (v6) o `./run.sh` autónomo con `--host`, `--port` y `--users`; servidor OpenAI-compatible en `http://127.0.0.1:20000`.
- Relojes: 1.100 MHz para prefill/visión y 1.350 MHz para decode, con guarda INA228/ARC de 10 ms (`usleep(10000)`) entre ambos.
- Latencia y throughput: ver tabla de benchmarks; primer arranque con conversión de ~90-150 s y arranque en caliente de ~13-14 s.
- Requiere Linux x86_64.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Despliegue | Datos de rendimiento |
|---|---|---|---|---|---|
| Lottolabs/NemoChonk-Nano-95B-A7B-Preview-TT-Mixed-BFP4-BFP8-QB2-tt-model | 95,2 B totales / 6,7 B activos | 1.048.576 tokens | mistral-5-ecosystem-open-weight-license | QuietBox 2, C++20 bare-metal | Hasta 301,6 t/s B=1 R=4; 1.520,0 t/s agregados B=8 R=2 |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2 B totales / 6,7 B activos | no disponible | mistral-5-ecosystem-open-weight-license | Pesos safetensors estándar | no disponible |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- El repositorio no contiene pesos (0,0 GB): la descarga de `mistralai/NemoChonk-Nano-95B-A7B-Preview` es obligatoria en el primer arranque, con los riesgos de disponibilidad y cambios de revisión que ello implica.
- La licencia es `mistral-5-ecosystem-open-weight-license` (etiqueta HF `other`): deben revisarse las restricciones de uso comercial y redistribución en el enlace de licencia antes de producción.
- El bundle está ligado a hardware específico (QuietBox 2, 4 chips, KMD >= 2.11.0): no es portable a GPUs convencionales.
- El contexto crece a costa de latencia: el TTFT pasa de 105,5 ms a 1K a 13,282 s a 128K, y el modo Accuracy Mode consume ~100 GiB extra de disco.
- Idiomas soportados no declarados; no hay garantía documentada de cobertura multilingüe.
- No se han publicado datos de calidad (MMLU, HumanEval, GSM8K) ni mediciones de sesgos o alucinación en la información disponible.
- El campo `tt_model_summary` cita 569 t/s a 8K B=8 y 314 t/s B=1 a 1K, cifras distintas de las medidas del matrix v3.1.0: conviene verificar qué configuración produce cada una antes de extrapolar.
- El repositorio tiene 0 descargas y 0 likes: no hay evidencia comunitaria de estabilidad más allá de los registros del autor.

## Enlaces
- Hugging Face: https://huggingface.co/Lottolabs/NemoChonk-Nano-95B-A7B-Preview-TT-Mixed-BFP4-BFP8-QB2-tt-model
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- Release binaria v3.1.0: https://github.com/LottoLottoLotto/qb2-baremetal/releases/tag/v3.1.0-nemochonk-nano-95b
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
