# medalion-tech/pl-drug-nli

## Resumen

pl-drug-nli es un modelo de clasificación de texto en polaco especializado en verificación de afirmaciones farmacéuticas contra fragmentos de la Charakterystyka Produktu Leczniczego (ChPL), el equivalente polaco de la ficha técnica de un medicamento. Lo desarrolla medalion-tech y su función es determinar si una afirmación sobre un fármaco (por ejemplo, una frase generada por un chatbot o un asistente de IA) queda confirmada, contradicha o no está cubierta por el texto de referencia. Devuelve una de tres etiquetas (`POTWIERDZONE`, `SPRZECZNE`, `BRAK_INFORMACJI`) junto con la cita literal del documento que la respalda o refuta.

Técnicamente no es un único modelo, sino un conjunto de dos cross-encoders ModernBERT ajustados a partir de `OPI-PIB/pl-ModernBERT-base` (149 millones de parámetros) y `OPI-PIB/pl-ModernBERT-large` (476 millones), cuyas predicciones se promedian en una clase `ChplVerifier` que añade reglas de seguridad deterministas. El modelo principal que se publica en safetensors tiene 149.331.459 parámetros, está orientado a clasificación de pares de secuencias y se distribuye también en formato ONNX con cuantización int8.

Su relevancia radica en el nicho: la verificación automática de respuestas de asistentes farmacológicos y sistemas RAG sobre documentación de medicamentos, donde una falsa confirmación puede tener consecuencias clínicas. El modelo declara métricas de falsa aceptación por debajo del 1 % en conjuntos de test con fármacos no vistos durante el entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), cross-encoder para clasificación de pares |
| Parámetros totales | 149.331.459 (modelo base publicado); el conjunto incluye además un variante large de 476 M |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ModernBERT soporta ventanas largas, pero la model card no especifica el máximo configurado) |
| Tipos de cuantización | ONNX int8 (publicado); safetensors en precisión completa |
| Idiomas soportados | polaco (pl) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo se basa en ModernBERT, una arquitectura encoder con atención de ventana local y global alternada, rotación posicional y capas de embedding modernizadas. Se trata de un cross-encoder: recibe el par (afirmación, fragmento de ChPL) y produce una distribución sobre tres clases. El sistema completo combina dos cross-encoders (base y large) mediante promedio de probabilidades dentro de la clase `ChplVerifier`, que además aplica reglas de negocio en código.

La model card no detalla el volumen de tokens de entrenamiento ni la composición exacta del dataset, pero sí indica que los conjuntos de test se construyeron con principios activos no presentes en entrenamiento ni validación, y que las afirmaciones fueron generadas con Qwen3.8-27B y etiquetadas de forma independiente por dos modelos de lenguaje. Las reglas de la clase `ChplVerifier` incorporan comprobaciones numéricas deterministas (edad, eGFR, aclaramiento de creatinina, peso corporal, intervalo entre dosis y dosis máxima), bloqueo de confirmación ante contradicciones en otras frases del fragmento, división en ventanas para secciones largas y umbrales calibrados por separado para PyTorch y ONNX int8.

## Capacidades

- Clasificación de triple etiqueta de afirmaciones farmacéuticas: confirmada, contradictoria o sin información.
- Extracción de evidencia: devuelve citas literales con rol (`potwierdza`/`zaprzecza`) y rango de caracteres en el texto original.
- Distinción de tipo de afirmación (`permissive` frente a `restrictive`) con umbrales de aceptación distintos.
- Verificación numérica de condiciones posológicas (edad, eGFR, aclaramiento de creatinina, peso, intervalo entre dosis, dosis máxima).
- Rechazo de filas de tablas de dosificación que no corresponden al paciente consultado.
- Segmentación de secciones largas en ventanas con retorno de la cita y su posición.
- Flag `needs_review` cuando hay indicios contradictorios o una regla numérica altera la decisión.
- Modo estricto (`mode="strict"`) que reduce el riesgo de falsa aceptación a costa de menor sensibilidad.
- Backends PyTorch y ONNX int8 con calibración independiente.
- No soporta tool calling, agentes ni generación de texto: es exclusivamente un clasificador de pares.

## Casos de uso

- Verificación de respuestas de asistentes farmacológicos: antes de mostrar una recomendación a un farmacéutico o paciente, el sistema pasa la afirmación y el fragmento de ChPL recuperado por RAG y solo la publica si el modelo la marca como confirmada con evidencia citada.
- Guardarraíl en pipelines RAG sobre ChPL: cada respuesta generada por un LLM se contrasta contra los fragmentos recuperados; las afirmaciones permisivas ("se puede combinar sin ajustar dosis") se someten al umbral más exigente para evitar falsas autorizaciones.
- Revisión de interacciones medicamentosas: dado un fragmento de la sección 4.5 de la ChPL, el modelo identifica si una combinación concreta está contraindicada, requiere precaución o no aparece mencionada, devolviendo la frase exacta que lo respalda.
- Soporte a revisión farmacéutica manual: el flag `needs_review` y la cita con posición de caracteres permiten al revisor saltar directamente al pasaje relevante del documento en lugar de leer la sección completa.
- Control de calidad de documentación: comparar afirmaciones extraídas de materiales promocionales o resúmenes internos contra la ChPL oficial para detectar discrepancias antes de su publicación.
- Verificación de condiciones posológicas: comprobar si una recomendación de dosis es válida para un paciente concreto evaluando en código los parámetros numéricos (eGFR, peso, edad) contra las condiciones del texto.
- Despliegue en entornos con recursos limitados: la variante ONNX int8 permite ejecutar la verificación en CPU con cuatro hilos, adecuada para servicios de moderación en tiempo casi real.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre dos conjuntos de test con principios activos no vistos en entrenamiento. Las columnas de "falsas aceptaciones" y "confirmaciones correctas" se refieren a afirmaciones de tipo permisivo.

