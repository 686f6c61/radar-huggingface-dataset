# muzerai/Qwen3.5-9B-MD-Merge-v1-MLX-5bit

## Resumen

Qwen3.5-9B-MD-Merge-v1-MLX-5bit es un checkpoint experimental publicado por el usuario muzerai (jaycall) que combina, mediante fusión de pesos, dos modelos: el base Qwen/Qwen3.5-9B y el donante Jackrong/Qwopus3.5-9B-v3.5. No se trata de un modelo entrenado desde cero ni de una arquitectura nueva: es un merge selectivo de las proyecciones FFN (gate, up y down) de las capas 0 a 15 del modelo donante sobre el modelo base, con el resto de tensores intactos. El resultado se distribuye en cuantización MLX affine de 5 bits (group size 64), pensada para inferencia en Apple Silicon.

El modelo es multimodal (acepta texto e imagen) y conserva el proyector visual del base sin modificarlo. Cuenta con 9.409.813.744 parámetros totales y un repositorio de 7,3 GB. La model card es explícitamente prudente: el autor indica que no se ha demostrado una mejora amplia de rendimiento frente al modelo base ni frente a su versión anterior v0, y que la evaluación se limita a 48 casos sintéticos en coreano.

Su relevancia es acotada: sirve como ejemplo reproducible de una metodología de fusión selectiva "accuracy-first" y como artefacto listo para ejecutar en MLX sobre hardware Apple. No debe interpretarse como una alternativa consolidada a Qwen3.5-9B para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (hereda la de Qwen3.5-9B); merge de pesos, sin cambios arquitectonicos |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine 5-bit, group size 64; algunos tensores conservan mayor precision |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX 5-bit); existe tambien una variante GGUF y un master BF16 segun la model card |
| Tamano del repositorio | 7,3 GB (7.237 GB decimales de pesos) |
| Modelos base | Qwen/Qwen3.5-9B (base), Jackrong/Qwopus3.5-9B-v3.5 (donante) |
| Pico de asignacion MLX | 7,29 GiB durante la evaluacion de texto |

## Arquitectura y entrenamiento

El checkpoint no incorpora entrenamiento adicional. La receta de fusión es una interpolación lineal por grupo de tensores: para cada grupo g se calcula W_g = W_0,g + λ_A,g (W_A,g − W_0,g) + λ_B,g (W_B,g − W_0,g), en FP32 y restaurando después el dtype original. En la práctica se aplica λ_A = 1 y λ_B = 0 sobre las proyecciones FFN gate/up/down del donante Qwopus en las capas 0 a 15, dejando el resto de grupos en el modelo base. Un tercer candidato (GLM Distill) se evaluó durante la búsqueda pero no aporta pesos al checkpoint final.

La selección de coeficientes es lexicográfica sobre cuatro criterios: maximizar el número de aciertos C(λ), minimizar las pérdidas a nivel de categoría R(λ), minimizar la NLL media por categoría y minimizar el número de grupos modificados G(λ). Se cribaron 94 entradas candidatas y se llegó a 16 candidatos de selección, un espacio de búsqueda acotado que el propio autor reconoce que no constituye un óptimo global. De los 775 tensores del master BF16, 48 difieren del base; visión, embeddings, LM head, normalización y MTP permanecen sin cambios en el master BF16 (la cuantización posterior sí afecta a tensores soportados). El checkpoint opcional mtp/ también se convierte a 5 bits, aunque los ejemplos no activan MTP ni reclaman aceleración por esa vía.

## Capacidades

- Generación de texto y razonamiento en coreano e inglés, heredados de Qwen3.5-9B.
- Entrada de imagen: el checkpoint es multimodal y conserva el proyector visual del base.
- Modo thinking heredado del base (la evaluación del autor se realizó con thinking desactivado y etiquetas think eliminadas en la comparación).
- Adherencia a formato estructurado: la evaluación incluye casos con salida JSON validada por igualdad de objeto parseado.
- Trazado de código en tareas acotadas (la model card aclara que las tareas de código prueban trazado, no generación general de código).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX 5-bit con pico de 7,29 GiB encaja en un Mac con 64 GiB (probado en M1 Max) y permite ejecutar un modelo de 9B multimodal sin GPU dedicada, útil para prototipado offline.
- Evaluación de metodologías de model merging: sirve como caso reproducible (receta, scores de selección y verificación de pesos publicados) para investigadores que estudien fusión selectiva de FFN y criterios lexicográficos de selección.
- Pruebas de cuantización MLX: al publicarse junto a los resultados del master BF16 y de la variante GGUF, permite comparar la degradación introducida por 5 bits (27/48 frente a 28/48 en la evaluación del autor) en un conjunto fijo de 48 casos.
- Experimentos de multimodalidad ligera: los chequeos sintéticos de color izquierda/derecha sobre imagen permiten validar que el pipeline visual sigue operativo tras el merge y la cuantización, como smoke test en integraciones MLX-VLM.
- Generación de respuestas estructuradas en coreano: los casos de evaluación con salida JSON exacta sugieren uso en tareas de extracción o formateo acotado donde el formato importa tanto como el contenido.
- Docencia y divulgación: la model card documenta límites estadísticos de evaluaciones pequeñas, lo que lo convierte en un ejemplo útil para enseñar por qué 48 casos sintéticos no demuestran superioridad.

## Benchmarks y rendimiento

Evaluación del autor sobre 48 casos sintéticos en coreano, decodificación greedy, thinking desactivado, semilla 42 y límite de 128 tokens, en Apple M1 Max (64 GiB):

