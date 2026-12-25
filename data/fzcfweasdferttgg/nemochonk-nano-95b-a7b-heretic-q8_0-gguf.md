# fzcfweasdferttgg/NemoChonk-Nano-95B-A7B-Heretic-Q8_0-GGUF

## Resumen
NemoChonk-Nano-95B-A7B-Heretic-Q8_0-GGUF es una conversión a GGUF del modelo sintético `synthetic0x/NemoChonk-Nano-95B-A7B-Heretic`, un modelo multimodal de imagen y texto con arquitectura de mezcla de expertos (MoE) y aproximadamente 98.500 millones de parámetros totales, de los que unos 7.000 millones se activan por token (A7B). La conversión la publica el usuario `fzcfweasdferttgg` y reproduce el checkpoint base en formato GGUF con los expertos enrutados nativos en MXFP4 y los pesos densos convertidos a Q8_0.

El modelo deriva, a través del checkpoint "Heretic", de `mistralai/NemoChonk-Nano-95B-A7B-Preview` y se distribuye bajo la licencia Mistral 5 Ecosystem Open-Weight License, con condiciones específicas para uso comercial y MaaS. Es relevante porque mantiene el formato MXFP4 de los expertos sin recuantizar y porque, según la model card, admite un contexto configurado de hasta 1.048.576 tokens con caché KV en Q8_0, además de decodificación especulativa MTP (multi-token prediction) integrada.

La ficha se basa exclusivamente en los metadatos del Hub y la model card del propio repositorio; no se dispone de resultados de benchmarks ni de datos de entrenamiento publicados en la información proporcionada.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con decodificación especulativa MTP integrada |
| Parametros totales | 98.492.739.727 (~98,5B) |
| Parametros activos | ~7B (indicado por la nomenclatura A7B) |
| Longitud de contexto | Hasta 1.048.576 tokens configurados (probado en Strata NemoChonk; prompt completo de 1M no benchmarkeado) |
| Tipos de cuantizacion | Q8_0 (pesos densos, 405 tensores), MXFP4 (58 tensores de expertos enrutados), F32 (612 tensores); proyector de visión en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (licencia "other" con condiciones comerciales/MaaS) |
| Formato de pesos | GGUF (archivo principal de 55.182.847.200 bytes, 1.075 tensores) + mmproj GGUF BF16 (3.375.479.104 bytes, 277 tensores) |

## Arquitectura y entrenamiento
La arquitectura es un transformer con capas de mezcla de expertos (MoE), orientado a tareas de imagen a texto. La model card indica que el checkpoint fuente ya almacenaba los expertos enrutados en MXFP4, por lo que la conversión no ha recuantizado esos tensores desde un GGUF de precisión reducida: se han conservado nativos. Los pesos densos en BF16 se han convertido a Q8_0. El archivo principal contiene 1.075 tensores: 405 en Q8_0, 58 en MXFP4 y 612 en F32, e incluye un módulo MTP de una capa para decodificación especulativa. El modelo se acompaña de un proyector de visión Pixtral en BF16 con 277 tensores.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, la existencia de fases de RLHF o DPO, ni innovaciones adicionales más allá de lo indicado (MXFP4 en expertos, MTP embebido y soporte nativo de contexto de 1M en el motor Strata). La relación declarada con el modelo base es `base_model_relation: quantized`.

## Capacidades
- Generación de texto conversacional a partir de entrada de imagen y texto (`image-text-to-text`).
- Razonamiento y generación de código: no hay evidencia explícita en la model card; tratar como no confirmado.
- Matemáticas: no confirmado en la información disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente; el MTP embebido y el contexto de 1M habilitan casos agenticos, pero no se documentan.
- Capacidades multilingües: no disponibles.
- Decodificación especulativa MTP con profundidad 3 (según configuración verificada).
- Soporte de entrada real de imagen mediante el proyector BF16 Pixtral.
- Servido compatible con OpenAI a través del motor Strata.

