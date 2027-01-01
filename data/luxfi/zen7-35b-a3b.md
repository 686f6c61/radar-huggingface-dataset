# luxfi/zen7-35b-a3b

## Resumen

Zen 7 Base 35B-A3B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) híbrido derivado del checkpoint canónico `zenlm/zen7-35b-a3b` y redistribuido por luxfi como edición específica para la Lux Network. Se distribuye en precisión completa BF16, con 35B parámetros totales y 3B parámetros activos por token, lo que lo sitúa en el segmento de modelos de gran capacidad con coste computacional reducido por inferencia.

La arquitectura es un MoE híbrido de 40 capas con 256 expertos enrutados (8 activos por token) y un máximo de 1.048.576 posiciones de contexto declaradas en la configuración, lo que lo hace adecuado para tareas de contexto largo, razonamiento multi-paso y codificación agéntica. La model card menciona soporte para agentic coding y MCP, y la familia cuenta con ediciones cuantizadas (NVFP4, MLX 4-bit y GGUF ternario) para despliegue.

Es relevante como checkpoint de referencia para fine-tuning primario, investigación y cuantización posterior, ya que se publica en BF16 sin pérdida de precisión y con digest SHA-256 verificables, orientado a nodos L0/L1 con atestación post-cuántica e inferencia verificable on-chain.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrido (40 capas, 256 expertos enrutados, 8 activos por token, `ple_layer_ids = [2]`) |
| Parámetros totales | ~35B declarados por el autor; 56.823.261.843 parámetros de pesos completos según metadatos del Hub |
| Parámetros activos | 3B por token |
| Longitud de contexto | 1.048.576 posiciones máximas en `config.json` |
| Tipos de cuantización | BF16 (esta edición); la familia ofrece NVFP4, MLX 4-bit y GGUF ternario en repositorios hermanos |
| Idiomas soportados | Inglés, chino y multilingüe (según etiquetas del Hub) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (1.466 tensores en 33 shards, ~113,6 GB) + pesos de recurrencia en `extras/zen7_loop_weights.safetensors` (~24,5 MB) |

Nota: existe una discrepancia entre los "35B" del nombre/model card y los 56.823.261.843 parámetros reportados por los metadatos del Hub; conviene verificar el número efectivo al cargar el modelo.

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE híbrida con 40 capas y 256 expertos enrutados, de los cuales se activan 8 por token. Incluye una capa con `ple_layer_ids = [2]` (probablemente «positional/layer embedding») y pesos de recurrencia separados en `extras/zen7_loop_weights.safetensors`, lo que sugiere un componente recurrente o de bucle (loop) adicional al bloque transformer. La ventana máxima declarada es de 1.048.576 posiciones.

No se detallan en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF, DPO u otras técnicas de alineación. La model card indica que esta edición es un finetune del checkpoint base `zenlm/zen7-35b-a3b` (relación `finetune`) y menciona etiquetas de capacidades como agentic-coding y MCP, sin especificar los datos o procedimientos concretos.

## Capacidades

- Generación de texto en inglés, chino y multilingüe.
- Razonamiento multi-paso y conversación multi-turno, con ventana de contexto muy extensa (hasta 1.048.576 posiciones declaradas).
- Codificación agéntica («agentic coding») según las etiquetas y descripción del autor.
- Soporte de MCP (Model Context Protocol) declarado en las etiquetas del modelo.
- Capacidad declarada de «freehand» (término del autor sin más detalle en la información disponible).
- Inferencia verificable y atestación post-cuántica en el contexto de Lux Network L0/L1 (según la model card).
- Capacidad de visión no confirmada: el tag de pipeline incluye `image-text-to-text`, pero la model card describe el modelo como `text-generation`; el dato es ambiguo.
- No se menciona explícitamente soporte de tool calling estándar ni modo «thinking» (etiquetas think).

## Casos de uso

- **Fine-tuning primario y destilación:** al publicarse en BF16 completo, sirve como punto de partida para ajuste supervisado, DPO o destilación hacia variantes más pequeñas, sin la pérdida de precisión de un checkpoint ya cuantizado.
- **Cuantización propia:** el autor proporciona ya ediciones NVFP4, MLX 4-bit y GGUF ternario; este BF16 es la referencia para generar cuantizaciones adicionales (GPTQ, AWQ, GGUF) con control de calidad.
- **Investigación de arquitecturas MoE híbridas:** con 256 expertos, 8 activos y un componente recurrente separado, es útil para estudiar enrutamiento, balanceo de carga y comportamiento de capas de bucle.
- **Razonamiento sobre documentos extensos:** la ventana declarada de 1.048.576 posiciones permite analizar corpus largos (código fuente, expedientes, literatura técnica) sin troceado agresivo, aunque la longitud efectiva debe validarse empíricamente.
- **Agentes de programación multi-paso:** las etiquetas de agentic coding y MCP apuntan a flujos de agente que orquestan herramientas; con 3B parámetros activos, el coste por paso es bajo frente a un denso de 35B.
- **Despliegue en nodos con inferencia verificable:** la edición está pensada para nodos L0/L1 de Lux Network con atestación post-cuántica y verificación on-chain; los digest SHA-256 permiten fijar una revisión concreta (`--revision <commit-sha>`).
- **Evaluación comparativa en entornos con requisitos de licencia permisiva:** Apache-2.0 facilita uso comercial y redistribución en productos derivados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a `zenlm.io/benchmarks` (HIP-0311 SEI v1.0 y RSI Bench), `zenlm.io/witness` (diagnósticos `Cl(4,1)` y Cayley–Dickson) y `proofs.hanzo.ai`, pero no incluye cifras concretas en el material proporcionado.

