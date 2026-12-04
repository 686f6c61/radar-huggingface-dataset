# Chungulus/Qwen4-35B-A3B-MLX-6bit-Group32

## Resumen

Qwen4-35B-A3B-MLX-6bit-Group32 es una conversión cuantizada a 6 bits (con agrupación de tamaño 32) del modelo multimodal Qwen/Qwen4-35B-A3B, empaquetada en formato MLX para su ejecución en hardware Apple Silicon. La publica el usuario Chungulus como artefacto derivado, no como modelo original: el trabajo de entrenamiento corresponde al equipo de Qwen (Alibaba), mientras que esta ficha cubre la distribución cuantizada concreta y su uso práctico en entornos MLX.

El modelo base es un transformer de mezcla de expertos (MoE) con capacidades de imagen-a-texto, es decir, acepta entradas multimodales (imagen y texto) y genera texto. Según los pesos en safetensors del repositorio, el total de parámetros almacenados asciende a 55.964.637.075, un dato que incluye el codificador visual y el drafter MTP nativo empaquetado junto al modelo. El nombre comercial "35B-A3B" sugiere 35 mil millones de parámetros totales y 3 mil millones activos por token, aunque el recuento real de tensores en el repo es superior por la inclusión del encoder de visión y el módulo de decodificación especulativa.

La relevancia de esta ficha es doble: por un lado documenta una ruta de despliegue local de un MoE multimodal de gran tamaño en Macs con memoria unificada; por otro, advierte de que se trata de un artefacto de cuantización de terceros con cero descargas y cero interacciones en el momento de la consulta, lo que implica que su validación empírica es prácticamente inexistente fuera del autor. La licencia Apache 2.0 del modelo base se mantiene en la redistribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con codificador visual y drafter MTP |
| Parametros totales | 55.964.637.075 (pesos en safetensors del repo, incluye vision encoder y MTP) |
| Parametros activos | no disponible (el nombre comercial indica "A3B", sin confirmación numérica en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits con group size 32 (MLX) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), con carpeta `mtp-drafter/` separada |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer de mezcla de expertos (MoE) con pipeline multimodal image-text-to-text. El repositorio cuantizado conserva el codificador visual y añade un drafter MTP (multi-token prediction) nativo en el subdirectorio `mtp-drafter/`, lo que habilita decodificación especulativa dentro del propio paquete. La cuantización aplicada es de 6 bits con agrupación de 32, un compromiso habitual en MLX para preservar calidad mientras se reduce el footprint respecto a fp16; los parámetros exactos de cuantización quedan registrados en `config.json`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base empleó RLHF, DPO u otras técnicas de alineación. Tampoco se detallan innovaciones de atención (linear attention, sliding window, etc.) más allá de la mención al drafter MTP. El autor indica que el tokenizer original proviene del checkpoint fuente fijado y que se verificaron inventario de parámetros y checksums de los ficheros subidos, pero no aporta métricas de evaluación.

## Capacidades

- Generación de texto conversacional multi-turno.
- Procesamiento de imagen y texto combinados (image-text-to-text): descripción, respuesta a preguntas visuales y razonamiento sobre imágenes.
- Decodificación especulativa mediante el drafter MTP incluido en `mtp-drafter/`.
- Ejecución nativa en MLX sobre Apple Silicon (CPU/GPU unificada).
- Soporte de tool calling y function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información.
- Capacidades multilingües: no disponible (la model card no declara idiomas).
- Modo thinking explícito: no disponible en la información.
- Capacidades de audio: no disponible.

## Casos de uso

