# nativ-community/SenseNova-Loop-9B-6bit

## Resumen

SenseNova-Loop-9B-6bit es una conversión cuantizada a 6 bits para MLX del modelo multimodal SenseNova-Loop-9B, desarrollado originalmente por SenseTime (organización sensenova). Esta versión, publicada por nativ-community, empaqueta los pesos en formato safetensors optimizado para Apple Silicon, de modo que el modelo pueda ejecutarse en Macs con memoria unificada mediante la librería mlx-vlm. El modelo acepta entradas de texto e imagen y produce texto, con soporte de plantilla de razonamiento opcional (etiquetas think).

La arquitectura es un transformer con "looping": 32 capas físicas de decodificador que se ejecutan como 56 visitas, cada una con su propia caché, lo que incrementa la profundidad efectiva sin aumentar el número de parámetros almacenados. Incorpora un router mHC (multi-head communication) cuyos pesos se mantienen en FP32, y una torre de visión que permanece en BF16. El total de parámetros es de 9.412.959.856 (aproximadamente 9,4 mil millones).

La relevancia de esta ficha es doble: por un lado, documenta un modelo base poco común por su diseño de capas repetidas y su ventana de contexto declarada de 512K tokens; por otro, muestra el estado del arte en cuantización MLX de modelos visión-lenguaje, con cuantización afín de 6 bits y group size 64 que reduce el peso a 8,2 GB manteniendo el router en precisión completa. La licencia Apache 2.0 facilita su uso comercial, aunque la validación publicada es limitada (pruebas de humo, no benchmarks).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con capas repetidas (looped transformer), visión-lenguaje, router mHC |
| Parámetros totales | 9.412.959.856 (~9,4B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 512K tokens declarados (no validado en esta conversión) |
| Tipos de cuantización | 6 bits afín, group size 64, en proyecciones y embeddings del lenguaje; torre de visión en BF16; router mHC en FP32 |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 8.201 GB (7.638 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de decodificador con 32 capas físicas que se ejecutan en 56 visitas mediante un mecanismo de bucle (looping), cada visita con caché independiente. Esta técnica permite reutilizar pesos y aumentar la profundidad computacional efectiva sin multiplicar el número de parámetros. Incluye una torre de visión para entradas de imagen y un router mHC (multi-head communication) que gestiona la combinación de información entre visitas. En esta conversión MLX se omite la compuerta de bucle (loop gate) usada solo en entrenamiento, y los 96 tensores del router mHC se conservan byte a byte idénticos a los originales en FP32.

No se dispone de información detallada sobre el volumen de tokens de entrenamiento, la composición del dataset ni las etapas de alineación (RLHF/DPO) en la documentación proporcionada. La model card menciona que el modelo soporta una plantilla de razonamiento (thinking) activable mediante `enable_thinking=True`, lo que sugiere algún tipo de entrenamiento orientado a razonamiento, pero no se especifican los detalles. La conversión se realizó desde el checkpoint original en coma flotante (revisión 329a65f) con MLX 0.32.4, aplicando cuantización afín de 6 bits con group size 64.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Comprensión de imágenes y descripción visual (image-text-to-text).
- Soporte de múltiples imágenes en una misma consulta mediante lista ordenada y `num_images`.
- Modo de razonamiento opcional (plantilla con etiquetas think) activable por configuración.
- Razonamiento aritmético básico (la validación reporta 17 + 25 = 42).
- Capacidades multilingües limitadas a inglés y chino.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso en la información disponible.
- No se documenta soporte de audio ni de vídeo.

## Casos de uso

- Descripción y etiquetado de imágenes en local: el modelo puede procesar una imagen y generar descripciones en inglés o chino, útil para pipelines de catalogación de contenido que deban ejecutarse sin conexión en un Mac.
- Asistente conversacional multimodal en Apple Silicon: con 8,2 GB de pesos y memoria unificada, permite desplegar un chatbot que alterna texto e imágenes en equipos de sobremesa y portátiles de gama alta.
- Prototipado de razonamiento visual: el modo thinking permite explorar cadenas de razonamiento sobre imágenes para tareas de análisis de documentos o escenas, aunque sin garantías de calidad benchmarkeada.
- Investigación sobre looped transformers: al conservar la estructura de 56 visitas y el router mHC en FP32, sirve como banco de pruebas para estudiar el efecto del bucle en tareas visión-lenguaje.
- Evaluación de cuantización MLX: útil para comparar la degradación de un modelo multimodal al pasar de BF16 a 6 bits afín con group size 64 en hardware Apple.
- Procesamiento de documentos largos con imagen: la ventana declarada de 512K tokens permitiría, en teoría, manejar contextos extensos combinando texto e imágenes, si bien esta conversión no ha validado ese límite.
- Uso educativo y demos locales: la licencia Apache 2.0 y la instalación vía pip facilitan su inclusión en talleres y entornos de aprendizaje sin coste de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las pruebas realizadas son "smoke checks, not a quality benchmark": una comprobación aritmética (17 + 25 = 42) y una descripción de imagen (identificación de gatos) en un Apple M5 Max con 128 GB de memoria unificada. No hay datos de MMLU, HumanEval, GSM8K ni métricas multimodales como MMMU o DocVQA.

## Requisitos de hardware

- VRAM/memoria unificada: los pesos ocupan 8,201 GB (7,638 GiB); se recomienda al menos 16 GB de memoria unificada para dejar margen a la caché KV y al procesador de visión.
- Hardware validado: Apple M5 Max con 128 GB de memoria unificada.
- GPU recomendadas: exclusivamente Apple Silicon (M1, M2, M3, M4, M5 en variantes Pro/Max/Ultra). No es compatible con CUDA ni con GPUs NVIDIA (A100, H100, RTX 4090) en este formato MLX.
- ¿Cabe en GPU de consumo? Sí, en Macs con memoria unificada de 16 GB o más; no aplica a GPUs dedicadas de consumo por el formato MLX.
- Despliegue: mlx-vlm con soporte de SenseNova Loop (PR #2752 de Neywa-Labs), instalable vía pip desde el repositorio. No compatible con vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput: no disponibles. La model card no reporta métricas de velocidad.
- Restricción: el verificador especulativo fusionado de Qwen3.5 no está soportado y es rechazado por la implementación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SenseNova-Loop-9B-6bit (esta ficha) | 9,4B | 512K declarados (no validados) | Apache 2.0 | MLX safetensors 6-bit | Solo Apple Silicon; visión-lenguaje; looped transformer |
| SenseNova-Loop-9B (base) | 9,4B | 512K declarados | Apache 2.0 | safetensors BF16 | Checkpoint original; requiere hardware con más memoria |
| Qwen2.5-VL-7B | ~7B | 128K | Apache 2.0 | safetensors, GGUF | Visión-lenguaje ampliamente soportado en vLLM y llama.cpp |
| Llama 3.2 11B Vision | ~11B | 128K | Llama 3.2 Community License | safetensors | Restricciones de licencia para uso comercial; soporte multimodal |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada, por lo que la comparación se limita a parámetros, contexto, licencia y disponibilidad de formato.

## Limitaciones y advertencias

- Validación insuficiente: las pruebas publicadas son de humo (una operación aritmética y una descripción de imagen), no un benchmark de calidad.
- Contexto no validado: el límite de 512K tokens no ha sido comprobado en esta conversión.
- Idiomas limitados: solo inglés y chino; no se garantiza un rendimiento aceptable en castellano.
- Riesgo de alucinación: no cuantificado; como todo modelo generativo, puede producir descripciones visuales o respuestas factualmente incorrectas.
- Sesgos: no documentados en la model card; se desconoce la composición del dataset de entrenamiento.
- Compatibilidad restringida: requiere una revisión específica de mlx-vlm (PR #2752); las versiones estándar pueden no cargar el modelo.
- Sin soporte de decodificación especulativa: el verificador fusionado de Qwen3.5 es rechazado por la implementación.
- Licencia: Apache 2.0 permite uso comercial, pero el usuario debe verificar las condiciones del modelo base y de los datos de entrenamiento originales.
- Precisión reducida: la cuantización a 6 bits puede degradar tareas sensibles a precisión numérica o de razonamiento complejo; no se ha medido la pérdida respecto al BF16.
- Ecosistema limitado: al ser un formato MLX, no se integra con stacks de producción basados en CUDA ni con servidores de inferencia convencionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nativ-community/SenseNova-Loop-9B-6bit
- Modelo base: https://huggingface.co/sensenova/SenseNova-Loop-9B
- Revisión del checkpoint original: https://huggingface.co/sensenova/SenseNova-Loop-9B/tree/329a65f701ba8c48b73c30d0cbaa6f0449733673
- PR de soporte SenseNova Loop en mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm/pull/2752
- Repositorio mlx-vlm (revisión validada): https://github.com/Neywa-Labs/mlx-vlm.git (commit 3e90e9d9628ab386ff8dfbe561b09859cad9e3b9)
