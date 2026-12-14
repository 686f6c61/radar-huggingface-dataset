# aramkris/fineweb-edu-124m-chat-sft

## Resumen

FineWeb-Edu 124M chat (SFT) es un modelo de lenguaje de 124 millones de parámetros desarrollado por el usuario aramkris, consistente en una versión ajustada por instrucciones (SFT) del modelo base FineWeb-Edu 124M, un GPT entrenado desde cero dentro del proyecto tinystories-ARM-model. El modelo resuelve la tarea de generación de texto conversacional en inglés siguiendo un formato simple de turnos `User: …` / `Assistant: …`, sin tokens especiales, y cerrando cada respuesta con el token `<|endoftext|>`.

El ajuste se realizó sobre 409.000 conversaciones del dataset smol-smoltalk, calculando la pérdida únicamente sobre las palabras del asistente, durante 11.284 actualizaciones que completaron en 19 minutos sobre una GPU A100 en Colab. Es relevante como ejemplo reproducible de un pipeline completo de entrenamiento e instrucción desde cero con recursos muy limitados, y como referencia para estudiar el coste de la instrucción sobre un modelo base pequeño.

La arquitectura es un transformer GPT de tipo decoder-only con 124 millones de parámetros, licencia MIT y disponibilidad pública en Hugging Face en formato PyTorch. El modelo está orientado a experimentación e investigación, no a producción, dado su tamaño reducido y su conocimiento factual limitado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GPT decoder-only (transformer), entrenado desde cero |
| Parámetros totales | 124 millones (según el nombre del modelo; no se detalla desglose en la model card) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en PyTorch, `best_model_params.pt`) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`best_model_params.pt`), repositorio de 0,5 GB |

## Arquitectura y entrenamiento

El modelo es un GPT decoder-only entrenado desde cero en el proyecto tinystories-ARM-model, con 124 millones de parámetros. El modelo base se entrenó sobre los datasets BaoMinhTran/mini-fineweb-edu y HuggingFaceTB/cosmopedia, y posteriormente se ajustó por instrucciones (SFT) sobre 409.000 conversaciones de HuggingFaceTB/smol-smoltalk. Durante el SFT se aplicó pérdida únicamente sobre las palabras del asistente, con 11.284 actualizaciones completadas en 19 minutos sobre una A100 de Colab.

El formato conversacional es plano: los turnos se marcan con `User: …` y `Assistant: …`, sin tokens especiales, y la respuesta termina con `<|endoftext|>`. No se menciona el uso de RLHF ni DPO en esta versión, aunque existe una variante posterior ajustada con DPO (fineweb-edu-124m-chat-dpo) que reduce la repetición de 4-gramas del 12,4 % al 6,5 % y aumenta la tasa de respuestas que terminan correctamente del 70 % al 86 %. No se detallan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en inglés en formato conversacional de un solo turno y multi-turno básico.
- Respuesta a preguntas generales en el formato `User: …` / `Assistant: …`.
- Cierre explícito de respuestas con el token `<|endoftext|>`.
- Capacidad de seguir instrucciones básicas adquirida mediante SFT.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe más allá del inglés.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Experimentación educativa sobre pipelines de entrenamiento desde cero: el modelo permite reproducir un flujo completo de preentrenamiento y SFT en una sola A100 en menos de 20 minutos, útil para cursos y tutoriales de LLM.
- Investigación sobre el coste de la instrucción: permite medir de forma controlada cómo el SFT degrada el rendimiento en benchmarks (de 42,3 en el base a 38,5 en el SFT) para estudiar técnicas de mitigación.
- Generación de respuestas conversacionales de baja latencia en entornos sin GPU: al ser un modelo de 124M y 0,5 GB, puede ejecutarse en CPU con el código de inferencia del repositorio, adecuado para demos locales.
- Evaluación de formatos de chat sin tokens especiales: sirve como referencia para comparar esquemas de prompt planos frente a plantillas con tokens especiales en modelos pequeños.
- Estudio de repetición y degeneración en modelos pequeños: la comparación con la variante DPO (12,4 % frente a 6,5 % de 4-gramas repetidos) lo convierte en un caso de análisis de técnicas de alineación.
- Prototipado de asistentes de dominio muy acotado: con ajuste adicional sobre datos propios, el modelo puede servir para tareas cerradas de respuesta corta en inglés donde no se requiera conocimiento factual amplio.
- Benchmarking de infraestructura de inferencia: su tamaño reducido permite comparar motores y configuraciones de despliegue sin coste elevado de GPU.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos sobre 100 preguntas reservadas con decodificación greedily:

| Modelo | Pérdida sobre respuestas de referencia | 4-gramas repetidos | Respuestas que terminan | Media en benchmarks |
|---|---|---|---|---|
| Este modelo (SFT) | 1,156 | 12,4 % | 70 % | 38,5 |
| SFT + DPO | 1,196 | 6,5 % | 86 % | 38,4 |
| Base (fineweb-edu-124m-base) | no disponible | no disponible | no disponible | 42,3 |

La model card indica que el modelo base obtiene 42,3 en la media de los mismos cinco benchmarks, de modo que el ajuste por instrucciones cuesta aproximadamente 4 puntos. No se detallan los nombres individuales de esos cinco benchmarks ni sus resultados por tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,5 GB en precisión completa (FP32) para 124M de parámetros; menos de 0,3 GB en FP16/BF16; el repositorio ocupa 0,5 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el propio autor entrenó el SFT en una A100 de Colab, pero la inferencia cabe en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1 GB de VRAM (GTX 1050, RTX 2060, RTX 4090, etc.) y también en CPU.
- Opciones de despliegue: el repositorio tinystories-ARM-model proporciona `load_model`, `load_model_config` y la función `answer` para inferencia en CPU o GPU; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; el entrenamiento de 11.284 actualizaciones sobre 409K conversaciones tardó 19 minutos en A100, pero no se publican cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fineweb-edu-124m-chat-sft | 124M | no disponible | 38,5 media en 5 benchmarks; 12,4 % 4-gramas repetidos | MIT | Hugging Face (0 descargas, 0 likes) |
| fineweb-edu-124m-chat-dpo | 124M | no disponible | 38,4 media; 6,5 % 4-gramas repetidos; 86 % respuestas que terminan | MIT | Hugging Face |
| fineweb-edu-124m-base | 124M | no disponible | 42,3 media en 5 benchmarks | MIT | Hugging Face |

No se dispone de datos en la información proporcionada para comparar con modelos externos de tamaño similar (por ejemplo, GPT-2 124M o TinyStories); dicha comparación se indica como no disponible.

## Limitaciones y advertencias

- Conocimiento factual muy limitado: la model card advierte explícitamente de que el modelo responde con la forma correcta pero con el conocimiento del modelo base, dando respuestas plausibles y a menudo incorrectas en hechos.
- Alta tasa de repetición: un 12,4 % de 4-gramas repetidos en las respuestas evaluadas, lo que indica tendencia a la degeneración en generaciones largas.
- Tasa de terminación incompleta: solo el 70 % de las respuestas terminan correctamente con `<|endoftext|>`.
- Solo inglés: el modelo está entrenado y etiquetado únicamente para inglés.
- Longitud de contexto no documentada: no se especifica la ventana máxima, lo que dificulta planificar conversaciones largas.
- Formato de prompt rígido: requiere el esquema `User: …` / `Assistant: …` sin tokens especiales; desviarse de él puede degradar la calidad.
- Licencia MIT: permite uso comercial, pero el tamaño y las limitaciones factuales hacen que no sea adecuado para aplicaciones en producción que requieran fiabilidad.
- Sin datos de sesgo: no se documentan evaluaciones de sesgo ni de seguridad.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema mínimo y sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aramkris/fineweb-edu-124m-chat-sft
- Modelo base: https://huggingface.co/aramkris/fineweb-edu-124m-base
- Variante DPO: https://huggingface.co/aramkris/fineweb-edu-124m-chat-dpo
- Repositorio de entrenamiento e inferencia: https://github.com/a-ramakrishnan/tinystories-ARM-model
- Dataset mini-fineweb-edu: https://huggingface.co/datasets/BaoMinhTran/mini-fineweb-edu
- Dataset cosmopedia: https://huggingface.co/datasets/HuggingFaceTB/cosmopedia
- Dataset smol-smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
