# muzerai/Qwen3.5-9B-MD-Merge-GGUF-Q5_K_M

## Resumen

Qwen3.5-9B-MD-Merge-GGUF-Q5_K_M es una cuantización GGUF Q5_K_M del checkpoint experimental muzerai/Qwen3.5-9B-MD-Merge, un modelo resultante de la fusión de pesos (model merge) construido sobre Qwen/Qwen3.5-9B. Lo publica el autor independiente jaycall (alias muzerai) y no se trata de un modelo entrenado desde cero, sino de una combinación de dos checkpoints derivados: Jackrong/Qwopus3.5-9B-v3.5 como experto A y Jackrong/Qwen3.5-9B-GLM5.1-Distill-v1 como experto B. El objetivo declarado es estudiar la selección de coeficientes de merge mediante estadísticas locales de salida y de la dinámica de memoria del operador Gated DeltaNet, una técnica que el autor denomina MD-Merge v0.

El modelo conserva la arquitectura multimodal de Qwen3.5-9B (texto e imagen) con 9.197.093.888 parámetros totales, y esta release concreta se distribuye en formato GGUF Q5_K_M para llama.cpp, junto con un proyector de visión F16 (mmproj-F16.gguf) para entrada de imágenes. El contexto operativo documentado en los ejemplos de carga es de 8192 tokens. La licencia es Apache 2.0.

Su relevancia es acotada y experimental: el propio autor advierte que no se reclama mejora general, novedad algorítmica ni comportamiento libre de alucinaciones, y que el ablation solo-salida seleccionó coeficientes idénticos en los 24 bloques DeltaNet, por lo que los experimentos no demuestran un beneficio añadido del término de memoria. Resulta útil como artefacto reproducible para investigar técnicas de merge y para probar inferencia multimodal en local con llama.cpp, no como sustituto de un modelo de producción validado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basado en Qwen3.5-9B con bloques Gated DeltaNet (según model card); merge de pesos, sin cambios de arquitectura |
| Parametros totales | 9.197.093.888 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 8192 tokens (valor usado en el ejemplo de carga con llama-server; no se documenta el máximo nativo) |
| Tipos de cuantizacion | GGUF Q5_K_M (tipos de tensor mixtos, no uniformemente 5 bits); proyector de visión en F16; master en BF16 |
| Idiomas soportados | ko, en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) + mmproj-F16.gguf para visión |

## Arquitectura y entrenamiento

El modelo es un merge de pesos, no un entrenamiento. La receta parte del checkpoint base Qwen/Qwen3.5-9B y aplica, por grupo de parámetros g, la combinación W_g = W_0,g + λ_A,g (W_A,g − W_0,g) + λ_B,g (W_B,g − W_0,g), calculando los deltas en FP32 y restaurando el dtype original. Los coeficientes λ se seleccionan de una rejilla fija mediante estadísticas locales de salida y del operador de memoria en tres prompts de calibración. La actualización Gated DeltaNet que se monitoriza es S_t = α_t S_{t−1}(I − β_t k_t k_t^T) + β_t v_t k_t^T. Embeddings, tensores de visión, LM head, normalizaciones y MTP permanecen congelados respecto al base.

No hay datos de entrenamiento nuevos: no se aporta número de tokens, composición de dataset ni etapas de RLHF/DPO, porque el proceso es exclusivamente de fusión. El autor documenta limitaciones matemáticas explícitas: igualar autovalores y magnitudes de escritura no garantiza igualar direcciones de actualización de memoria; el suelo de 10^−7 en el clipping logarítmico introduce desviación respecto al autovalor logarítmico exacto; la ponderación de fuentes (el doble de peso para la fuente que pasa) es heurística; la selección local por bloque no garantiza un óptimo global; y el encoder de visión se preserva pero no se usa para seleccionar coeficientes. El ablation solo-salida eligió coeficientes idénticos en los 24 bloques DeltaNet, de modo que el término de memoria no aporta evidencia de beneficio en estos experimentos.

## Capacidades

