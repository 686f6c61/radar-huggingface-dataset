# HCHs/NemoChonk-Flash-422B-A24B-Preview-DT-Q1

## Resumen

NemoChonk-Flash-422B-A24B-Preview-DT-Q1 es una cuantización comunitaria de tipo Q1 publicada por el usuario HCHs sobre el checkpoint nativo HCHs/NemoChonk-Flash-422B-A24B-Preview-DT-Native, que a su vez deriva del modelo Mistral NemoChonk-Flash-422B-A24B-Preview. El modelo es una arquitectura de mezcla de expertos (MoE) con 422.000 millones de parámetros totales y 24.000 millones activos por token, orientada a inferencia de texto y visión mediante el motor doit sobre entornos ROCm.

La particularidad de esta versión es su formato de cuantización extremo a 1 bit: cada peso se representa con un bit de signo más un selector de vector de magnitudes de cuatro elementos, con identificadores vectoriales de 6 bits para W1 y de 2 bits para W2. Solo se recuantizan las matrices W1 y W2 de las 18.432 FFN enrutadas principales; el núcleo compartido, la atención, el enrutamiento, el tokenizador y el codificador de visión se mantienen byte a byte idénticos a la versión nativa. Los pesos enrutados ocupan 2,119 bits por peso con metadatos incluidos y los tres archivos suman 150,21 GB.

La relevancia de esta publicación es experimental: demuestra una ruta para ejecutar un MoE de 422B con 24B activos en hardware de consumo (Radeon 8060S de 64 GiB en el caso documentado) con cachés KV independientes para el modelo principal y el módulo MTP, a costa de tráfico intensivo de SSD y de una pérdida de calidad mensurable pero acotada en diagnósticos sintéticos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer con 18.432 FFN enrutadas principales, expertos compartidos, atención, enrutamiento y módulo MTP (multi-token prediction) |
| Parámetros totales | 422.000 millones |
| Parámetros activos | 24.000 millones |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q1 (1 bit de signo + selector de vector de magnitudes; W1 con IDs de 6 bits, W2 con IDs de 2 bits); expertos draft (512 MTP) en MXFP4 original; escalas E8M0 comprimidas sin pérdida a 2 bits con excepciones; cachés KV en BF16, FP8 E4M3FN y FP4 E2M1 |
| Idiomas soportados | No disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (etiqueta `other`) |
| Formato de pesos | Contenedor propio `.dt` (`flash-core.dt`, `flash-experts.dt`, `flash-vision.dt`) para el motor doit; los bits MXFP4 de los expertos draft se conservan en sus bytes originales |

## Arquitectura y entrenamiento

El modelo base es un MoE de 422B parámetros totales y 24B activos que combina atención transformer clásica con expertos compartidos y 18.432 FFN enrutadas, más un módulo MTP que añade 512 expertos draft dedicados a decodificación especulativa. La cuantización Q1 registrada en esta ficha no implica ningún reentrenamiento ni ajuste fino: el proceso parte del release nativo verificado y recuantiza únicamente W1 y W2 de las FFN enrutadas principales. El núcleo (expertos compartidos, atención, enrutamiento, pesos comunes de MTP y tokenizador) y el codificador de visión con su adaptador se copian byte a byte del original; el codificador de visión se carga bajo demanda.

El esquema de codificación Q1 almacena un bit de signo por peso y un selector de vector de magnitudes de cuatro elementos; el selector usa 6 bits de ID en W1 y 2 bits de ID en W2, lo que da una ocupación final de 2,119 bits por peso incluyendo metadatos. Las escalas E8M0 originales se comprimen sin pérdida a un flujo de código de 2 bits con excepciones, y los 512 expertos MTP mantienen el MXFP4 original. El autor documenta un diagnóstico sintético de siguiente token con 77,63 % de acuerdo con el modelo nativo y una KL media de 0,24296 nats, que no establece paridad de calidad general ni de contexto largo. No hay datos sobre composición del dataset, Tokens de entrenamiento ni uso de RLHF o DPO.

## Capacidades

- Generación de texto autoregresiva sobre una arquitectura MoE con 24B parámetros activos por token.
- Decodificación especulativa mediante módulo MTP con 512 expertos draft en MXFP4.
- Comprensión de imágenes mediante codificador de visión y adaptador nativos cargados bajo demanda (`flash-vision.dt`).
- Selección independiente y combinable de precisión de caché KV: BF16, FP8 E4M3FN y FP4 E2M1, tanto en el modelo principal como en MTP.
- Ejecución servida a través del motor doit con API compatible con chat (ID de modelo `doit-flash-q1`) y panel de monitorización en `127.0.0.1:8080/monitor`.
- Verificación de integridad de pesos y escalas mediante script incluido (`verify_flash_quant.py`) y ficheros de checksums.
- Idiomas y capacidades de tool calling o agentes: no disponible en la información proporcionada.

