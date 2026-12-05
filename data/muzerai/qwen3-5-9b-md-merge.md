# muzerai/Qwen3.5-9B-MD-Merge

## Resumen

Qwen3.5-9B-MD-Merge es un checkpoint experimental publicado por el usuario muzerai (jaycall) que resulta de la fusión de pesos de tres modelos basados en la familia Qwen3.5: el modelo base Qwen/Qwen3.5-9B, el experto A Jackrong/Qwopus3.5-9B-v3.5 y el experto B Jackrong/Qwen3.5-9B-GLM5.1-Distill-v1. No se trata de un modelo entrenado desde cero, sino de una combinación de tensores mediante una técnica propia denominada MD-Merge v0 (Memory Dynamics-Aware Model Merging), orientada a arquitecturas Gated DeltaNet.

El modelo tiene 9.653.104.368 parámetros en formato safetensors BF16 y mantiene las capacidades multimodales del checkpoint base (entrada de texto e imagen), si bien la selección de coeficientes de fusión se realizó únicamente con prompts de texto. La model card es explícitamente conservadora: el autor no reclama mejoras generales de rendimiento, novedad algorítmica ni ausencia de alucinaciones, y presenta los resultados como un estudio preliminar de selección de coeficientes.

La relevancia del checkpoint es fundamentalmente metodológica: documenta un proceso reproducible de fusión por grupos de parámetros con ablaciones, recetas de merge y resultados estructurados publicados junto al modelo. Para producción generalista resulta poco adecuado por su carácter experimental, su escasa validación (12 casos en coreano) y sus 7 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con Gated DeltaNet (arquitectura Qwen3.5), multimodal texto-imagen |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (formato principal, con tensores FP32 de origen retenidos); release MLX 5-bit mencionada |
| Idiomas soportados | ko, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); conversión MLX para Apple Silicon |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del checkpoint base Qwen3.5-9B, que combina capas de atención con bloques Gated DeltaNet, un mecanismo de memoria recurrente con actualización del estado según la ecuación S_t = α_t S_{t-1}(I − β_t k_t k_t^T) + β_t v_t k_t^T. El checkpoint incluye además un codificador de visión preservado del modelo base, lo que habilita entradas de imagen, y un módulo MTP (multi-token prediction) que permanece congelado en la fusión.

No hay entrenamiento adicional. La fusión se realiza en FP32 por grupos de parámetros con la fórmula W_g = W_{0,g} + λ_{A,g}(W_{A,g} − W_{0,g}) + λ_{B,g}(W_{B,g} − W_{0,g}), donde los coeficientes λ se eligen de una rejilla fija mediante estadísticas locales de salida y del operador de memoria evaluadas sobre tres prompts de calibración. Los embeddings, tensores de visión, LM head, normalizaciones y MTP quedan congelados al modelo base. La ablación solo con salida seleccionó coeficientes idénticos en los 24 bloques DeltaNet, por lo que el autor concluye que estos experimentos no demuestran beneficio añadido del término de memoria.

## Capacidades

- Generación de texto y razonamiento en inglés y coreano.
- Entrada multimodal de imagen (codificador de visión preservado del base), con pruebas de humo sintéticas limitadas.
- Modo thinking desactivable mediante plantilla de chat (etiquetas think).
- Ejecución de tareas estructuradas: respuestas en JSON y cadenas con coincidencia exacta en la evaluación publicada.
- Recuerdo de código y aritmética básica verificados en los tests de ejecución (3/3).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües adicionales fuera de ko/en: no disponibles.

## Casos de uso

- Investigación sobre fusión de modelos: reproducir la receta merge_recipe.json y la ablación publicada para estudiar la selección de coeficientes en arquitecturas Gated DeltaNet, comparando el efecto del término de memoria frente a la ablación solo con salida.
- Prototipado de asistentes bilingües coreano-inglés: el checkpoint declara soporte de ambos idiomas y puede emplearse en entornos de experimentación con prompts estructurados, aunque sin garantías de calidad general.
- Pruebas de pipelines multimodales en Apple Silicon: la ruta de carga con mlx-vlm y el script de test de imagen permiten validar integraciones de visión en hardware de Apple antes de migrar a modelos más validados.
- Evaluación de técnicas de merge en entornos de investigación académica: los ficheros eval-md-v0-heldout.json, eval-base-heldout.json y multimodal-test-results.json sirven como material de comparación reproducible.
- Docencia y divulgación sobre arquitecturas híbridas: el modelo y su documentación matemática (METHOD.md) ilustran el funcionamiento de Gated DeltaNet y los límites de las fusiones por grupos de parámetros.
- Verificación de infraestructura de inferencia: los scripts test_text.py y las pruebas de imagen permiten comprobar la instalación de mlx-vlm, la plantilla de chat y el manejo de modo thinking desactivado en un checkpoint de 9,6 mil millones de parámetros.
- No recomendado como base para producción generalista: la validación se limita a 12 casos coreanos estructurados y 2 preguntas sintéticas de imagen, insuficiente para garantizar fiabilidad.

