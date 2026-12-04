# Chungulus/Qwen4-35B-A3B-Uncensored-MLX-4bit

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-4bit es una conversión cuantizada a 4 bits en formato MLX del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, publicada por el usuario Chungulus. Se trata de un modelo de arquitectura MoE (mezcla de expertos) de la familia Qwen4, con un total de 55.964.637.075 parámetros reales en los tensores safetensors, aunque la nomenclatura "35B-A3B" sugiere aproximadamente 35 mil millones de parámetros totales y 3 mil millones activos por token. El pipeline declarado es image-text-to-text, lo que indica capacidades multimodales de visión y lenguaje.

La relevancia de esta ficha es doble: por un lado, documenta una variante "uncensored" (sin los ajustes de alineación habituales) de un modelo Qwen4, orientada a usos donde las restricciones de contenido del modelo original resultan limitantes; por otro, ofrece una versión optimizada para ejecución en hardware Apple Silicon mediante MLX, incluyendo el codificador de visión y un drafter MTP nativo para decodificación especulativa.

El repositorio tiene un tamaño de 33,9 GB y fue creado el 4 de diciembre de 2026. La licencia declarada es Apache 2.0, lo que permite uso comercial y redistribución con atribución. No obstante, al ser una conversión de un modelo derivado a su vez de otro, conviene verificar la cadena de licencias del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (familia Qwen4), con codificador de visión |
| Parametros totales | 55.964.637.075 (safetensors); nomenclatura comercial "35B" |
| Parametros activos | aproximadamente 3B (según nomenclatura A3B; no confirmado en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX), ajustes registrados en config.json |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con subcarpeta mtp-drafter/ |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos (MoE) de la familia Qwen4, según la etiqueta qwen4_moe. La nomenclatura "35B-A3B" indica aproximadamente 35 mil millones de parámetros totales con unos 3 mil millones activos por token, un diseño que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamaño. El recuento real de parámetros en safetensors es de 55.964.637.075, superior al nominal, lo que puede deberse a la inclusión del codificador de visión, del drafter MTP y de otros componentes auxiliares en el cómputo total.

La conversión MLX-4bit conserva el codificador de visión y el drafter MTP nativo en la subcarpeta mtp-drafter/, lo que habilita decodificación especulativa multi-token (MTP, multi-token prediction) para acelerar la generación. Los detalles sobre el número de tokens de entrenamiento, la composición del dataset y si hubo RLHF o DPO no están disponibles en la información proporcionada. El modelo base es una variante "uncensored", lo que implica que se han eliminado o reducido los ajustes de alineación y rechazo de contenido del modelo original; no se documenta el método exacto empleado para ello.

## Capacidades

- Generación de texto conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con codificador de visión integrado.
- Razonamiento de múltiples pasos y tareas de agente (inferido de la familia Qwen4; no confirmado explícitamente en la model card).
- Decodificación especulativa mediante drafter MTP nativo.
- Ejecución optimizada en Apple Silicon a través de MLX y MLX-VLM.
- Capacidades multilingües: no disponibles en la información.
- Soporte de tool calling o function calling: no disponible en la información.
- Modo "uncensored": respuestas sin los filtros de contenido del modelo alineado original.

## Casos de uso

- Investigación sobre alineación y censura: permite estudiar el comportamiento de un modelo sin ajustes de rechazo frente a su versión alineada, comparando respuestas en dominios sensibles.
- Generación de texto creativo sin restricciones: útil para escritura de ficción, guiones o narrativa que aborden temas que los modelos alineados rechazan por defecto.
- Prototipado en Mac con Apple Silicon: la cuantización MLX-4bit y el soporte de MLX-VLM permiten ejecutar un MoE multimodal de gran tamaño en un Mac Studio o MacBook Pro con memoria unificada, sin GPU dedicada.
- Análisis de imágenes con descripción libre: el codificador de visión permite tareas de image-text-to-text como descripción de imágenes, extracción de información visual o respuesta a preguntas sobre imágenes.
- Evaluación de decodificación especulativa: el drafter MTP incluido sirve para medir ganancias de throughput en entornos MLX frente a generación autoregresiva estándar.
- Desarrollo de asistentes conversacionales de dominio específico: con licencia Apache 2.0, se puede ajustar o desplegar en productos comerciales que requieran respuestas sin filtros por defecto.
- Benchmarking de cuantización: comparar la degradación de calidad de la versión 4-bit MLX frente al modelo base en tareas de razonamiento y visión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 33,9 GB, por lo que se necesita al menos esa cantidad de memoria libre para cargar los pesos en 4 bits, más overhead de activaciones y contexto.
- Hardware objetivo: Apple Silicon con MLX (M1/M2/M3/M4 en configuraciones de memoria unificada alta, típicamente 48 GB o más para margen de contexto).
- GPU NVIDIA: no es el formato nativo; requeriría conversión a otro formato (GGUF, safetensors estándar) para usar con CUDA.
- Cabe en consumer GPU: no en formato MLX; en formato alternativo, un MoE de ~35B en 4 bits podría caber en GPUs de 24 GB solo si se descargan expertos dinámicamente, lo cual no está documentado.
- Opciones de despliegue: MLX-VLM (con soporte Qwen4), según la model card. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la presencia del drafter MTP sugiere mejoras de velocidad, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-MLX-4bit | ~56B reales (MoE, ~3B activos) | no disponible | Apache 2.0 | MLX safetensors 4-bit | Hugging Face |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (base) | ~35B nominales (MoE) | no disponible | no disponible | safetensors | Hugging Face |
| Qwen4-35B-A3B (original alineado) | ~35B nominales (MoE) | no disponible | no disponible | safetensors | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas. La comparación se limita a parámetros, licencia y formato.

## Limitaciones y advertencias

- Modelo "uncensored": no aplica los filtros de contenido del modelo alineado, por lo que puede generar contenido sensible, ofensivo o inseguro; no es apto para despliegues públicos sin moderación externa.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se documentan evaluaciones de fidelidad.
- Idiomas soportados no documentados; el rendimiento en castellano no está verificado.
- Longitud de contexto no disponible; no se puede planificar su uso en tareas de contexto largo sin verificación empírica.
- Formato MLX exclusivo: no es directamente compatible con ecosistemas CUDA (vLLM, TGI); requiere conversión para otros backends.
- Cadena de licencias: aunque la licencia declarada es Apache 2.0, el modelo base es un derivado de Qwen4; conviene verificar los términos del modelo original y del derivado OpenUncensored antes de uso comercial.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de comunidad ni de validación independiente de la calidad de la cuantización.
- El recuento real de parámetros (55,96B) difiere del nominal (35B), lo que puede afectar a estimaciones de memoria y a comparaciones con otros modelos.
- Fecha de creación en 2026: verificar que el modelo base y el ecosistema MLX-VLM referenciado estén disponibles y sean estables.

## Enlaces

- Hugging Face: https://huggingface.co/Chungulus/Qwen4-35B-A3B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Repositorio MLX-VLM con soporte Qwen4: https://github.com/Blaizzy/mlx-vlm/tree/bb224121e7f5a88ba727635a2f1ae7a4a9b0ccb1
