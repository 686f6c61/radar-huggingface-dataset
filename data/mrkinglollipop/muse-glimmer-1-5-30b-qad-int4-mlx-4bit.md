# MrKingLollipop/Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit

## Resumen

Muse-Glimmer-1.5-30B es un modelo multimodal de tipo image-text-to-text desarrollado por Meta, con un transformer causal denso de 29,6B parámetros (52 capas) acoplado a un codificador visual ViT-G/14 Perception Encoder de unos 1,8B parámetros. Esta ficha describe el repack de cuantización publicado por MrKingLollipop: una versión MLX 4-bit orientada a Apple Silicon que preserva de forma bit-exacta los códigos de peso QAD (Quantization-Aware Distillation) del checkpoint oficial de Meta, en lugar de recalcularlos mediante PTQ.

El problema que resuelve este artefacto es la pérdida de precisión que introduce la conversión convencional a MLX: re-cuantizar desde BF16 o des-cuantizar y volver a cuantizar descarta la rejilla entrenada por QAD y añade entre un 3,1% y un 3,7% de degradación de perplejidad. El repack evita ese proceso mediante una reinterpretación algebraica de los nibbles `uint4` originales y la expansión exacta de `group_size=256` a `group_size=64`, formato que habilita los kernels NAX de Apple M5 en oMLX y `mlx 0.32.5+`, además del borrado especulativo con el drafter DFlash-2.

Es relevante ahora porque permite ejecutar un modelo multimodal de 30B en hardware Apple Silicon con un peso total de 17,40 GB (16,21 GiB) más 1,87 GB de drafter, y con una caché KV de aproximadamente 1,74 GB a 128K de contexto en BF16 completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso de 52 capas con atención híbrida 3:1 (39 capas de ventana deslizante local) y codificador visual ViT-G/14 Perception Encoder de 50 capas |
| Parametros totales | 29,6B en el modelo de lenguaje más ~1,8B en el codificador visual; el recuento de parámetros del repo figura como sin verificar |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128K (verificado en la medición de caché KV del autor) |
| Tipos de cuantizacion | 4-bit affine con `group_size=64` en el backbone; en `vision_tower`: 4-bit affine `gs=32` en `q_proj`, `k_proj`, `proj`, `mlp.fc1` y 8-bit affine `gs=32` en `v_proj` y `mlp.fc2`; 718 tensores sin cuantizar en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en 4 shards (2.872 tensores, 17,40 GB), empaquetado `uint32` para los códigos cuantizados y `bfloat16` para escalas y sesgos; librería `mlx` |

Dimensiones internas del backbone: `hidden_size=6656`, `intermediate_size=19968`, SwiGLU, atención con compuertas, 32 cabezas Q y 2 cabezas KV, `head_dim=128`.

## Arquitectura y entrenamiento

El backbone es un transformer causal denso con SwiGLU y atención con compuertas, que alterna en proporción 3:1 capas de atención local con ventana deslizante (39 capas) y capas de atención global. La parte multimodal la aporta un Perception Encoder ViT-G/14 de 50 capas, con un `vision_adapter`, un `vision_projection` y un `patch_embedder` que permanecen en BF16. El checkpoint base de Meta fue entrenado con Quantization-Aware Distillation (QAD) sobre un formato empaquetado `fractional_q4` con `group_size=256` y la relación $w = (q + \text{offset}) \cdot \text{scale}$, con $q \in \{0,\dots,15\}$.

