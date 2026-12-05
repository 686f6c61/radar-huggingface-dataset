# muzerai/Qwen3.5-9B-MD-Merge-MLX-5bit

## Resumen

Qwen3.5-9B-MD-Merge-MLX-5bit es un checkpoint experimental publicado por el usuario muzerai (jaycall) en Hugging Face, fruto de un merge de modelos sobre la arquitectura Qwen3.5-9B y posteriormente cuantizado en formato MLX affine de 5 bits. No se trata de un modelo entrenado desde cero, sino de una fusión de dos checkpoints "expertos" (Qwopus3.5-9B-v3.5 y Qwen3.5-9B-GLM5.1-Distill-v1) sobre la base Qwen3.5-9B, aplicando una metodología propia denominada MD-Merge v0 que selecciona coeficientes de mezcla por grupos de parámetros a partir de estadísticas de salida local y de la dinámica del operador de memoria Gated DeltaNet.

El modelo tiene 9.409.813.744 parámetros y un tamaño de repositorio de 7,3 GB, coherente con la cuantización a 5 bits. Soporta entradas de texto e imagen (el codificador visual se preserva del modelo base, aunque no participa en la selección de coeficientes del merge). Su relevancia es fundamentalmente metodológica: documenta un experimento sobre cómo elegir coeficientes de fusión en arquitecturas híbridas con atención lineal, con una evaluación muy acotada y advertencias explícitas del autor sobre sus limitaciones.

La licencia es Apache 2.0 y los idiomas declarados son coreano e inglés. El autor es transparente respecto al alcance: no se reclama mejora general, novedad algorítmica ni ausencia de alucinaciones; los resultados publicados se basan en 12 casos estructurados en coreano y pruebas sintéticas de imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con Gated DeltaNet (atención lineal) y componentes multimodales, derivado de Qwen3.5-9B |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no es un modelo MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine 5-bit con group size 64; parámetros de visión y otros no cuantizados conservan mayor precisión; existe versión BF16 del merge |
| Idiomas soportados | coreano (ko), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantización MLX, orientada a Apple Silicon) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, una arquitectura que incorpora bloques Gated DeltaNet con actualización de estado recurrente de la forma S_t = α_t S_{t-1}(I − β_t k_t k_t^T) + β_t v_t k_t^T, junto con componentes de atención estándar y un codificador visual preservado del checkpoint base. No hay entrenamiento adicional: el checkpoint es el resultado de un merge de pesos entre la base y dos modelos expertos, con coeficientes seleccionados por grupo de parámetros mediante una fórmula de combinación de deltas en FP32 con restauración del dtype original.

La metodología MD-Merge v0 selecciona los coeficientes λ_A,g y λ_B,g de una rejilla fija usando estadísticas de salida local y del operador de memoria sobre tres prompts de calibración. Los embeddings, tensores de visión, LM head, normalizaciones y MTP permanecen congelados respecto a la base. El autor documenta un ablation solo de salida que seleccionó coeficientes idénticos en los 24 bloques DeltaNet, por lo que los experimentos no demuestran un beneficio añadido del término de memoria. La cuantización MLX 5-bit se convirtió de forma independiente desde el maestro BF16.

## Capacidades

- Generación de texto en coreano e inglés, con modo de razonamiento desactivable (etiquetas think gestionadas por la plantilla de chat).
- Entrada de imágenes: el codificador visual del modelo base se conserva y el modelo acepta entradas multimodales texto-imagen.
- Razonamiento estructurado: la evaluación publicada incluye respuestas en JSON y cadenas con coincidencia exacta.
- Recuperación de código y aritmética básica: verificada en las pruebas de ejecución del autor (3/3 en comprobaciones básicas).
- Copia e instrucciones en coreano: probado con instrucciones de copia literal.
- No se documenta soporte de tool calling, function calling ni comportamiento agéntico multi-paso.
- No se documenta soporte de audio.

## Casos de uso

- Evaluación de metodologías de merge: el checkpoint sirve como referencia reproducible para estudiar la selección de coeficientes por grupos en arquitecturas con atención lineal, gracias a los ficheros de receta y procedencia publicados.
- Inferencia local en Apple Silicon: la cuantización MLX 5-bit con group size 64 permite ejecutar un modelo de 9,4 mil millones de parámetros en un Mac con memoria unificada, usando mlx-vlm como runtime.
- Prototipado de asistentes bilingües coreano-inglés: el modelo puede gestionar conversaciones en ambos idiomas, aunque sin garantías de calidad general fuera del conjunto evaluado.
- Pruebas de pipelines multimodales ligeros: la ruta de carga con mlx-vlm y entradas de imagen permite validar integraciones de visión-texto en entornos de desarrollo sobre macOS.
- Investigación sobre cuantización: la comparación entre BF16 y MLX 5-bit publicada por el autor (tasas de generación de 21,49 y 55,60 tokens/s respectivamente en M1 Max) es útil para estudiar el impacto de la cuantización en latencia.
- Docencia y experimentación académica: al ser un merge documentado con ecuaciones y limitaciones matemáticas explícitas, es adecuado como material de estudio sobre fusión de modelos y operadores de memoria recurrentes.
- Verificación de reproducibilidad: los scripts test_text.py y los JSON de resultados permiten reproducir las comprobaciones básicas en hardware Apple.

## Benchmarks y rendimiento

