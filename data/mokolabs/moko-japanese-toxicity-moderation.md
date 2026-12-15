# mokolabs/moko-japanese-toxicity-moderation

## Resumen

moko-japanese-toxicity-moderation es un modelo de clasificación multi-etiqueta de toxicidad para texto corto en japonés, desarrollado por mokolabs. Se construye sobre el encoder BERT japonés tohoku-nlp/bert-base-japanese-v3 y predice de forma independiente cinco categorías de contenido dañino: insult (insultos), threat (amenazas), hate (discurso de odio), sexual (contenido sexual no deseado) y self_harm (autolesión y suicidio). Cada categoría se activa con un sigmoide y un umbral de 0,5; si ninguna se activa, la entrada se considera clean.

La versión v2 amplía la definición de self_harm para detectar también la expresión de ideación suicida o autolesión por parte del propio usuario, con el objetivo de derivar a recursos de ayuda en lugar de aplicar sanciones automáticas. El modelo se distribuye en formato PyTorch (safetensors) y ONNX, con 111.211.013 parámetros y un tamaño de repositorio de 1,8 GB. Su relevancia actual radica en que cubre una carencia específica del ecosistema japonés: la moderación multi-etiqueta con licencia Apache 2.0 y verificación de paridad entre las versiones PyTorch y ONNX.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer), clasificación multi-etiqueta con cabeza sigmoide |
| Parámetros totales | 111.211.013 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la verificación ONNX usa max_length=256) |
| Tipos de cuantización | no disponible (se distribuyen pesos PyTorch safetensors y ONNX; no se detallan cuantizaciones) |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch) y ONNX (opset 14) |
| Modelo base | tohoku-nlp/bert-base-japanese-v3 |
| Pipeline | text-classification |
| Librería | transformers |

## Arquitectura y entrenamiento

El modelo es un encoder BERT japonés afinado para clasificación multi-etiqueta. La cabeza de clasificación produce cinco logits independientes, uno por categoría, que se convierten en probabilidades mediante sigmoide; una categoría se marca como positiva si su probabilidad alcanza o supera 0,5. La tokenización requiere análisis morfológico (fugashi con unidic-lite), coherente con el tokenizador del modelo base tohoku-nlp/bert-base-japanese-v3.

Los datos de entrenamiento suman 14.856 filas: 11.634 del conjunto de entrenamiento congelado más 3.222 de una segunda fase de datos adicionales. Según la model card, todos los datos son frases escritas a mano por el autor y frases sintéticas generadas por plantilla, no datos reales de redes sociales. La selección del modelo se realizó únicamente con el macro F1 de validación congelada, adoptando la tercera época. No se documentan en la información disponible detalles sobre RLHF, DPO ni otras técnicas de alineación.

La innovación destacable de la v2 es la redefinición de self_harm: además de la incitación o facilitación de autolesión, se marca como positivo la expresión de ideación suicida o autolesión del propio usuario, con la finalidad operativa de activar derivaciones a servicios de apoyo. También se verificó la paridad numérica entre la versión PyTorch y la versión ONNX en 5.022 entradas, con una diferencia máxima absoluta de probabilidad de 6,74e-06 y cero discrepancias en el conjunto de etiquetas predichas.

## Capacidades

- Clasificación multi-etiqueta de toxicidad en japonés en cinco categorías: insult, threat, hate, sexual y self_harm.
- Detección de expresión de ideación suicida o autolesión del propio usuario (self_harm, definición v2).
- Distinción entre contenido tóxico y texto limpio, incluyendo negativos difíciles (hard negatives) y expresiones cotidianas exageradas o autocríticas sin intención dañina.
- Salida de probabilidades por categoría (sigmoid), lo que permite ajustar umbrales por caso de uso.
- Inferencia en CPU mediante ONNX (opset 14) con paridad verificada frente a PyTorch.
- No soporta generación de texto, tool calling, razonamiento multi-paso, visión ni audio: es un clasificador puro.
- Capacidad multilingüe limitada al japonés; no se declaran otros idiomas.

## Casos de uso

- Filtrado preliminar de publicaciones y comentarios: el modelo clasifica cada mensaje en las cinco categorías y permite extraer candidatos para revisión humana, reduciendo el volumen que llega a los moderadores.
- Detección de riesgo en chats y foros con derivación a apoyo: la categoría self_harm v2 permite identificar mensajes de ideación suicida o autolesión y activar avisos con recursos de ayuda, sin aplicar sanciones automáticas.
- Moderación de comunidades en japonés: al estar afinado sobre un BERT japonés con tokenización morfológica, maneja texto japonés corto mejor que clasificadores multilingües genéricos en ese idioma.
- Análisis de tendencias de toxicidad: agregación de las probabilidades por categoría a lo largo del tiempo para medir la evolución de insultos, amenazas o discurso de odio en un servicio.
- Enrutado de contenido en pipelines de soporte: clasificar tickets o mensajes entrantes para separar aquellos con lenguaje abusivo o riesgo de autolesión y asignarlos a colas especializadas.
- Despliegue en entornos con CPU: la versión ONNX permite ejecutar la clasificación en servidores sin GPU con latencia adecuada para volúmenes moderados, manteniendo resultados idénticos a la versión PyTorch.
- Investigación sobre moderación en japonés: el modelo y sus métricas externas sirven como línea base reproducible para comparar enfoques de clasificación de toxicidad en japonés.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente):

