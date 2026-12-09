# feathery23333/jigsaw-toxic-comment-deberta-v3-base

## Resumen

El modelo `feathery23333/jigsaw-toxic-comment-deberta-v3-base` es un clasificador de texto en inglés afinado a partir de `microsoft/deberta-v3-base` para la tarea de detección de toxicidad del desafío de Kaggle Jigsaw Toxic Comment Classification. Dado un comentario en inglés, devuelve seis puntuaciones independientes (una por etiqueta: `toxic`, `severe_toxic`, `obscene`, `threat`, `insult` e `identity_hate`) mediante una activación sigmoide, de modo que una misma entrada puede activar varias etiquetas simultáneamente. Es, por tanto, un modelo de clasificación multi-etiqueta y no un modelo generativo.

Se trata de un proyecto de curso académico, no de un modelo de producción: el autor publica los pesos del modelo individual y el código de entrenamiento e inferencia, y menciona aparte los resultados de un ensemble anterior del equipo que no está incluido en el repositorio. El modelo tiene 184.426.758 parámetros (DeBERTa-v3-base), un tamaño de repositorio de 0,7 GB y fue entrenado durante una sola época sobre el conjunto de entrenamiento original de Jigsaw a través de un espejo público en Hugging Face.

Su relevancia es acotada: sirve como referencia reproducible de un pipeline de moderación de comentarios en inglés sobre Wikipedia, con métricas de validación internas muy altas (ROC-AUC medio de 0,98812), pero sin evaluación en el conjunto de test oficial de Kaggle, sin licencia declarada y con solo 42 descargas. Es útil para experimentación y para estudiar el flujo de trabajo, no como componente listo para desplegar en moderación real sin revisión adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3-base, atención desacoplada y embeddings de posición relativos) |
| Parametros totales | 184.426.758 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (truncado cabeza-cola durante entrenamiento e inferencia) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF, ONNX ni cuantizadas) |
| Idiomas soportados | inglés (`en`) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tarea | clasificación multi-etiqueta de toxicidad (6 etiquetas, activación sigmoide) |
| Modelo base | microsoft/deberta-v3-base |
| Dataset de entrenamiento | Heliosoph/Jigsaw-Toxic-Comments (espejo público del Jigsaw original) |
| Tamaño del repositorio | 0,7 GB |
| Descargas / likes | 42 / 1 |

## Arquitectura y entrenamiento

La arquitectura es un encoder DeBERTa-v3-base (transformer bidireccional con atención desacoplada y embeddings de posición relativos) coronado por una cabeza de clasificación de seis salidas con activación sigmoide y pérdida de entropía cruzada binaria (BCE) por etiqueta. El entrenamiento consistió en un ajuste fino de una sola época sobre el conjunto de entrenamiento original de Jigsaw, accedido a través del espejo `Heliosoph/Jigsaw-Toxic-Comments`. Se realizó una partición aleatoria 90/10 con semilla 42, resultando en 143.613 comentarios de entrenamiento y 15.958 de validación.

Los hiperparámetros documentados son: longitud máxima de 256 tokens con truncado que conserva el principio y el final de los comentarios largos, batch size de 8 y learning rate de 2e-5. No se menciona uso de RLHF, DPO ni ninguna técnica de alineación adicional; es un ajuste supervisado estándar. No se documentan innovaciones técnicas destacables (decodificación especulativa, atención lineal, etc.), ni el número total de tokens vistos, ni la composición detallada del dataset más allá de su origen (páginas de discusión de Wikipedia en inglés).

## Capacidades

- Clasificación multi-etiqueta de toxicidad en inglés con seis salidas independientes: `toxic`, `severe_toxic`, `obscene`, `threat`, `insult` e `identity_hate`.
- Puntuaciones por etiqueta obtenidas con sigmoide; el autor advierte explícitamente que no están garantizadas como probabilidades calibradas.
- Manejo de entradas largas mediante truncado cabeza-cola a 256 tokens, conservando inicio y final del comentario.
- No soporta generación de texto, razonamiento, código, matemáticas, visión ni audio.
- No soporta tool calling ni function calling.
- No está diseñado para agentes ni razonamiento multi-paso.
- Capacidad multilingüe: únicamente inglés.
- No dispone de modo thinking ni etiquetas think.
- Incluye un script `predict.py` para inferencia con el mismo truncado que en entrenamiento.

## Casos de uso

- Moderación de comentarios en foros y wikis en inglés: el modelo puntúa cada comentario con seis etiquetas, lo que permite priorizar la revisión humana de aquellos con puntuaciones altas en `threat` o `identity_hate` sin bloquear automáticamente.
- Filtrado previo en pipelines de contenido generado por usuarios: integrado como primera etapa de triaje antes de un revisor humano, reduce el volumen de comentarios que llegan a revisión manual.
- Investigación académica sobre detección de toxicidad: sirve como línea base reproducible con métricas de validación documentadas (ROC-AUC medio 0,98812) para comparar con otros enfoques.
- Análisis de sesgo y robustez: al ser un modelo pequeño y abierto, permite estudiar cómo se comporta ante citas, sátira o lenguaje reclamado por comunidades, tal y como advierte el autor.
- Etiquetado asistido de datasets: puede usarse para preanotar comentarios en inglés y acelerar la construcción de corpus de toxicidad, con revisión posterior.
- Experimentación educativa: reproduce un flujo completo de ajuste fino de DeBERTa-v3 para clasificación multi-etiqueta, útil en cursos y talleres.
- Detección de discurso de odio dirigido a grupos de identidad: la etiqueta `identity_hate` permite señalizar este subtipo concreto para revisión especializada.