| Variante | Test 1: falsas aceptaciones | Test 1: confirmaciones correctas | Test 2: falsas aceptaciones | Test 2: confirmaciones correctas |
|---|---:|---:|---:|---:|
| PyTorch, modo por defecto | 11/2805 (0,39 %) | 988/1291 (76,5 %) | 22/2925 (0,75 %) | 956/1250 (76,5 %) |
| PyTorch, modo estricto | 7/2805 (0,25 %) | 945/1291 (73,2 %) | 16/2925 (0,55 %) | 922/1250 (73,8 %) |
| ONNX int8, modo por defecto | 13/2805 (0,46 %) | 1001/1291 (77,5 %) | 30/2925 (1,03 %) | 972/1250 (77,8 %) |
| ONNX int8, modo estricto | 7/2805 (0,25 %) | 923/1291 (71,5 %) | 17/2925 (0,58 %) | 884/1250 (70,7 %) |
| Muse-Glimmer-30B (zero-shot, referencia) | 14/2805 (0,50 %) | 1039/1291 (80,5 %) | 29/2925 (0,99 %) | 1028/1250 (no disponible el porcentaje completo en la información) |

El autor declara además una precisión global del 90,6 % y 90,1 % sobre las tres clases en los dos conjuntos de test.

## Requisitos de hardware

- El modelo base de 149 M de parámetros en fp32 ocupa aproximadamente 600 MB; en ONNX int8 baja a unos 150 MB.
- Inferencia en CPU viable: la variante ONNX int8 con 4 hilos está pensada para despliegues sin GPU.
- GPU consumer suficiente: cualquier tarjeta con 4 GB o más de VRAM puede ejecutar el modelo en fp16 o fp32 con margen amplio (RTX 3060, RTX 4060, RTX 4090, etc.).
- GPU de datacenter (A100, H100) no necesarias para este tamaño; útiles solo para alto throughput por lotes.
- Despliegue: transformers con PyTorch, onnxruntime para la variante int8, y text-embeddings-inference según los tags del repositorio. No se documenta soporte para vLLM ni llama.cpp (no es un modelo generativo).
- Latencia y throughput: no disponibles en la información proporcionada.
- El conjunto completo incluye también el variante large de 476 M, que requiere más memoria (aproximadamente 1,9 GB en fp32) pero no se detalla su despliegue por separado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pl-drug-nli (medalion-tech) | 149 M (base) + 476 M (large) | no disponible | NLI farmacéutico en polaco, triple etiqueta con evidencia | Apache 2.0 | Hugging Face, safetensors y ONNX |
| Muse-Glimmer-30B | 30 000 M (aproximado) | no disponible | Verificación zero-shot de referencia | no disponible | no disponible |
| OPI-PIB/pl-ModernBERT-base | 149 M | no disponible | Encoder base en polaco, sin ajuste a NLI | no disponible | Hugging Face |
| OPI-PIB/pl-ModernBERT-large | 476 M | no disponible | Encoder base en polaco, sin ajuste a NLI | no disponible | Hugging Face |

La comparación con Muse-Glimmer-30B es la única referencia de rendimiento publicada por el autor: el modelo especializado iguala o supera en falsas aceptaciones al modelo grande zero-shot con una fracción de los parámetros, aunque este último obtiene algo más de recall en confirmaciones correctas.

## Limitaciones y advertencias

- Solo evalúa el fragmento de texto que recibe: no es una base de datos de interacciones ni sustituye a la ChPL completa.
- El resultado requiere validación por personal con competencias sanitarias; el modelo no es un producto sanitario.
- Un sistema que genere alertas clínicas para pacientes concretos a partir de este modelo puede quedar sujeto al Reglamento (UE) 2017/745 (MDR).
- `BRAK_INFORMACJI` significa que el fragmento no menciona el tema, no que la combinación sea segura; interpretarlo al revés es un riesgo clínico grave.
- Las métricas de falsa aceptación son bajas pero no nulas (0,39 %–1,03 % según variante y test); en producción conviene usar el modo estricto o el flag `needs_review`.
- Idioma limitado al polaco; no soporta castellano ni otros idiomas.
- No se documentan sesgos específicos ni evaluación de robustez ante texto adversarial.
- La longitud de contexto configurada no se especifica; para secciones largas el sistema divide en ventanas, lo que puede fragmentar condiciones que cruzan ventanas.
- El tipo de afirmación debe pasarse explícitamente para obtener el umbral correcto; si se omite, la detección por palabras clave puede clasificar mal y aplicar el umbral más estricto.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad regulatoria en contexto médico recae en el integrador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/medalion-tech/pl-drug-nli
- Modelo base: https://huggingface.co/OPI-PIB/pl-ModernBERT-base
- Modelo base large: https://huggingface.co/OPI-PIB/pl-ModernBERT-large
