# hanzoai/zen7-35b-a3b

## Resumen
Zen 7 Base 35B-A3B (BF16) es la edición de Hanzo AI de un modelo Mixture-of-Experts (MoE) de 35.000 millones de parámetros totales y 3.000 millones activos por token, derivado del checkpoint canónico zenlm/zen7-35b-a3b mediante fine-tuning. Está empaquetado en precisión BF16 y distribuido en safetensors, pensado como base para fine-tuning primario, investigación y cuantización posterior en el ecosistema Hanzo Cloud y hanzo-engine.

La arquitectura es un MoE híbrido de 40 capas con 256 expertos enrutados y 8 activos por token, además de una capa de recurrencia auxiliar (extras/zen7_loop_weights.safetensors), con un contexto máximo de 1.048.576 posiciones según el config.json. El modelo se etiqueta para generación de texto y conversación, con soporte declarado de agentic coding, MCP y capacidades multilingües (inglés, chino y otros idiomas).

Es relevante ahora porque el repositorio pesa 113,7 GB (56.823.261.843 parámetros en los metadatos del Hub) y se ofrece como checkpoint base de precisión completa para quienes necesitan partir de pesos BF16 en lugar de ediciones ya cuantizadas (NVFP4, MLX 4-bit o GGUF ternario) publicadas por el mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido (transformer con capa de recurrencia auxiliar "loop"), 40 capas, 256 expertos enrutados, 8 activos por token, ple_layer_ids = [2] |
| Parametros totales | 56.823.261.843 (metadatos del Hub); la model card declara 35B totales |
| Parametros activos | Aproximadamente 3B por token (según la model card) |
| Longitud de contexto | 1.048.576 posiciones (config.json) |
| Tipos de cuantizacion | BF16 (checkpoint base); ediciones separadas NVFP4, MLX 4-bit y GGUF ternario por el autor |
| Idiomas soportados | Inglés, chino y multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (1.466 tensores en 33 shards, 113.646.722.552 bytes) más extras/zen7_loop_weights.safetensors (24.549.824 bytes) |

## Arquitectura y entrenamiento
Zen 7 35B-A3B emplea una arquitectura MoE híbrida: 40 capas, 256 expertos enrutados con 8 expertos activos por token y una capa de procesamiento de embeddings (ple_layer_ids = [2]). Adicionalmente incluye pesos de recurrencia en un fichero separado (extras/zen7_loop_weights.safetensors, 24,5 MB), lo que sugiere un mecanismo de iteración tipo "loop" sobre el estado oculto. La ventana máxima configurada es de 1.048.576 posiciones.

El checkpoint se distribuye en BF16 (16 bits), con 1.466 tensores repartidos en 33 shards safetensors que suman 113,6 GB, más el fichero de pesos de recurrencia. No consta en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. La checkcard menciona diagnósticos formales ("Satori Witness Explorer (Cl(4,1) & Cayley–Dickson diagnostics)", "Machine-Checked Formal Proofs") y benchmarks propietarios (HIP-0311 SEI v1.0 & RSI Bench), pero no se detallan sus resultados ni metodología.

## Capacidades
- Generación de texto y conversación multi-turno en modo text-generation.
- Razonamiento y programación orientada a agentes ("agentic-coding" en los tags).
- Soporte declarado de MCP (Model Context Protocol) para integración con herramientas y servidores externos.
- Capacidades multilingües (inglés y chino como idiomas principales, además de "multilingual").
- Integración prevista con hanzo-engine y api.hanzo.ai ("endpoints_compatible").
- No se documentan capacidades de visión ni audio pese a la etiqueta image-text-to-text del Hub; no disponible en la información proporcionada.