## Benchmarks y rendimiento

El autor reporta ROC-AUC sobre su partición de validación interna (10 % del conjunto de entrenamiento, 15.958 comentarios). No son resultados del test oficial de Kaggle ni de una evaluación independiente.

| Etiqueta | ROC-AUC (validación interna) |
|---|---:|
| toxic | 0,98916 |
| severe_toxic | 0,99140 |
| obscene | 0,99468 |
| threat | 0,98508 |
| insult | 0,99066 |
| identity_hate | 0,97777 |
| **Media de las seis etiquetas** | **0,98812** |

El autor menciona además una puntuación de ensemble de 0,98885 en una presentación anterior del equipo, pero aclara que corresponde a modelos distintos y que los pesos del ensemble no están en el repositorio. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque no aplican a esta tarea, ni métricas de precisión, recall o F1 en el conjunto de test oficial.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,75 GB solo para pesos (184 M de parámetros), más activaciones y overhead; en la práctica, menos de 2 GB para lotes pequeños.
- En fp16: aproximadamente 0,37 GB para pesos, con un consumo total típico por debajo de 1,5 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; funciona en RTX 3060, RTX 4060, RTX 4090, A100 y H100 sin problema.
- Cabe holgadamente en GPU de consumo, incluidas GTX 1650 (4 GB) y superiores.
- Opciones de despliegue: PyTorch con `transformers` (script `predict.py` incluido), pipeline `text-classification` de Hugging Face, y servidores de inferencia como TGI o vLLM para clasificación por lotes. No se documentan variantes GGUF para llama.cpp ni Ollama.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo, se espera un throughput alto en GPU modernas, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| feathery23333/jigsaw-toxic-comment-deberta-v3-base | 184 M | 256 tokens | Clasificación multi-etiqueta de toxicidad (6 etiquetas) | no disponible | Hugging Face, 42 descargas |
| microsoft/deberta-v3-base | 184 M | 512 tokens (configuración base) | Modelo base de propósito general | MIT | Hugging Face, muy difundido |
| unitary/toxic-bert | ~110 M (BERT-base) | 512 tokens | Clasificación multi-etiqueta de toxicidad (6 etiquetas Jigsaw) | Apache 2.0 | Hugging Face, ampliamente usado |
| martin-ha/toxic-comment-model | ~110 M (DistilBERT) | 512 tokens | Clasificación de toxicidad binaria | no disponible | Hugging Face |

La comparación con `unitary/toxic-bert` es la más directa: misma tarea y mismas seis etiquetas, pero con licencia Apache 2.0 explícita y mayor adopción. El modelo aquí descrito parte de DeBERTa-v3-base, que suele superar a BERT-base en tareas de comprensión, pero su ventana efectiva es de 256 tokens frente a los 512 de las alternativas, y carece de licencia declarada, lo que complica su uso comercial. No se dispone de comparaciones de rendimiento directas entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento se realizó sobre páginas de discusión de Wikipedia en inglés; el rendimiento puede degradarse en otras plataformas, idiomas, grupos o contextos, incluidos la cita, la sátira y el lenguaje reclamado por comunidades.
- Riesgo de alucinación: no aplica en sentido generativo, pero las puntuaciones no están calibradas y pueden producir falsos positivos y negativos; el autor no proporciona un umbral de decisión optimizado.
- Limitaciones de contexto: ventana de 256 tokens con truncado cabeza-cola; comentarios más largos pierden contenido intermedio, y un pipeline estándar de `transformers` puede truncar de forma distinta a la del entrenamiento.
- Limitaciones de idioma: solo inglés; no se ha evaluado en otros idiomas.
- Restricciones de licencia: la licencia no está disponible, lo que impide asumir permiso para uso comercial sin consultar al autor.
- Las métricas reportadas proceden de una partición interna de validación, no del test oficial de Kaggle; las etiquetas raras (`threat`, `identity_hate`) pueden variar según la partición.
- No ha sido evaluado de forma independiente ni en el conjunto de test oficial en esta ejecución.
- Es un proyecto de curso con 42 descargas y 1 like; no hay garantía de mantenimiento ni soporte.
- Las seis salidas pueden solaparse y deben revisarse en contexto antes de usarse para moderación; no se recomienda su uso automatizado sin supervisión humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/feathery23333/jigsaw-toxic-comment-deberta-v3-base
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Dataset espejo: https://huggingface.co/datasets/Heliosoph/Jigsaw-Toxic-Comments
- Competición original de Kaggle: https://www.kaggle.com/c/jigsaw-toxic-comment-classification-challenge
