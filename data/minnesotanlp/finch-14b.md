# minnesotanlp/Finch-14B

## Resumen

Finch-14B es un ajuste fino completo (full fine-tune) de Qwen3-14B desarrollado por Minnesota NLP (minnesotanlp) para realizar búsqueda evolutiva en programas. El modelo recibe un programa candidato, su puntuación y el feedback de intentos previos, y propone una nueva versión del programa que debe ser evaluada contra el mismo objetivo. De este modo actúa como operador de mutación dentro de un bucle de búsqueda evolutiva aplicado a optimización de código y descubrimiento científico.

La propuesta subyacente es Evolution Fine-Tuning (EFT), descrita en el artículo arXiv 2606.29082. En lugar de entrenar con pares de instrucción y respuesta clásicos, EFT utiliza el historial de una búsqueda como datos de entrenamiento: cada ejemplo empareja un programa anterior junto a su evaluación con una revisión que elevó la puntuación. El modelo se entrena sobre la Finch-Collection, una colección de tareas de programación y problemas matemáticos y científicos.

Con 14.768.307.200 parámetros almacenados en un único fichero safetensors de 29,54 GB en BF16, Finch-14B pertenece a una familia de modelos que incluye variantes de 2B, 4B, 8B, 9B, 27B y versiones con KTO adicional. Su relevancia actual radica en que ofrece un modelo abierto (licencia Apache 2.0) especializado en un rol muy concreto —proponer mejoras a programas dentro de un bucle de búsqueda— y listo para servirse con vLLM o Transformers sin pasos de conversión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-14B, ajustada en modo full fine-tune) |
| Parámetros totales | 14.768.307.200 (14,77 B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de despliegue con vLLM indica `--max-model-len 32768`) |
| Tipos de cuantización | no disponible (pesos publicados en BF16; no se documentan cuantizaciones oficiales en la información disponible) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (un único fichero BF16, 29,54 GB) |

Otros datos del repositorio: biblioteca `transformers`, pipeline `text-generation`, etiquetas `text-generation-inference` y `endpoints_compatible`, tamaño del repo 29,5 GB, creado el 2026-12-26 y actualizado el 2026-12-27.

## Arquitectura y entrenamiento

Finch-14B parte de Qwen3-14B y aplica un full fine-tune (todos los parámetros, no adaptadores) mediante Evolution Fine-Tuning. El método emplea el historial de una búsqueda evolutiva como señal de entrenamiento: a partir de un programa candidato y su evaluación, construye ejemplos de revisión que mejoran la puntuación obtenida. Los datos provienen de la Finch Collection (dataset `minnesotanlp/Finch-Collection`), que reúne tareas de programación, problemas matemáticos y descubrimiento científico, incluyendo problemas como el de mínimo solapamiento de Erdős y tareas de programación competitiva que aparecen en el artículo original.

La innovación técnica destaca menos por cambios en el bloque transformer que por el paradigma de entrenamiento: EFT convierte al modelo en un operador de mutación que aprende a reutilizar ideas de áreas distintas y a refinar códigos propuestos dentro de un proceso guiado por puntuación y feedback, en lugar de generar una solución de cero. No se documentan en la información disponible detalles sobre número de tokens de entrenamiento, composición exacta del dataset, etapas de RLHF o DPO, ni la técnica de cuantización; se conoce que el ajuste se etiqueta como EFT y que existen variantes KTO (Finch-4B-KTO y Finch-8B-KTO) que combinan EFT con KTO. La model card no menciona capacidades de decodificación especulativa ni attention lineal para esta versión.

## Capacidades

- Generación de texto y código en inglés.
- Operador de mutación para búsqueda evolutiva: propone una nueva versión de un programa a partir del programa candidato, su puntuación y el feedback de intentos previos.
- Optimización de código y resolución de tareas de programación competitiva.
- Descubrimiento científico aplicado a problemas matemáticos (por ejemplo, el mínimo solapamiento de Erdős).
- Razonamiento multi-paso dentro del bucle de búsqueda: el modelo puede encadenar revisiones sucesivas mientras el framework de búsqueda evalúa y selecciona.
- Integración con pipelines de búsqueda existentes mediante API compatible con OpenAI (`http://localhost:8000/v1`) en despliegue vLLM.
- Capacidad conversacional según las etiquetas del repositorio (`conversational`).
- No se documentan en la información disponible soporte de tool calling, function calling, capacidades de visión, audio ni modo de razonamiento explícito con etiquetas think para este modelo.

## Casos de uso

