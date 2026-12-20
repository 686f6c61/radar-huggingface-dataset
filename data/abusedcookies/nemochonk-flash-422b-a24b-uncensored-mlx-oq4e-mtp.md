# AbusedCookies/NemoChonk-Flash-422B-A24B-Uncensored-MLX-oQ4e-mtp

## Resumen

NemoChonk Flash 422B A24B Uncensored MLX oQ4e MTP es una conversión cuantizada en formato MLX (Apple Silicon) del modelo Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored, a su vez una edición "abliterated" (sin mecanismos de rechazo) del Mistral 5 Flash Preview. Lo publica el usuario AbusedCookies y está orientado a ejecución local en Macs con memoria unificada, mediante cuantización mixta oMLX de 4 bits y un script opcional de streaming desde SSD para checkpoints que no caben en memoria.

El modelo es multimodal (pipeline image-text-to-text), con arquitectura Mixture-of-Experts de 422B parámetros totales y 24B activos por token, e incluye codificador de visión y una cabeza Lightning MTP (multi-token prediction) que permanece residente en memoria. El checkpoint pesa 242,88 GB (226,20 GiB), por encima de la memoria unificada de un Mac de 128 GiB, por lo que el autor documenta un modo de streaming que mantiene solo una fracción de los expertos en RAM.

Su relevancia radica en demostrar la viabilidad de ejecutar un MoE de este tamaño en hardware consumer de Apple mediante cuantización agresiva, streaming de expertos y decodificación especulativa con MTP, aunque con penalizaciones severas de latencia y sin benchmarks publicados que avalen su calidad tras la edición de rechazo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (36 capas decoder MoE) con codificador de visión y cabeza Lightning MTP |
| Parametros totales | 422B (según nomenclatura del modelo; recuento no verificado) |
| Parametros activos | 24B (según nomenclatura del modelo; recuento no verificado) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | oQ4e (oMLX enhanced level 4, grupo 64 en plan affine, grupo 128 en código; expertos enrutados en MXFP4 con grupo 32) |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | MLX safetensors (cuantizado 4-bit) |

## Arquitectura y entrenamiento

El modelo base es Mistral 5 Flash Preview, un transformer Mixture-of-Experts con 36 capas decoder MoE. La conversión aplica cuantización mixta oMLX de nivel 4 mejorado: plan affine con grupo 64, grupo 128 para código y calibración con 128 secuencias multilingües de longitud 512. Los 36 capas MoE conservan su formato original MXFP4 para expertos enrutados con grupo 32. El informe de calibración registra 269 aplicaciones de datos de importancia y 7 entradas ausentes.

La edición "uncensored" proviene de Xylolabs, que aplicó una proyección que preserva la norma usando una base de rechazo de rango 8 sobre 106 matrices BF16 dirigidas en los bloques decoder 8 a 49. El autor de esta conversión verificó que las 106 matrices difieren del checkpoint original de Mistral y que cuatro tensores de control coinciden byte a byte, sin aplicar edición adicional de rechazo. Incluye cabeza Lightning MTP para decodificación especulativa y un script opcional de streaming SSD que mantiene 64 de 512 expertos enrutados por capa en memoria (ajustable vía FLASH_RESIDENT).

## Capacidades

- Generación de texto conversacional multimodal (entrada de imagen y texto).
- Razonamiento con control de esfuerzo mediante `reasoning_effort` en niveles low, high (por defecto) y max, con etiquetas think.
- Modo de respuesta directa mediante `direct_answer: true` que prefija un bloque de pensamiento vacío en esfuerzo bajo.
- Decodificación especulativa con cabeza Lightning MTP residente en memoria.
- Capacidades multilingües: no confirmadas en la información disponible (la calibración incluyó secuencias multilingües, pero no se detallan idiomas).
- Soporte de tool calling y agentes: no documentado explícitamente en la información disponible.
- Edición "abliterated": reduce los rechazos del modelo base, con el riesgo asociado de aumentar respuestas dañinas y errores confiados.

## Casos de uso

