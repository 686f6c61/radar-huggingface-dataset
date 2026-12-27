# billytesterman/clef-2-dcide-ONNX

## Resumen

`clef-2-dcide-ONNX` es una exportación a ONNX Runtime de `Cloudflare/clef-2`, una cuantización distribuida y autónoma de la versión ONNX para el runtime `dcide` (y, en general, para cualquier ONNX Runtime 1.32 o superior con los operadores contribuidos de `com.microsoft`). El modelo original, `clef-2`, es una mezcla de expertos (MoE) de un total de 35 mil millones de parámetros con 3 mil millones de parámetros activos, derivada de Qwen4-35B-A3B y equipada con una cabeza de esquema conjunta (*joint schema head*). Acepta texto, JSON, imágenes y vídeo como entrada, y está diseñado para tareas de decisión y elección entre opciones.

La ficha hf `billytesterman/clef-2-dcide-ONNX` empaqueta el modelo en ~39.9 GB de pesos en formato ONNX, con cuantización agresiva: los expertos en 4 bits, las proyecciones (atención, atención lineal, experto compartido, hiper-conexiones y proyecciones de n-gramas) en 8 bits, y las partes sensibles (embeddings, cabeza LM, routers, normas, convoluciones y la cabeza de esquema) en bf16 o fp32. Incluye también un codificador visual en fp16 (`vision_encoder_fp16.onnx`) para atender imágenes y pares de fotogramas de vídeo.