- Optimización de código en un bucle evolutivo: usar Finch-14B como operador de mutación dentro de frameworks como OpenEvolve, donde recibe un programa, su puntuación y feedback previo, y propone una revisión que el framework evalúa para la siguiente generación.
- Búsqueda de soluciones en programación competitiva: el modelo parte del artículo original, que evalúa tareas de programación competitiva; resulta adecuado para generar variantes de algoritmos y comparar su rendimiento en un juez automático.
- Descubrimiento matemático asistido: aplicar el modelo a problemas de optimización combinatoria como el mínimo solapamiento de Erdős, generando y refinando construcciones que mejoran la puntuación objetivo.
- Ajuste automático de heurísticas y parámetros: en pipelines con una función de coste evaluable, usar el modelo para proponer cambios en reglas heurísticas o parámetros y dejar que la búsqueda decida cuáles sobreviven.
- Generación de código en producción asistida por feedback: integrar el modelo en un flujo de CI/CD que evalúe las propuestas con tests y devuelva la puntuación resultante como feedback para la siguiente iteración.
- Investigación sobre métodos de entrenamiento: servir el modelo con vLLM (`vllm serve minnesotanlp/Finch-14B --max-model-len 32768`) para reproducir experimentos de EFT y comparar con los modelos base y las variantes de 2B a 27B.
- Exploración científica reproducida en entornos con un único GPU: al ser un full fine-tune con licencia Apache 2.0 y servible con vLLM, puede desplegarse en un solo nodo para experimentos controlados de búsqueda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Inferencia en BF16: los 14,77 B parámetros ocupan unos 29,54 GB de pesos (coincide con el tamaño del repo), por lo que se necesita VRAM superior a ~30 GB para cargar los pesos en memoria, más memoria para la caché KV según la longitud de contexto configurada (el ejemplo con vLLM usa 32768 tokens).
- GPU recomendadas: A100 80 GB, H100 80 GB o L40S 48 GB; en GPUs de 40 GB el despliegue con contexto largo requiere planificación de memoria.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) en BF16; solo cabría con cuantización de menor precisión, pero no se documentan cuantizaciones oficiales para este modelo.
- Opciones de despliegue: vLLM (comando explícito en la model card: `vllm serve minnesotanlp/Finch-14B --max-model-len 32768`), Transformers (carga directa), y endpoints compatibles con la API de OpenAI en `http://localhost:8000/v1`. La etiqueta `text-generation-inference` sugiere compatibilidad con TGI aunque no se da un comando concreto.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Base | Parámetros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Finch-14B (este modelo) | Qwen3-14B | 14,77 B | no disponible (ejemplo vLLM con 32768) | EFT (full fine-tune) | Apache 2.0 | Hugging Face, vLLM, Transformers |
| Qwen3-14B | — | 14 B | no disponible en esta ficha | entrenamiento base | Apache 2.0 | Hugging Face |
| Finch-8B | Qwen3-8B | 8 B | no disponible | EFT | Apache 2.0 | Hugging Face |
| Finch-9B | Qwen3.5-9B | 9 B | no disponible | EFT | Apache 2.0 | Hugging Face |
| Finch-27B | Qwen3.5-27B | 27 B | no disponible | EFT | Apache 2.0 | Hugging Face |

No hay datos de benchmarks publicados que permitan comparar el rendimiento numérico de Finch-14B con Qwen3-14B ni con las demás variantes de la familia Finch en la información disponible.

## Limitaciones y advertencias

- El modelo está entrenado y etiquetado únicamente en inglés; el uso en castellano u otros idiomas no está garantizado.
- Es un modelo especializado en el rol de operador de mutación dentro de una búsqueda evolutiva; fuera de ese uso puede degradar respecto al Qwen3-14B base, ya que no es un asistente general.
- No se informa de evaluación comparativa frente al modelo base, por lo que no hay evidencia publicada de su comportamiento en tareas fuera del bucle de búsqueda.
- Riesgo de alucinación y de proponer código sintácticamente o semánticamente incorrecto: la propia naturaleza del bucle evolutivo presupone que cada propuesta se valida con evaluación automática; nunca debe ejecutarse sin sandbox ni revisión.
- La memoria necesita un GPU de más de 30 GB en BF16; no hay cuantizaciones oficiales documentadas, lo que limita su despliegue en hardware de consumo.
- El modelo tiene 0 descargas y 0 likes en el Hub y se creó el 2026-12-26, por lo que la validación externa de la comunidad es mínima.
- La licencia Apache 2.0 permite uso comercial, pero al tratarse de un full fine-tune sobre Qwen3-14B conviene revisar también las condiciones del modelo base (Apache 2.0 en la información disponible).
- Depende de las dependencias del base Qwen3 para el tokenizador y la plantilla de conversación; no se documenta en esta ficha un tokenizador específico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/minnesotanlp/Finch-14B
- Dataset: https://huggingface.co/datasets/minnesotanlp/Finch-Collection
- Artículo (arXiv): https://arxiv.org/abs/2606.29082
- Página del proyecto: https://open-galapagos.github.io/evolution_finetuning/
- Código en GitHub: https://github.com/Open-Galapagos/evolution_finetuning
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Variantes de la familia: Finch-2B (https://huggingface.co/minnesotanlp/Finch-2B), Finch-4B (https://huggingface.co/minnesotanlp/Finch-4B), Finch-8B (https://huggingface.co/minnesotanlp/Finch-8B), Finch-9B (https://huggingface.co/minnesotanlp/Finch-9B), Finch-27B (https://huggingface.co/minnesotanlp/Finch-27B), Finch-4B-KTO (https://huggingface.co/minnesotanlp/Finch-4B-KTO), Finch-8B-KTO (https://huggingface.co/minnesotanlp/Finch-8B-KTO)
- Licencia: https://www.apache.org/licenses/LICENSE-2.0
