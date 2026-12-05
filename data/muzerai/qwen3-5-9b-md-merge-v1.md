# muzerai/Qwen3.5-9B-MD-Merge-v1

## Resumen

Qwen3.5-9B-MD-Merge-v1 es un checkpoint multimodal experimental creado por jaycall (alias muzerai) mediante fusión selectiva de pesos (model merging), no mediante entrenamiento desde cero. Parte del modelo base Qwen/Qwen3.5-9B y utiliza como donante Jackrong/Qwopus3.5-9B-v3.5, del que incorpora únicamente las proyecciones FFN gate/up/down de las capas 0 a 15. El resto de grupos de tensores permanece idéntico al modelo base. El resultado es un modelo de 9.653.104.368 parámetros (aproximadamente 9,65 mil millones) con soporte para entradas de texto e imagen.

La propuesta metodológica se denomina "Accuracy-First Selective FFN Merging": una búsqueda acotada de recetas de mezcla que prioriza lexicográficamente la precisión en un conjunto de selección de 32 casos sintéticos en coreano, penalizando la pérdida de categorías y minimizando el número de grupos modificados. El autor es explícito al señalar que se trata de un experimento y que no se ha demostrado una mejora amplia frente a versiones anteriores ni frente al modelo base.

El modelo es relevante como ejemplo de técnica de merging selectivo con verificación aritmética y de dtype de los 775 tensores del maestro BF16, así como por su documentación transparente de resultados negativos y limitaciones. No obstante, sus métricas de evaluación son muy modestas y se basan en un conjunto sintético pequeño, por lo que no debe considerarse una alternativa consolidada a los modelos base de su categoría.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (qwen3_5), basada en Qwen3.5-9B; sin cambios arquitectónicos ni parámetros añadidos |
| Parámetros totales | 9.653.104.368 |
| Parámetros activos | no disponible (no es MoE según la información proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 (maestro), MLX 5-bit, GGUF; el autor indica que ambas cuantizaciones parten del maestro BF16 verificado |
| Idiomas soportados | coreano (ko), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16 y FP32 originales), además de MLX y GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del checkpoint Qwen3.5-9B, un transformer multimodal que acepta texto e imagen. No se realizó entrenamiento adicional ni se modificó la arquitectura: se trata de una fusión aritmética de pesos. La receta aplicada combina, para cada grupo de tensores g, la fórmula W_g = W_0,g + λ_A,g (W_A,g − W_0,g) + λ_B,g (W_B,g − W_0,g), calculada en FP32 y restaurada al dtype original del tensor. En la receta elegida se usan las proyecciones FFN gate/up/down de Qwopus en las capas 0 a 15 con λ_A = 1 y λ_B = 0; el resto de grupos permanece en el modelo base. El modelo GLM Distill se evaluó durante la búsqueda pero no aporta pesos al checkpoint final.