| Modelo / formato | Aciertos / total | Precision | Tokens/s de generacion |
|---|---:|---:|---:|
| Base Qwen3.5-9B | 27/48 | 56,25% | no comparado |
| Qwopus | 28/48 | 58,33% | no comparado |
| GLM Distill | 27/48 | 56,25% | no comparado |
| MD-Merge v0 BF16 | 28/48 | 58,33% | no comparado |
| v1 BF16 | 28/48 | 58,33% | 26,68 |
| v1 MLX-5bit (este checkpoint) | 27/48 | 56,25% | 65,99 |
| v1 GGUF | 28/48 | 58,33% | 33,04 |

El autor señala que el BF16 seleccionado y v0 obtuvieron 28/48 con casos pasa/falla idénticos, y que el único acierto adicional sobre el base consistió en devolver `P1215` en lugar de `1215` cuando se requería este último, lo que no demuestra mejora general de memoria o razonamiento. No se realizó reselección sobre un conjunto held-out. El formato 5-bit pierde un acierto respecto al master BF16. Los chequeos multimodales son 3/3 en texto básico y 2/2 en color sintético izquierda/derecha, sin que constituyan una evaluación amplia de alucinación o multimodalidad. El throughput de generación excluye el procesamiento de prompt y no es un benchmark controlado entre backends.

## Requisitos de hardware

- Pico de asignación MLX medido: 7,29 GiB durante la evaluación de texto (no es RAM total del sistema).
- Tamaño de pesos: 7,237 GB decimales, incluyendo proyector o pesos MTP cuando se suministran.
- Hardware probado: Apple M1 Max con 64 GiB. El formato MLX requiere Apple Silicon; Python 3.12 y mlx-vlm 0.8.3 según la model card.
- GPU NVIDIA: no hay datos de despliegue ni latencias en A100, H100 o RTX 4090 en la información disponible; para esas plataformas habría que usar la variante GGUF o el master BF16, no el checkpoint MLX.
- Cabe en GPU de consumo solo en el sentido de Apple Silicon unificado; para GPUs discretas de consumo no se aportan medidas.
- Opciones de despliegue: MLX / mlx-vlm para este checkpoint; GGUF para llama.cpp u Ollama (variante publicada por el autor); vLLM y TGI no están documentados para este formato.
- Throughput medido en el formato 5-bit: 65,99 tokens/s de generación en M1 Max, frente a 26,68 del BF16 y 33,04 del GGUF, en las condiciones descritas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Evaluacion del autor (48 casos) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Qwen3.5-9B-MD-Merge-v1-MLX-5bit | 9,41B | no disponible | 27/48 (56,25%) | Apache 2.0 | Hugging Face, formato MLX 5-bit |
| Qwen/Qwen3.5-9B (base) | 9B (aprox.) | no disponible | 27/48 (56,25%) | Apache 2.0 | Hugging Face |
| Jackrong/Qwopus3.5-9B-v3.5 (donante) | 9B (aprox.) | no disponible | 28/48 (58,33%) | no disponible | Hugging Face |
| Jackrong/Qwen3.5-9B-GLM5.1-Distill-v1 | 9B (aprox.) | no disponible | 27/48 (56,25%) | no disponible | Hugging Face |

La comparación se limita a los modelos evaluados por el autor con el mismo conjunto de 48 casos; no hay datos de benchmarks estándar (MMLU, HumanEval, GSM8K) para ninguno de ellos en la información proporcionada.

## Limitaciones y advertencias

- Las evaluaciones se basan en 48 casos sintéticos en coreano y no permiten establecer superioridad estadística, mejoras amplias en código o razonamiento, ni ausencia de alucinaciones.
- Las puntuaciones de coincidencia exacta incluyen el formato; las tareas de código prueban trazado, no generación general.
- Las ganancias de un solo grupo no tienen por qué componer; la búsqueda cubre solo un subconjunto de capas y combinaciones y no es un óptimo global.
- Las imágenes no se usaron para seleccionar coeficientes; preservar los pesos de visión no garantiza conservar todo el comportamiento multimodal.
- El formato 5-bit pierde un acierto frente al master BF16 (27/48 frente a 28/48); la cuantización no preserva necesariamente todas las respuestas.
- El método no establece un beneficio independiente de la dinámica de memoria ni novedad algorítmica.
- Idiomas declarados solo coreano e inglés; el rendimiento en castellano no está evaluado.
- La licencia Apache 2.0 permite uso comercial, pero el autor solicita cortesía de atribución a jaycall (muzerai); esta petición no altera la licencia.
- Modelo experimental con 0 descargas y 0 likes en el momento de la consulta; sin validación externa conocida.
- El checkpoint MLX está atado a Apple Silicon; para otras plataformas hay que recurrir a la variante GGUF o al master BF16.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/muzerai/Qwen3.5-9B-MD-Merge-v1-MLX-5bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Donante seleccionado: https://huggingface.co/Jackrong/Qwopus3.5-9B-v3.5
- Donante evaluado (sin pesos en el merge): https://huggingface.co/Jackrong/Qwen3.5-9B-GLM5.1-Distill-v1
- Metodo completo: METHOD.md (en el repositorio)
- Receta de merge: merge_recipe.json (en el repositorio)
- Puntuaciones de seleccion: selection-frozen.json (en el repositorio)
- Verificacion de pesos del master: weight-verification.json (en el repositorio)
- Procedencia y revisiones fijadas: provenance.json (en el repositorio)
- Respuestas de evaluacion: eval-heldout.json, eval-base.json, eval-v0.json (en el repositorio)
- Resultados de smoke test: text-test-results.json, multimodal-test-results.json (en el repositorio)
