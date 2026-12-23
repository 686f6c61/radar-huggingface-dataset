# CyprienDubois/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-DFlash2-Basalt-Vision

## Resumen
Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-DFlash2-Basalt-Vision es un paquete en formato Basalt (versión 2) publicado por el usuario CyprienDubois. Se trata de una conversión local, no oficial, del modelo Qwen4-35B-A3B en su variante cuantizada GSQ-RCO IQ3_XXS elaborada por ISTA-DASLab, a la que se añaden el proyector de visión BF16 de Qwen4, la tabla PLE (per-layer token embedding / n-gram) en BF16 y un drafter RadixArk DFlash2 para decodificación especulativa. Todo ello empaquetado para el motor Basalt-RTX40 v0.3.16 (sm_89, RTX 40).

El modelo subyacente es un transformer MoE de 35.000 millones de parámetros totales con 3.000 millones activos por token, orientado a generación de texto, razonamiento, código y visión. La relevancia de este paquete es práctica: permite servir una variante multimodal del modelo en GPUs de consumo de la serie RTX 40 con cuantización agresiva (IQ3_XXS) y aceleración por drafter, con instrucciones de despliegue y hashes verificables.

El repo tiene 59,6 GB, licencia Apache 2.0 y 0 descargas en el momento de la consulta. No es una release oficial de Qwen, ISTA-DASLab ni RadixArk; el autor declara explícitamente que no hubo entrenamiento ni fine-tuning, solo reempaquetado de artefactos fijados por revisión y SHA-256.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con proyector de visión y tabla PLE (n-gram) BF16 |
| Parámetros totales | 35B (según nombre del modelo; no se detalla desglose) |
| Parámetros activos | 3B (según nombre del modelo) |
| Longitud de contexto | Hasta 524.288 tokens en la receta de servicio documentada (`--max-context 524288`) |
| Tipos de cuantización | IQ3_XXS (expertos), Q8_0 (proyecciones del drafter y matrices QSA attn_k/attn_v/output), BF16 (PLE y proyector de visión) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (versión 2), 15 secciones; empaquetado desde GGUF y safetensors |

## Arquitectura y entrenamiento
El paquete se construye a partir de tres artefactos upstream fijados por revisión: los shards GGUF IQ3_XXS de ISTA-DASLab (expertos y tabla PLE BF16), el proyector de visión BF16 `mmproj-Qwen4-35B-A3B-BF16.gguf` (902.822.048 bytes) y el drafter `RadixArk/Qwen4-35B-A3B-Dflash2` (`model.safetensors`). El conversor de Basalt-RTX40 v0.3.16 genera 14 secciones para el paquete de visión (59.124.812.891 bytes) y añade una 15ª sección `dflash2` tras adjuntar el drafter (59.554.739.279 bytes, SHA-256 `4959f41c...`). Los expertos no se recuantizan; la tabla PLE se conserva byte a byte; el proyector de visión no se cuantiza.

Innovaciones técnicas del empaquetado: (1) decodificación especulativa mediante drafter DFlash2 con `--spec 8`; (2) bloques `blk.40.nextn.*` (next-n/MTP) descartados por el conversor, de modo que el único drafter es DFlash2; (3) redondeo Q8_0 de 20 matrices QSA (`attn_k`, `attn_v`, `output`) y de las proyecciones del drafter (fc, q/k/v/o, gate/up/down); (4) verificación del paquete con `--verify` reportando 1022 tensores comprobados y 0 diferencias. No se documenta información sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF/DPO.

## Capacidades
- Generación de texto y razonamiento en un modelo MoE de 35B totales / 3B activos.
- Procesamiento de imágenes mediante proyector de visión BF16 (`vision/mmproj` + `vision/text_vocab`), con límite de 64–16.384 tokens fusionados por imagen.
- Decodificación especulativa con drafter DFlash2 (aceleración de inferencia, `--spec 8`).
- Contexto largo de hasta 524.288 tokens con KV en int8 y `--kv-resident 20480`.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Vídeo: explícitamente no declarado ni validado (solo imágenes).