La selección de candidatos se realiza mediante un orden lexicográfico que minimiza, por este orden: el negativo del recuento de aciertos en el pase de selección de 32 casos, el número de categorías con pérdida de aciertos, la media de log-verosimilitud negativa por categoría y el número de grupos de receta modificados. Se cribaron 94 entradas candidatas que dieron lugar a 16 candidatos de selección; el autor advierte que esta búsqueda acotada no constituye un óptimo global. La verificación independiente confirmó que los 775 tensores del maestro BF16 cumplen la aritmética y el dtype esperados, y que 48 tensores difieren del base. Visión, embeddings, LM head, normalización y MTP permanecen sin cambios en el maestro BF16; la cuantización posterior sí altera los tensores soportados.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Qwen3.5-9B.
- Entrada multimodal de imagen: el checkpoint soporta texto e imagen, con verificaciones sintéticas de color izquierda/derecha superadas (2/2).
- Cumplimiento de formato estructurado: la evaluación mide coincidencia exacta de cadenas y igualdad de objetos JSON parseados, lo que indica capacidad de seguir formatos de salida.
- Soporte multilingüe limitado a coreano e inglés según la model card; no se declaran otros idiomas.
- Modo thinking: la evaluación se realizó con thinking deshabilitado y se aplica limpieza de etiquetas think en las respuestas; no se documenta el comportamiento del modo thinking en producción.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Evaluación de técnicas de merging: el checkpoint sirve como caso de estudio reproducible para investigadores que quieran analizar el efecto de fusionar selectivamente proyecciones FFN de un donante en un subconjunto de capas, con receta y verificaciones publicadas.
- Experimentación con cuantización en Apple Silicon: el autor proporciona flujos de MLX 5-bit y GGUF medidos en un M1 Max de 64 GiB, útil para comparar latencia y precisión entre backends en hardware de consumo.
- Procesamiento de texto estructurado en coreano e inglés: dado que la evaluación se centra en coincidencia exacta de cadenas y JSON, el modelo puede probarse en tareas de extracción de campos o formateo de salidas en esos idiomas, siempre con validación adicional.
- Prototipado multimodal ligero: al conservar los pesos de visión del base, puede emplearse en pruebas de descripción de imágenes o comprobaciones básicas de entrada visual, aunque el autor advierte que la selección de coeficientes no usó imágenes.
- Investigación sobre alucinación y fidelidad: la documentación incluye respuestas completas de evaluación (eval-heldout.json, eval-base.json, eval-v0.json), lo que facilita auditar fallos concretos y comparar con el base.
- Docencia y divulgación: como ejemplo didáctico de model merging con verificación aritmética de tensores y selección lexicográfica de recetas, adecuado para explicar el proceso completo desde los checkpoints fuente hasta el artefacto final.

## Benchmarks y rendimiento

| Modelo / formato | Aciertos / total | Precisión | Tokens/s de generación |
|---|---:|---:|---:|
| Base Qwen3.5-9B | 27/48 | 56,25% | no comparado |
| Qwopus | 28/48 | 58,33% | no comparado |
| GLM Distill | 27/48 | 56,25% | no comparado |
| MD-Merge v0 BF16 | 28/48 | 58,33% | no comparado |
| v1 BF16 | 28/48 | 58,33% | 26,68 |
| v1 MLX 5-bit | 27/48 | 56,25% | 65,99 |
| v1 GGUF | 28/48 | 58,33% | 33,04 |

Medición realizada en Apple M1 Max (64 GiB) con 48 casos sintéticos estructurados en coreano, decodificación greedy, thinking deshabilitado, semilla 42 y límite de 128 tokens. Las cadenas se comparan por coincidencia exacta tras limpiar etiquetas think y espacios exteriores; los JSON por igualdad de objeto parseado; las respuestas truncadas se consideran fallo. El autor advierte que la prueba mide tareas concretas y adherencia a formato, no fluidez amplia ni inteligencia en coreano, y que algunas familias de tareas se solapan con datos de desarrollo. El BF16 seleccionado y v0 obtuvieron 28/48 con casos idénticos de acierto y fallo; la única diferencia fue una respuesta que devolvió `P1215` en lugar de `1215`. No se realizó reselección con conjunto held-out.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: el repo pesa 19,306 GB en archivos de pesos (incluye proyector o pesos MTP cuando se suministran); se necesita al menos esa cantidad de memoria más overhead, por lo que no cabe en GPUs de consumo de 16 GB en BF16.
- Cuantización MLX 5-bit: el autor reporta una asignación pico de 18,23 GiB en MLX durante la evaluación de texto, lo que permite ejecución en un Apple M1 Max de 64 GiB.
- GGUF: el formato está disponible y medido a 33,04 tokens/s en el hardware del autor; el tamaño exacto del archivo GGUF no se detalla en la información proporcionada.
- GPU recomendadas: no disponible en la información proporcionada; el autor solo documenta ejecución en Apple Silicon (M1 Max, 64 GiB) con mlx-vlm 0.8.3 y Python 3.12.
- Cabe en GPU de consumo: no confirmado para BF16; las variantes cuantizadas podrían caber en GPUs de 24 GB, pero no se aportan medidas.
- Opciones de despliegue: MLX (mlx-vlm), GGUF (backend no especificado), safetensors BF16; no se documentan vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput: 26,68 tokens/s en BF16, 65,99 tokens/s en MLX 5-bit y 33,04 tokens/s en GGUF, todos medidos en M1 Max y excluyendo el procesamiento de prompt; el autor indica que no es un benchmark controlado entre backends.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión en el conjunto del autor | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Qwen3.5-9B-MD-Merge-v1 | 9,65 B | no disponible | 28/48 (58,33%) | Apache 2.0 | Hugging Face (muzerai) |
| Qwen/Qwen3.5-9B (base) | no disponible en la información | no disponible | 27/48 (56,25%) | no disponible en la información | Hugging Face (Qwen) |
| Jackrong/Qwopus3.5-9B-v3.5 | no disponible en la información | no disponible | 28/48 (58,33%) | no disponible en la información | Hugging Face (Jackrong) |
| Jackrong/Qwen3.5-9B-GLM5.1-Distill-v1 | no disponible en la información | no disponible | 27/48 (56,25%) | no disponible en la información | Hugging Face (Jackrong) |