| Modelo | Aciertos / total | Precisión | Tokens/s de generación observados |
|---|---|---|---|
| Base Qwen3.5-9B | 11/12 | 91,7% | 19,38 |
| BF16 MD-Merge | 11/12 | 91,7% | 21,49 |
| Qwen3.5-9B-MD-Merge-MLX-5bit | 12/12 | 100,0% | 55,60 |

Medido en Apple M1 Max (64 GiB) con decodificación greedy, límite de 128 tokens y modo de razonamiento desactivado. Los 12 casos son estructurados, en coreano, y varían valores dentro de cuatro plantillas de calibración; no constituyen un benchmark lingüístico amplio. Las respuestas de cadena usan coincidencia exacta, las de JSON igualdad de objeto parseado y las truncadas se consideran fallos. El autor advierte que el 12/12 no establece superioridad general. La prueba de imagen pasa 2/2 preguntas sintéticas de color izquierda/derecha, sin que ello demuestre comprensión visual amplia ni calidad de OCR. Las tasas de generación excluyen el procesamiento del prompt y no son una comparación controlada entre backends.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 7,3 GB, por lo que se necesita al menos esa cantidad de memoria unificada o VRAM para cargar los pesos en 5 bits; la versión BF16 requiere aproximadamente el doble.
- Hardware validado: Apple M1 Max con 64 GiB de memoria unificada, usando mlx-vlm.
- GPU NVIDIA: no se documenta soporte; el formato es MLX affine, específico del ecosistema Apple Silicon.
- GPU de consumo: cabe en equipos Apple Silicon con memoria unificada suficiente (32 GiB o más recomendable por margen para el contexto y el codificador visual).
- Opciones de despliegue: mlx-vlm (ruta oficial documentada, con carga mediante load, apply_chat_template y generate); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 55,60 tokens/s de generación observados en M1 Max con la cuantización 5-bit, frente a 21,49 tokens/s en BF16, excluyendo el procesamiento del prompt.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión en el set del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-MD-Merge-MLX-5bit | 9,41 B | no disponible | 12/12 (100%) | Apache 2.0 | Hugging Face, formato MLX 5-bit |
| Qwen3.5-9B (base) | 9 B (aprox.) | no disponible | 11/12 (91,7%) | Apache 2.0 (según la información disponible) | Hugging Face |
| Qwen3.5-9B-MD-Merge (BF16) | 9,41 B | no disponible | 11/12 (91,7%) | Apache 2.0 | Hugging Face |
| Qwopus3.5-9B-v3.5 (experto A) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Qwen3.5-9B-GLM5.1-Distill-v1 (experto B) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La comparación se limita a los modelos implicados en el merge y al base, ya que no se han publicado resultados frente a alternativas externas de la misma categoría en la información disponible.

## Limitaciones y advertencias

- El propio autor declara que el modelo es experimental y que no se reclama mejora general, novedad algorítmica ni comportamiento libre de alucinaciones.
- La evaluación se reduce a 12 casos estructurados en coreano con plantillas de calibración; no es un benchmark lingüístico amplio y no permite extrapolar calidad general.
- El ablation solo de salida seleccionó coeficientes idénticos en los 24 bloques DeltaNet, por lo que no se demuestra beneficio del término de memoria del método MD-Merge.
- Limitaciones matemáticas documentadas: coincidir en autovalores y magnitudes de escritura no garantiza coincidir en direcciones de actualización de memoria; el suelo de 10^-7 en el clipping logarítmico introduce desviación respecto al autovalor logarítmico exacto; la ponderación doble de fuentes correctas frente a incorrectas es heurística y no un óptimo probado; la selección local por bloque no garantiza un óptimo global del modelo compuesto.
- El codificador visual se preserva, pero las imágenes no se usan para seleccionar coeficientes; las pruebas visuales son smoke tests posteriores al merge y no demuestran comprensión visual ni OCR.
- Idiomas declarados limitados a coreano e inglés; no se documenta rendimiento en castellano ni en otros idiomas.
- Formato MLX affine 5-bit específico de Apple Silicon: no es desplegable directamente en ecosistemas CUDA sin reconversión.
- Licencia Apache 2.0 permite uso comercial, pero el autor solicita cortesía de atribución a jaycall (muzerai) y enlace al repositorio al citar el modelo o el método; esta petición no añade condiciones legales.
- Sin datos publicados sobre sesgos, contexto máximo efectivo ni robustez en producción; el número de descargas (1) y likes (0) indica que no ha sido validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/muzerai/Qwen3.5-9B-MD-Merge-MLX-5bit
- Modelo base del merge: https://huggingface.co/muzerai/Qwen3.5-9B-MD-Merge
- Qwen3.5-9B (base original): https://huggingface.co/Qwen/Qwen3.5-9B
- Experto A: https://huggingface.co/Jackrong/Qwopus3.5-9B-v3.5
- Experto B: https://huggingface.co/Jackrong/Qwen3.5-9B-GLM5.1-Distill-v1
- Perfil del autor: https://huggingface.co/muzerai
- Ecuaciones y limitaciones del método: METHOD.md (referenciado en la model card del repositorio)
- Receta de merge: merge_recipe.json (referenciado en la model card del repositorio)
- Procedencia de revisiones: provenance.json (referenciado en la model card del repositorio)
- Resultados de evaluación estructurada: eval-mlx-5bit-heldout.json y eval-base-heldout.json (referenciados en la model card)
- Resultados de prueba de imagen: multimodal-test-results.json (referenciado en la model card)
- Resultados de pruebas de texto: text-test-results.json (referenciado en la model card)
