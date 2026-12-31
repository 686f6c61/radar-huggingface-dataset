# jancirnodziewiaty/Artemis-31B-v1.2-oQ6e-mtp

## Resumen

Artemis-31B-v1.2-oQ6e-mtp es una cuantización en precisión mixta del modelo Artemis-31B-v1.2 de TheDrummer, publicada por el usuario jancirnodziewiaty. Se trata de un checkpoint de 31.743B de pesos lógicos (30.704B en el modelo de lenguaje, 0.570B en el componente de visión y 0.470B en una cabeza MTP) pensado para ejecutarse con la librería MLX de Apple, es decir, sobre hardware Apple Silicon.

La cuantización se ha realizado con oQ (oMLX v0.8.5.dev1), una herramienta de cuantización de precisión mixta, y da como resultado una media efectiva de 7.004 bits por peso. El checkpoint ocupa 27.789 GB en disco (25.880 GiB), una reducción sustancial frente a un equivalente en BF16, que rondaría los 63 GB. Se incluye además un drafter MTP (multi-token prediction) orientado a decodificación especulativa.

Su relevancia es práctica: permite ejecutar en un Mac con memoria unificada de 32 GB o más un modelo de 31B con calidad cercana a 8 bits en las capas sensibles, algo que no sería viable con pesos de precisión completa. La información pública disponible es escasa: no hay model card descriptiva del entrenamiento, ni benchmarks, ni licencia declarada en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con componente de visión y cabeza MTP; la arquitectura concreta no está detallada (etiqueta `gemma4` en el repo) |
| Parametros totales | 31.743B lógicos (30.704B lenguaje + 0.570B visión + 0.470B MTP) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precisión mixta: 6 bits afín grupo 64 (87,1% de los pesos), 8 bits afín grupo 64 (9,6%), BF16 (3,3%); media efectiva 7.004 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX), 27.789 GB / 25.880 GiB en disco |

## Arquitectura y entrenamiento

El modelo base es TheDrummer/Artemis-31B-v1.2. La etiqueta `gemma4` del repositorio sugiere que deriva de una arquitectura de la familia Gemma 4, pero no se aporta confirmación ni detalle de capas, atención o ventana de contexto. El checkpoint incluye tres componentes con tamaños documentados: el modelo de lenguaje (30.704B), un componente de visión (0.570B) y una cabeza MTP de 0.470B, lo que indica que el modelo original es multimodal y que soporta predicción de múltiples tokens.

La cuantización se realizó con oQ de oMLX v0.8.5.dev1, asignando 6 bits con grupo 64 a la mayor parte de los pesos y manteniendo en 8 bits y BF16 las capas identificadas como más sensibles. El drafter MTP incluido procede de TheDrummer/Artemis-31B-v1.2-MTP y está pensado para decodificación especulativa: sirve como modelo borrador que propone varios tokens por paso, verificados por el modelo principal, lo que reduce la latencia de generación en inferencia autoregresiva. No se dispone de información sobre tokens de entrenamiento, composición del dataset, técnicas de alineación (RLHF/DPO) ni detalles del proceso de cuantización más allá de los ratios publicados.

## Capacidades

- Generación de texto en el modelo base; calidad concreta y comportamiento no disponibles por falta de benchmarks.
- Capacidad multimodal de visión por la presencia de un componente de visión de 0.570B, siempre que el runtime MLX la exponga.
- Decodificación especulativa mediante la cabeza MTP incluida, con un impacto de 0.875 GiB de almacenamiento adicional.
- Ejecución nativa en Apple Silicon mediante MLX, CUDA/ROCm no soportados por esta librería.
- Soporte de tool calling y function calling: no disponible en la información.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información.
- Capacidades multilingües: no disponible en la información.

## Casos de uso

