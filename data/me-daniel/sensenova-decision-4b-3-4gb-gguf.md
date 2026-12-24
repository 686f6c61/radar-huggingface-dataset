# Me-Daniel/SenseNova-Decision-4B-3.4GB-GGUF

## Resumen

SenseNova-Decision-4B es un modelo multimodal de 4.547 millones de parámetros (4,55 B) desarrollado por SenseNova/OpenSenseNova, especializado en tareas de decisión: en lugar de generar texto libre, responde a cada pregunta en una sola pasada devolviendo probabilidades de opción, una probabilidad sí/no, una valoración, una caja delimitadora (bounding box) o un intervalo temporal. Acepta entradas de texto, imagen y vídeo, lo que lo hace adecuado para grounding visual y temporal.

Esta ficha corresponde a una cuantización comunitaria en GGUF de 3,4 GB (frente a los 9,1 GB del BF16 original), publicada por el usuario Me-Daniel y no por SenseNova. La cuantización utiliza una importance matrix (imatrix) y una asignación de bits por grupo de tensores optimizada para minimizar la divergencia KL respecto al modelo original: el embedding se almacena a 3 bits, las matrices de atención a 5-8 bits y las capas feed-forward a 4-5 bits. Según la model card, sobre 820 preguntas de opción múltiple retenidas (inglés y chino, con y sin imagen) coincide con el original en 811 de 820 casos y mantiene la precisión en 85,6 %.