- Generación de texto conversacional en coreano e inglés, con soporte de modo thinking desactivable (las comprobaciones del autor se ejecutan con thinking deshabilitado).
- Entrada de imagen a través del proyector mmproj-F16.gguf, con arquitectura multimodal heredada de Qwen3.5-9B; las pruebas visuales son smoke tests posteriores al merge.
- Razonamiento estructurado y salida en JSON: la evaluación de 12 casos usa comparación por igualdad de objeto parseado, lo que implica capacidad de producir JSON válido en ese conjunto.
- Copia literal e instrucciones de recall (comprobación de copia en coreano y recall de código en las pruebas de texto).
- Aritmética básica (suma) verificada en las comprobaciones de ejecución.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Investigación de técnicas de merge: el repositorio incluye merge_recipe.json, METHOD.md y provenance.json, lo que permite reproducir la selección de coeficientes y comparar el ablation solo-salida frente al que incorpora el término de memoria en los 24 bloques DeltaNet.
- Inferencia multimodal local en estaciones de trabajo: con llama-server, el GGUF y el proyector F16 permiten responder preguntas sobre imágenes sin depender de la nube, útil para prototipos de clasificación visual simple (el autor valida 2/2 preguntas sintéticas de color izquierda/derecha).
- Evaluación de cuantización Q5_K_M: al existir un master BF16 y esta conversión independiente, sirve para medir la degradación introducida por la cuantización en tareas de formato estricto (JSON, copia literal) con decodificación greedy.
- Asistente conversacional coreano-inglés en local: los 12 casos de evaluación son de coreano estructurado y las pruebas de texto incluyen una instrucción de copia en coreano, lo que lo hace adecuado para validar pipelines bilingües ko/en sobre llama.cpp.
- Benchmarking de backend en Apple Silicon: el autor reporta tasas de generación en un M1 Max de 64 GiB (19,38 tok/s base, 21,49 tok/s BF16, 22,61 tok/s Q5_K_M), de modo que el modelo sirve como carga de prueba para comparar revisiones de llama.cpp.
- Pruebas de regresión de pipelines de inferencia: los scripts test_text.py y los JSON de resultados permiten montar comprobaciones automáticas de recall de código, suma y copia con coincidencia exacta y fallo en truncamiento.
- Docencia y divulgación sobre model merging: las ecuaciones de merge y de Gated DeltaNet, junto con las limitaciones matemáticas declaradas, constituyen material concreto para explicar por qué igualar estadísticas locales no garantiza un modelo compuesto óptimo.

## Benchmarks y rendimiento

| Modelo | Aciertos / total | Precisión | Tokens/s observados |
|---|---|---|---|
| Base Qwen3.5-9B | 11/12 | 91,7% | 19,38 |
| BF16 MD-Merge | 11/12 | 91,7% | 21,49 |
| Qwen3.5-9B-MD-Merge-GGUF-Q5_K_M | 11/12 | 91,7% | 22,61 |

