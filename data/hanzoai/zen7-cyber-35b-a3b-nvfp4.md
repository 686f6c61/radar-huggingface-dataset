# hanzoai/zen7-cyber-35b-a3b-nvfp4

## Resumen

Zen 7 Cyber 35B-A3B NVFP4 es un modelo MoE (mixture of experts) especializado en ciberseguridad defensiva, análisis de vulnerabilidades e ingeniería de detección, desarrollado por Hanzo AI, Inc. junto con Zoo Labs Foundation. Se trata de una variante de la familia Zen 7 que parte del modelo base `zenlm/zen7-cyber-35b-a3b-nvfp4`, del cual esta edición de Hanzo es un fine-tune orientado a su despliegue en Hanzo Cloud, `api.hanzo.ai` y `hanzo-engine`.

El modelo combina una arquitectura híbrida MoE con 35.000 millones de parámetros totales y 3.000 millones activos por token, lo que reduce el coste computacional por inferencia frente a un modelo denso de tamaño equivalente. Incorpora además 57 tensores densos especializados fusionados sobre el backbone MoE compartido, pesos de recurrencia complementarios y una ventana máxima configurada de 1.048.576 posiciones en `config.json`.

Su relevancia actual radica en dos factores: la cuantización NVFP4 (formato FP4 de NVIDIA) que reduce el peso del repositorio a 46,9 GB, y su enfoque específico en tareas de seguridad con soporte declarado para MCP (Model Context Protocol) y flujos agénticos, lo que lo hace apto para entornos empresariales de análisis y monitorización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hybrid MoE (`qwen4_moe`), 40 capas, 256 expertos enrutados con 8 activos por token, `ple_layer_ids = [2]` |
| Parametros totales | 35B (A3B: 3B activos por token) |
| Parametros activos | 3B |
| Longitud de contexto | 1.048.576 posiciones maximas en `config.json` |
| Tipos de cuantizacion | NVFP4 (FP4 de NVIDIA), etiqueta adicional de 8-bit via modelopt |
| Idiomas soportados | Ingles y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (124.267 tensores en 7 shards, 46.877.916.172 bytes; pesos de recurrencia complementarios en `extras/zen7_loop_weights.safetensors`) |

## Arquitectura y entrenamiento

La arquitectura declarada es un MoE híbrido con 40 capas y 256 expertos enrutados, de los cuales 8 se activan por token. El campo `ple_layer_ids = [2]` indica la existencia de una capa de embedding posicional o positional layer embedding en la capa 2. El modelo incorpora además 57 tensores densos específicos del dominio de ciberseguridad fusionados sobre el backbone MoE compartido, y un conjunto de pesos de recurrencia complementarios (`zen7_loop_weights.safetensors`, 24.549.824 bytes) que sugieren un mecanismo de procesamiento iterativo o de bucle.

No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron técnicas de RLHF, DPO u otras estrategias de alineación. Tampoco se especifica el proceso de cuantización NVFP4 más allá de la referencia a NVIDIA NVFP4 y la etiqueta `modelopt`. El identificador de arquitectura `qwen4_moe` sugiere una familia tipo Qwen MoE, pero no se confirma en la documentación proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline `image-text-to-text`).
- Procesamiento de entradas de imagen y texto combinadas, según el pipeline declarado.
- Especialización en ciberseguridad defensiva, análisis de vulnerabilidades e ingeniería de detección.
- Soporte declarado para MCP (Model Context Protocol), orientado a integración con herramientas y agentes.
- Capacidades multilingües además del inglés.
- Orientado a flujos agénticos y de razonamiento multi-paso según la descripción del autor.
- No se documentan explícitamente capacidades de tool calling, function calling, matemáticas avanzadas ni modo de razonamiento extendido (thinking), por lo que deben considerarse no verificadas.

## Casos de uso

