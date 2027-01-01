# luxfi/zen8-mlx-4bit

## Resumen

Zen 8 Genesis · MLX 4-bit es un checkpoint cuantizado en formato MLX affine de 4 bits (group_size=64) de un modelo multimodal híbrido de tipo Mixture-of-Experts (MoE), con 256 expertos enrutados y 8 activos por token. Lo publica el usuario luxfi como edición "Lux Network" derivada del checkpoint canónico zenlm/zen8-mlx-4bit, obra de Hanzo AI, Inc. (San Francisco) y Zoo Labs Foundation, orientado a nodos L0/L1 de Lux Network con atestación post-cuántica e inferencia verificable on-chain.

El modelo está pensado para ejecutarse en Apple Silicon mediante la librería MLX y para despliegue en redes federadas de investigación en vivo (zoo.network), donde los operadores pueden optar por participar en rondas de evolución federada. Su relevancia radica en combinar un MoE multimodal de gran capacidad con una huella en disco de 29,43 GiB, cuantización de 4 bits y un modo adaptativo que incluye bancos de memoria NVMe mapeados en RAM, recursión (TTT) y actualizaciones BitDelta de 1 bit.

El repositorio ocupa 31,6 GB, usa 7 shards de safetensors indexados y declara una longitud máxima de 1.048.576 posiciones en config.json. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal híbrida (256 expertos enrutados, 8 activos por token, ple_layer_ids = [2]) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (la ficha indica 8 expertos activos por token, sin cifra de parámetros activos) |
| Longitud de contexto | 1.048.576 posiciones (según config.json) |
| Tipos de cuantizacion | 4-bit affine MLX (group_size=64); 1-bit BitDelta en modo adaptativo |
| Idiomas soportados | inglés (en) y chino (zh), con etiqueta multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX affine 4-bit en safetensors; 7 shards .safetensors indexados; artefacto recurrente complementario en safetensors; SHA256SUMS para verificación |

## Arquitectura y entrenamiento

Zen 8 se presenta como un modelo multimodal híbrido MoE con 256 expertos enrutados y 8 activos por token, con el mecanismo PLE aplicado en la capa 2 (ple_layer_ids = [2]) y una ventana máxima de 1.048.576 posiciones declarada en config.json. La lineage declarada parte de zenlm/zen7-35b-a3b (Zen 7 → Zen 8 Genesis). El formato es cuantización affine 4-bit de MLX con block size 64, repartida en siete shards .safetensors y acompañada de un artefacto de bucle recurrente (extras/loop_manifest.json y extras/zen7_loop_weights.safetensors), que sugiere una capa recurrente o de peso compartido entre iteraciones.

El entrenamiento se describe en el marco de "Public Live Research": el checkpoint canónico de 16 bits BF16 es zenlm/zen8, y el repo MLX 4-bit derivado se obtiene por cuantización. Entre los mecanismos mencionados en la model card figuran RLVR, evolución federada (hanzo-evo), decodificación especulativa, TTT (test-time training), HMEM (bancos de memoria NVMe mmap con firma ML-DSA-65) y PLE. La evaluación se separa en tres pistas explícitas bajo la nomenclatura HIP-0311: weight_only (checkpoint estático sin herramientas), system_track (con herramientas/MCP y recuperación) y adaptive_zen8 (con HMEM, PLE y TTT activos). La interpretación de términos como PLE, HMEM o TTT no está desarrollada en la documentación proporcionada, por lo que conviene verificarla en los enlaces del repositorio.

## Capacidades

