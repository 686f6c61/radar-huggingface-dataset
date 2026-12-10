# Driw0x/my_awesome_qa_model

## Resumen

`Driw0x/my_awesome_qa_model` es un modelo de respuesta extractiva de preguntas (extractive question answering) obtenido al afinar DistilBERT sobre un subconjunto de SQuAD. Lo desarrolla el usuario Driw0x como ejercicio práctico del Hugging Face LLM Course, no como un sistema pensado para producción. Dada una pregunta y un pasaje de contexto, el modelo predice las posiciones de inicio y fin del fragmento de respuesta dentro del propio contexto; no genera texto libre ni responde con conocimiento propio.

Arquitectonicamente es un transformer encoder de tipo DistilBERT, la versión destilada de BERT-base, con 66.364.418 parametros totales y pesos en formato safetensors. El entrenamiento se realizó sobre los primeros 5.000 ejemplos del split de entrenamiento de `rajpurkar/squad`, con una división interna 80/20 (4.000 ejemplos de entrenamiento y 1.000 de evaluación), tres épocas y una longitud máxima de secuencia de 384 tokens.

Su relevancia es fundamentalmente didáctica: sirve para reproducir un flujo completo de fine-tuning para question answering con Transformers, incluyendo la alineación de respuestas a nivel de carácter con los offsets del tokenizador. No se han publicado métricas de Exact Match ni F1, y el propio autor advierte que no ha sido validado para uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilado de BERT-base) |
| Parametros totales | 66.364.418 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 384 tokens (longitud máxima de secuencia en preprocesado y entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión de entrenamiento; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `distilbert/distilbert-base-uncased`, un encoder transformer de 6 capas y 66 millones de parámetros obtenido por destilación de BERT-base, y se afina con una cabeza de question answering que produce logits de inicio y fin sobre la secuencia de entrada. El preprocesado tokeniza pregunta y contexto conjuntamente con longitud máxima de 384, truncamiento `only_second` (solo se recorta el contexto), `return_offsets_mapping=True` para mapear la respuesta a nivel de carácter a posiciones de token, y padding a longitud máxima. Cuando la respuesta queda fuera del contexto truncado, sus posiciones se asignan al índice de token 0.

El entrenamiento se realizó con la API `Trainer` de Hugging Face sobre los primeros 5.000 ejemplos del split de entrenamiento de SQuAD, divididos en 4.000 para entrenamiento y 1.000 para evaluación. Hiperparámetros: learning rate 2e-5, batch size 16 (entrenamiento y evaluación), 3 épocas, weight decay 0.01, semilla 42, scheduler lineal y optimizador AdamW (`ADAMW_TORCH_FUSED`). No se aplicó RLHF ni DPO, ni se emplearon técnicas de decodificación especulativa o atención lineal. La pérdida de validación final reportada es 1.7391; no se calculó Exact Match ni F1.

## Capacidades

- Respuesta extractiva de preguntas en inglés: localiza el span de respuesta dentro de un contexto proporcionado.
- Predicción de posiciones de inicio y fin de token (logits `start_logits` y `end_logits`).
- Alineación de respuestas a nivel de carácter mediante offset mappings del tokenizador.
- Integración nativa con `transformers` (`AutoTokenizer`, `AutoModelForQuestionAnswering`).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agéntico.
- No dispone de modo de razonamiento (thinking), visión ni audio.
- Capacidad multilingüe: limitada al inglés; no se documentan otros idiomas.

## Casos de uso

- Ejercicio formativo de question answering extractivo: reproducir el flujo completo de fine-tuning de DistilBERT con la API `Trainer` y verificar la alineación de spans con offsets.
- Extracción de respuestas en documentos estructurados cortos: dado un pasaje de menos de 384 tokens en inglés (por ejemplo, un párrafo de FAQ), devolver el fragmento que responde a una pregunta concreta.
- Prototipado de pipelines de búsqueda con respuesta: usar el modelo como etapa extractiva sobre fragmentos recuperados por un buscador, aceptando que solo devuelve texto presente en el contexto.
- Docencia y material de curso: servir de ejemplo de referencia para comparar con BERT-base afinado y medir el coste/beneficio de la destilación.
- Pruebas de integración con la librería `transformers`: validar el pipeline `question-answering` en entornos de desarrollo con recursos limitados (el repo ocupa 0,5 GB).
- Experimentación con truncamiento de contexto: analizar el comportamiento del modelo cuando la respuesta cae fuera de la ventana de 384 tokens, dado que no se aplica estrategia de ventana deslizante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta pérdida de validación:

| Metrica | Valor |
|---|---|
| Validation loss (epoca 1) | 2.5810 |
| Validation loss (epoca 2) | 1.8591 |
| Validation loss (epoca 3) | 1.7391 |
| Exact Match (SQuAD) | no disponible |
| F1 (SQuAD) | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,3 GB en fp32 (66 M de parámetros), y menos de 0,2 GB en fp16 o int8; cifras orientativas, no publicadas por el autor.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; también es viable en CPU para volúmenes moderados.
- Cabe en cualquier GPU de consumo (GTX 1050, RTX 2060, RTX 3060, RTX 4090, etc.) y en entornos sin GPU.
- Opciones de despliegue: `transformers` con PyTorch, pipeline `question-answering`, y exportación a ONNX; no se documentan pesos GGUF para llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento QA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Driw0x/my_awesome_qa_model | 66 M | 384 tokens | solo validation loss 1.7391; sin EM/F1 | Apache 2.0 | Hugging Face |
| distilbert/distilbert-base-uncased | 66 M | 512 tokens | modelo base sin afinar para QA | Apache 2.0 | Hugging Face |
| deepset/bert-base-cased-squad2 | ~110 M | 512 tokens | afinado en SQuAD 2.0; métricas publicadas por el autor (no disponibles en esta ficha) | no disponible en esta ficha | Hugging Face |

La comparación con alternativas afinadas en SQuAD queda limitada porque el modelo evaluado no publica Exact Match ni F1 y se entrenó solo con 4.000 ejemplos del split de entrenamiento, sin usar el split oficial de validación.

## Limitaciones y advertencias

- Entrenado únicamente con los primeros 5.000 ejemplos del split de entrenamiento de SQuAD; no se usó el split oficial de validación.
- No se calcularon Exact Match ni F1; la evaluación se limita a la pérdida de validación.
- Solo puede extraer un span del contexto proporcionado; no genera respuestas ausentes del contexto.
- Los contextos de más de 384 tokens se truncan sin estrategia de ventana deslizante, por lo que las respuestas fuera de la ventana se pierden.
- Si la respuesta queda fuera del contexto truncado, el preprocesado la asigna al índice de token 0, lo que puede introducir ruido en el entrenamiento.
- Hereda sesgos y errores de DistilBERT y de SQuAD.
- Solo soporta inglés.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el autor indica explícitamente que el modelo no ha sido validado para producción ni para casos de alto riesgo.
- Riesgo de alucinación bajo en el sentido generativo (no inventa texto), pero puede devolver spans incorrectos o irrelevantes cuando la respuesta no está en el contexto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Driw0x/my_awesome_qa_model
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset SQuAD: https://huggingface.co/datasets/rajpurkar/squad
- Repositorio de formación del autor (notebook de entrenamiento): https://huggingface.co/Driw0x/hf-ai-courses
- Hugging Face LLM Course: https://huggingface.co/learn/llm-course