## Casos de uso
- Análisis de imágenes con contexto muy largo: el modelo admite hasta 1.048.576 tokens configurados, útil para transcribir y razonar sobre documentos escaneados extensos o colecciones de capturas en una única petición, siempre que el despliegue se haga con un motor NemoChonk-capable.
- Servicio conversacional multimodal en producción: la model card verifica servido compatible con OpenAI vía Strata, lo que permite integrarlo detrás de APIs estándar para chat con imagen.
- Decodificación acelerada en GPU AMD: la configuración validada usa 4× Radeon RX 9070 XT con caché KV Q8_0 y MTP de profundidad 3, un caso realista para despliegues en hardware AMD de consumo/prosumer.
- Procesamiento por lotes de imagen-texto en pipelines de datos: el reparto MoE con ~7B parámetros activos reduce coste por token frente a un modelo denso de 95B, adecuado para tareas masivas como etiquetado o resumen de imágenes.
- Evaluación comparativa de cuantizaciones: al mantener expertos en MXFP4 y densos en Q8_0, sirve para medir el impacto de esa mezcla frente a cuantizaciones uniformes.
- I+D en decodificación especulativa: el MTP de una capa embebida con profundidad configurable 3 permite experimentar con throughput en motores compatibles.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card no reporta MMLU, HumanEval, GSM8K ni otras métricas; solo confirma el contexto configurado de 1.048.576 tokens (sin benchmarkeado de un prompt completo de 1M).

## Requisitos de hardware
- VRAM para inferencia: el repositorio pesa 58,6 GB y el GGUF principal 55,2 GB; con caché KV Q8_0 a contexto completo de 1M los requisitos crecen sustancialmente. No se ha publicado un cálculo exacto de VRAM por contexto.
- GPU validadas: 4× Radeon RX 9070 XT (configuración verificada en la model card con el motor Strata NemoChonk HIP 0.1.95).
- GPU recomendadas (A100, H100, RTX 4090): no disponibles en la información proporcionada.
- Encaje en GPU de consumo: requiere múltiples GPU de gama alta; no cabe en una sola GPU de consumo individual.
- Opciones de despliegue: motor Strata NemoChonk con soporte directo de MXFP4 en GGUF. Los runtimes GGUF genéricos y el runtime `ncx` pueden no aceptar este archivo.
- Latencia y throughput: no disponibles; no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Heretic-Q8_0-GGUF (este) | ~98,5B totales / ~7B activos MoE | 1.048.576 (configurado) | Sí (imagen-texto) | Mistral 5 Ecosystem Open-Weight | GGUF en HF |
| NemoChonk-Nano-95B-A7B-Heretic (base) | ~98,5B / ~7B | No disponible | Sí | Mistral 5 Ecosystem Open-Weight | Checkpoint original en HF |
| NemoChonk-Nano-95B-A7B-Preview | No disponible | No disponible | Sí | Mistral 5 Ecosystem Open-Weight | HF (mistralai) |

Rendimiento comparativo: no disponible (sin benchmarks publicados para ninguno de los modelos en la información suministrada).

## Limitaciones y advertencias
- Compatibilidad restringida: la model card advierte que los runtimes GGUF genéricos y el runtime `ncx` pueden no aceptar este archivo; se requiere un motor Strata NemoChonk-capable con soporte directo de MXFP4 en GGUF.
- Contexto de 1M configurado pero no benchmarkeado con prompt completo; el rendimiento real a esa longitud no está validado.
- Licencia restrictiva con condiciones comerciales y de MaaS: la Mistral 5 Ecosystem Open-Weight License incluye cláusulas comerciales/MaaS que deben revisarse en `LICENSE.md` antes de uso en producción.
- Idiomas soportados no disponibles: no se puede asumir cobertura multilingüe.
- Sesgos conocidos y riesgo de alucinación: no documentados en la información disponible.
- Estado del repositorio: 0 descargas y 0 likes, autor no oficial (`fzcfweasdferttgg`) y creado el 2026-12-25; verificar integridad con `sha256sum -c SHA256SUMS.txt` antes de usar en producción.
- Origen sintético: el modelo base proviene de `synthetic0x`, lo que añade incertidumbre sobre la procedencia y calidad del entrenamiento.

## Enlaces
- Hugging Face (este GGUF): https://huggingface.co/fzcfweasdferttgg/NemoChonk-Nano-95B-A7B-Heretic-Q8_0-GGUF
- Modelo base (Heretic): https://huggingface.co/synthetic0x/NemoChonk-Nano-95B-A7B-Heretic
- Origen upstream (Preview): https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