El proceso de repack de este repositorio conserva los códigos `uint4` de Meta sin alterarlos, reinterpretando los nibbles empaquetados en `uint8` (`[N, K/2]`, orden little-endian) como palabras `uint32` de MLX (`[N, K/8]`), y replicando cada `scale` y `bias` fraccional de `gs=256` sobre cuatro sub-bloques consecutivos de `gs=64`. Las escalas y los sesgos se calculan en FP32 y se castean de `float16` a `bfloat16`, con un redondeo relativo medio de ~0,5% (1 ULP de BF16) y un error RMS relativo inferior al 1%. En el codificador visual, los códigos simétricos `int8` se desplazan de forma sin pérdida en +128, con `biases = -128 * scales` para que `int8 = 0` se des-cuantice a 0,0 exacto. El script `convert_glimmer15_mlx.py` incluido permite auditar y reproducir ambos repositorios desde los checkpoints de Meta. No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto conversacional en pipeline `image-text-to-text`.
- Comprensión de imágenes mediante el Perception Encoder ViT-G/14.
- Tool calling y function calling (etiqueta declarada por el autor).
- Flujos agénticos multietapa, con soporte de cuatro agentes de programación concurrentes verificado en las mediciones del autor.
- Decodificación especulativa mediante el drafter DFlash-2 emparejado (`DraftVocabulary` pruning en oMLX 0.8.7+).
- Ejecución optimizada en Apple Silicon con kernels NAX `gs=64` Q4 de prefill en Apple M5 y `quantized_matmul` nativo.
- Capacidad multilingüe: no disponible.

## Casos de uso

- Asistente de programación agéntico en local: el modelo puede ejecutar tareas de codificación de varios pasos sobre Apple Silicon con un drafter especulativo que eleva la decodificación a 164–170 tok/s en un solo flujo, según las mediciones del autor con M5 Max y oMLX 0.8.9.
- Automatización de agentes concurrentes: los 188,4 tok/s agregados end-to-end y los 245,0 tok/s de decodificación sumada con cuatro agentes en paralelo lo hacen viable para pipelines de CI/CD que lanzan varias tareas de análisis o parcheo a la vez.
- Atención al cliente con imágenes adjuntas: al aceptar entrada image-text-to-text y disponer de 128K de contexto, puede gestionar conversaciones multi-turno con capturas, tickets o documentos escaneados sin recortar el historial.
- Procesamiento de documentos largos con partes visuales: la ventana de 128K y la caché KV de ~1,74 GB en BF16 permiten resumir o extraer datos de expedientes extensos que mezclan texto y páginas escaneadas.
- Anotación y extracción estructurada con tool calling: el soporte de function calling permite que el modelo invoque esquemas de extracción y devuelva datos validados por herramientas en lugar de texto libre.
- Despliegue en estaciones de trabajo sin GPU dedicada: con 17,40 GB de pesos más 1,87 GB de drafter, cabe en equipos Apple Silicon de gama alta y evita depender de servidores con A100 o H100.
- Evaluación e investigación de cuantización: el repositorio incluye el script de conversión y documenta la disposición exacta de tensores y precisiones, lo que lo convierte en una referencia reproducible para estudiar el impacto de QAD frente a PTQ.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos cuantitativos facilitados son de rendimiento de inferencia y de fidelidad de la cuantización:

| Metrica | Valor | Entorno |
|---|---|---|
| Decodificacion single-stream en codigo | 164–170 tok/s | Apple M5 Max, oMLX 0.8.9, DFlash-2 + M5 NAX `PackedLinear` |
| Decodificacion end-to-end en caliente | 154 tok/s | Mismo entorno |
| Decodificacion agregada end-to-end | 188,4 tok/s | 4 agentes de codigo concurrentes |
| Decodificacion sumada | 245,0 tok/s | 4 agentes de codigo concurrentes |
| Decodificacion a contexto de 16K | 83,2 tok/s | Mismo entorno |
| Degradacion de perplejidad evitada frente a PTQ ingenuo | +3,1% a +3,7% | Comparativa declarada por el autor |
| Error RMS relativo de escalas y sesgos | < 1% | Verificacion del repack |

## Requisitos de hardware

