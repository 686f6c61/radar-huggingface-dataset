# Athekunal/ultrabert-jev-150m-sigmoid-norm

## Resumen

UltraBERT-JEV 150M (sigmoid-norm) es un modelo de decisión basado en un encoder UltraBERT-150M afinado por Athekunal sobre el modelo base dmis-lab/UltraBERT-150M. Su función es leer un estado (una o varias pasajes de contexto), una pregunta y una lista de opciones, y escoger una opción en un único forward pass sin generar texto: se coloca un token de máscara delante de cada opción y se puntúa cada una a partir de los logits del token enmascarado.

La receta de puntuación de este checkpoint es la sigmoide de la diferencia entre los logits de " yes" y " no", normalizada por la suma sobre todas las opciones. Se entrenó durante una época (batch 32, learning rate 1,5e-5) sobre la mezcla de 13 conjuntos de datos Reason+Long del trabajo LLM-as-Jev, con Nimble añadido. El modelo tiene 189.960.960 parámetros según los metadatos del Hub y un tamaño de repositorio de 0,8 GB.

Es relevante porque propone una alternativa de bajo coste a los modelos generativos para tareas de selección múltiple y clasificación con contexto largo: no decodifica tokens, por lo que la latencia es la de un encoder. El autor reporta 61,9 % de exactitud en dev y 61,8 % en test sobre la media de 13 conjuntos de datos, y 50,4 % en la media de seis benchmarks externos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo transformer (UltraBERT), con clase de modelo propia incluida en transformers 5.20.2 |
| Parametros totales | 189.960.960 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 10.240 tokens en entrenamiento |
| Tipos de cuantizacion | No disponible (el autor recomienda explícitamente cargar en fp32; bf16 altera los resultados hasta 8 puntos) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder UltraBERT de 150M de parámetros (189,96M contados en los metadatos) afinado completamente para una tarea de decisión con máscaras. El prompt de entrenamiento coloca un token de máscara delante de cada opción bajo el formato "Mark the correct option with yes and every other option with no"; cada opción k se puntúa con los logits del token enmascarado en su posición, y la decisión es la opción con mayor puntuación. No hay generación de texto ni decodificación autoregresiva.

El entrenamiento consistió en una época con batch 32 y learning rate 1,5e-5 sobre la mezcla de 13 conjuntos de datos Reason+Long del trabajo LLM-as-Jev, a la que se añadió Nimble. La receta de puntuación concreta de este checkpoint es la sigmoide de la diferencia " yes" menos " no", dividida por la suma de las puntuaciones de todas las opciones (sigmoid-norm). Existen otros tres checkpoints hermanos de 150M con la misma datos y ajustes pero distinta función de pérdida y puntuación (softmax-yes, sigmoid-norm con softmax y sqrt-softplus).

## Capacidades

- Decisión sobre opciones múltiples en un único forward pass, sin generar texto.
- Puntuación de cada opción individual mediante los logits del token de máscara, lo que permite ordenar alternativas y no solo elegir la mejor.
- Manejo de contexto formado por una lista de pasajes (por ejemplo, un contrato o un contexto con hechos) seguidos de pregunta y opciones.
- Clasificación binaria yes/no y selección entre N opciones con el mismo formato de prompt.
- Razonamiento implícito sobre documentos largos (hasta 10.240 tokens en entrenamiento).
- No soporta tool calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Evaluación de contratos y documentos legales: el modelo recibe el texto del contrato como estado y preguntas cerradas con opciones (por ejemplo, si una cláusula permite subcontratación), y devuelve la opción más probable sin generar explicaciones.
- Filtrado de candidatos en pipelines de búsqueda o RAG: dado un contexto recuperado y una lista de afirmaciones candidatas, se puntúa cada una y se selecciona la que mejor se ajusta, aprovechando que el coste es el de un encoder y no el de un generador.
- Moderación y clasificación de contenido: con opciones predefinidas (categorías de riesgo), el modelo decide en un forward pass, lo que facilita integrarlo en servicios de baja latencia.
- Verificación de hechos en preguntas de opción múltiple: el modelo puede usarse como componente de un sistema de QA donde el estado son los pasajes recuperados y las opciones son las respuestas candidatas.
- Enrutamiento de consultas en asistentes: clasificar la intención del usuario entre un conjunto cerrado de opciones para dirigir la petición al módulo adecuado.
- Anotación automática de conjuntos de datos: preetiquetar pares contexto-pregunta con opciones para acelerar la revisión humana, dado que el modelo devuelve puntuaciones por opción.
- Evaluación comparativa de sistemas de decisión: servir como línea base de 150M en benchmarks de selección múltiple con contexto largo.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Media sobre 13 conjuntos de datos (dev) | 61,9 % de exactitud |
| Media sobre 13 conjuntos de datos (test) | 61,8 % de exactitud |
| Media sobre 6 benchmarks externos (BoolQ, MMLU, MMLU-Pro, ARC-Challenge, WinoGrande, SciQ) | 50,4 % |
| JevBench v1.4.2.2 (231 ítems públicos) | 58,4 % |