## Requisitos de hardware

- **VRAM en BF16:** ~227 GB solo para los pesos (113,6 GB de archivo; en memoria BF16 con los 56.823M de parámetros del Hub serían ~113,6 GB de pesos, más KV cache y activaciones). Con los 35B declarados serían ~70 GB. En la práctica, el despliegue en BF16 exige múltiples GPU.
- **GPU recomendadas:** H100 80 GB (2-4 unidades), A100 80 GB (2-4 unidades) para BF16; no cabe en una RTX 4090 (24 GB) en BF16.
- **Consumer GPU:** no en BF16. Sí mediante las ediciones cuantizadas de la familia (NVFP4, MLX 4-bit, GGUF ternario), cuyos requisitos exactos no se detallan en la información disponible.
- **Opciones de despliegue:** vLLM (`vllm serve luxfi/zen7-35b-a3b --dtype bfloat16 --trust-remote-code`), Hanzo Engine (`hanzo-engine serve -m luxfi/zen7-35b-a3b --port 36900`) y, para las variantes cuantizadas, las herramientas habituales asociadas (MLX, GGUF/llama.cpp).
- **Latencia y throughput:** no disponibles. Con 3B parámetros activos por token, el coste por token es bajo en teoría, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| luxfi/zen7-35b-a3b | ~35B totales / 3B activos (56,8B según Hub) | 1.048.576 declarados | Apache-2.0 | Edición Lux BF16, fine-tune de zenlm/zen7-35b-a3b |
| zenlm/zen7-35b-a3b | Igual (es el base) | Igual | Apache-2.0 | Checkpoint canónico del que deriva esta edición |
| zenlm/zen7-35b-a3b-nvfp4 | Igual | Igual | Apache-2.0 | Cuantización NVFP4 para servicio |
| zenlm/zen7-35b-a3b-mlx-4bit | Igual | Igual | Apache-2.0 | Cuantización MLX 4-bit para Apple Silicon |
| zenlm/zen7-mini-35b-a3b-GGUF | Igual (versión mini/ternaria) | No disponible | Apache-2.0 | Cuantización GGUF ternaria |

No se dispone en la información proporcionada de comparativas con modelos externos a la familia Zen (por ejemplo, otros MoE de tamaño similar); por tanto, la comparación con alternativas de la misma categoría queda como no disponible.

## Limitaciones y advertencias

- **Discrepancia en parámetros:** el nombre y la model card indican 35B totales, mientras los metadatos del Hub reportan 56.823.261.843; conviene verificar antes de planificar infraestructura.
- **Longitud efectiva de contexto:** las 1.048.576 posiciones provienen de `config.json`; no hay evaluación publicada que confirme su rendimiento real en contextos tan largos.
- **Riesgo de alucinación:** no hay datos de evaluación de fidelidad ni de seguridad; como todo LLM, puede generar contenido plausible pero incorrecto.
- **Sesgos:** no se documentan análisis de sesgos; el entrenamiento bilingüe inglés/chino puede desequilibrar el rendimiento en español u otros idiomas, no listados explícitamente.
- **Ambigüedad multimodal:** el tag `image-text-to-text` sugiere capacidades de visión, pero la tarjeta describe un modelo de `text-generation`; no asumir visión sin comprobarla.
- **Requisitos de licencia:** Apache-2.0 permite uso comercial, pero incluye obligaciones de atribución y NOTICE, y las cláusulas de patentes asociadas.
- **Código remoto:** las instrucciones de vLLM usan `--trust-remote-code`, lo que implica ejecutar código del repositorio; auditar antes de usar en producción.
- **Ecosistema propietario:** algunas capacidades (inferencia verificable, nodos Lux) dependen de infraestructura externa al modelo; no son funciones intrínsecas del checkpoint.
- **Madurez:** el repositorio tiene 0 descargas y 0 likes y fue creado y actualizado el mismo día (2027-01-01); es un artefacto nuevo sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/luxfi/zen7-35b-a3b
- Modelo base: https://huggingface.co/zenlm/zen7-35b-a3b
- Cuantización NVFP4: https://huggingface.co/zenlm/zen7-35b-a3b-nvfp4
- Cuantización MLX 4-bit: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-4bit
- GGUF ternario: https://huggingface.co/zenlm/zen7-mini-35b-a3b-GGUF
- Benchmarks: https://zenlm.io/benchmarks
- Witness Explorer: https://zenlm.io/witness
- Pruebas formales: https://proofs.hanzo.ai
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- zoo.network: https://zoo.network
- Lux Network: https://lux.network
- SHA256SUMS: https://huggingface.co/zenlm/zen7-35b-a3b/raw/main/SHA256SUMS
- LICENSE: https://huggingface.co/zenlm/zen7-35b-a3b/raw/main/LICENSE
- NOTICE: https://huggingface.co/zenlm/zen7-35b-a3b/raw/main/NOTICE
