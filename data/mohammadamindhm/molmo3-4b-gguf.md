# MohammadAminDHM/Molmo3-4B-GGUF

## Resumen

Molmo3-4B-GGUF es una conversión no oficial a formato GGUF del modelo multimodal Molmo3-4B, desarrollado por el Allen Institute for AI (Ai2). El repositorio, publicado por MohammadAminDHM, empaqueta el backbone de texto en cuantización F16 junto con un proyector multimodal (mmproj) que incluye la torre de visión, el conector y una cabeza de "pointing" para selección estructurada de puntos en imágenes. El modelo resuelve tareas de comprensión imagen-texto y grounding visual dentro de llama.cpp, sin necesidad de Python en tiempo de inferencia.

La relevancia de esta conversión radica en que habilita la inferencia nativa de un modelo de visión y pointing en llama.cpp mediante el subsistema `mtmd`, algo que hasta ahora requería runtimes específicos de Python. Sin embargo, requiere un parche obligatorio sobre llama.cpp en el commit `759d43c` para cargar el mmproj, ya que las builds estándar rechazan el tipo de proyector `molmo3`. Se trata de una vista previa técnica v0.1.0 validada en CPU y CUDA, no de un lanzamiento general.

El modelo tiene aproximadamente 4.412 millones de parámetros totales (backbone de texto Qwen3-style de 36 capas, torre de visión de 25 capas y cabeza de pointing), contexto de 16.384 tokens y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal: backbone de texto Qwen3-style (36 capas, 2560 hidden, 9728 FFN, 32 cabezas / 8 KV) + torre de visión (1152 wide, 25 capas, 16 cabezas, 378×378, parches 14×14) + conector + cabeza de pointing |
| Parametros totales | 4.412.079.616 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens |
| Tipos de cuantizacion | F16 (texto); tensores de visión/conector/pointing en F16 (normas 1-D en F32) |
| Idiomas soportados | no disponible (validación realizada con prompts en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo combina un backbone de texto con arquitectura tipo Qwen3 (36 capas, dimensión oculta 2560, FFN de 9728, 32 cabezas de atención con 8 cabezas KV, contexto de 16.384 tokens) con una torre de visión de 1152 de ancho, 25 capas, 16 cabezas y entrada de 378×378 con parches de 14×14. Los tokens de imagen se proyectan al espacio de 2560 dimensiones del modelo de texto mediante un conector. Adicionalmente, el mmproj incluye una cabeza de pointing que permite selección estructurada de puntos en la imagen original sin parsear coordenadas del texto generado.

La conversión se realizó con `convert_hf_to_gguf.py` incluido en el parche del runtime, sin fine-tuning adicional. El repositorio no proporciona datos sobre el entrenamiento original del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO), ya que se trata de una conversión de un checkpoint de Ai2. La validación incluida es de corrección numérica frente al checkpoint de referencia en Transformers 5.26.0 (PyTorch 2.9.0+cu128), no de rendimiento.

## Capacidades

- Comprensión de imagen y texto: el modelo acepta una imagen más un prompt de texto, o solo texto.
- Pointing nativo 2D: la cabeza de grounding se evalúa en llama.cpp y decodifica una selección estructurada a un punto en la imagen original, sin parsear coordenadas del texto generado.
- Grounding visual: localización de objetos y regiones mediante la cabeza de pointing.
- Generación de texto conversacional (pipeline `image-text-to-text`, tag `conversational`).
- Capacidad de texto puro cuando se usa únicamente el GGUF de texto sin mmproj.
- Soporte de inferencia en CPU y CUDA con un único árbol de código, sin Python en tiempo de inferencia.
- No se documentan capacidades de tool calling, agentes, matemáticas, código ni modo de razonamiento en la información disponible.

## Casos de uso

- Análisis de imágenes en local con llama.cpp: el modelo permite describir imágenes y responder preguntas sobre ellas en entornos sin GPU dedicada, usando el binario `llama-mtmd-cli` con el par de GGUF (texto + mmproj) y el parche de runtime aplicado.
- Grounding y localización de objetos: mediante `llama-mtmd-debug` con el modo `f09`, se obtienen puntos decodificados en píxeles sobre la imagen original, útil para pipelines de anotación automática o verificación de detecciones.
- Automatización de inspección visual en CPU: al ejecutarse en CPU sin Python, puede integrarse en servidores de bajo coste para tareas de clasificación o descripción de imágenes por lotes.
- Prototipado de interfaces de pointing: la salida JSON/bin del modo debug (selecciones por paso, queries, logits y puntos decodificados) sirve para desarrollar y depurar sistemas de interacción visual antes de llevarlos a producción.
- Validación de conversiones GGUF: el repositorio incluye checksums, procedencia y validación de paridad numérica, por lo que es útil como referencia para verificar conversiones multimodales en llama.cpp.
- Investigación en modelos multimodales pequeños: con ~4B parámetros y contexto de 16K, es adecuado para experimentos académicos con recursos limitados que necesiten visión y grounding en un runtime C++.
- Evaluación de paridad CPU/CUDA: los resultados de validación documentados (paridad matemática 5/5, pointing 5/5, bloque de regresión 11 OK) permiten usar el repositorio como banco de pruebas de backend.