## Casos de uso
- Asistente de programación agéntico: el modelo está etiquetado para agentic-coding y declara soporte de MCP, por lo que puede encadenar llamadas a herramientas (lectura de repositorio, ejecución de tests) dentro de flujos de desarrollo.
- Fine-tuning específico de dominio: al ser el checkpoint BF16 canónico, es la base adecuada para ajuste con LoRA o SFT completo antes de cuantizar a NVFP4, MLX 4-bit o GGUF.
- Despliegue propio con vLLM: la model card incluye el comando `vllm serve hanzoai/zen7-35b-a3b --dtype bfloat16 --trust-remote-code`, pensado para servir el modelo en clústeres con GPUs de gran memoria.
- Investigación de arquitecturas MoE "hybrid loop": los pesos de recurrencia separados permiten estudiar el efecto del mecanismo de bucle sin reentrenar.
- Atención con contexto muy largo: la ventana de 1.048.576 posiciones permite tareas de resumen de documentos extensos y análisis de repositorios completos, aunque con coste computacional elevado.
- Generación multilingüe inglés-chino: útil para equipos con documentación o clientes en ambos idiomas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card remite a zenlm.io/benchmarks (HIP-0311 SEI v1.0 y RSI Bench), pero no incluye cifras ni comparativas en el contenido extraído.

## Requisitos de hardware
- VRAM estimada en BF16: el repositorio ocupa 113,7 GB, por lo que la carga completa requiere del orden de 120 GB de memoria (GPU o combinación de múltiples GPUs/cpus offload). Al ser MoE con 3B activos, el cómputo por token es inferior al de un denso equivalente, pero los pesos totales deben residir en memoria o en offload.
- GPU recomendadas: clústeres con varias A100 80GB, H100 80GB o H200 para BF16 sin cuantizar; una sola H100 80GB no es suficiente para los 113,7 GB completos sin cuantización u offload.
- Consumer GPU: no cabe en RTX 4090 (24 GB) en BF16; con las ediciones cuantizadas del autor (NVFP4, MLX 4-bit, GGUF ternario) sí podría ser viable en GPUs de 24-32 GB.
- Opciones de despliegue: vLLM (`--dtype bfloat16 --trust-remote-code`), hanzo-engine (`hanzo-engine serve -m hanzoai/zen7-35b-a3b --port 36900`), y las ediciones cuantizadas para llama.cpp/Ollama (GGUF) o MLX en Apple Silicon.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares
No disponible. En la información proporcionada no se incluyen modelos comparables con datos de rendimiento que permitan una comparativa rigurosa.

## Limitaciones y advertencias
- No hay datos publicados de benchmarks en la información disponible; no se puede validar el rendimiento frente a alternativas.
- Se desconoce la composición del dataset y si hubo RLHF/DPO, lo que impide evaluar sesgos y alineación con precisión.
- La etiqueta del Hub "image-text-to-text" no está respaldada por la model card ni por el pipeline declarado (text-generation): asumir modalidad únicamente de texto.
- La discrepancia entre el nombre 35B y los 56.823.261.843 parámetros contabilizados en metadatos del Hub indica que se debe verificar el conteo real antes de dimensionar hardware.
- La ventana de 1.048.576 posiciones es la configuración máxima; el coste de atención y la memoria KV con esa longitud pueden ser prohibitivos en producción sin optimizaciones adicionales.
- Licencia Apache-2.0 permite uso comercial, pero la distribución canónica pertenece a zenlm/zen7-35b-a3b y la edición Hanzo AI es un fine-tune derivado; conviene revisar NOTICE para atribuciones de terceros.
- Riesgo de alucinación: no cuantificado en la información disponible.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/hanzoai/zen7-35b-a3b
- Modelo base: https://huggingface.co/zenlm/zen7-35b-a3b
- Edición NVFP4: https://huggingface.co/zenlm/zen7-35b-a3b-nvfp4
- Edición MLX 4-bit: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-4bit
- Edición GGUF ternario: https://huggingface.co/zenlm/zen7-mini-35b-a3b-GGUF
- Checksums: https://huggingface.co/zenlm/zen7-35b-a3b/raw/main/SHA256SUMS
- Licencia: https://huggingface.co/zenlm/zen7-35b-a3b/raw/main/LICENSE
- NOTICE: https://huggingface.co/zenlm/zen7-35b-a3b/raw/main/NOTICE
- Benchmarks: https://zenlm.io/benchmarks
- Witness Explorer: https://zenlm.io/witness
- Pruebas formales: https://proofs.hanzo.ai
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
