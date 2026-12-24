# asdfsczxca/SOAR

## Resumen

SOAR (Semi-Supervised Open-Vocabulary Aerial Object Detection via Dual-Aware Enhanced Prior Denoising) es un modelo de detección de objetos en imágenes aéreas de teledetección con vocabulario abierto y capacidad zero-shot, publicado como pesos oficiales asociados a un artículo aceptado en AAAI-26. Lo desarrolla el autor identificado en Hugging Face como `asdfsczxca`, con código en el repositorio `Man-PaperRejected/SOAR`.

El modelo aborda la detección de categorías no vistas durante el entrenamiento en dominios aéreos (DIOR y DOTA), un escenario donde los detectores cerrados fallan por la escasez de anotaciones y la gran variabilidad de escalas y orientaciones de los objetos. Se distribuye en modo HBB (bounding boxes horizontales) con backbone Swin-T y checkpoints entrenados sobre DIOR (16 clases base + 4 novel) y DOTA (11 base + 4 novel).

Es relevante por su enfoque semisupervisado combinado con denoising de priors y por publicar métricas GZSD (generalized zero-shot detection) y ZSD en dos de los benchmarks aéreos más usados, lo que facilita la comparación con otros detectores de vocabulario abierto en teledetección.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos con backbone Swin-T (Swin Transformer Tiny, patch 4, ventana 7, entrada 224 en el backbone), modo HBB (bounding boxes horizontales) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`.pth`) |

## Arquitectura y entrenamiento

SOAR es un detector de objetos de vocabulario abierto orientado a imágenes aéreas que emplea un backbone Swin-T inicializado con pesos de ImageNet-1K (`swin_tiny_patch4_window7_224.pth`). El nombre del método indica un esquema de entrenamiento semisupervisado con "dual-aware enhanced prior denoising", aunque la model card no detalla la arquitectura interna completa (decodificador, módulo de alineación texto-visión ni mecanismo de denoising).

Los checkpoints publicados incluyen dos inicializaciones de etapa 1: `soar_init_from_gdino_swint.pth` para DIOR y `soar_s1_aerial_init.pth` para DOTA, lo que sugiere que el entrenamiento parte de una inicialización derivada de Grounding DINO con backbone Swin-T. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de alineación como RLHF/DPO (no aplicables a un detector de visión). El dataset y los embeddings asociados se publican en un repositorio separado de Hugging Face.

## Capacidades

- Detección de objetos en imágenes aéreas y de teledetección en modo HBB (cajas horizontales).
- Detección de vocabulario abierto: permite consultar categorías mediante texto, no limitadas a las clases vistas en entrenamiento.
- Detección zero-shot (ZSD): evalúa clases novel nunca vistas durante el entrenamiento.
- Detección generalizada zero-shot (GZSD): combina clases base y novel en la misma evaluación.
- Entrenamiento semisupervisado, orientado a escenarios con anotaciones parciales.
- Dos dominios cubiertos: DIOR (16 clases base + 4 novel) y DOTA (11 clases base + 4 novel).
- No se documentan capacidades de generación de texto, código, matemáticas, audio ni vídeo.

## Casos de uso

- Análisis de imágenes satelitales para inventario de infraestructuras: el modelo permite consultar categorías mediante prompts de texto y detectar objetos en escenas aéreas, útil en planificación urbanística y seguimiento de cambios.
- Monitorización medioambiental: detección de clases no incluidas en el conjunto de entrenamiento gracias al modo zero-shot, lo que reduce la necesidad de reanotar imágenes para cada nueva categoría de interés.
- Búsqueda de objetos en grandes archivos de teledetección: el modo de vocabulario abierto permite filtrar imágenes por consultas textuales sin entrenar un detector específico por clase.
- Escenarios con anotación parcial: el componente semisupervisado de SOAR es adecuado cuando solo una fracción de las imágenes está etiquetada, algo común en proyectos de cartografía aérea.
- Evaluación comparativa de detectores aéreos: los checkpoints GZSD y ZSD sobre DIOR y DOTA sirven como referencia reproducible para investigaciones en detección zero-shot en teledetección.
- Prototipado en investigación académica: al estar asociado a un artículo de AAAI-26 y publicar pesos y código, facilita la reproducción de experimentos y la comparación de técnicas de denoising de priors.

## Benchmarks y rendimiento

Resultados publicados en la model card para los checkpoints con backbone Swin-T en modo HBB:

| Checkpoint | Dataset | GZSD mAP50 | GZSD Base | GZSD Novel | GZSD HM | ZSD mAP50 |
|---|---|---|---|---|---|---|
| `dior_swint_hbb.pth` | DIOR (16 Base + 4 Novel) | 70.55 | 77.26 | 43.68 | 55.81 | 48.64 |
| `dota_swint_hbb.pth` | DOTA (11 Base + 4 Novel) | 62.58 | 73.65 | 32.14 | 44.75 | 52.83 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc. no aplican a un detector) ni comparativas numéricas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Al tratarse de un detector con backbone Swin-T, el consumo típico de inferencia en FP32/FP16 suele ser moderado, pero no hay datos confirmados.
- GPU recomendadas: no disponibles. El tamaño Swin-T es compatible en principio con GPU consumer, pero no se especifica.
- Cabe en consumer GPU: no confirmado en la documentación disponible.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un detector); el repo de código es la vía principal de ejecución.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Backbone | Tarea | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SOAR (este modelo) | Swin-T | Detección aérea open-vocabulary / zero-shot (HBB) | Entrada 224 en backbone; resolución de detección no disponible | no disponible | Pesos en Hugging Face y código en GitHub |
| Grounding DINO | Swin-T / otros | Detección open-vocabulary genérica | no disponible | no disponible en esta ficha | Público (referencia de inicialización de SOAR) |
| Otros detectores aéreos zero-shot | no disponible | Detección en DIOR/DOTA | no disponible | no disponible | no disponible |

No se dispone de comparativas numéricas con modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Licencia no especificada en la model card ni en los metadatos de Hugging Face: no se puede confirmar el uso comercial.
- Solo se publican pesos en modo HBB (cajas horizontales); no hay checkpoints para OBB (cajas orientadas) en la información disponible.
- El modelo está especializado en imágenes aéreas (DIOR, DOTA); su rendimiento fuera de ese dominio no está documentado.
- Riesgo de alucinación en detección: como detector zero-shot, puede generar cajas para categorías novel con baja precisión (GZSD Novel de 43.68 en DIOR y 32.14 en DOTA).
- No se detallan sesgos, limitaciones de idioma (no aplica) ni restricciones adicionales de uso.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; el código y los pesos deben validarse antes de uso en producción.
- No hay información sobre cuantización ni despliegue optimizado para producción.

## Enlaces

- Hugging Face: https://huggingface.co/asdfsczxca/SOAR
- Dataset y embeddings: https://huggingface.co/datasets/asdfsczxca/SOAR
- Código: https://github.com/Man-PaperRejected/SOAR
- Artículo (AAAI-26): no disponible enlace directo en la información proporcionada.