## Benchmarks y rendimiento

La model card no incluye benchmarks de rendimiento (MMLU, HumanEval, GSM8K, etc.). Los datos disponibles son de validación de corrección frente al checkpoint de referencia en Transformers 5.26.0 (PyTorch 2.9.0+cu128), greedy, seed 1, `max_new_tokens=96`:

| Comprobacion | CPU | CUDA |
|---|---|---|
| Paridad matematica, 5/5 casos | 5/5 PASS (≤ 2 bf16 ulp, `cos_min ≥ 0.99998`) | 5/5 PASS con tolerancia documentada (≤ 4 ulp, marca `[cuda-tolerance]`) |
| Pointing extremo a extremo, 5/5 casos | 5/5 PASS, error normalizado 0.0009–0.0412 | 5/5 PASS, ids/selecciones idénticos a CPU |
| Bloque de regresion Molmo3 | 11 OK, 0 FAIL | 11 OK, 0 FAIL |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en F16 suman aproximadamente 9,75 GB (8,83 GB del GGUF de texto + 920 MB del mmproj), por lo que se necesita alrededor de 10-12 GB de VRAM o RAM para cargar ambos archivos en F16.
- GPU recomendadas: no se especifican en la documentación; por tamaño, caben en GPUs con 12 GB o más (RTX 3060 12GB, RTX 4070, RTX 4080, RTX 4090, A100, H100). La validación se realizó en CUDA sin detallar el modelo de GPU.
- Cabe en GPU de consumo: sí, en modelos con al menos 12 GB de VRAM para F16; no se ofrecen cuantizaciones menores en este repositorio.
- Opciones de despliegue: exclusivamente llama.cpp con el parche `runtime/llama.cpp-molmo3-f09-759d43c.patch` aplicado sobre el commit `759d43c1ea14b12bcc18b1dc4405da3a8d46ed69`. Ollama, vLLM y LM Studio no están probados ni soportados. Se requiere toolchain C++17 y CMake 3.14+.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de alternativas en la información proporcionada, por lo que la comparativa se limita a características estructurales conocidas:

| Modelo | Parametros | Contexto | Vision/Pointing | Licencia | Formato |
|---|---|---|---|---|---|
| Molmo3-4B-GGUF (esta conversion) | ~4,4B | 16.384 | Si (vision + pointing) | Apache 2.0 | GGUF (llama.cpp con parche) |
| allenai/Molmo3-4B (base) | ~4B | 16.384 | Si (vision + pointing) | Apache 2.0 | safetensors (Transformers) |
| Alternativas GGUF multimodales de ~4B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Requiere un parche obligatorio de llama.cpp: las builds estándar rechazan el mmproj con el error `unknown projector type: molmo3`; sin el parche no hay entrada de imagen ni pointing.
- Ollama, vLLM y LM Studio no están probados ni soportados; los snippets automáticos de Hugging Face no funcionan.
- Es una vista previa técnica v0.1.0, no un lanzamiento general de Molmo3.
- Conversión no oficial: el autor no es Ai2; consultar el archivo NOTICE para detalles.
- Solo se validó con prompts en inglés; el soporte multilingüe no está documentado.
- No se ofrecen cuantizaciones por debajo de F16, lo que limita el despliegue en GPUs de menos de 12 GB.
- Riesgo de alucinación y sesgos: no documentados en la información disponible, pero aplican los del modelo base de Ai2.
- La cabeza de pointing es opcional; un mmproj sin ella carga imágenes pero pierde los diagnósticos de pointing, y una cabeza parcialmente convertida se rechaza al cargar.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las condiciones de atribución y el NOTICE de la conversión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MohammadAminDHM/Molmo3-4B-GGUF
- Modelo base: https://huggingface.co/allenai/Molmo3-4B
- llama.cpp (repositorio upstream): https://github.com/ggml-org/llama.cpp
- Parche de runtime: `runtime/llama.cpp-molmo3-f09-759d43c.patch` (dentro del repositorio)
- Documentación de build: `docs/BUILD_AND_RUN.md` (dentro del repositorio)
- Documentación de validación: `docs/VALIDATION.md` (dentro del repositorio)
- Interfaz de pointing: `docs/F09_INTERFACE.md` (dentro del repositorio)
- Procedencia: `docs/PROVENANCE.md` y `CHECKSUMS.txt` (dentro del repositorio)
