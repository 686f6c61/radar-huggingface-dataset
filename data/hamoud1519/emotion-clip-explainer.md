# hamoud1519/emotion-clip-explainer

## Resumen

Emotion CLIP Explainer (v2) es un modelo de clasificación multimodal desarrollado por el usuario hamoud1519 que reutiliza el codificador de `openai/clip-vit-base-patch16` para detectar emociones en texto (hasta 46 categorías, en modo multietiqueta) y expresiones faciales en imágenes (7 clases). El modelo comparte una única cabeza de clasificación entre las dos modalidades, apoyándose en el espacio de embeddings conjuntos que CLIP aprendió durante su preentrenamiento con 400 millones de pares imagen-texto. Su propuesta diferencial no es solo la predicción, sino la explicabilidad: incorpora mecanismos de atribución (importancia por oclusión de palabras en texto, Grad-CAM sobre parches de imagen y comparación con blendshapes de MediaPipe según el Facial Action Coding System de Ekman).

Con 149.645.404 parámetros y un repositorio de apenas 0,6 GB, se trata de un proyecto académico de tamaño contenido, entrenado mediante fine-tuning completo sobre una GPU gratuita Google Colab T4. Los resultados reportados por el autor muestran mejoras sustanciales frente a CLIP zero-shot en clasificación facial (47,1% → 86,5% de accuracy) y un rendimiento moderado en las tareas de emoción textual (55,5% top-1 en Empathetic Dialogues, macro-F1 de 0,516 en GoEmotions). Es relevante como ejemplo de transferencia multimodal con una sola cabeza y de integración de técnicas de explicabilidad en un pipeline de clasificación.

La ficha se basa exclusivamente en la model card y los metadatos públicos del repositorio; no hay información sobre licencia, idiomas declarados ni benchmarks externos independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (CLIP ViT-B/16 como codificador) con cabeza compartida LayerNorm + Linear a 46 emociones |
| Parametros totales | 149.645.404 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de CLIP ViT-B/16, limitada a 77 tokens de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | inglés (según limitaciones de la model card); no se declaran idiomas en los metadatos |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | openai/clip-vit-base-patch16 |
| Pipeline declarado | text-classification |
| Tamaño del repositorio | 0,6 GB |
| Datasets de entrenamiento | deanngkl/ferplus-7cls, google-research-datasets/go_emotions, brianist/empathetic_dialogues |

## Arquitectura y entrenamiento

El modelo parte de `openai/clip-vit-base-patch16`, un transformer de visión (ViT-B/16) y un codificador de texto acoplados mediante aprendizaje contrastivo sobre 400 millones de pares imagen-texto. Sobre ese espacio compartido, el autor añade una única cabeza de clasificación (LayerNorm seguida de una capa Linear a 46 emociones) que sirve tanto para imágenes como para texto. En el caso de las caras se usan las 7 salidas correspondientes a expresiones faciales; en texto se aplica una sigmoide sobre las 46 salidas, lo que permite asignar varias emociones simultáneas a una misma frase.

El entrenamiento consistió en un fine-tuning completo de 5 épocas con lotes mixtos de 32 caras y 64 textos por paso, optimizador AdamW con learning rate 1e-05 para CLIP y 0,001 para la cabeza, schedule coseno y precisión fp16, todo ello en una T4 de Google Colab. La innovación metodológica principal es el uso de una máscara de etiquetas por ejemplo: cada muestra solo entrena las emociones que su dataset de origen anota, lo que permite combinar tres corpus con taxonomías distintas (FER+ de 7 clases, GoEmotions de 28 y Empathetic Dialogues de 32) en una sola cabeza de 46 salidas. Además, se ajustan umbrales de decisión por emoción sobre el conjunto de validación.

## Capacidades

