# MC7ever/Qwen4-35B-A3B-UNCENSORED-JANGHT2.3-TBv3-Loop4

## Resumen

Qwen4-35B-A3B-UNCENSORED-JANGHT2.3-TBv3-Loop4 es una derivación comunitaria del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario MC7ever. Se trata de una cuantización mixta en formato MLX (JANGHT2.3, aproximadamente 2,3 bits por peso de media) sobre la que se ha superpuesto un stack de prompts, scripts y plantillas de chat denominado "Rocket Intellect V3.2.1". El resultado es un paquete orientado a inferencia local en Apple Silicon (oMLX, Osaurus) con capacidades multimodales nativas de imagen y vídeo, y un modo de audio implementado mediante un sidecar externo.

El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con atención híbrida lineal/completa, cabezas MTP (multi-token prediction) y un componente DFlash2. El repositorio contiene 26.419.461.779 parámetros reales en safetensors (24,5 GB), aunque la nomenclatura del nombre alude a "35B-A3B" por herencia del modelo original. La ventana de contexto nativa es de 1.048.576 tokens, ampliable de forma declarativa a 4.194.304 (u 8.388.608 en modo experimental) mediante un script que ajusta `max_position_embeddings` y el factor RoPE sin reentrenamiento.

Su relevancia radica en dos factores: por un lado, demuestra el ecosistema de derivaciones "uncensored" y de rol (roleplay) sobre modelos Qwen4 en hardware de consumo; por otro, introduce un conjunto de utilidades de orquestación (panel de agentes, debate multiángulo, control del número de expertos activos) que se ejecutan en espacio de prompt sin modificar los pesos. La licencia declarada es Apache-2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE con atención híbrida lineal/completa, PLE n-gram, MTP y DFlash2 |
| Parámetros totales | 26.419.461.779 (safetensors) |
| Parámetros activos | no disponible (el nombre indica "A3B", sin desglose verificado) |
| Longitud de contexto | 1.048.576 nativa; 4.194.304 declarada; 8.388.608 experimental |
| Tipos de cuantización | JANGHT2.3 mixed-bit MLX (expertos ~1,78 bpw, global ~2,3 bpw); 8-bit declarado en tags |
| Idiomas soportados | inglés y chino (según model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX); carpeta DFlash2 y torre de visión incluidas |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer MoE que combina capas de atención lineal con capas de atención completa, lo que reduce el coste computacional en contextos largos. Incorpora además un indexer para eficiencia en contexto extendido, hyper-connections, un cabezal MTP (multi-token prediction) para decodificación especulativa y un submódulo DFlash2. La torre de visión de Qwen4 está presente de forma nativa (`language_model_only: false`), con soporte de parches temporales para vídeo mediante `video_token_id`.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base. La derivación de MC7ever es explícitamente "zero-training": no se han modificado los pesos más allá de la cuantización mixta JANGHT2.3. Las innovaciones del paquete son de orquestación en tiempo de inferencia: plantilla de chat con "constructs" (etiquetas como `{REASON:...}`), panel de agentes con debate multiángulo, escalado dinámico del número de expertos activos (`set_moe_experts`, de 4 a 12), ajuste de contexto y YaRN en caliente, y un puente de audio que delega la transcripción a un sidecar (Qwen3-Omni, MiniCPM-o, etc.) sin proyector de audio en los pesos.

## Capacidades

- Generación de texto, razonamiento y modo "thinking" con etiquetas think controlables mediante constructs.
- Capacidades de código y matemáticas heredadas del modelo base (sin benchmarks publicados en esta ficha).
- Visión nativa: procesamiento de imágenes mediante la torre de visión de Qwen4.
- Vídeo nativo: parches temporales a través de `video_token_id`.
- Audio únicamente mediante sidecar externo (Qwen3-Omni, Qwen2.5-Omni, MiniCPM-o, Nemotron Omni, WeMM-Video); no hay proyector de audio en los pesos.
- Orquestación de agentes: panel multi-agente, debate "Make-it-Heavy", profundidad latente Loop4-HC (loop 1 a 4) en espacio de prompt.
- Control del número de expertos activos en runtime (4-6 ligero, 8 estándar, 10-12 pesado).
- Multilingüe limitado a inglés y chino según la model card.
- Personajes y "cast" de rol predefinidos (Ashentale / Fracture Sprawl) integrados en la plantilla de chat.
- Modo instruct sin razonamiento (`{REASON:iheavy}`).