## Casos de uso

- **Evaluación experimental de cuantización extrema MoE**: usar los scripts de diagnóstico incluidos (`flash-quant-quality-v2.json`) para medir acuerdo con el modelo nativo y KL media antes de adoptar Q1 en cualquier flujo productivo.
- **Inferencia local en GPU de consumo de 64 GiB**: el autor documenta generación corta con MTP3 en una Radeon 8060S con Windows y ROCm, pensado para prototipado y pruebas de concepto más que para producción.
- **Estudio de decodificación especulativa con MTP**: los 512 expertos draft en MXFP4 permiten medir aceleración de decodificación comparando frente al modelo principal con la misma caché KV (BF16, FP8 o FP4).
- **Exploración multimodal de bajo presupuesto de memoria**: cargando `flash-vision.dt` bajo demanda, el modelo puede incorporar imágenes sin mantener el codificador de visión residente en todo momento.
- **Investigación sobre compresión de escalas E8M0**: la codificación sin pérdida a flujo de 2 bits con excepciones es reutilizable como referencia para otros esquemas de cuantización de MoE.
- **Benchmarking de tráfico de SSD**: el propio autor indica que, en sistemas de 64 GiB, la inferencia de texto espera tráfico sustancial de disco; sirve para caracterizar el coste real de servir un MoE de este tamaño con pesos en almacenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de calidad documentado es el diagnóstico sintético de siguiente token con 77,63 % de acuerdo con el modelo nativo y KL media de 0,24296 nats, que el autor advierte explícitamente que no establece paridad de calidad general, de contexto largo ni de precisión en visión.

## Requisitos de hardware

- **Tamaño en disco**: 150,21 GB para los tres archivos `.dt`.
- **Memoria del sistema**: el autor menciona sistemas de 64 GiB con tráfico sustancial de SSD para inferencia de texto; no se especifica VRAM mínima.
- **GPU recomendada**: el único hardware documentado es una Radeon 8060S (APU con memoria unificada de 64 GiB) en Windows con ROCm e HIP RTC.
- **GPU de centros de datos**: no disponible. El flujo de ejecución está descrito exclusivamente para ROCm y el motor doit.
- **Opciones de despliegue**: motor doit (servidor propio `server.py`, interfaz de chat y monitor); vLLM, llama.cpp, Ollama y TGI no están soportados en la documentación proporcionada.
- **Latencia y throughput**: no disponibles; el autor solo describe inferencia experimental con alto tráfico de SSD.

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye referencias ni resultados de modelos alternativos de tamaño o tarea comparables.

## Limitaciones y advertencias

- La cuantización es con pérdida y el autor advierte de salidas incorrectas o repetitivas; conserva la versión nativa para recuperación sin pérdida.
- Los diagnósticos publicados (77,63 % de acuerdo y KL 0,24296 nats) son sintéticos y de longitud corta; no acreditan calidad general, paridad en contexto largo ni precisión en visión.
- La inferencia de texto se marca como experimental y puede generar tráfico sustancial de SSD en sistemas de 64 GiB.
- No hay información sobre idiomas soportados, sesgos conocidos, riesgo de alucinación ni comportamiento en contextos largos.
- Solo se documenta soporte sobre ROCm con HIP RTC; no se indica compatibilidad con CUDA ni con pilas de inferencia habituales.
- La licencia es la Mistral 5 Ecosystem Open-Weight License, con condiciones comerciales específicas que deben revisarse íntegramente antes de cualquier uso comercial; este derivado no implica afiliación con Mistral.
- Los datos de la ficha reflejan 0 descargas y 0 me gusta, y el modelo se creó el 28 de diciembre de 2026, por lo que la validación externa es mínima.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HCHs/NemoChonk-Flash-422B-A24B-Preview-DT-Q1
- Modelo nativo base: https://huggingface.co/HCHs/NemoChonk-Flash-422B-A24B-Preview-DT-Native
- Checkpoint original de Mistral: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview/tree/5941d164b2d55751022d52304750b9878eafac29
- Motor doit: https://github.com/hanchangha1127/doit
- Guía de configuración: https://github.com/hanchangha1127/doit/blob/main/agent.md
- Formato de cuantización: https://github.com/hanchangha1127/doit/blob/main/docs/quant.md
- Árbol de archivos del modelo: https://huggingface.co/HCHs/NemoChonk-Flash-422B-A24B-Preview-DT-Q1/tree/main
- Licencia: https://huggingface.co/HCHs/NemoChonk-Flash-422B-A24B-Preview-DT-Q1/blob/main/LICENSE.md