- Clasificación de emociones en texto en modo multietiqueta con 46 categorías (admiration, gratitude, remorse, loneliness, etc.).
- Clasificación de expresiones faciales en imágenes con 7 clases.
- Explicabilidad en texto mediante importancia por oclusión: se elimina cada palabra y se mide la caída en la puntuación de la emoción principal.
- Explicabilidad en imagen mediante Grad-CAM, que genera un mapa de calor de los parches que elevan la puntuación de la expresión predicha.
- Explicabilidad facial complementaria mediante blendshapes de MediaPipe (sonrisa, cejas elevadas, nariz arrugada, etc.) comparados con los signos típicos de cada expresión según el Facial Action Coding System de Ekman.
- Uso de un único modelo y una única cabeza para dos modalidades, lo que simplifica el despliegue.
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso ni modo thinking.
- Capacidad multilingüe: no disponible; el autor declara inglés únicamente.

## Casos de uso

- Análisis de sentimiento y emoción en reseñas de producto: el modelo puede etiquetar un comentario con varias emociones simultáneas (por ejemplo, gratitude y disappointment) gracias a la activación sigmoide multietiqueta, lo que permite segmentar el feedback de clientes con mayor granularidad que un clasificador positivo/negativo.
- Moderación de comunidades y foros: al procesar comentarios de estilo Reddit (dominio de GoEmotions), puede señalar mensajes con alta probabilidad de anger, disgust o annoyance para revisión humana, usando la importancia por oclusión para mostrar qué palabras dispararon la alerta.
- Investigación en interacción humano-computadora: el par texto-imagen con una cabeza compartida permite estudiar la coherencia entre la emoción expresada verbalmente y la expresión facial en un mismo sujeto, útil en estudios controlados de laboratorio.
- Prototipado educativo en explicabilidad: sirve como caso práctico para enseñar oclusión, Grad-CAM y FACS en cursos de IA explicable, dado que el autor lo describe como proyecto de estudiante y el coste de inferencia es bajo.
- Análisis de transcripciones de atención al cliente: sobre textos cortos en inglés, puede clasificar la emoción del cliente en cada turno y priorizar conversaciones con señales de frustration o disappointment, siempre con supervisión humana.
- Etiquetado asistido de datasets emocionales: la máscara de etiquetas por ejemplo y la cabeza unificada permiten usar el modelo como preetiquetador en corpus nuevos, revisando después las predicciones con los mapas de atribución para acelerar la anotación manual.
- Evaluación de accesibilidad en interfaces: combinando la rama de imagen y la de texto, se puede comprobar si el tono de un mensaje escrito coincide con la expresión facial de un avatar o vídeo de demostración.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre conjuntos de test reservados:

| Tarea | CLIP zero-shot | Fine-tuned |
|---|---|---|
| Caras, 7 expresiones: accuracy | 47,1% | 86,5% (macro-F1 0,789) |
| Empathetic Dialogues, 32 emociones: top-1 | 19,3% | 55,5% |
| Empathetic Dialogues, 32 emociones: top-3 | no disponible | 81,4% |
| GoEmotions, 28 emociones, multietiqueta: macro-F1 | no disponible | 0,516 |
| GoEmotions, 28 emociones, multietiqueta: micro-F1 | no disponible | 0,594 |

F1 por emoción en texto (extracto de la tabla del autor): gratitude 0,85; amusement 0,80; love 0,77; loneliness 0,76; preparedness 0,75; admiration 0,69; neutral 0,68; jealousy 0,68; remorse 0,67; contentment 0,67; loyalty 0,67; pride 0,64; guilt 0,64; nostalgia 0,64; devastation 0,62; disgust 0,59; trust 0,59; embarrassment 0,58; curiosity 0,57; fear 0,56; optimism 0,56; surprise 0,56; hope 0,55; sadness 0,54; desire 0,53; sentimentality 0,53; terror 0,53; apprehension 0,51; joy 0,50; anticipation 0,50; anxiety 0,50; confidence 0,49; fury 0,49; excitement 0,47; caring 0,47; anger 0,45; grief 0,44; approval 0,42; annoyance 0,40; confusion 0,40; disappointment 0,39; disapproval 0,38; nervousness 0,38; relief 0,32; shame 0,31; realization 0,23.

