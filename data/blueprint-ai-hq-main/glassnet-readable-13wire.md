# blueprint-ai-hq-main/glassnet-readable-13wire

## Resumen

Glassnet-readable-13wire es un modelo de lenguaje a nivel de palabra desarrollado por blueprint-ai-hq-main, un proyecto de investigación centrado en la interpretabilidad mecanística. Su particularidad no es el rendimiento, sino la transparencia estructural: la predicción de cada palabra se calcula como una suma exacta de contribuciones de conceptos con nombre, y la capa de respuesta se poda para que cada palabra conserve únicamente las conexiones (wires) imprescindibles. El resultado es una mediana de 13 wires por palabra (p90 de 15, máximo de 17) sobre un total de 42 conceptos.

El modelo es deliberadamente pequeño: 2.558.714 parámetros, vocabulario de 6.256 palabras y una ventana de contexto de 64 tokens. No es un asistente conversacional ni un modelo de propósito general; es un artefacto de investigación para estudiar hasta qué punto se puede mantener la legibilidad de un modelo sin sacrificar demasiada precisión. Se distribuye como un fichero NPZ de 8,92 MB que se carga con NumPy, sin dependencias de frameworks de deep learning.

Su relevancia actual radica en la línea de trabajo sobre modelos interpretables por diseño (concept-bottleneck, sparse wiring). Frente al modelo denso de 42 conceptos, que obtiene 0,6068 de precisión en las mismas ventanas, este checkpoint alcanza 0,5584 tras un recorte que cuesta 1,19 puntos. La poda se realizó sin reentrenamiento, usando únicamente los pesos, lo que refuerza la honestidad metodológica del resultado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje a nivel de palabra con cuello de botella de conceptos (concept-bottleneck) y proyección dispersa top-k; implementado en NumPy |
| Parametros totales | 2.558.714 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64 tokens (ventana a nivel de palabra) |
| Tipos de cuantizacion | no disponible (pesos almacenados como arrays NumPy en NPZ) |
| Idiomas soportados | no disponible (vocabulario de 6.256 palabras, idioma no declarado) |
| Licencia | AGPL-3.0 |
| Formato de pesos | NPZ (NumPy, fichero `readable_text_13wire_mass90.npz`, 8,92 MB) |

## Arquitectura y entrenamiento

La arquitectura es una red de conceptos con dos etapas: una proyección de embeddings de palabra hacia 42 conceptos con nombre mediante una transformación afín seguida de sigmoide, y una capa de respuesta lineal que combina esos conceptos para producir logits por palabra. La predicción es, por tanto, una suma exacta de contribuciones de conceptos, lo que permite atribuir cada respuesta a un conjunto identificable de wires. La capa de respuesta se poda por palabra conservando el número mínimo de wires cuyos pesos absolutos cubren el 90% del peso total absoluto de esa palabra (mínimo 1, sin tope), lo que deja un 68,66% de los pesos de respuesta exactamente a cero.

El modelo parte del checkpoint `ours30topk20_s0_best`, entrenado con una proyección dura top-20 durante 30 épocas. Sobre él se aplicó un único paso post-entrenamiento de poda, sin reentrenamiento. La poda se eligió tras medir en datos de retención y utiliza solo los pesos, no las etiquetas, por lo que no introduce información de test en la construcción del wiring. El coste medido del recorte es de 1,19 puntos de precisión (0,5703 antes, 0,5584 después) sobre las mismas ventanas. El modelo es de una sola semilla; la rama top-20 sin podar dispone de dos semillas (58,67% y 58,37%, media 58,52 ±0,15), con brechas emparejadas de -5,13 y -4,72 frente a la rama densa, lo que sitúa el coste de la legibilidad en este número de wires en aproximadamente 4,9 ±0,3 puntos, más 1,2 adicionales por el recorte.

## Capacidades

- Predicción de palabra enmascarada a nivel de palabra: dado un contexto de hasta 64 tokens, estima la palabra en posiciones enmascaradas.
- Atribución exacta por concepto: cada logit es una suma de contribuciones de conceptos con nombre, lo que permite auditar qué conceptos sostienen cada respuesta.
- Legibilidad estructural: mediana de 13 wires por palabra (p90 15, máximo 17) sobre 42 conceptos, con un 68,66% de pesos de respuesta a cero.
- Auditabilidad de etiquetas: los nombres de concepto superan la auditoría de honestidad de etiquetas en 26 de 26 casos en esta familia de ramas, y la auditoría se mantiene con 10 y 20 wires.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales.
- No es multilingüe declarado ni conversacional; no mantiene diálogo.