- VRAM o memoria unificada estimada: 17,40 GB (16,21 GiB) de pesos objetivo más 1,87 GB (1,74 GiB) del drafter DFlash-2, es decir, 19,28 GB (~17,95 GiB) combinados; a ello se suma una caché KV de ~1,74 GB a 128K de contexto en BF16 completo.
- GPU recomendadas: Apple M5 Max con aceleradores neuronales NAX, entorno para el que el autor verificó las cifras de rendimiento. El repositorio está orientado a Apple Silicon y a Apple M5.
- Cabe en GPU de consumo: sí, en Apple Silicon de gama alta con memoria unificada suficiente; no hay datos para GPUs de consumo NVIDIA.
- Opciones de despliegue: oMLX 0.8.7 o superior (0.8.9 verificado), librería `mlx` 0.32.5+, `mlx-vlm`; para desplegar el formato safetensors MLX en otros entornos sería necesario convertir de nuevo los pesos. No hay información disponible sobre vLLM, llama.cpp u Ollama para este repositorio.
- Latencia y throughput: 164–170 tok/s single-stream, 83,2 tok/s a 16K de contexto y 188,4 tok/s agregados con cuatro agentes, en el entorno M5 Max + oMLX 0.8.9 citado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit (este repo) | 29,6B LM + ~1,8B vision | 128K | 4-bit affine `gs=64`, codigos QAD bit-exactos, escalas BF16 | Apache 2.0 | Hugging Face, 17,40 GB, 148 descargas |
| meta-models/Muse-Glimmer-1.5-30B-INT4 | 29,6B LM + ~1,8B vision | No disponible | `fractional_q4` empaquetado, `gs=256` | Apache 2.0 | Hugging Face (repositorio oficial de Meta) |
| MrKingLollipop/Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit | Drafter emparejado | No aplica | 4-bit MLX | Apache 2.0 | Hugging Face, 1,87 GB (1,74 GiB) |
| Modelos comparables de otros fabricantes | No disponible | No disponible | No disponible | No disponible | No disponible |

El único diferencial verificable frente al checkpoint oficial de Meta es la rejilla de cuantización (`gs=64` en lugar de `gs=256`) y el formato de destino (MLX affine frente a `fractional_q4`), con los códigos de peso idénticos bit a bit.

## Limitaciones y advertencias

- El recuento de parámetros del repositorio figura como sin verificar; las cifras de 29,6B y ~1,8B proceden de la model card del autor del repack y no de una verificación independiente.
- El CSV de idiomas del repositorio está vacío, por lo que no se puede confirmar el comportamiento multilingüe ni la cobertura real de idiomas.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni de benchmarks de calidad para este checkpoint, de modo que no hay evidencia cuantitativa que acote ese riesgo.
- Cuantización agresiva a 4 bits en el backbone y 4/8 bits en el codificador visual: puede afectar a tareas sensibles a precisión numérica; no hay comparativa publicada contra el modelo en BF16.
- Dependencia de hardware y software concretos: los kernels NAX `gs=64` y el borrado con DFlash-2 requieren Apple M5 y oMLX 0.8.7+ o `mlx` 0.32.5+; fuera de ese entorno el rendimiento no está caracterizado.
- Las mediciones de throughput (164–170 tok/s, 188,4 tok/s agregados) provenienen del autor y de un único entorno de pruebas, sin replicación externa conocida.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución, pero conviene revisar las obligaciones de la licencia del modelo base de Meta y la procedencia Apache 2.0 frente a una posible procedencia Llama (el campo `license: apache-2.0` aparece únicamente en los metadatos del repack).
- Disponibilidad de contexto: las cifras de caché KV a 128K están declaradas por el autor; no se especifica el número de capas con ventana deslizante usado en ese cálculo.
- Advertencia de producción: el tamaño del repositorio (17,40 GB) y la necesidad de memoria unificada suficiente limitan el despliegue a equipos de gama alta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MrKingLollipop/Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit
- Modelo base oficial (INT4): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Modelo base en BF16: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter DFlash-2 emparejado: https://huggingface.co/MrKingLollipop/Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit
- Script de conversión incluido en el repo: `convert_glimmer15_mlx.py`
- Paper del Perception Encoder: https://arxiv.org/abs/2504.13181
- Paper referenciado en las etiquetas del repo: https://arxiv.org/abs/2609.19969
- Documentación de MLX: https://github.com/ml-explore/mlx
- Documentación de MLX-VLM: https://github.com/Blaizzy/mlx-vlm
