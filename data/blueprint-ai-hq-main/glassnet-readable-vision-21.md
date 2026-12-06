# blueprint-ai-hq-main/glassnet-readable-vision-21

## Resumen

Glassnet-readable-vision-21 es un clasificador de imágenes de Fashion-MNIST desarrollado por blueprint-ai-hq-main que se distingue por su arquitectura completamente interpretable: cada una de sus 21 neuronas de la capa intermedia es una fórmula con nombre que cualquier persona puede calcular a mano a partir de los píxeles. No contiene ninguna capa oculta aprendida de tipo caja negra; el modelo se carga con numpy y safetensors, sin necesidad de PyTorch.

Con 15.977 parámetros totales, el modelo está diseñado para demostrar que un clasificador legible puede alcanzar un rendimiento comparable a un modelo convencional del mismo tamaño. En la evaluación reportada por el autor, obtiene un 84,62% de precisión en el conjunto de retención, frente al 84,86% de un control plano con idéntico número de parámetros, mismos datos y misma receta de entrenamiento.

La relevancia del modelo es fundamentalmente metodológica: las ablaciones de anulación y barajado de la capa de conceptos (que colapsan la precisión a ~10%) demuestran que la capa nombrada es la que realiza el trabajo real y que la capa de respuesta lee contenido por imagen, no el promedio de la capa. Está pensado para investigación en interpretabilidad y para entornos educativos, no para visión general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal feedforward con capa intermedia de 21 conceptos nombrados y auditables; sin capas ocultas de caja negra |
| Parametros totales | 15.977 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (clasificador de imágenes de 28x28 píxeles en escala de grises) |
| Tipos de cuantizacion | no disponible (pesos en float32) |
| Idiomas soportados | en (etiquetas y documentación) |
| Licencia | MIT |
| Formato de pesos | safetensors (float32), cargable con numpy |

## Arquitectura y entrenamiento

El modelo es una red feedforward de tres capas efectivas: entrada de 784 píxeles (28x28), una capa intermedia de 21 conceptos y una capa de respuesta con 10 clases (prendas de vestir de Fashion-MNIST). La innovación central es que cada neurona de la capa intermedia corresponde a una fórmula explícita y nombrada, como `is_bright` (`mean(pixel) > 0.50`), `has_vertical_edges` (`mean|dI/dx| > 0.18`) o `has_diagonal_structure` (`mean|dI/dx - dI/dy| > 0.12`). Cada concepto es una afirmación binaria (0/1) sobre la imagen, computada directamente de los píxeles.

El entrenamiento busca que cada neurona coincida con su fórmula correspondiente, y posteriormente se audita si la neurona realmente se activa con su propio nombre mediante AUROC contra la fórmula. De los 21 conceptos, 20 pasan su auditoría de honestidad. La capa de respuesta es una transformación lineal exacta: `logits = concepts @ answer.W + answer.b`, lo que significa que cada término de la decisión es la contribución exacta de un concepto nombrado, no una aproximación. El autor reporta que la arquitectura legible iguala en media al control plano del mismo tamaño, con una dispersión entre semillas notablemente menor (desviación estándar de 0,49 puntos frente a 1,26 del control, 2,6 veces más estrecha, sobre 8 semillas).

## Capacidades

- Clasificación de imágenes de prendas de vestir en 10 clases sobre Fashion-MNIST (28x28 en escala de grises).
- Explicabilidad exacta: cada predicción se descompone en las contribuciones de los 21 conceptos nombrados, con la aritmética visible.
- Auditoría de honestidad de conceptos: 20 de 21 neuronas pasan la verificación AUROC contra su propia fórmula.
- Identificación de conceptos que argumentan en contra de la predicción, además de los que la apoyan.
- Carga sin dependencias de deep learning: solo numpy y safetensors.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No describe imágenes en palabras ni generaliza a fotografías.

## Casos de uso