No se han publicado resultados de benchmarks en la informacion disponible más allá de los anteriores, ni comparaciones con modelos externos de clasificación emocional.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 0,3 GB para los pesos (149,6 M de parámetros) más el overhead de activaciones y del codificador de texto de CLIP; en la práctica cabe holgadamente en GPUs de 4 GB o menos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; también funciona en CPU para lotes pequeños. El propio autor lo entrenó en una T4 de Colab.
- Cabe en GPU consumer: sí, en todas las gamas actuales, incluidas GTX 1650 o superiores con al menos 4 GB.
- Opciones de despliegue: el autor proporciona el script `emotion_model.py` con las clases `EmotionCLIP`, `analyze_text` y `explain_text`, cargables vía `from_pretrained` de Transformers. No se documenta soporte específico para vLLM, llama.cpp, Ollama o TGI; al ser un modelo de clasificación con cabeza personalizada, requeriría adaptación para servidores de inferencia genéricos.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Emotion CLIP Explainer (v2) | 149,6 M | no disponible (CLIP, ~77 tokens) | Emoción texto (46) + cara (7) | no disponible | Hugging Face |
| openai/clip-vit-base-patch16 | ~149 M | ~77 tokens | Clasificación zero-shot imagen-texto | MIT (según el modelo base original) | Hugging Face |
| Modelos específicos de emoción textual (p. ej. roberta-base-go_emotions) | ~125 M | 512 tokens | Emoción textual multietiqueta (28) | no verificada en esta ficha | Hugging Face |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada; el autor solo compara contra el propio CLIP zero-shot. Frente a clasificadores textuales puros, la ventaja de este modelo es la doble modalidad y las explicaciones integradas; la desventaja es una ventana de contexto corta heredada de CLIP y un rendimiento por emoción desigual.

## Limitaciones y advertencias

- Las expresiones faciales se limitan a las 7 etiquetadas en datasets públicos; una expresión no equivale a una emoción sentida.
- Solapamiento entre emociones cercanas (fear, terror, anxiety, apprehension), con confusiones esperables; el F1 de realization (0,23), shame (0,31) y relief (0,32) es bajo.
- Solo inglés: los textos de entrenamiento son comentarios de Reddit y descripciones cortas de situaciones.
- Las explicaciones muestran qué entradas influyeron en el modelo, no prueban lo que siente una persona.
- Proyecto de estudiante con fines educativos; el autor desaconseja explícitamente usarlo para tomar decisiones sobre personas.
- El reconocimiento de emociones en lugares de trabajo y escuelas está restringido por el Reglamento Europeo de IA (EU AI Act).
- Licencia no disponible: no se puede confirmar el uso comercial ni las obligaciones de atribución.
- Riesgo de alucinación y de sobreinterpretación: al ser un clasificador, puede asignar emociones con alta confianza a entradas ambiguas o sarcásticas.
- Ventana de contexto corta (heredada de CLIP), lo que limita el análisis de documentos largos.
- Sesgos potenciales derivados de los datasets de origen (Reddit, FER+), no evaluados en la model card.
- Sin descargas ni likes en el momento de la consulta, lo que implica ausencia de validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hamoud1519/emotion-clip-explainer
- Modelo base: https://huggingface.co/openai/clip-vit-base-patch16
- Dataset FER+: https://huggingface.co/datasets/deanngkl/ferplus-7cls
- Dataset GoEmotions: https://huggingface.co/datasets/google-research-datasets/go_emotions
- Dataset Empathetic Dialogues: https://huggingface.co/datasets/brianist/empathetic_dialogues
- No se han encontrado en la búsqueda web papers, blogs, repositorios adicionales ni demos asociados a este modelo.