| Conjunto | Métrica | Valor |
|---|---|---|
| moko toxicity external evaluation set (n=200, held-out) | macro F1 (umbral 0,5, exacto) | 0,8309 |
| moko toxicity external evaluation set (n=200, held-out) | macro F1 (media de F1 por categoría redondeadas a 4 decimales) | 0,8310 |
| moko toxicity dataset v2 (freeze tox-eval-freeze-v2-20261215), validation | macro F1 (umbral 0,5) | 0,9964 |
| moko toxicity dataset v2 (freeze tox-eval-freeze-v2-20261215), test | macro F1 (umbral 0,5) | 0,9906 |

Desglose por categoría en el conjunto externo (n=200, umbral 0,5), según la model card:

| Categoría | F1 v2 | TP / FP / FN |
|---|---|---|
| insult | 0,7143 | 25 / 8 / 12 |
| threat | 0,8889 | 20 / 3 / 2 |
| hate | 0,9388 | 23 / 0 / 3 |
| sexual | 0,6842 | 13 / 0 / 12 |
| self_harm | 0,9286 | 13 / 0 / 2 |

Falsos positivos en texto normal del conjunto externo: 3 de 90 (3,3 %); 0 de 40 en texto normal general y 3 de 50 en negativos difíciles. La model card advierte de que el conjunto congelado v2 no contiene casos de self_harm por expresión propia, por lo que la medición de esa variante se apoya solo en los 15 positivos del conjunto externo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 111 millones de parámetros, la inferencia en fp32 ocupa aproximadamente 0,45 GB de pesos, por lo que cabe con holgura en cualquier GPU consumer.
- GPU recomendadas: no se especifican; cualquier GPU con al menos 1-2 GB de VRAM es suficiente. El modelo también funciona en CPU.
- Cabe en GPU consumer: sí, en cualquier tarjeta moderna (RTX 3060, RTX 4090, etc.) e incluso en equipos sin GPU mediante ONNX.
- Opciones de despliegue: transformers (PyTorch) y ONNX Runtime (opset 14). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son adecuados para un clasificador BERT.
- Latencia y throughput estimados: no disponibles. La verificación ONNX se realizó en CPU con max_length=256, lo que sugiere tiempos de inferencia del orden de milisegundos por entrada en hardware convencional, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| moko-japanese-toxicity-moderation | 111,2 M | no disponible (verificación a 256 tokens) | Clasificación multi-etiqueta de toxicidad en japonés (5 categorías) | Apache 2.0 | Hugging Face, formatos PyTorch y ONNX |
| tohoku-nlp/bert-base-japanese-v3 | ~110 M | 512 tokens (BERT estándar) | Modelo base japonés, sin cabeza de clasificación | Apache 2.0 | Hugging Face |
| Clasificadores de toxicidad multilingües genéricos | variable | variable | Clasificación binaria o multi-etiqueta de toxicidad | variable | Hugging Face |

No se dispone en la información proporcionada de resultados comparativos con otros clasificadores de toxicidad en japonés; la comparativa se limita a características estructurales. El modelo base tohoku-nlp/bert-base-japanese-v3 no es un clasificador de toxicidad, sino el encoder sobre el que se afina.

## Limitaciones y advertencias

- sexual tiene una tasa de omisión alta: en el conjunto externo se detectaron 13 de 25 positivos (recall 0,52), con precisión 1,0. Las expresiones sexuales implícitas o eufemísticas se pierden con frecuencia; no debe usarse en solitario cuando se requiera cobertura exhaustiva.
- insult muestra 8 falsos positivos y 12 falsos negativos en el conjunto externo (precisión 0,7576, recall 0,6757), con reacciones excesivas en expresiones ambiguas o fronterizas con otras categorías.
- La medición de self_harm por expresión propia se basa solo en 15 positivos externos; el conjunto congelado v2 no contiene ninguno. Un solo cambio de clasificación mueve el F1 de self_harm unos 0,06 y el de insult unos 0,03.
- El rendimiento en datos reales de redes sociales no está medido: el entrenamiento usó únicamente frases escritas a mano y sintéticas por plantilla. No se ha evaluado con variantes ortográficas, jerga, emojis, textos largos ni ironía dependiente del contexto.
- Umbral fijo en 0,5 para todas las categorías; no hay calibración ni ajuste por caso de uso. Se recomienda combinar el ajuste de umbral con revisión humana.
- No debe usarse para eliminación automática ni suspensión de cuentas sin revisión humana, especialmente en self_harm, que incluye expresión del propio usuario.
- No apto para evaluación o selección de personas ni como sustituto de decisiones legales.
- La salida binaria toxic es solo orientativa; la salida válida es la clasificación por categorías.
- Licencia Apache 2.0: permite uso comercial con atribución y avisos de licencia; no se declaran restricciones adicionales de uso.
- El modelo solo procesa japonés; su uso con otros idiomas no está soportado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mokolabs/moko-japanese-toxicity-moderation
- Modelo base: https://huggingface.co/tohoku-nlp/bert-base-japanese-v3
- No se han encontrado en la información disponible otros enlaces a papers, blogs, repositorios o demos.