El autor indica que este checkpoint es aproximadamente 8 a 10 puntos menos preciso que los checkpoints hermanos de 380M en test y en los benchmarks externos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: alrededor de 0,8 GB de pesos más activaciones; cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- El autor recomienda cargar los pesos en fp32 porque los logits del token enmascarado son grandes (en torno a 200) y bf16 cambia la exactitud hasta 8 puntos en documentos largos (MuSiQue).
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090) o profesional (A100, H100) es suficiente; el modelo no requiere GPU de gama alta.
- Despliegue: transformers 5.20.2 con torch 2.9 (que incluyen la clase UltraBERT). No se debe pasar trust_remote_code=True, porque el código remoto del repositorio base nombra los pesos de forma distinta y dejaría los pesos sin cargar.
- No se han publicado datos de latencia ni throughput en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Athekunal/ultrabert-jev-150m-sigmoid-norm | 189,96M | 10.240 tokens (entrenamiento) | 61,8 % test (media 13 datasets); 50,4 % externos | Apache 2.0 | Hugging Face |
| Athekunal/ultrabert-jev-380m-softmax-yes | No disponible | No disponible | Aproximadamente 8-10 puntos por encima del 150M según el autor | No disponible | Hugging Face |
| dmis-lab/UltraBERT-150M | 150M (modelo base) | No disponible | No disponible | No disponible | Hugging Face |

Los tres checkpoints de 150M del mismo autor (softmax-yes, sigmoid-norm y sqrt-softplus) comparten datos, ajustes y prompt, y difieren solo en la función de puntuación y la pérdida.

## Limitaciones y advertencias

- Entrenado y evaluado solo en inglés; la exactitud fuera de la mezcla de entrenamiento baja (alrededor del 50 % en seis benchmarks externos como MMLU y BoolQ).
- Entradas de como máximo 10.240 tokens en entrenamiento; contextos más largos quedan fuera de la distribución vista.
- El modelo no proporciona razones ni justificación de su elección.
- Hay que usar el prompt exacto de entrenamiento y los tokens " yes" y " no"; un uso genérico de fill-mask no reproduce los resultados reportados.
- Cargar en bf16 degrada la exactitud hasta 8 puntos en documentos largos; es obligatorio fp32 para reproducir las cifras.
- No pasar trust_remote_code=True: el código remoto del repositorio base no carga correctamente los pesos.
- Licencia Apache 2.0, permisiva para uso comercial, pero sin garantías del autor sobre el rendimiento en dominios distintos al de entrenamiento.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de decisiones erróneas cuando la pregunta queda fuera de la distribución de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Athekunal/ultrabert-jev-150m-sigmoid-norm
- Modelo base: https://huggingface.co/dmis-lab/UltraBERT-150M
- Paper UltraBERT-JEV: https://arxiv.org/abs/2611.17867v1
- Paper LLM-as-Jev: https://arxiv.org/abs/2610.02076
- Checkpoint hermano 380M: https://huggingface.co/Athekunal/ultrabert-jev-380m-softmax-yes
- Checkpoint hermano 150M softmax-yes: https://huggingface.co/Athekunal/ultrabert-jev-150m-softmax-yes
- Checkpoint hermano 150M sqrt-softplus: https://huggingface.co/Athekunal/ultrabert-jev-150m-sqrt-softplus