- Inferencia local en Mac con 32 GB o más de memoria unificada: el checkpoint de 25.880 GiB cabe con margen en equipos de 32 GB y ofrece un modelo de 31B con precisión efectiva de 7 bits, útil para prototipar y ejecutar sin conexión.
- Desarrollo y estudio de decodificación especulativa: la inclusión del drafter MTP permite medir tasas de aceptación, ganancias de latencia y degradación de calidad en sustratos MLX, y publicar resultados reproducibles.
- Evaluación comparativa de cuantización afín de precisión mixta frente a 4 bits uniforme: la proporción 87/10/3 de pesos en 6, 8 y 16 bits permite estudiar el compromiso entre tamaño, latencia y perplejidad.
- Experimentos de visión y lenguaje en local: si el runtime MLX expone el componente de visión, puede emplearse para tareas de descripción de imágenes o preguntas sobre figuras en entornos sin GPU dedicada.
- Asistentes personales offline en macOS: con 31B y un contexto desconocido pero probablemente de decenas de miles de tokens, cubre redacción, resumen y análisis de documentos en equipos de escritorio Apple.
- Servicio interno de baja concurrencia: MLX permite levantar un endpoint local para tareas de generación de texto en un Mac Studio, adecuado para desarrollo y no para producción multiusuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. No hay evaluación de MMLU, HumanEval, GSM8K ni de la degradación de calidad introducida por cuantizar respecto al modelo base TheDrummer/Artemis-31B-v1.2.

## Requisitos de hardware

- VRAM/memoria unificada: el checkpoint almacenado ocupa 25.880 GiB; durante la inferencia hay que sumar el KV cache, por lo que 28-30 GB de memoria dedicada al modelo es un punto de partida razonable. En equipos con cuantización dinámica de caché puede ajustarse.
- Hardware recomendado: Mac con Apple Silicon y 32 GB o más de memoria unificada (M1 Max 32 GB, M2 Max 32/64 GB, M3 Max, M4 Max, Mac Studio M2/M3 Ultra). Funciona en equipos de 32 GB con poco margen; 48-64 GB es recomendable para contextos largos.
- No cabe en GPUs consumer NVIDIA con 24 GB (RTX 4090) en formato MLX, y tampoco se distribuye en formato GGUF que lo permita; no hay opción CUDA con este checkpoint.
- Despliegue: MLX y mlx-lm en macOS. No se han publicado pesos GGUF, vLLM, TGI ni Ollama para este repositorio.
- Latencia y throughput: no disponibles. La inclusión del drafter MTP sugiere que el autor prevé aceleración mediante especulación, pero no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros lógicos | Almacenamiento | Contexto | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| Artemis-31B-v1.2-oQ6e-mtp (este) | 31.743B | 25.880 GiB (7.004 bits/peso) | no disponible | no disponible | safetensors MLX |
| TheDrummer/Artemis-31B-v1.2 (base) | 31.743B | no disponible en la info | no disponible | no disponible | formato del modelo base |
| TheDrummer/Artemis-31B-v1.2-MTP (drafter) | 0.470B (cabeza MTP) | no disponible | no disponible | no disponible | safetensors |

No se dispone de datos comparativos de rendimiento ni de modelos alternativos equivalentes de la misma categoría; el único punto de comparación documentado es el modelo base y su cabeza MTP, ambos de TheDrummer y sin métricas publicadas en la información disponible.

## Limitaciones y advertencias

- No se declara licencia en el repositorio ni en la model card. El uso comercial depende de la licencia del modelo base TheDrummer/Artemis-31B-v1.2, que no está documentada aquí: debe verificarse antes de cualquier despliegue.
- Riesgo de alucinación desconocido: no hay evaluaciones ni datos de entrenamiento; los modelos derivados de Gemma suelen presentar sesgos de idioma hacia el inglés y limitaciones de contexto, pero no se confirma en este caso.
- El recuento de parámetros se declara sin verificar por el propio autor; el número de 31.743B corresponde a pesos lógicos, no a un conteo validado.
- Cuantización de precisión mixta sin evaluación: no existe medida de la degradación de calidad frente al modelo base; el uso para tareas sensibles a errores (código, matemáticas) requiere validar con evaluación propia.
- Solo funciona con MLX en macOS: no hay ejecución en Linux, Windows ni GPU NVIDIA, lo que restringe producción a hardware Apple.
- La etiqueta `gemma4` no se acompaña de documentación; si el modelo base tiene una licencia y restricciones de uso específicas, este fork hereda obligaciones.
- El contexto máximo, temperaturas y formato de prompt recomendados no están documentados: hay que consultar la model card de TheDrummer/Artemis-31B-v1.2.

## Enlaces

- Repositorio del modelo: https://huggingface.co/jancirnodziewiaty/Artemis-31B-v1.2-oQ6e-mtp
- Modelo base: https://huggingface.co/TheDrummer/Artemis-31B-v1.2
- Drafter MTP: https://huggingface.co/TheDrummer/Artemis-31B-v1.2-MTP
- Herramienta de cuantización oQ / oMLX: https://github.com/jundot/omlx