Su relevancia actual reside en que demuestra un flujo completo de cuantización MoE (QMoE / MatMulNBits) hasta ONNX Runtime, ejecutable en CPU, manteniendo los logits de decisión idénticos a la referencia en PyTorch en fp32 (cambio nulo en las opciones elegidas sobre el conjunto de validación). Es un artefacto útil para desarrolladores que quieren integrar la familia `clef-2` en pipelines de decisión con imágenes o vídeo sin depender del stack PyTorch.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (256 expertos por capa), derivada de Qwen4-35B-A3B, con atención lineal y atención estándar, hiper-conexiones y cola de n-gramas; cabeza de esquema conjunta (*joint schema head*) |
| Parámetros totales | ~35B (según la model card: "Qwen4-35B-A3B") |
| Parámetros activos | ~3B (nomenclatura "A3B") |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | QMoE 4 bits asimétrico (bloque 32) para expertos y tabla de n-gramas; MatMulNBits 8 bits asimétrico (bloque 32) para proyecciones; bf16 para embeddings, cabeza LM, routers, normas y convoluciones; fp32 para la cabeza de esquema conjunta |
| Idiomas soportados | No disponible (idiomas no listados en la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (graphs + ficheros de datos `.onnx_data`); codificador visual en ONNX fp16 |
| Diálogo | No disponible |
| Tamaño del repo | 39.9 GB |
| Runtime de inferencia | ONNX Runtime ≥ 1.32 con contrib op `com.microsoft` (CPU y WebGPU para la variante fp32; CUDA para la variante bf16) |
| Tokenizador | `tokenizer.json` de Qwen (conversión de `Qwen/Qwen4-35B-A3B`, variante `tokenizer-compat`) |
| Pipeline (HF) | `image-text-to-text` |
| Librería | `onnxruntime` |
| Modelo base | `Cloudflare/clef-2` (commit `0fe0dd34811ce7402715d7f37ea48ae3147394df`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es una mezcla de expertos derivada de Qwen4-35B-A3B, con 256 expertos por capa y 3B parámetros activos sobre un total de 35B. Combinada con atención estándar y atención lineal, hiper-conexiones y una tabla de n-gramas que se consulta en CPU (pocas filas por token), la variante `clef-2` añade una cabeza de esquema conjunta (*joint schema head*) que consume preguntas, opciones y tipos de pregunta serializadas mediante `encode_record` (en `joint_schema_model.py` de Cloudflare). El modelo lee texto, JSON, imágenes y vídeo gracias a un codificador visual independiente (`vision_encoder_fp16.onnx`) que produce `image_features` de dimensión 2048 por cada 4 patches de 16 píxeles.

La cuantización no se hizo desde cero: se parte de `clef-2` en PyTorch (fp32) y se exporta con dos scripts de `dcide` (`internal/tools/quantize/export_clef2.py` y `export_qwen35_vision.py`). Los detalles de datos de entrenamiento, número de tokens, composición del dataset y si hubo RLHF o DPO no están disponibles en la información proporcionada. Tampoco se especifican innovaciones de entrenamiento adicionales; el foco de la ficha está en la exportación y cuantización de inferencia.

## Capacidades

- Generación de decisiones entre opciones mediante logits y softmax (tipos: nulo = 0, opción = 1, puntuación = 2).
- Comprensión de texto y JSON.
- Comprensión de imágenes a través de `vision_encoder_fp16.onnx` (pasa por `pixel_values` y `image_grid_thw`).
- Comprensión de vídeo mediante concatenación de pares de fotogramas del codificador visual.
- Razonamiento de tipo múltiple opción y puntuación con `question_spans`, `option_spans` y `option_question`.
- Manejo de contexto largo en la práctica: la referencia incluye casos de hasta 8 062 tokens.
- Ejecución multiplataforma: CPU (variante fp32 para WebGPU/CPU) y CUDA (variante bf16); la tabla de n-gramas se consulta en disco, no consume RAM.
- Compatibilidad con `dcide` (`encode_record`, descripción `decision.json`) para serialización de peticiones.
- No está documentado el soporte de *tool calling* ni de modo *thinking* en la información proporcionada.

## Casos de uso

- **Sistemas de decisión con esquema**: usar `clef-2-dcide-ONNX` en un pipeline que recibe una pregunta estructurada y varias opciones, y devuelve la opción con mayor logit. Es adecuado porque la salida está normalizada por softmax y la ficha documenta fidelidad frente a PyTorch (cambio nulo en las elecciones).
- **Verificación documental multimodal**: extraer features de un PDF/imagen con el codificador visual y formular preguntas tipo test sobre campos (fecha, importe, firma). La combinación texto+imagen+esquema de opciones es exactamente lo que modela el *joint schema head*.
- **Análisis de vídeo con selección de eventos**: para vídeos cortos, invocar el codificador visual por pares de fotogramas y puntuar opciones del tipo "¿qué evento ocurre en el fotograma N?". El coste computacional se controla con la cuantización 4/8 bits.
- **Inferencia en CPU/WebGPU**: la variante `model_q4.onnx` es ejecutable en CPU con ONNX Runtime 1.32 y contrib `com.microsoft`; vale para despliegues en servidores sin GPU (por ejemplo, 28.2 s para 1 042 tokens en un i7-7700 con 62 GiB de RAM).
- **Clasificación de tipo "puntuación"**: en tareas de *scoring* (tipos 2) sobre respuestas generadas o recuperadas por otro sistema, el modelo puntúa cada opción con un logit y permite *reranking* o filtrado.
- **Evaluación comparada con PyTorch**: como referencia de validación, los 12 casos (21 preguntas, hasta 4 865 tokens) en `internal/d1/testdata/reference_clef2.json` sirven para comprobar que la cuantización mantiene las decisiones del modelo original.
- **Integración en el runtime `dcide`**: la propia model card orienta a los usuarios de `dcide` para el formateo de entradas (`encode_record`, `decision.json`), lo que permite sustituir un backend de decisión por este sin reescribir el cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La ficha solo aporta tiempos y memoria de inferencia en CPU con ONNX Runtime 1.32 sobre un Intel Core i7-7700 (4 núcleos, 8 hilos), con 62 GiB de RAM:

| Tokens de entrada | Tiempo por pregunta | Memoria residente pico |
|---|---|---|
| 1 042 | 28.2 s | 24.2 GiB |
| 3 868 | 110.9 s | 26.2 GiB |
| 8 062 | 250.0 s | 30.0 GiB |

Fidelidad frente a PyTorch fp32 (12 casos, 21 preguntas, hasta 4 865 tokens): diferencia máxima 0.0374 en probabilidades, media 0.0079, sin cambios en las elecciones. No hay mediciones en GPU.

## Requisitos de hardware

- **VRAM/RAM estimada**: según el tamaño de los pesos, la ejecución completa en memoria requiere ~39.9 GB (25.0 GB de pesos + 11.8 GB de tabla de n-gramas + 2.1 GB auxiliares). La tabla de n-gramas se consulta desde disco (pocas filas por token), por lo que el requisito de RAM puede reducirse; los tiempos medidos en CPU implican hasta 30 GiB residentes en contexto largo.
- **GPU recomendadas**: la variante bf16 (`onnx/model_q4bf16.onnx`) está pensada para CUDA; con ~35B parámetros en MoE y cuantización 4/8 bits, son adecuadas A100/H100 80 GB o, en el peor caso, GPUs de 48 GB para pesos. La variante fp32 (`onnx/model_q4.onnx`) apunta a WebGPU/CPU.
- **GPU de consumo**: no está documentado. Dado el tamaño de pesos (~25 GB en el grafo base) más tabla de n-gramas en disco, una RTX 4090 (24 GB) iría muy justa; sería necesario validar el plan de memoria y posible *offload*. No hay datos oficiales.
- **Despliegue**: ONNX Runtime ≥ 1.32 con contrib op `com.microsoft`; compatible con WebGPU (variante fp32) y CUDA (variante bf16); integrado con `dcide`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: en CPU (i7-7700), 28.2 s para 1 042 tokens, 110.9 s para 3 868 y 250.0 s para 8 062. No hay medición en GPU ni tasa de tokens/s.

## Comparativa con modelos similares

No disponible: la información proporcionada solo compara con el propio `Cloudflare/clef-2` en PyTorch fp32, que se usa como referencia de fidelidad (cambio nulo en las elecciones), y no incluye otros modelos comparables de la misma categoría.

## Limitaciones y advertencias

- **Idiomas**: la model card no declara idiomas soportados; no se debe asumir cobertura multilingüe.
- **Rendimiento en GPU**: no medido; no hay garantía de latencias aceptables en CUDA/WebGPU sin evaluar.
- **Requisitos de memoria**: el modelo exige RAM/VRAM considerable (hasta ~30 GiB residentes en CPU con 8k tokens) y ~39.9 GB de disco por el tamaño del repo.
- **Licencia**: Apache-2.0 en la ficha; conviene revisar condiciones de los componentes heredados de Qwen y de `Cloudflare/clef-2`.
- **Cabeza de decisión**: la salida no es texto libre, sino logits por opción; no sirve como modelo generativo abierto sin adaptaciones. La precisión del *joint schema head* se ha verificado solo sobre 12 casos.
- **Tabla de n-gramas**: se consulta en disco; rendimiento degradado en almacenamiento lento o sin disco local.
- **Riesgo de alucinación y sesgos**: no se documentan; como modelo MoE derivado de Qwen, se esperan los sesgos propios del modelo base, pero no hay análisis en la información disponible.
- **Soporte de tool calling / agentes**: no documentado.

## Enlaces

- Hugging Face: https://huggingface.co/billytesterman/clef-2-dcide-ONNX
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Runtime `dcide`: https://github.com/xen0bit/dcide
- Tokenizador de referencia: `Qwen/Qwen4-35B-A3B` (`tokenizer-compat`)
- Fichero de referencia de validación: `internal/d1/testdata/reference_clef2.json` (en el repo `dcide`)
- Scripts de exportación: `internal/tools/quantize/export_clef2.py` y `export_qwen35_vision.py` (en el repo `dcide`)
- Model card de Qwen: no disponible