Es relevante porque demuestra que una cuantización bien diseñada puede reducir el peso a casi un tercio sin pérdida medible de precisión en este tipo de tareas, y porque el modelo cubre una categoría poco habitual: modelos que emiten decisiones estructuradas (clasificación, grounding, localización temporal) en lugar de texto generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido de 32 capas: una capa de atención completa cada cuatro capas, el resto con atención lineal |
| Parametros totales | 4.547.151.364 (4,55 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF DMix Q4_K_M (3,4 GB); el modelo base dispone de BF16 (9,1 GB) |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido de 32 capas en el que cada cuarta capa usa atención completa y las tres restantes usan atención lineal, lo que reduce el coste computacional en secuencias largas. La pipeline declarada en el Hub es `text-classification`, aunque el modelo es multimodal: procesa texto, imágenes y vídeo junto con una pregunta y produce salidas estructuradas mediante cabezales específicos de opción, caja delimitadora e intervalo temporal.

Los detalles de entrenamiento del modelo original (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. Respecto a la cuantización, la model card documenta el proceso: se recogió una importance matrix en el runtime SenseNova-Decision a partir de 690 peticiones de decisión (texto en inglés y chino, imágenes, cajas y fotogramas de vídeo) no usadas para evaluación; después se bajó cada grupo de tensores por separado y se puntuó el desplazamiento de las respuestas. El resultado asigna 3 bits al embedding, 5-8 bits a las matrices de atención y 4-5 bits a las capas feed-forward. Las partes de visión y los cabezales de opción, caja y tiempo se copian sin cambios del original.

## Capacidades

- Clasificación de opción múltiple: devuelve probabilidades sobre las opciones de una pregunta.
- Preguntas sí/no con probabilidad asociada.
- Valoraciones (ratings) sobre escalas.
- Grounding de imagen: devuelve una caja delimitadora sobre la imagen.
- Grounding temporal en vídeo: devuelve un intervalo temporal sobre una línea de tiempo.
- Entrada multimodal: texto, imagen y vídeo en una misma petición.
- Respuesta en una sola pasada sin generación de texto libre.
- Multilingüe: chino e inglés.
- Extracción de características (`feature-extraction` en los tags del Hub).
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- No dispone de tool calling, modo de razonamiento con etiquetas think ni generación de texto conversacional, según la información disponible.

## Casos de uso

- Moderación y clasificación de contenido: el modelo evalúa un texto o una imagen con una pregunta cerrada y devuelve la probabilidad de cada opción, lo que permite fijar umbrales de decisión sin postprocesar texto generado.
- Detección de phishing en correos: la model card incluye un ejemplo (`examples/en/email.json`) cuya respuesta esperada es `"phishing"`; el modelo clasifica el correo en una sola pasada con probabilidad asociada.
- Grounding de objetos en imágenes: dada una imagen y una descripción, devuelve la caja delimitadora del objeto; útil en pipelines de anotación automática o verificación de detecciones.
- Localización temporal en vídeo: dada una pregunta sobre un vídeo, devuelve el intervalo de tiempo relevante; aplicable a búsqueda de momentos concretos en archivos de vídeo.
- Enrutamiento de peticiones (When2Call): el benchmark When2Call presente en la evaluación sugiere uso para decidir cuándo invocar una herramienta o acción; el modelo devuelve la probabilidad de la opción elegida.
- Análisis de reseñas: el benchmark de reseñas de Amazon indica uso para clasificar sentimiento o valorar reseñas con una salida probabilística.
- Evaluación educativa multimodal: los benchmarks AI2D y ScienceQA apuntan a preguntas sobre diagramas y ciencia; el modelo responde directamente con la opción y su probabilidad.
- Clasificación de intenciones: el benchmark CLINC150 indica uso en clasificación de intenciones de usuario en asistentes o chatbots.

## Benchmarks y rendimiento

La model card no publica resultados absolutos de benchmarks del modelo original, pero sí compara la cuantización con el original BF16 y con un Q4_K_M estándar sobre 820 preguntas de opción múltiple retenidas.

| Metrica | Este archivo (3,4 GB) | Q4_K_M estandar (3,4 GB) | Original BF16 (9,1 GB) |
|---|---|---|---|
| KL medio respecto al original (menor es mejor) | 0,0043 | 0,0095 | – |
| Misma respuesta que el original | 811 / 820 | 797 / 820 | – |
| Inglés (texto) | 474 / 480 | 465 / 480 | – |
| Chino (texto) | 179 / 180 | 174 / 180 | – |
| Preguntas sobre imagen | 158 / 160 | 158 / 160 | – |
| Precision | 85,6 % | 85,2 % | 85,6 % |
| Cajas (80): solapamiento con el original | 0,979 | 0,971 | – |
| Cajas: solapamiento con la caja correcta | 0,849 | 0,845 | 0,846 |
| Tiempo (40): solapamiento con el original | 0,950 | 0,904 | – |
| Tiempo: solapamiento con el intervalo correcto | 0,724 | 0,704 | 0,732 |

Desglose de KL medio por benchmark (este archivo frente a Q4_K_M estándar): ARC 0,00041 frente a 0,00081; ANLI 0,00461 frente a 0,01301; CLINC150 0,01701 frente a 0,01572; When2Call 0,00649 frente a 0,02775; reseñas de Amazon 0,00169 frente a 0,00652; SST-2 0,00186 frente a 0,00185; CMMLU 0,00681 frente a 0,01121; OCNLI 0,00104 frente a 0,00646; C3 0,00118 frente a 0,00319; AI2D 0,00616 frente a 0,01713; ScienceQA 0,00058 frente a 0,00082. El KL medio de esta cuantización es 0,46 veces el del Q4_K_M estándar (intervalo del 95 %: 0,27-0,76); es más cercano en nueve de once benchmarks, igual en SST-2 y ligeramente peor en CLINC150. El solapamiento se mide como intersección sobre unión (1 = idéntico). La confianza de la respuesta elegida varía menos de 0,1 puntos porcentuales de media, pero hasta 33 puntos en una pregunta individual muy ajustada.

## Requisitos de hardware

- VRAM estimada: el archivo pesa 3,4 GB; con overhead de runtime y contexto cabe en GPUs de 4-6 GB en la práctica, aunque no se publican cifras exactas de VRAM de inferencia.
- GPUs recomendadas: no se especifican modelos concretos. La model card indica que se probó en un Apple M5 Pro con 24 GB de memoria unificada; en Linux con GPU NVIDIA se siguen las instrucciones de SenseNova con CUDA Toolkit instalado, pero el autor solo probó Mac.
- Cabe en GPU de consumo: sí, por tamaño de pesos (3,4 GB), aunque no hay confirmación de pruebas en GPUs de consumo concretas.
- Opciones de despliegue: requiere el runtime SenseNova-Decision (repositorio OpenSenseNova/SenseNova-Decision). No funciona en llama.cpp estándar, LM Studio ni Ollama. El runtime incluye un servidor HTTP local (`./run.sh --api`).
- Latencia y throughput: no disponibles. La model card solo señala que la primera ejecución compila el programa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo de salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SenseNova-Decision-4B (BF16) | 4,55 B | No disponible | Decisiones estructuradas (opciones, cajas, intervalos) | Apache 2.0 | Hugging Face (sensenova/SenseNova-Decision-4B) |
| SenseNova-Decision-4B GGUF DMix Q4_K_M (este archivo) | 4,55 B | No disponible | Igual que el original | Apache 2.0 | Hugging Face (Me-Daniel/SenseNova-Decision-4B-3.4GB-GGUF) |
| Q4_K_M estándar del mismo original | 4,55 B | No disponible | Igual que el original | Apache 2.0 | No disponible como archivo público identificado |

No se dispone de información sobre otros modelos comparables de la misma categoría (modelos de decisión multimodal con salida estructurada) en la documentación proporcionada.

## Limitaciones y advertencias

- Es una cuantización comunitaria, no una publicación oficial de SenseNova; el mantenimiento y las actualizaciones dependen del autor del repositorio.
- No funciona en llama.cpp estándar, LM Studio ni Ollama: requiere el runtime SenseNova-Decision, lo que limita su integración en ecosistemas habituales.
- Solo se ha probado en macOS con Apple silicon; el soporte en Linux con GPU NVIDIA no está verificado por el autor.
- Idiomas limitados a chino e inglés; no hay datos sobre otros idiomas.
- No genera texto libre ni soporta tool calling o agentes; su uso está restringido a tareas de decisión con salidas estructuradas.
- La confianza de la respuesta puede desviarse hasta 33 puntos porcentuales en preguntas individuales muy ajustadas, aunque la media sea inferior a 0,1 puntos.
- El modelo puede alucinar en el sentido de asignar alta probabilidad a una opción incorrecta; la precisión medida es del 85,6 % en el conjunto de evaluación, no del 100 %.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar los términos del modelo base y del runtime.
- No se han publicado datos sobre sesgos, longitud de contexto ni comportamiento fuera de los benchmarks evaluados.

## Enlaces

- Hugging Face (esta cuantización): https://huggingface.co/Me-Daniel/SenseNova-Decision-4B-3.4GB-GGUF
- Modelo base: https://huggingface.co/sensenova/SenseNova-Decision-4B
- Runtime SenseNova-Decision: https://github.com/OpenSenseNova/SenseNova-Decision
- GGUF oficial de referencia (runtime): https://huggingface.co/sensenova/SenseNova-Decision-4B-GGUF
