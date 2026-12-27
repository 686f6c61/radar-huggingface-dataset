# abliter8-ai/Mistral-NanoChonk-95B-A7B-GSQ-RCO-faf

## Resumen

Mistral-NanoChonk-95B-A7B-GSQ-RCO-faf es un empaquetado cuantizado del modelo Mistral NemoChonk-Nano 95B-A7B-Preview, publicado por abliter8-ai. El modelo base es una mezcla de expertos (MoE) desarrollada por Mistral que contiene 95.200 millones de parámetros totales, de los cuales unos 6.700 millones se activan por token, y acepta texto e imagen como entrada con una ventana de contexto de 1.048.576 tokens.

El repositorio distribuye los pesos en el formato `.faf` del motor faf (mantenido por Cheblan, anteriormente fastasfuck), orientado a ejecución en GPU integrada AMD Radeon 8060S con arquitectura Strix Halo (gfx1151) sobre ROCm. La cuantización GSQ-RCO aplica anchos de bits distintos según la tolerancia de cada capa, e integra un cabezal de decodificación especulativa propio, denominado `c4-d5-r3b`, que propone hasta 5 tokens por paso (frente a los 3 del cabezal MTP nativo del checkpoint original).

La relevancia de este repositorio reside en que permite ejecutar en memoria unificada de 128 GB un MoE de 95B con capacidades de visión y contexto de 1M tokens. Es, por tanto, un caso de cuantización agresiva orientada a hardware de consumo, no un modelo nuevo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con cabezal MTP |
| Parámetros totales | 95.200 millones |
| Parámetros activos | 6.700 millones por token (512 expertos enrutados por capa, 10 seleccionados por token y 1 experto compartido) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantización | GSQ-RCO en formato `.faf` (tronco denso HT4, cabezal/latente Q8_G64, expertos nativos MXFP4) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | `.faf` (motor faf 2.1.0+); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un MoE de Mistral con 95,2B de parámetros y 6,7B activados por token, organizado en capas de expertos con 512 expertos enrutados por capa (10 seleccionados por token más 1 compartido). Admite entrada multimodal de texto e imagen y una ventana de 1M de tokens. El checkpoint original de Mistral incluye un cabezal multi-token prediction (MTP) que propone 3 tokens por adelantado; sobre él, abliter8-ai ha entrenado un cabezal adicional, `s125`, que propone hasta 5 tokens.

El empaquetado GSQ-RCO se construye sobre el pack previo de Cheblan (`weights_speedy_ht4.faf`): conserva los 913 tensores del modelo base y sustituye 15 tensores del cabezal MTP por el drafter Depth-5 `c4-d5-r3b`, destilado a partir de rollouts del objetivo GSQ-RCO de abliter8-ai. Se han verificado los 512 sesgos FP32 del enrutador byte a byte y el hash de 929 de 929 componentes tensoriales. Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto y procesamiento de imágenes (pipeline `image-text-to-text`).
- Decodificación especulativa nativa mediante cabezal MTP propio, con hasta 5 tokens propuestos por paso.
- Compatibilidad con drafter externo opcional DFlash2.
- Razonamiento, código y matemáticas: no se han documentado evaluaciones concretas en la información disponible.
- Tool calling y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (los idiomas no están listados).
- Modo de pensamiento (thinking): no disponible.

## Casos de uso

- Análisis de documentos largos con imágenes: la ventana de 1.048.576 tokens permite cargar libros, informes o expedientes completos junto con figuras y tablas sin fragmentación, algo que los modelos de 32K o 128K obligan a trocear.
- Procesamiento local en equipos con Strix Halo: al caber los pesos (50,34 GiB) en memoria unificada de 128 GB de un Radeon 8060S, es viable ejecutar un MoE de 95B sin GPU dedicada ni servidores en la nube.
- Asistentes con contexto persistente: un contexto de 1M tokens permite mantener sesiones largas con historial completo, útil en herramientas de revisión de código o atención técnica especializada.
- Extracción de información de capturas y formularios: la entrada de imagen permite digitalizar documentos escaneados y devolver campos estructurados en un único paso.
- Inferencia con decodificación especulativa: el cabezal MTP de 5 tokens está pensado para reducir la latencia en generaciones largas; conviene medirlo en el hardware objetivo antes de producción.
- Laboratorio de cuantización y benchmarking: el repositorio sirve como caso de estudio reproducible de GSQ-RCO sobre ROCm, con hashes de componentes y pruebas registradas para validar el pipeline de cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El autor solo documenta una ejecución registrada sobre AMD Radeon 8060S (128 GB de memoria unificada), Linux x86_64, motor `Cheblan/faf 2.0.1`, a 131.072 tokens de contexto. No se publican métricas de precisión ni de velocidad.

