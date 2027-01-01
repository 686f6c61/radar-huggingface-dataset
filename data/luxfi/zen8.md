# luxfi/zen8

## Resumen
Zen 8 (repositorio `luxfi/zen8`, edición Lux Network) es un modelo multimodal de tipo imagen-texto-a-texto desarrollado por Hanzo AI, Inc. y Zoo Labs Foundation, derivado mediante ajuste fino del checkpoint canónico `zenlm/zen8`. Se distribuye como checkpoint de entrenamiento en BF16 y emplea una arquitectura híbrida MoE con 256 expertos enrutados, 8 activos por token y una ventana máxima declarada de 1.048.576 posiciones.

El modelo está orientado a investigación abierta y a evolución federada opcional sobre `zoo.network`, con garantías de atestación post-cuántica (ML-DSA-65) y agregación tolerante a fallos bizantinos. Su relevancia radica en la combinación de contexto extremadamente largo, capacidad multimodal y un marco de entrenamiento continuo distribuido, todo bajo licencia Apache 2.0.

El repositorio ocupa 113,7 GB e incluye 33 shards safetensors principales más un artefacto de bucle de recurrencia. Los pesos totales declarados en los metadatos del Hub ascienden a 56.823.261.843 parámetros.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE multimodal híbrida (transformer con capa PLE, 256 expertos enrutados, 8 activos por token) |
| Parámetros totales | 56.823.261.843 |
| Parámetros activos | 8 de 256 expertos enrutados (conteo de parámetros activos no disponible) |
| Longitud de contexto | 1.048.576 posiciones máximas (según `config.json`) |
| Tipos de cuantización | BF16 canónico; versiones cuantizadas externas (MLX 4-bit); cuantización 1-bit BitDelta en runtime adaptativo |
| Idiomas soportados | Inglés (en), chino (zh) y multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (33 shards en BF16) |

## Arquitectura y entrenamiento
Zen 8 emplea una arquitectura MoE multimodal híbrida con 256 expertos enrutados y 8 activos por token, además de una capa PLE (`ple_layer_ids = [2]`) y una ventana de contexto máxima de 1.048.576 posiciones. La línea declarada procede de Zen 7 (`zenlm/zen7-35b-a3b`) hacia Zen 8 Genesis. Se incluye un artefacto de bucle de recurrencia (`extras/loop_manifest.json` y `extras/zen7_loop_weights.safetensors`).

El entrenamiento incorpora RLVR (refuerzo con verificación) y un esquema de evolución federada opcional sobre `zoo.network` mediante la pila en Rust `hanzo-evo`. Los nodos participantes intercambian únicamente deltas comprimidos y telemetría verificable, firmados con ML-DSA-65 (NIST FIPS 204), con agregación tolerante a bizantinos basada en recorte de norma, filtrado por similitud coseno y medias recortadas. La evaluación se separa en tres pistas: `weight_only`, `system_track` y `adaptive_zen8`, esta última con memoria adaptativa (HMEM), PLE y TTT activados. No se detallan en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades
- Generación de texto y razonamiento conversacional multi-turno.
- Procesamiento multimodal imagen-texto-a-texto.
- Capacidad multilingüe declarada (inglés, chino y multilingüe).
- Contexto de hasta 1.048.576 posiciones para documentos y conversaciones extensas.
- Enrutamiento MoE con 8 expertos activos por token para eficiencia computacional.
- Soporte de evaluación aumentada con herramientas y MCP (pista `system_track`, HIP-0300).
- Aprendizaje continuo adaptativo opcional (HMEM, PLE, TTT) con cuantización BitDelta de 1 bit.
- Participación en evolución federada con atestación post-cuántica ML-DSA-65.
- Compatibilidad con endpoints y despliegue mediante Hanzo Engine y vLLM.