- Asistente visual local en macOS: usar `mlx_vlm.generate` con prompts que combinen una imagen y una pregunta (por ejemplo, "describe el error de esta captura de pantalla") aprovechando el codificador visual conservado y la ejecución en memoria unificada del Mac.
- Prototipado de pipelines image-text-to-text sin GPU dedicada: equipos con Apple Silicon de gama alta pueden ejecutar el modelo cuantizado a 6 bits para validar ideas antes de migrar a infraestructura CUDA.
- Análisis de documentos escaneados: extracción de información de facturas, formularios o capturas mediante preguntas en lenguaje natural, apoyándose en la ventana de contexto del modelo base (no confirmada en esta ficha).
- Investigación sobre cuantización MLX: comparar la calidad de 6 bits group 32 frente a otras configuraciones (4 bits, 8 bits) sobre el mismo modelo base para estudiar la degradación en tareas multimodales.
- Generación asistida de descripciones de imágenes en catálogos o repositorios internos, donde la latencia no es crítica y prima el coste cero de infraestructura cloud.
- Evaluación de decodificación especulativa: medir el speedup real del drafter MTP en MLX frente a generación autoregresiva estándar, útil para quienes investigan optimizaciones de inferencia.
- Demostraciones y docencia: ejecutar un MoE multimodal de gran tamaño en un portátil para clases o talleres, sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo ocupa 51,2 GB en disco; en ejecución MLX necesita cargar los pesos cuantizados más overhead de activaciones y caché KV, por lo que se recomienda al menos 64 GB de memoria unificada y, preferiblemente, 96 GB o más para contexto largo.
- GPU recomendadas: Apple Silicon con memoria unificada amplia (M2 Ultra, M3 Ultra, M4 Max con 64-128 GB). No es ejecutable en GPU NVIDIA mediante MLX; para CUDA habría que recurrir a otra conversión del modelo base.
- ¿Cabe en GPU consumer? En el ecosistema Apple, sí en configuraciones de gama alta con 64 GB o más. En GPUs consumer NVIDIA (RTX 4090, 24 GB) no cabe sin cuantizaciones más agresivas y una conversión distinta a GGUF/AWQ.
- Opciones de despliegue: `mlx-vlm` (rama con soporte Qwen4, según el autor), `mlx_lm` para partes de texto si se separa el encoder visual. vLLM, llama.cpp, Ollama y TGI no están soportados para este paquete MLX concreto.
- Latencia y throughput: no disponibles; no hay mediciones publicadas por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Formato |
|---|---|---|---|---|---|
| Chungulus/Qwen4-35B-A3B-MLX-6bit-Group32 | 55,96 B (pesos en repo) | no disponible | image-text-to-text | apache-2.0 | safetensors MLX 6-bit |
| Qwen/Qwen4-35B-A3B (base) | no disponible en la información | no disponible | image-text-to-text | apache-2.0 | safetensors (fp/bf16 presumiblemente) |
| Otras conversiones MLX del mismo base | no disponible | no disponible | image-text-to-text | apache-2.0 (heredada) | MLX 4-bit / 8-bit (no confirmadas) |

La comparativa con alternativas de otros fabricantes (por ejemplo, MoE multimodales de Mistral, Llama o DeepSeek) no está disponible en la información proporcionada, y no se han facilitado cifras de rendimiento que permitan un contraste cuantitativo.

## Limitaciones y advertencias

- Artefacto de terceros: no es una publicación oficial de Qwen; la calidad de la cuantización no ha sido validada por el equipo original ni por evaluaciones independientes (0 descargas, 0 likes en el momento de la consulta).
- Sin benchmarks: no hay métricas que permitan estimar la degradación introducida por la cuantización a 6 bits frente al modelo base.
- Idiomas no declarados: no se puede garantizar un rendimiento multilingüe concreto, especialmente en castellano.
- Riesgo de alucinación inherente a los modelos generativos, agravado por la ausencia de evaluaciones publicadas sobre esta conversión.
- Dependencia de una rama específica de `mlx-vlm` (commit fijado en la model card); cambios posteriores en la librería pueden romper la compatibilidad.
- Requiere `--trust-remote-code` en el ejemplo de uso, lo que implica ejecutar código del repositorio; conviene auditar los ficheros antes de desplegar en producción.
- El recuento de parámetros en safetensors (55,96 B) difiere del nombre comercial "35B", por la inclusión del encoder visual y el drafter MTP; a la hora de dimensionar hardware hay que guiarse por el tamaño real del repo (51,2 GB), no por la etiqueta.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda conservar el aviso de licencia y verificar la licencia del checkpoint base enlazado.
- No hay soporte documentado para vLLM, TGI, llama.cpp u Ollama; el despliegue queda restringido al ecosistema MLX.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Chungulus/Qwen4-35B-A3B-MLX-6bit-Group32
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- MLX-VLM con soporte Qwen4: https://github.com/Blaizzy/mlx-vlm/tree/bb224121e7f5a88ba727635a2f1ae7a4a9b0ccb1