La comparación se limita a los cuatro checkpoints evaluados por el autor con el mismo conjunto sintético de 48 casos; no se dispone de resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para ninguno de ellos en la información proporcionada.

## Limitaciones y advertencias

- Las evaluaciones sintéticas pequeñas no permiten establecer superioridad estadística, mejoras amplias en código o razonamiento, ni comportamiento libre de alucinaciones.
- Las puntuaciones por coincidencia exacta incluyen el formato; las tareas de código prueban trazabilidad, no generación general de código.
- Las ganancias de un solo grupo no tienen por qué componerse; la búsqueda cubre solo un subconjunto de capas y combinaciones, y no es un óptimo global.
- Las entradas de imagen no se usaron para seleccionar coeficientes; preservar los pesos de visión no garantiza conservar todo el comportamiento multimodal.
- El método no establece un beneficio independiente de la dinámica de memoria ni novedad algorítmica.
- El modelo solo declara coreano e inglés; no hay soporte documentado de castellano ni de otros idiomas.
- La cuantización no preserva necesariamente todas las respuestas: MLX 5-bit bajó a 27/48 frente a 28/48 en BF16 y GGUF.
- El autor califica el checkpoint como experimental y no como una mejora demostrada sobre v0; conviene validar en tareas reales antes de cualquier uso en producción.
- La licencia Apache 2.0 se mantiene sin condiciones adicionales, aunque el autor solicita cortesía de atribución a jaycall (muzerai) al citar el modelo o el método.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/muzerai/Qwen3.5-9B-MD-Merge-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Donante seleccionado: https://huggingface.co/Jackrong/Qwopus3.5-9B-v3.5
- Donante evaluado (sin pesos en el checkpoint): https://huggingface.co/Jackrong/Qwen3.5-9B-GLM5.1-Distill-v1
- Método completo (METHOD.md, en el repo): https://huggingface.co/muzerai/Qwen3.5-9B-MD-Merge-v1/blob/main/METHOD.md
- Receta de mezcla (merge_recipe.json, en el repo): https://huggingface.co/muzerai/Qwen3.5-9B-MD-Merge-v1/blob/main/merge_recipe.json
- Puntuaciones de selección (selection-frozen.json, en el repo): https://huggingface.co/muzerai/Qwen3.5-9B-MD-Merge-v1/blob/main/selection-frozen.json
- Verificación de pesos (weight-verification.json, en el repo): https://huggingface.co/muzerai/Qwen3.5-9B-MD-Merge-v1/blob/main/weight-verification.json
- Procedencia (provenance.json, en el repo): https://huggingface.co/muzerai/Qwen3.5-9B-MD-Merge-v1/blob/main/provenance.json
- Respuestas de evaluación (eval-heldout.json, eval-base.json, eval-v0.json, en el repo): https://huggingface.co/muzerai/Qwen3.5-9B-MD-Merge-v1
- Resultados de pruebas de texto e imagen (text-test-results.json, multimodal-test-results.json, en el repo): https://huggingface.co/muzerai/Qwen3.5-9B-MD-Merge-v1
- Perfil del autor: https://huggingface.co/muzerai