## Casos de uso
- Análisis de documentos extensos: la ventana de 1.048.576 posiciones permite procesar libros completos, informes legales o bases de código sin truncamiento.
- Atención al cliente multimodal: gestiona conversaciones multi-turno con imágenes adjuntas (capturas, productos) aprovechando el pipeline image-text-to-text.
- Generación y revisión de código en pipelines: la pista `system_track` con herramientas y MCP facilita integración en flujos de CI/CD con llamadas verificadas.
- Investigación federada distribuida: nodos con `hanzo-evo` contribuyen deltas firmados sin exportar datos crudos, útil para organizaciones con restricciones de privacidad.
- Razonamiento verificado (RLVR): tareas donde se requiere comprobación formal, con soporte de pruebas verificadas por máquina publicadas en `proofs.hanzo.ai`.
- Inferencia en Apple Silicon y GPU de consumo: mediante la versión MLX 4-bit o el motor `hanzo-engine` con `mmap` sobre NVMe y offload a RAM.
- Evaluación comparativa reproducible: checkpoints BF16 con `SHA256SUMS` y revisiones fijables para estudios reproducibles.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card remite a `zenlm.io/benchmarks` (HIP-0311 SEI v1.0 y RSI Bench), al explorador de testigos `zenlm.io/witness` y a `proofs.hanzo.ai`, pero no incluye cifras concretas en el material proporcionado.

## Requisitos de hardware
- VRAM estimada: el checkpoint BF16 completo ocupa 105,86 GiB en disco (113,7 GB de repositorio), por lo que la inferencia en BF16 requiere del orden de 110-120 GiB de VRAM sin cuantizar.
- GPU recomendadas: configuraciones multi-GPU de clase A100/H100 para BF16 completo; GPUs de consumo (RTX 4090, etc.) únicamente con cuantización.
- GPU de consumo: la card indica soporte para inferencia con menos de 4 GB y menos de 8 GB de VRAM mediante pesos cuantizados y `mmap` NVMe con `hanzo-engine`.
- Apple Silicon: versión `zenlm/zen8-mlx-4bit` para servicio local.
- Opciones de despliegue: Hanzo Engine (`hanzo-engine serve -m luxfi/zen8 --port 36900`) y vLLM (`vllm serve luxfi/zen8 --dtype bfloat16 --trust-remote-code`).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Zen 8 (luxfi/zen8) | 56,8 B (MoE, 8/256 activos) | 1.048.576 | Apache 2.0 | Hugging Face, Hanzo Engine, vLLM |
| Zen 7 (zenlm/zen7-35b-a3b) | No disponible (línea declarada 35B-A3B) | No disponible | No disponible en la información | Hugging Face |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- No hay resultados de benchmarks publicados en el material disponible; el rendimiento real no puede verificarse con datos concretos.
- Riesgo de alucinación no evaluado en la información proporcionada.
- Idiomas declarados limitados a inglés, chino y multilingüe sin detalle de cobertura por idioma.
- El repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validación comunitaria; la fecha de creación y actualización es 2027-01-01.
- El uso de `--trust-remote-code` en vLLM implica ejecutar código del repositorio; debe revisarse antes de producción.
- La evolución federada en `zoo.network` es opcional y requiere opt-in explícito; conviene auditar el stack `hanzo-evo` antes de participar.
- Las funcionalidades adaptativas (HMEM, PLE, TTT) requieren runtime específico y no están disponibles en despliegues estándar.
- Licencia Apache 2.0 permite uso comercial, pero deben respetarse las atribuciones del archivo NOTICE.

## Enlaces
- Hugging Face: https://huggingface.co/luxfi/zen8
- Modelo base canónico: https://huggingface.co/zenlm/zen8
- Versión MLX 4-bit: https://huggingface.co/zenlm/zen8-mlx-4bit
- Zen 7 (línea declarada): https://huggingface.co/zenlm/zen7-35b-a3b
- Benchmarks: https://zenlm.io/benchmarks
- Testigos diagnósticos: https://zenlm.io/witness
- Pruebas formales: https://proofs.hanzo.ai
- Sitio Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Red de investigación: https://zoo.network
- Lux Network: https://lux.network
- Hanzo Network: https://hanzo.network
- SHA256SUMS: https://huggingface.co/zenlm/zen8/raw/main/SHA256SUMS
- Licencia: https://huggingface.co/zenlm/zen8/raw/main/LICENSE
- NOTICE: https://huggingface.co/zenlm/zen8/raw/main/NOTICE