## Casos de uso

- Roleplay local inmersivo en Apple Silicon: la plantilla incluye personajes (celery, vesper, rook, etc.) y una biblia de mundo, de modo que un usuario con un Mac de 64-128 GB puede mantener conversaciones multi-turno coherentes sin servicios externos.
- Asistente de análisis de documentos largos: con la ventana declarada de 4M tokens y atención lineal, es viable cargar repositorios de documentación o transcripciones extensas y consultar sobre ellos, manteniendo precaución en sistemas de 32 GB.
- Procesamiento de vídeo para resumen o etiquetado: los parches temporales permiten describir secuencias; útil en pipelines de catalogación de archivos audiovisuales.
- Transcripción y actuación sobre audio: mediante el puente Omni, se transcribe un clip y se pasa el texto al panel de agentes para resumir o ejecutar acciones.
- Generación de código con debate multiángulo: el construct `panel-*` fuerza varias perspectivas antes de sintetizar, adecuado para diseño de sistemas (por ejemplo, un KV store distribuido en Rust, como propone la propia model card).
- Experimentación en investigación sobre cuantización extrema: el formato JANGHT2.3 (~2,3 bpw) sirve para estudiar la degradación de calidad en MoE con cuantización mixta por expertos.
- Prototipado de agentes autónomos: `self_improving_run` y `agent_panel` permiten probar bucles de auto-mejora episódica y steering contrastivo sin infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el repo ocupa 24,5 GB en disco; en inferencia MLX se necesita al menos esa cantidad más overhead, por lo que 32 GB de memoria unificada es el mínimo práctico y 64-128 GB es recomendable para contextos largos.
- GPU recomendadas: el formato es MLX, por lo que el hardware objetivo son chips Apple M-series (M1 Pro/Max en adelante, M2/M3/M4 Pro, Max y Ultra). No es un formato pensado para CUDA.
- GPU de consumo: cabe en Mac con 32 GB o más; en GPUs NVIDIA no es directamente utilizable sin conversión a otro formato (no documentada en la información disponible).
- Despliegue: oMLX y Osaurus (servidor por defecto en `http://127.0.0.1:1337`); también se puede usar la librería `mlx` directamente. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-UNCENSORED-JANGHT2.3-TBv3-Loop4 | 26,4B (MoE) | 1M nativo / 4M declarado | MLX safetensors | Apache-2.0 | Hugging Face, 721 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B (MoE, A3B) | 1M nativo | safetensors | Apache-2.0 | Hugging Face oficial |
| Otras derivaciones "uncensored" de Qwen4 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparado entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El etiquetado "uncensored" implica que se han relajado o eliminado filtros de seguridad en la plantilla; el contenido generado puede ser inapropiado y requiere supervisión en producción.
- La cuantización a ~2,3 bpw degrada la calidad frente al modelo base; no hay evaluación publicada del impacto.
- El contexto de 4M es declarativo, no entrenado: la model card advierte que las capas de atención completa y la memoria unificada limitan la longitud realmente utilizable, y recomienda prudencia en sistemas de 32 GB.
- El audio no está integrado en los pesos; depende de un sidecar externo, lo que añade latencia y complejidad operativa.
- Idiomas limitados a inglés y chino según la model card; el rendimiento en castellano no está documentado.
- Riesgo de alucinación inherente al modelo base, agravado por la cuantización extrema y por los modos de debate multiángulo, que pueden generar texto plausible sin fundamento.
- El paquete incluye scripts de Python (`rocket_intellect_v3.py`, `apply_long_context.py`) que modifican configuración en tiempo de ejecución; conviene auditar su comportamiento antes de usarlos en entornos compartidos.
- La licencia Apache-2.0 se hereda del modelo base, pero las condiciones de uso de los personajes y la "biblia" de Ashentale no están especificadas.
- Solo 721 descargas y 1 like en el momento de la consulta: ecosistema de validación muy reducido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MC7ever/Qwen4-35B-A3B-UNCENSORED-JANGHT2.3-TBv3-Loop4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio Osaurus / Rocket Intellect: https://github.com/shadyuwugurl/osaurus/tree/main/Packages/RocketIntellect