- Investigación en interpretabilidad: el modelo sirve como banco de pruebas controlado donde cada neurona tiene una semántica verificable, permitiendo estudiar qué significa que una red "use" un concepto frente a que solo lo contenga.
- Docencia en machine learning: el script `explain_image.py` permite a estudiantes ver la aritmética exacta de una predicción, con las fórmulas de cada concepto y sus contribuciones, sin necesidad de instalar PyTorch.
- Auditoría de modelos de visión: el patrón de ablaciones (anulación y barajado de la capa intermedia) se puede replicar para verificar si una capa de representación realmente aporta información por imagen o solo estadística agregada.
- Validación de pipelines de despliegue ligero: al cargarse con numpy y safetensors en un repo de 0,0 GB, es útil para probar flujos de inferencia sin GPU ni frameworks pesados.
- Estudio de estabilidad entre semillas: la menor dispersión reportada (0,49 frente a 1,26 puntos) lo hace adecuado para experimentos que requieren reproducibilidad y baja varianza.
- Referencia para diseño de arquitecturas legibles: las 21 fórmulas sirven como catálogo de conceptos de bajo nivel (brillo, contraste, simetría, bordes, textura) reutilizables en el diseño de modelos interpretables propios.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precisión en retención (held-out accuracy) | 84,62% |
| Control plano equivalente (mismos parámetros, datos y receta) | 84,86% |
| Precisión con la capa de conceptos anulada (zeroed) | 9,98% |
| Precisión con la capa de conceptos barajada (shuffled) | 9,55% |
| Conceptos que pasan la auditoría de honestidad | 20 de 21 |
| Parámetros | 15.977 |
| Neuronas de la capa intermedia | 21 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: prácticamente despreciable; los pesos en float32 ocupan aproximadamente 64 KB (15.977 parámetros × 4 bytes).
- GPU recomendadas: no requiere GPU; se ejecuta en CPU con numpy.
- Cabe en cualquier GPU consumer y en cualquier equipo con Python y numpy instalados.
- Opciones de despliegue: carga directa con numpy y safetensors; el repositorio incluye `explain_image.py` como explicador ejecutable. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño y la naturaleza del cómputo (operaciones sobre 784 píxeles y 21 conceptos) se espera un coste mínimo por imagen.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Precisión reportada | Interpretabilidad | Licencia |
|---|---|---|---|---|---|
| glassnet-readable-vision-21 | 15.977 | Fashion-MNIST | 84,62% | Total (21 conceptos nombrados y auditados) | MIT |
| Control plano del mismo tamaño (reportado por el autor) | 15.977 | Fashion-MNIST | 84,86% | Nula (capa oculta de caja negra) | no disponible |
| Otros clasificadores de Fashion-MNIST | no disponible | Fashion-MNIST | no disponible | no disponible | no disponible |

La única comparación directa disponible es la del control plano incluido por el propio autor, que iguala en media la precisión pero con mayor varianza entre semillas. No se dispone de datos de benchmarks de alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Ámbito restringido: solo clasifica imágenes de 28x28 en escala de grises de prendas de vestir de Fashion-MNIST; no generaliza a fotografías ni a otras distribuciones visuales.
- No describe imágenes en palabras ni genera texto: es un clasificador, no un modelo multimodal.
- Un concepto de los 21 no pasa la auditoría de honestidad, por lo que su nombre puede no reflejar fielmente lo que la neurona computa.
- Las cifras de precisión y dispersión provienen exclusivamente del autor y no han sido replicadas de forma independiente en la información disponible.
- Riesgo de sesgo: el modelo hereda los sesgos y la composición del dataset Fashion-MNIST, incluyendo posibles desequilibrios entre clases y artefactos propios del dataset.
- Riesgo de alucinación en el sentido de clasificaciones erróneas confiadas: al ser un clasificador lineal sobre conceptos binarios, puede asignar alta confianza a predicciones incorrectas en imágenes atípicas.
- Licencia MIT: permite uso comercial y modificación, pero conviene conservar el aviso de copyright y no atribuir al modelo capacidades de visión general que no tiene.
- Para producción real de visión se recomienda un modelo entrenado sobre datos del dominio objetivo; este checkpoint es adecuado para investigación, docencia y auditoría, no como componente de un sistema de visión general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/blueprint-ai-hq-main/glassnet-readable-vision-21
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