- Análisis de vulnerabilidades en pipelines de seguridad: el modelo puede revisar descripciones de CVE, parches y configuraciones para señalar patrones de riesgo, aprovechando su especialización declarada en vulnerability analysis.
- Ingeniería de detección: generación y refinamiento de reglas de detección (por ejemplo, firmas YARA o reglas Sigma) a partir de descripciones de incidentes en lenguaje natural, con validación iterativa mediante MCP.
- Triaje de alertas SOC: clasificación y priorización de alertas de seguridad en conversaciones multi-turno con contexto largo, gracias a la ventana configurada de 1.048.576 posiciones.
- Asistente de respuesta a incidentes: soporte a analistas durante investigaciones activas, resumiendo evidencia textual e imágenes adjuntas (capturas, diagramas) gracias al pipeline image-text-to-text.
- Automatización de revisiones de configuración: verificación de hardening de sistemas y comparación con baselines de seguridad en flujos agénticos.
- Integración en herramientas de desarrollo seguras: asistencia en revisión de código orientada a seguridad dentro de pipelines internos, con la ventaja de la licencia Apache 2.0 para uso comercial.
- Despliegue en entornos empresariales con Hanzo Cloud o `hanzo-engine`: el modelo está empaquetado específicamente para `api.hanzo.ai` y el motor propietario de Hanzo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card enlaza a `zenlm.io/benchmarks` (HIP-0311 SEI v1.0 y RSI Bench) y a `zenlm.io/witness` (diagnósticos Satori Witness Explorer) y `proofs.hanzo.ai`, pero no se incluyen cifras concretas en la documentación proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 46,9 GB en disco en formato NVFP4. La VRAM necesaria para cargar los pesos en GPU es del orden de 47 GB más el overhead de activaciones y KV cache; no se proporciona una cifra oficial.
- GPU recomendadas: NVIDIA con soporte nativo de NVFP4 (Blackwell, serie B200 y superiores). El formato NVFP4 es específico de NVIDIA y requiere hardware compatible; no se documenta compatibilidad con generaciones anteriores.
- Cabe en GPU consumer: no se confirma. Por tamaño de pesos (46,9 GB) excede la VRAM de GPU consumer actuales (RTX 4090 con 24 GB, RTX 5090 con 32 GB), por lo que se requeriría descarga parcial o cuantización adicional no documentada.
- Opciones de despliegue: `hanzo-engine` (comando `hanzo-engine serve -m hanzoai/zen7-cyber-35b-a3b-nvfp4 --port 36906`) y vLLM (`vllm serve ... --trust-remote-code`). No se documenta soporte para llama.cpp, Ollama ni TGI, y el formato NVFP4 probablemente limita estas opciones.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zen 7 Cyber 35B-A3B NVFP4 (este) | 35B totales / 3B activos | 1.048.576 | Ciberseguridad defensiva y MCP | Apache 2.0 | Hugging Face, Hanzo Cloud |
| `zenlm/zen7-cyber-35b-a3b-nvfp4` | 35B / 3B activos | 1.048.576 | Maestro canonico del que deriva este | Apache 2.0 | Hugging Face |
| `zenlm/zen7-35b-a3b-nvfp4` | 35B / 3B activos | 1.048.576 | Base general Zen 7 del que deriva el Cyber | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks ni de comparativas con modelos externos a la familia Zen 7 en la información proporcionada. La comparación se limita a las variantes referenciadas en la propia model card.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. El modelo declara entrenamiento predominantemente en inglés y soporte multilingüe sin detalle.
- Riesgo de alucinación: no se proporcionan métricas ni evaluaciones de fiabilidad; en tareas de ciberseguridad, la alucinación en identificadores de CVE, nombres de herramientas o reglas de detección puede derivar en falsos positivos o negativos con impacto operativo.
- Limitación de idioma: los idiomas declarados son `en` y `multilingual` sin especificación de cobertura; el rendimiento en español no está documentado.
- Restricción de licencia: Apache 2.0 permite uso comercial, pero el despliegue puede estar vinculado a términos propios de Hanzo Cloud o `hanzo-engine` que no se detallan en la model card.
- Requisito de hardware NVFP4: el formato de cuantización exige GPUs NVIDIA compatibles; no hay ruta documentada para hardware alternativo (AMD, Apple Silicon) ni para CPU-only.
- El campo `ple_layer_ids`, los pesos de recurrencia (`zen7_loop_weights.safetensors`), los "Satori Witness" y las "formal proofs" se mencionan sin documentación técnica accesible en la ficha; su función exacta en inferencia no está verificada.
- La etiqueta `8-bit` junto a `nvfp4`/`fp4` en los metadatos no es consistente con el formato nominal NVFP4 y no se aclara en la documentación.
- Estadísticas del repositorio en cero (0 descargas, 0 likes) en el momento de la consulta; no hay evidencia pública de uso o validación por terceros.
- Aviso recurrente de la model card: la relación `base_model_relation: finetune` sobre el mismo identificador `zenlm/zen7-cyber-35b-a3b-nvfp4` apunta a que esta edición es un derivado de la versión canónica, no un modelo independiente.

## Enlaces

- Hugging Face: https://huggingface.co/hanzoai/zen7-cyber-35b-a3b-nvfp4
- Modelo base canonico: https://huggingface.co/zenlm/zen7-cyber-35b-a3b-nvfp4
- Modelo Zen 7 general: https://huggingface.co/zenlm/zen7-35b-a3b-nvfp4
- Benchmarks: https://zenlm.io/benchmarks
- Satori Witness Explorer: https://zenlm.io/witness
- Pruebas formales: https://proofs.hanzo.ai
- Hanzo AI: https://hanzo.ai
- Zen LM: https://zenlm.io
- Zoo Labs Foundation: https://zoo.ngo
- Zoo Network: https://zoo.network
- SHA256SUMS: https://huggingface.co/zenlm/zen7-cyber-35b-a3b-nvfp4/raw/main/SHA256SUMS
- NOTICE: https://huggingface.co/zenlm/zen7-cyber-35b-a3b-nvfp4/raw/main/NOTICE
- LICENSE: https://huggingface.co/zenlm/zen7-cyber-35b-a3b-nvfp4/raw/main/LICENSE