## Casos de uso

- Investigación en interpretabilidad: analizar qué conceptos contribuyen a cada predicción de palabra y cómo se distribuye el peso entre wires, gracias a la suma exacta y a la poda por umbral de masa.
- Auditoría de nombres de concepto: verificar que las etiquetas de los 42 conceptos describen de forma honesta lo que el modelo aprende, usando la auditoría 26/26 como referencia metodológica.
- Estudio de compromisos precisión-legibilidad: comparar este checkpoint podado con la rama densa (0,6068) y la top-20 sin podar (0,5703) para cuantificar el coste de la transparencia estructural.
- Docencia y divulgación: un modelo de 2,5 M de parámetros cargable con NumPy en una sola línea permite explicar mecanismos de atención conceptual y dispersión sin infraestructura de GPU.
- Reproducibilidad de experimentos: el fichero incluye hash SHA-256 y todas las mediciones están publicadas en el repositorio, lo que facilita replicar el recorte y las evaluaciones.
- Pruebas de metodología de poda sin reentrenamiento: el procedimiento de conservar el mínimo de wires que cubren el 90% de la masa absoluta es reutilizable como técnica de evaluación en otros modelos con cuello de botella de conceptos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precision enmascarada en retencion (1.500 ventanas, 1.259 posiciones) | 0,5584 |
| Precision antes del recorte (misma ventana) | 0,5703 |
| Coste del recorte | 1,19 puntos |
| Modelo denso de 42 conceptos (referencia) | 0,6068 |
| Rama top-20 sin podar, semilla 1 | 58,67% |
| Rama top-20 sin podar, semilla 2 | 58,37% |
| Media top-20 sin podar | 58,52 ±0,15 |
| Brecha emparejada frente a denso (semilla 1) | -5,13 puntos |
| Brecha emparejada frente a denso (semilla 2) | -4,72 puntos |
| Coste de legibilidad a este numero de wires | 4,9 ±0,3 puntos |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: el modelo completo ocupa 8,92 MB en NPZ y se evalúa con NumPy; no requiere GPU.
- VRAM estimada: prácticamente nula; cabe en memoria RAM de cualquier equipo convencional.
- GPU recomendadas: no aplica; cualquier GPU es sobredimensionada para 2,5 M de parámetros.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU (Raspberry Pi, portátiles básicos).
- Opciones de despliegue: carga directa con NumPy mediante `np.load` sobre el fichero NPZ; no hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, dado el formato y el tamaño.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño, la latencia esperada es de microsegundos a milisegundos por ventana en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision retencion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| glassnet-readable-13wire | 2.558.714 | 64 tokens | 0,5584 | AGPL-3.0 | Hugging Face (NPZ) |
| glassnet denso 42 conceptos | no disponible | 64 tokens | 0,6068 | no disponible | Referencia interna del proyecto |
| glassnet top-20 sin podar | no disponible | 64 tokens | 0,5703 (media 58,52%) | no disponible | Referencia interna del proyecto |

No se dispone de comparación con modelos externos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación, no un asistente: no mantiene conversaciones ni sigue instrucciones.
- Ventana de contexto muy corta (64 tokens a nivel de palabra) y vocabulario cerrado de 6.256 palabras.
- Precisión modesta (0,5584) y coste de legibilidad significativo frente al modelo denso (aproximadamente 4,9 ±0,3 puntos más 1,2 por el recorte).
- Resultado de una sola semilla para este checkpoint; la variabilidad entre semillas de la rama top-20 es de ±0,15 puntos.
- Idioma no declarado; no hay evidencia de capacidades multilingües.
- Licencia AGPL-3.0: el uso comercial exige cumplir las obligaciones de copyleft de la AGPL, incluida la distribución del código fuente si se ofrece como servicio en red.
- Riesgo de alucinación no evaluado en la información disponible; al ser un modelo de palabra enmascarada, el modo de fallo es la predicción incorrecta, no la generación libre.
- No apto para producción como sistema de generación de texto: su valor es metodológico y de auditoría.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/blueprint-ai-hq-main/glassnet-readable-13wire
- Repositorio con código, tests y mediciones: https://github.com/blueprint-ai-hq-git/glassnet