Medición en Apple M1 Max (64 GiB) sobre 12 casos estructurados en coreano, decodificación greedy, límite de 128 tokens y thinking desactivado. Los casos varían valores dentro de cuatro plantillas de calibración y no constituyen un benchmark amplio de idioma; las respuestas de cadena usan coincidencia exacta, las de JSON igualdad de objeto parseado y las truncadas se consideran fallo. El autor señala que MLX 5-bit obtiene 12/12 en este conjunto pequeño, sin que ello establezca superioridad general. Las tasas de generación excluyen el procesamiento de prompt y no son una comparación controlada entre backends. La prueba de imagen empaquetada pasa 2/2 preguntas sintéticas de color izquierda/derecha, sin que ello establezca comprensión visual amplia ni calidad OCR. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 7,6 GB, que incluye el GGUF Q5_K_M y el proyector F16; en GPU conviene reservar margen adicional para caché KV y contexto (el ejemplo usa 8192 tokens).
- GPU recomendadas: no hay datos específicos en la información proporcionada; el autor solo documenta ejecución en Apple M1 Max con 64 GiB de memoria unificada.
- Viabilidad en GPU de consumo: no confirmada explícitamente; por tamaño de archivo (7,6 GB) es plausible en GPUs con 8-12 GB de VRAM, pero no está verificado en la documentación disponible.
- Opciones de despliegue: llama.cpp mediante llama-server, con la revisión probada ec002f71ea36cde46c33e (truncada en la model card); se descarga con hf download y se lanza con -c 8192 -ngl 99 --jinja. No se documentan vLLM, TGI ni Ollama.
- Latencia y throughput: 22,61 tokens/s de generación en M1 Max para esta cuantización, excluyendo procesamiento de prompt; no se aportan cifras de latencia ni de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión en el set del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-MD-Merge-GGUF-Q5_K_M | 9,20 B | 8192 (ejemplo de carga) | 11/12 (91,7%) | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-9B (base) | 9,20 B (según base) | no disponible | 11/12 (91,7%) | no disponible en la información | Hugging Face |
| MD-Merge BF16 (master) | 9,20 B | no disponible | 11/12 (91,7%) | Apache 2.0 | Hugging Face |
| MD-Merge MLX 5-bit | 9,20 B | no disponible | 12/12 en el set pequeño | Apache 2.0 | Hugging Face |

La comparación se limita a las variantes del propio linaje porque la información proporcionada no incluye datos de modelos de terceros de la misma categoría; no disponible para alternativas externas.

## Limitaciones y advertencias

- El autor declara explícitamente que no se reclama mejora general, novedad algorítmica ni comportamiento libre de alucinaciones; el modelo puede alucinar como cualquier LLM de su tamaño.
- El ablation solo-salida seleccionó coeficientes idénticos en los 24 bloques DeltaNet, por lo que no hay evidencia de que el término de memoria aporte beneficio.
- La evaluación se reduce a 12 casos estructurados en coreano con cuatro plantillas de calibración; no es un benchmark amplio de idioma ni de razonamiento.
- Idiomas documentados únicamente ko y en; el rendimiento en castellano no está evaluado.
- La prueba visual es un smoke test de 2 preguntas sintéticas de color; no acredita comprensión visual amplia ni calidad OCR.
- El contexto documentado en el ejemplo de carga es de 8192 tokens; no se especifica el máximo nativo ni el comportamiento más allá de esa longitud.
- El modelo es un merge experimental, no un entrenamiento; los coeficientes provienen de una rejilla fija y de tres prompts de calibración, con selección local por bloque que no garantiza un óptimo global.
- La licencia Apache 2.0 permite uso comercial, pero el autor solicita cortesía de atribución a jaycall (muzerai); esta petición no añade condición legal.
- El repositorio registra 0 likes y 2343 descargas, sin validación independiente de la comunidad; la revisión de llama.cpp probada aparece truncada en la model card.
- Q5_K_M usa tipos de tensor mixtos, de modo que el tamaño efectivo y la degradación no son uniformes respecto a un 5-bit puro.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/muzerai/Qwen3.5-9B-MD-Merge-GGUF-Q5_K_M
- Checkpoint base del merge: https://huggingface.co/muzerai/Qwen3.5-9B-MD-Merge
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-9B
- Experto A: https://huggingface.co/Jackrong/Qwopus3.5-9B-v3.5
- Experto B: https://huggingface.co/Jackrong/Qwen3.5-9B-GLM5.1-Distill-v1
- Perfil del autor: https://huggingface.co/muzerai
- Resultados estructurados (Q5): eval-gguf-q5-heldout.json (en el repositorio)
- Resultados del base: eval-base-heldout.json (en el repositorio)
- Resultados de la prueba de imagen: multimodal-test-results.json (en el repositorio)
- Salidas de ejemplo sin puntuar: public-gguf-q5.json (en el repositorio)
- Ecuaciones y limitaciones completas: METHOD.md (en el repositorio)
- Receta de merge: merge_recipe.json (en el repositorio)
- Procedencia de revisiones: provenance.json (en el repositorio)
- Prompts y salidas de la prueba de texto: text-test-results.json (en el repositorio)