- Generación de texto conversacional y multimodal (pipeline image-text-to-text), con entrada de imágenes y texto.
- Enrutado MoE con 8 expertos activos por token sobre un total de 256, orientado a escalar capacidad sin multiplicar el coste por token.
- Razonamiento de múltiples pasos y uso de herramientas en la pista system_track, con soporte de MCP según HIP-0300.
- Decodificación especulativa configurable (utilizada con ajustes idénticos en comparaciones emparejadas).
- Continua learning opcional mediante TTT, HMEM y actualizaciones BitDelta en modo adaptive_zen8.
- Participación opcional en aprendizaje federado (hanzo-evo federate) con agregación bizantino-resiliente y firma ML-DSA-65 de cada delta.
- Capacidades multilingües declaradas: inglés y chino, con etiqueta genérica multilingual.
- Ventana de contexto muy amplia (1.048.576 posiciones) para documentos largos o conversaciones extensas.
- No se mencionan capacidades específicas de audio, visión pura (solo image-text-to-text) ni modo de razonamiento tipo etiquetas think; no disponible información adicional al respecto.

## Casos de uso

- Asistente conversacional con contexto extenso: la ventana de 1.048.576 posiciones permite mantener hilos de diálogo o documentos completos sin truncar; útil para atención al cliente multirronda o asistencia documental en Apple Silicon.
- Análisis de documentos y capturas de pantalla: con pipeline image-text-to-text se puede pasar una imagen junto a instrucciones para extraer información estructurada o resúmenes; encaja en flujos de trabajo de escritorio para usuarios en macOS.
- Agentes con uso de herramientas (MCP): la pista system_track con retrieval y llamadas MCP permite construir agentes que consultan bases externas antes de responder, controlar la verificación de fuentes y reducir alucinaciones al anclar la salida en recuperación.
- Inferencia local en Apple Silicon: al ser un paquete MLX 4-bit con 29,43 GiB en disco y 7 shards, puede servirse con mlx_lm.generate o hanzo-engine en estaciones Apple Silicon, útil para prototipado offline sin depender de la nube.
- Investigación federada y despliegue en red: operadores que optan por zoo.network pueden ejecutar hanzo-evo federate para contribuir deltas cuantizados por lotes, con deltas firmados por ML-DSA-65 y agregación robusta; caso de uso orientado a experimentos de entrenamiento que no exponen datos fuera del nodo.
- Evaluación reproducible de investigaciones MoE: el repositorio incluye SHA256SUMS y permite fijar una revisión concreta (--revision), lo que sirve para artículos, pruebas de regresión y comparativas controladas bajo HIP-0311.
- Servicio de inferencia verificable on-chain: la descripción indica "verifiable on-chain inference" para nodos L0/L1 de Lux Network, escenario que puede interesar a proyectos que certifiquen resultados de inferencia en cadena.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numéricos en la información disponible. La model card remite a zenlm.io/benchmarks (HIP-0311 SEI v1.0 y RSI Bench), zenlm.io/witness y proofs.hanzo.ai, pero no incluye cifras concretas de MMLU, HumanEval, GSM8K ni comparativas emparejadas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repo pesa 29,43 GiB en disco (incluido el artefacto recurrente), pero no se detalla la VRAM necesaria en la documentación proporcionada; la model card menciona despliegue en "Consumer-GPU & Edge serving (< 4 GB / < 8 GB VRAM)" solo como referencia general de otro packaging, sin aclarar la categoría de este repositorio.
- GPU recomendadas: no disponible de forma concreta; el backend declarado es MLX, por lo que el objetivo principal es Apple Silicon (series M). La model card menciona GPU de consumo y edge, sin listar modelos específicos (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: no confirmado; el modelo está empaquetado para MLX (macOS/Apple Silicon) y la documentación sugiere servir cuantizaciones en rangos <4 GB o <8 GB mediante NBME con host-RAM offloading, pero no atribuye estos límites a este zip.
- Opciones de despliegue: mlx_lm.generate (MLX LM), hanzo-engine serve (puerto 36900), y descarga verificable con hf download más shasum. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| luxfi/zen8-mlx-4bit | no disponible (MoE 256 expertos, 8 activos) | 1.048.576 | sin cifras publicadas | Apache 2.0 | MLX 4-bit, repo de 31,6 GB |
| zenlm/zen8-mlx-4bit (canónico) | no disponible (mismo linaje) | 1.048.576 según config del derivado | sin cifras | Apache 2.0 (según derivado) | disponible en HF |
| zenlm/zen8 (16-bit BF16) | no disponible | no disponible | sin cifras | Apache 2.0 (según derivado) | checkpoint canónico de entrenamiento |
| zenlm/zen7-35b-a3b | nombre sugiere 35B totales / 3B activos | no disponible | sin cifras | no disponible | HF |

No se dispone de datos suficientes en la información proporcionada para construir una comparativa numérica con alternativas de terceros de igual tamaño (por ejemplo, otros MoE abiertos); no disponible.

## Limitaciones y advertencias

- Sesgos: no se documentan análisis de sesgo, seguridad ni red-teaming en la model card. Al estar entrenado principalmente en inglés y chino, es previsible un rendimiento inferior en castellano u otros idiomas, pero no hay mediciones disponibles.
- Alucinación: es un modelo de lenguaje multimodal; no hay evidencias de evaluación de fidelidad en la información disponible. El uso de la pista system_track con retrieval/MCP es una mitigación operativa sugerida por la propia model card, no una garantía medida.
- Evaluación dependiente del runtime: las cifras SI o benchmarks HIP-0311 solo son válidas en la pista declarada; mezclar weight_only con adaptive_zen8 o system_track produce comparaciones no equivalentes. La versión 4-bit MLX cuantizada puede degradarse frente al checkpoint BF16; no hay cifras de esa degradación.
- Tamaño de contexto: 1.048.576 posiciones es una capacidad declarada en config.json, pero no hay validación publicada de la calidad efectiva a esa longitud; la ventana práctica en memoria es un riesgo a medir antes de producción.
- Licencia: Apache 2.0 permite uso comercial y modificación, siempre que se mantengan las atribuciones de NOTICE; las etiquetas "public-live-research" y la participación en la evolución federada de zoo.network son opt-in y no alteran la licencia, pero exigen consentimiento explícito.
- Madurez del repositorio: clon creado y actualizado el mismo día (2027-01-01), con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia pública de uso en producción.
- Dependencias exóticas: hanzo-engine, extras/loop_manifest.json, HMEM, PLE, TTT, ML-DSA-65 y BitDelta aparecen en la documentación sin definición técnica detallada; verificar compatibilidad, versión de MLX y firma de shards con SHA256SUMS antes de desplegar.
- Seguridad post-cuántica: la atestación ML-DSA-65 es una propiedad del flujo de evolución federada; no se describe cómo afecta a la inferencia local ni qué canal criptográfico se usa.
- No hay información sobre uso intensivo de memoria en Apple Silicon, latencia ni consumo energético; se desaconseja asumir rendimiento de GPU discreta en MLX.

## Enlaces

- [Repositorio en Hugging Face: luxfi/zen8-mlx-4bit](https://huggingface.co/luxfi/zen8-mlx-4bit)
- [Checkpoint canónico 16-bit BF16: zenlm/zen8](https://huggingface.co/zenlm/zen8)
- [Base del repo: zenlm/zen8-mlx-4bit](https://huggingface.co/zenlm/zen8-mlx-4bit)
- [Linaje declarado: zenlm/zen7-35b-a3b](https://huggingface.co/zenlm/zen7-35b-a3b)
- [SHA256SUMS](https://huggingface.co/zenlm/zen8-mlx-4bit/raw/main/SHA256SUMS)
- [LICENSE](https://huggingface.co/zenlm/zen8-mlx-4bit/raw/main/LICENSE)
- [NOTICE](https://huggingface.co/zenlm/zen8-mlx-4bit/raw/main/NOTICE)
- [Sitio Zen LM](https://zenlm.io)
- [Benchmarks Zen LM](https://zenlm.io/benchmarks)
- [Satori Witness Explorer](https://zenlm.io/witness)
- [Hanzo AI](https://hanzo.ai)
- [Hanzo Network](https://hanzo.network)
- [Proofs de Hanzo](https://proofs.hanzo.ai)
- [Zoo Labs Foundation](https://zoo.ngo)
- [Zoo Network](https://zoo.network)
- [Lux Network](https://lux.network)
