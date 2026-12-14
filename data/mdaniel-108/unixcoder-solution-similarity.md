# mdaniel-108/unixcoder-solution-similarity

## Resumen

UniXcoder fine-tuned for solution similarity es un modelo de embeddings de código derivado de `microsoft/unixcoder-base`, publicado por el usuario mdaniel-108. Su propósito es medir similitud entre soluciones a un mismo problema de programación de forma que dos soluciones escritas por autores distintos al mismo problema queden más cerca en el espacio de embeddings que dos soluciones del mismo autor a problemas diferentes. El modelo base genérico tiende a hacer lo contrario en esta tarea, porque los programadores reutilizan plantillas y estilos personales, lo que contamina la representación con información del autor.

El modelo se entrena con un objetivo InfoNCE sobre envíos aceptados en C++ del corpus Project CodeNet (Aizu Online Judge), con anclaje y positivo procedentes de dos usuarios distintos para el mismo problema y negativo duro tomado de otra solución del mismo usuario ancla. Es un modelo compacto (unos 126 millones de parámetros) orientado a extracción de características, no a generación, y se distribuye bajo licencia Apache-2.0.

Su relevancia es metodológica: propone una medida de convergencia de soluciones en estudios de programación asistida por IA, con validación en dos pools independientes del desarrollo del modelo y un análisis específico de separación entre algoritmos dentro de un mismo problema.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa, base de UniXcoder) |
| Parámetros totales | 125.929.728 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 510 tokens por ventana, con agregación ponderada por longitud sobre ventanas de 510 tokens; entrenamiento con longitud máxima de 384 tokens |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (entrenado exclusivamente con código C++) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/unixcoder-base`, un encoder tipo RoBERTa adaptado a código con 125,9 millones de parámetros. Sobre esa base se aplica un ajuste fino con objetivo contrastivo InfoNCE (temperatura 0,05). El anclaje y el positivo son dos soluciones de usuarios distintos al mismo problema; el negativo duro es una solución del mismo usuario ancla a otro problema. Se realizan 1.500 pasos con 16 problemas por lote, tasa de aprendizaje 2e-5 y longitud máxima de 384 tokens.

Los datos son 27.908 soluciones en C++ aceptadas en problemas de Aizu Online Judge dentro de Project CodeNet, todas anteriores al 20 de agosto de 2020, aportadas por 4.623 usuarios a 833 problemas, disjuntas de los problemas de evaluación del estudio. El modelo consume una vista preprocesada del código: anonimización de identificadores fuera de una lista blanca y eliminación de plantillas conservando solo las declaraciones alcanzables desde el árbol sintáctico de `main`. La agregación de embeddings se hace con mean-pooling sobre la última capa oculta, promediado por ventanas de 510 tokens ponderadas por longitud y normalización L2; la similitud es el coseno.

## Capacidades

- Extracción de embeddings de código C++ para medir similitud entre programas.
- Discriminación entre soluciones al mismo problema escritas por autores distintos frente a soluciones del mismo autor a problemas distintos.
- Separación moderada entre algoritmos distintos dentro de un mismo problema.
- Procesamiento de programas largos mediante ventanas de 510 tokens con agregación ponderada.
- Integración con `transformers` y con el pipeline de `feature-extraction`.
- Compatible con Text Embeddings Inference y endpoints de Hugging Face.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades multimodales ni multilingües declaradas.

## Casos de uso

- Detección de convergencia de soluciones en estudios de programación asistida por IA: el modelo permite comparar soluciones generadas por distintos autores o por un asistente y un humano para el mismo problema, con AUC de 0,961 en el pool de validación.
- Construcción de clústeres de soluciones por problema: agrupando embeddings de envíos de un juez en línea se pueden identificar familias de soluciones equivalentes sin depender de coincidencia textual.
- Análisis de reutilización de plantillas personales: al separar autor y problema, sirve para estudiar hasta qué punto un programador reutiliza estructuras propias en problemas distintos.
- Validación de pipelines de generación de código: comparar la salida de un modelo generativo con soluciones humanas aceptadas para estimar si converge al mismo tipo de solución.
- Investigación en educación en programación: medir similitud entre entregas de estudiantes para estudiar diversidad de enfoques por problema.
- Recuperación de soluciones relacionadas en un corpus de envíos C++: indexando embeddings y usando similitud coseno para localizar soluciones al mismo problema.
- Evaluación de separación algorítmica: con AUC de 0,678 en los pools DivAlgo, permite analizar si dos soluciones al mismo problema usan algoritmos distintos.

## Benchmarks y rendimiento

| Tarea | AUC |
|---|---|
| Mismo problema y otro usuario frente a mismo usuario y otro problema, pool de validación retenido (300 usuarios, 100 problemas) | 0,961 |
| Misma tarea, segundo pool independiente del desarrollo del modelo (203 usuarios) | 0,962 |
| Mismo frente a distinto algoritmo dentro de un problema, pools humanos DivAlgo (524 problemas) | 0,678 |
| Modelo base en la primera tarea con la misma vista | 0,606 |

## Requisitos de hardware

- VRAM estimada para inferencia en precisión nativa (fp32): en torno a 0,5 GB de pesos, aproximadamente 1 GB con activaciones y overhead.
- En fp16 o bf16: alrededor de 0,25 GB de pesos; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: RTX 3060, RTX 4090, A100 o H100; el modelo es pequeño y no requiere GPU de centro de datos.
- Cabe en GPU consumer de gama baja e incluso en CPU para volúmenes moderados.
- Despliegue mediante `transformers`, Text Embeddings Inference, vLLM (soporte de embeddings) o endpoints de Hugging Face.
- Throughput y latencia no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mdaniel-108/unixcoder-solution-similarity | 125,9 M | 510 tokens por ventana | Embeddings de similitud de soluciones C++ | Apache-2.0 | Hugging Face |
| microsoft/unixcoder-base | 125,9 M | 512 tokens | Embeddings y representación de código genérico | Apache-2.0 | Hugging Face |
| CodeBERT (microsoft/codebert-base) | 125 M | 512 tokens | Embeddings y representación de código | MIT | Hugging Face |
| GraphCodeBERT (microsoft/graphcodebert-base) | 125 M | 512 tokens | Representación de código con estructura de datos | Apache-2.0 | Hugging Face |

El modelo ajustado supera al base en la tarea de separación autor/problema (0,961 frente a 0,606), a costa de especializarse en C++ y en una vista preprocesada concreta.

## Limitaciones y advertencias

- Entrenado exclusivamente con C++; su comportamiento en otros lenguajes no está validado.
- Requiere la vista preprocesada de entrenamiento (anonimización con lista blanca y eliminación de plantillas con tree-sitter); usarlo con código sin procesar degrada la representación.
- La separación entre algoritmos distintos dentro de un mismo problema es solo moderada (AUC 0,678).
- Un AUC alto en la tarea controlada por el autor no demuestra que la representación esté libre de información del autor.
- La similitud refleja características compartidas del programa, no autoría ni copia.
- Riesgo de alucinación no aplica directamente al ser un modelo de embeddings, pero la similitud coseno puede producir falsos positivos entre soluciones estructuralmente parecidas y semánticamente distintas.
- Sesgos conocidos no documentados en la información disponible.
- Licencia Apache-2.0, permisiva para uso comercial, sin restricciones adicionales declaradas.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; sin validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mdaniel-108/unixcoder-solution-similarity
- Modelo base: https://huggingface.co/microsoft/unixcoder-base
- Repositorio del estudio: https://github.com/mdaniel-108/ai-solution-convergence
- Project CodeNet: https://github.com/IBM/Project_CodeNet