## Requisitos de hardware

- VRAM estimada: el archivo principal pesa 50,34 GiB y el conjunto de archivos grandes 53,45 GiB; hay que sumar la caché de contexto y los buffers de trabajo del motor.
- GPU recomendadas: AMD Radeon 8060S (Strix Halo, gfx1151) con 128 GB de memoria unificada, único hardware probado según el autor.
- Cabe en GPU de consumo: sí, en Strix Halo; en RTX 4090 (24 GB) o similares, no disponible con este formato.
- Opciones de despliegue: `Cheblan/faf 2.1.0+` (antes fastasfuck), con `faf-server`, `faf-webui` e imagen `ghcr.io/cheblan/faf:2.1.0`. No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles; el autor cita una mejora de prefill del +9,1 % al +13,3 % en faf 2.1.0 respecto a versiones previas para Mistral 5 Nano (4K–128K), sin valores absolutos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mistral-NanoChonk-95B-A7B-GSQ-RCO-faf | 95,2B totales / 6,7B activos | 1.048.576 | mistral-5-ecosystem-open-weight-license | HF, formato `.faf` |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95,2B totales / 6,7B activos | 1.048.576 | mistral-5-ecosystem-open-weight-license | HF, pesos originales |
| Cheblan/NemoChonk-Nano-95B-A7B-Preview-faf | 95,2B totales | 1.048.576 | no disponible | HF, formato `.faf` |
| abliter8-ai/NemoChonk-Nano-95B-A7B-DFlash2-EXL3-8bpw | 95,2B totales | no disponible | no disponible | HF, 8 bits EXL3 |

## Limitaciones y advertencias

- Hardware limitado: solo hay una ejecución registrada en Radeon 8060S con 128 GB; no hay datos de rendimiento en otras GPU ni en CPU.
- Formato propietario: los pesos solo cargan en el motor faf; no hay conversión a GGUF, safetensors ni compatibilidad con vLLM o llama.cpp documentada.
- Licencia: `mistral-5-ecosystem-open-weight-license`, con enlace a los términos del modelo base; conviene revisar sus restricciones antes de uso comercial.
- El aviso de la model card remite a `AGENTS.md` antes de la configuración; dicho archivo no está incluido en la información disponible.
- Al ser una cuantización de 50,34 GiB sobre 95,2B de parámetros (unos 4,2 bits por peso de media), cabe esperar pérdida de precisión frente al checkpoint original; no hay benchmarks que la cuantifiquen.
- Riesgo de alucinación y sesgos: no disponibles.
- Idiomas soportados: no disponible.
- Repositorio recién creado (19 de diciembre de 2026), con 0 descargas y 0 likes; el ecosistema de validación es mínimo.

## Enlaces

- Repositorio: https://huggingface.co/abliter8-ai/Mistral-NanoChonk-95B-A7B-GSQ-RCO-faf
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia del base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- Pack previo: https://huggingface.co/Cheblan/NemoChonk-Nano-95B-A7B-Preview-faf
- Drafter DFlash2: https://huggingface.co/TensorFold/NemoChonk-Nano-95B-A7B-DFlash2
- Copia EXL3 8bpw: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-DFlash2-EXL3-8bpw
- Motor faf: https://github.com/Cheblan/faf
- Parche PR #111: https://github.com/Cheblan/fastasfuck/pull/111
- Script de entrenamiento MTP: https://github.com/abliter8-ai/abliter8-ai-Mistral-NanoChonk-95B-A7B-GSQ-RCO
- Paper referencia 1: arxiv:2604.18556
- Paper referencia 2: arxiv:2605.00649