- Ejecución local de un MoE de gran escala en Mac con Apple Silicon: mediante el script `flash_ssd.py` y streaming desde SSD, un Mac de 128 GiB puede servir el modelo con una fracción residente de expertos, útil para investigación y experimentación en hardware consumer.
- Evaluación de técnicas de cuantización extrema: el checkpoint y sus informes de calibración (`oq_imatrix_report.json`, `build.json`) permiten estudiar el impacto de oQ4e y MXFP4 en un MoE de 422B.
- Estudio de ediciones "abliterated": la auditoría de las 106 matrices BF16 y los tensores de control sirve como caso de análisis reproducible de cómo una proyección de rango 8 altera el comportamiento de rechazo.
- Pruebas de decodificación especulativa con MTP: la cabeza Lightning MTP residente permite medir ganancias de throughput en generación greedy frente a decodificación estándar en entornos MLX.
- Servidor local compatible con OpenAI: el script expone `http://127.0.0.1:11423/v1`, lo que permite integrar el modelo en clientes y pipelines que hablen la API de OpenAI para pruebas internas.
- Benchmarking de streaming de expertos: el registro de lecturas en las 36 capas y 15 ciclos MTP (`smoke.json`) sirve para caracterizar latencia de cache misses en inferencia con expertos en disco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo documenta pruebas de humo en modo greedy: 391 para 17 × 23, "Madrid" para la capital de España y 15 para 9 + 6 en modo directo, con la frase esperada en 3 de 3 prompts benignos adicionales. Estas pruebas no miden tasa de rechazo general, precisión en contexto largo, visión ni uso de herramientas.

## Requisitos de hardware

- Peso del checkpoint: 242,88 GB (226,20 GiB), superior a la memoria unificada de un Mac de 128 GiB.
- En un Apple M5 Max con 128 GiB, el servidor de streaming reportó 50,49 GiB de asignaciones MLX activas inmediatamente tras la carga, excluyendo crecimiento de contexto, búferes temporales y otros procesos.
- Configuración por defecto del streaming: 64 de 512 expertos enrutados por capa residentes (FLASH_RESIDENT=0.125); una caché mayor requiere más memoria.
- Requiere SSD local rápido para el checkpoint completo y el runtime oMLX en la revisión probada (commit ac72c2f80a8d4d4888c8d7765382e117b39c8361) con sus paquetes y kernels MLX compatibles.
- Despliegue: oMLX con servidor loopback compatible con OpenAI; no se documentan opciones vLLM, llama.cpp, Ollama ni TGI para este formato MLX.
- Latencia y throughput: no disponibles; el autor advierte que los cache misses de expertos desde disco pueden ser mucho más lentos que la inferencia en memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk Flash 422B A24B Uncensored MLX oQ4e MTP | 422B totales / 24B activos | No disponible | mistral-5-ecosystem-open-weight-license | Hugging Face, formato MLX |
| Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored | 422B totales / 24B activos | No disponible | No disponible | Hugging Face, checkpoint BF16 |
| Mistral 5 Flash Preview (original) | 422B totales / 24B activos | No disponible | Licencia Mistral 5 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La edición "abliterated" puede aumentar respuestas dañinas y errores confiados; el autor recomienda revisar las salidas antes de actuar sobre ellas.
- Las pruebas de humo no miden tasa de rechazo general, precisión en contexto largo, visión ni uso de herramientas.
- El checkpoint completo no cabe en un Mac de 128 GiB; la carga ordinaria en la app de escritorio puede intentar cargar todo el checkpoint.
- El script de streaming instala hooks en interfaces privadas de oMLX y requiere el runtime exacto; no se debe habilitar la carga de código remoto.
- La cuantización oQ4e con calibración incompleta (7 entradas ausentes) puede degradar la calidad respecto al checkpoint BF16.
- Restricciones de licencia: mistral-5-ecosystem-open-weight-license, sección 2, con atribución a Xylolabs; revisar términos antes de uso comercial.
- El recuento de parámetros no está verificado y no debe inferirse tamaño de pesos ni VRAM a partir de él.
- No se documentan idiomas soportados ni longitud de contexto.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/AbusedCookies/NemoChonk-Flash-422B-A24B-Uncensored-MLX-oQ4e-mtp
- Modelo base: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored
- Modelo original: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Metodología de Xylolabs: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored/blob/085d2d8fbd19fa7d2ab52bdc594ff7c2789c2668/BENCHMARKS.md
- Runtime oMLX: https://github.com/jundot/omlx/tree/ac72c2f80a8d4d4888c8d7765382e117b39c8361
- Script de streaming: incluido en el repo como `code/flash_ssd.py`
- Informes de auditoría y calibración: `audit.json`, `oq_imatrix_report.json`, `build.json`, `smoke.json`, `SHA256SUMS` en el repositorio