## Casos de uso
- Inferencia multimodal local en RTX 40: servir el paquete con Basalt-RTX40 v0.3.16 permite ejecutar un MoE de 35B con visión en GPUs consumer de la serie RTX 40 (sm_89) usando cuantización IQ3_XXS y presupuesto de VRAM acotado (`--vram-reserve-mib 544`, `--resident-budget-gib 8`).
- Análisis de documentos con imágenes y contexto largo: la combinación de ventana de 524.288 tokens y proyector de visión permite procesar informes extensos con figuras o capturas, siempre que cada imagen respete el límite de 64–16.384 tokens fusionados.
- Evaluación del formato Basalt y del motor Basalt-RTX40: el paquete incluye `convert/convert.sh`, `convert/section-shas.txt` y `SHA256SUMS.txt`, lo que lo hace útil como caso de prueba reproducible de conversión, verificación y servicio.
- Benchmarking de decodificación especulativa: comparar rendimiento con y sin `--drafter dflash2 --spec 8` para medir la ganancia del drafter RadixArk en cargas de generación.
- Despliegue con caché KV en int8 y contexto extendido: útil en escenarios de resumen o recuperación sobre corpus largos donde el coste de VRAM del KV cache es el cuello de botella (`--kv int8 --kv-resident 20480`).
- Prototipado de asistentes visuales en local: al no requerir infraestructura cloud y tener licencia Apache 2.0, sirve para pruebas de concepto de asistentes que combinan texto e imagen en entornos con GPUs RTX 40.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita; el paquete pesa 59,6 GB y la receta de servicio usa `--resident-budget-gib 8`, `--ram-reserve-mib 8192`, `--checkpoint-pool-mib 256`, `--vram-reserve-mib 544` y `--kv-resident 20480`, lo que indica un diseño con offload parcial a RAM y presupuesto de VRAM acotado.
- GPU recomendadas: RTX 40 series (sm_89) según el motor Basalt-RTX40 v0.3.16; no se documentan A100, H100 ni otras.
- GPU consumer: sí, específicamente RTX 40 (sm_89); no se detallan modelos concretos (4090, 4080, etc.).
- Opciones de despliegue: motor Basalt-RTX40 v0.3.16 (fork de FahadAlAlawi). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: no disponibles; se menciona decodificación especulativa con `--spec 8` y `--prefill 32768 --max-running 1`, pero sin cifras medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| CyprienDubois/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-DFlash2-Basalt-Vision | 35B totales / 3B activos | 524.288 (receta) | Apache 2.0 | `.basalt` v2 | Visión + drafter DFlash2; conversión no oficial |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B / 3B | No disponible | No disponible | GGUF | Fuente upstream de expertos, PLE y proyector |
| Qwen/Qwen4-35B-A3B | 35B / 3B | No disponible | No disponible | No disponible | Modelo base original |
| RadixArk/Qwen4-35B-A3B-Dflash2 | No disponible | No disponible | No disponible | safetensors | Drafter de decodificación especulativa |

## Limitaciones y advertencias
- No es una release oficial: el autor declara que es una conversión local para evaluar el formato Basalt y su motor; no debe tratarse como distribución oficial de Qwen, ISTA-DASLab ni RadixArk.
- Sin entrenamiento ni fine-tuning: los pesos proceden de artefactos upstream reempaquetados; cualquier limitación del modelo base se hereda.
- Cuantización agresiva IQ3_XXS: puede degradar calidad respecto a BF16/FP16, especialmente en tareas sensibles a precisión numérica.
- Visión limitada a imágenes: el vídeo no está declarado ni validado; el límite por imagen es de 64–16.384 tokens fusionados.
- Dependencia de un motor específico: validado solo con Basalt-RTX40 v0.3.16 (sm_89); no hay garantía de funcionamiento en otras GPUs o motores.
- Verificación manual obligatoria: el motor no tiene flag `--verify-pack-sha`, por lo que hay que comprobar el SHA-256 del paquete antes de servir.
- Idiomas soportados, sesgos, riesgo de alucinación y comportamiento en tool calling no están documentados en la información disponible.
- Restricciones comerciales: licencia Apache 2.0 permite uso comercial, pero al ser un reempaquetado conviene revisar las licencias de los artefactos upstream (no detalladas aquí).
- 0 descargas y 0 likes: paquete muy reciente (creado el 2026-12-23) sin validación comunitaria.

## Enlaces
- Hugging Face: https://huggingface.co/CyprienDubois/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-DFlash2-Basalt-Vision
- Modelo base (GGUF): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Basalt-RTX40 v0.3.16 (fork FahadAlAlawi): no se proporciona URL en la información disponible; el autor indica el tarball `$HOME/opt/basalt-rtx40-v0.3.16-linux-x64` con SHA-256 `0f1fe7f1fa37e9664eaf73efacc6cbe995e8a7496af190288b09f6cc0c5f3ac7`.