## Benchmarks y rendimiento

| Modelo | Aciertos / total | Precision | Tokens/s de generacion |
|---|---|---|---|
| Base Qwen3.5-9B | 11/12 | 91,7 % | 19,38 |
| BF16 MD-Merge | 11/12 | 91,7 % | 21,49 |
| MLX 5-bit MD-Merge | 12/12 | 100 % | no disponible |

Medido en Apple M1 Max (64 GiB), con decodificación greedy, límite de 128 tokens y thinking desactivado. Los 12 casos son coreanos y estructurados, con variación de valores sobre cuatro plantillas de calibración; no constituyen un benchmark lingüístico amplio. Las respuestas de cadena usan coincidencia exacta, las de JSON igualdad de objeto parseado y las truncadas se consideran fallos. Las tasas de generación excluyen el procesamiento del prompt y no son una comparación controlada entre backends. La prueba de imagen pasa 2/2 preguntas sintéticas de color izquierda/derecha, sin que ello establezca comprensión visual amplia ni calidad OCR.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 19,3 GB de pesos, más overhead de activaciones y caché KV; se recomienda al menos 24 GB de memoria unificada o VRAM.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para BF16; en consumer de 16 GB sería necesaria cuantización, no publicada oficialmente en este repositorio.
- Apple Silicon: ruta validada con mlx-vlm en M1 Max de 64 GiB; el release MLX 5-bit reduce requisitos de memoria.
- Opciones de despliegue: mlx-vlm (ruta documentada), transformers con safetensors; vLLM, llama.cpp, Ollama y TGI no están documentados en la información disponible.
- Throughput observado: 21,49 tokens/s en BF16 sobre M1 Max de 64 GiB con greedy decoding, excluyendo procesamiento de prompt.
- Latencia: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-9B-MD-Merge | 9,65 B | no disponible | Apache 2.0 | Hugging Face, 7 descargas | Merge experimental, validación mínima |
| Qwen/Qwen3.5-9B (base) | 9 B aprox. | no disponible | Apache 2.0 | Hugging Face, upstream | Modelo base oficial, referencia de calidad |
| Jackrong/Qwopus3.5-9B-v3.5 | no disponible | no disponible | no disponible | Hugging Face, upstream | Experto A de la fusión |
| Jackrong/Qwen3.5-9B-GLM5.1-Distill-v1 | no disponible | no disponible | no disponible | Hugging Face, upstream | Experto B de la fusión, destilado de GLM |

Los datos de parámetros, contexto y licencia de los modelos de Jackrong no están disponibles en la información proporcionada. No se dispone de benchmarks comparativos adicionales más allá de la tabla de evaluación del propio autor.

## Limitaciones y advertencias

- Carácter experimental: el autor no reclama mejora general, novedad algorítmica ni comportamiento libre de alucinaciones.
- Validación insuficiente: 12 casos coreanos estructurados y 2 preguntas sintéticas de imagen; no hay benchmark amplio ni evaluación semántica de salidas libres.
- La ablación solo con salida seleccionó los mismos coeficientes en los 24 bloques DeltaNet, de modo que no se demuestra beneficio del término de memoria.
- Limitaciones matemáticas declaradas: la coincidencia de autovalores y magnitudes de escritura no garantiza direcciones de actualización de memoria coincidentes; el suelo de 1e-7 en el log estabiliza el diagnóstico pero difiere del autovalor logarítmico exacto; los objetivos proxy son heurísticos y no estados de verdad; la selección local por bloque no garantiza un óptimo global.
- El codificador de visión se preserva, pero las imágenes no se usaron para seleccionar coeficientes; las comprobaciones visuales son pruebas de humo posteriores al merge.
- Idiomas declarados limitados a coreano e inglés; rendimiento en castellano no evaluado.
- Riesgo de alucinación no cuantificado; sin evaluación de sesgos publicada.
- Licencia Apache 2.0 permite uso comercial, pero el autor solicita cortesía de atribución a jaycall (muzerai) y enlace al repositorio; esta petición no modifica la licencia.
- Contexto máximo no documentado en la información disponible, lo que impide planificar cargas de contexto largo.
- Escasa adopción (7 descargas, 0 likes) y ausencia de pipeline declarado en Hugging Face.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/muzerai/Qwen3.5-9B-MD-Merge
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Experto A: https://huggingface.co/Jackrong/Qwopus3.5-9B-v3.5
- Experto B: https://huggingface.co/Jackrong/Qwen3.5-9B-GLM5.1-Distill-v1
- Metodología completa: METHOD.md (referenciado en la model card, dentro del repositorio)
- Receta de merge: merge_recipe.json (dentro del repositorio)
- Procedencia de revisiones: provenance.json (dentro del repositorio)
- Resultados estructurados: eval-md-v0-heldout.json, eval-base-heldout.json, multimodal-test-results.json, public-md-v0.json (dentro del repositorio)
- Resultados de tests de texto: text-test-results.json (dentro del repositorio)
