# hamoud1519/emotion-clip-face-text

## Resumen

Emotion CLIP es un modelo de clasificación de emociones que unifica dos modalidades de entrada bajo un mismo cabezal de clasificación: fotografías de rostros y fragmentos de texto. Lo desarrolla el usuario de Hugging Face hamoud1519 como proyecto educativo y parte del checkpoint preentrenado openai/clip-vit-base-patch16, que sitúa imágenes y texto en un espacio de embeddings compartido. El modelo predice una de siete emociones (ira, asco, miedo, felicidad, tristeza, sorpresa y neutral), aplicando la taxonomía de Ekman a las etiquetas originales de cada conjunto de datos.

La propuesta técnica es un fine-tuning completo de todos los pesos de CLIP ViT-B/16 (149,6 millones de parámetros) con un único cabezal compartido compuesto por LayerNorm y una capa Linear. Se entrenó durante 5 épocas con lotes mixtos de 32 rostros y 64 textos por paso, usando AdamW con learning rate diferencial, scheduler coseno, precisión fp16 y entropía cruzada ponderada por clase. El entrenamiento se realizó en una GPU T4 gratuita de Google Colab, lo que da una idea de la escala modesta del proyecto.

Es relevante como ejemplo de reutilización de un modelo multimodal preentrenado para una tarea concreta de clasificación, y por su enfoque de cabezal compartido entre modalidades. No obstante, se trata de un modelo de autor individual, sin licencia declarada, sin idiomas documentados formalmente y con cero descargas en el momento de la consulta, por lo que su adopción en producción exige cautela. El contexto de uso previsto es la experimentación y el aprendizaje, no la toma de decisiones sobre personas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP ViT-B/16 (vision transformer + text encoder) con cabezal de clasificación compartido (LayerNorm + Linear) |
| Parametros totales | 149.625.351 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el encoder de texto de CLIP ViT-B/16 usa 77 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible (los datos de texto son únicamente en inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo reutiliza la arquitectura CLIP ViT-B/16 de OpenAI, compuesta por un vision transformer con parches de 16x16 y un encoder de texto tipo transformer, ambos proyectados a un espacio de embeddings conjunto. Sobre ese espacio se coloca un único cabezal de clasificación compartido por ambas modalidades, lo que permite que la misma capa final asigne probabilidades sobre las siete emociones tanto a una imagen de rostro como a una frase. El fine-tuning afecta a todos los pesos, no solo al cabezal.

Los datos de entrenamiento combinan tres fuentes. Para rostros se usa FER2013 (AutumnQiu/fer2013), con imágenes en escala de grises de 48x48 píxeles y siete emociones, con particiones oficiales de entrenamiento, validación y test. Para texto se emplean GoEmotions en su versión simplificada, con 28 emociones mapeadas a las siete etiquetas mediante el mapeo oficial de Ekman y restringiendo a textos de emoción única, y dair-ai/emotion, donde las etiquetas love y joy se mapean a felicidad. El entrenamiento usó 5 épocas, AdamW con learning rate de 1e-05 para CLIP y 0.001 para el cabezal, scheduler coseno, fp16 y entropía cruzada ponderada por clase. No se documenta uso de RLHF ni DPO.

## Capacidades

- Clasificación de emociones en rostros: asigna una de siete etiquetas (ira, asco, miedo, felicidad, tristeza, sorpresa, neutral) a una imagen de cara.
- Clasificación de emociones en texto: asigna la misma taxonomía de siete etiquetas a fragmentos de texto en inglés.
- Cabezal compartido entre modalidades: la misma capa final sirve para imagen y texto, lo que permite un único punto de integración.
- Inferencia con la librería transformers mediante clases personalizadas (EmotionCLIP, predict_text, predict_face) incluidas en el repositorio.
- No soporta tool calling ni function calling.
- No está diseñado para razonamiento multi-paso ni para uso como agente.
- No dispone de modo thinking, visión general (más allá de la clasificación de rostros), audio ni generación de texto libre.
- Capacidades multilingües no documentadas; los datos de texto son exclusivamente en inglés.

## Casos de uso

- Análisis de experiencia de usuario en aplicaciones: clasificar reacciones faciales capturadas con consentimiento en pruebas de usabilidad para agrupar respuestas emocionales y detectar puntos de fricción en una interfaz.
- Moderación de contenido asistida: etiquetar comentarios de una comunidad en inglés según su carga emocional para priorizar la revisión humana de mensajes con ira o asco, usando la salida del clasificador como señal adicional.
- Investigación académica en procesamiento afectivo: servir como línea base reproducible para comparar técnicas de transfer learning sobre CLIP en tareas de reconocimiento emocional multimodal.
- Prototipado rápido de demos interactivas: integrar el modelo en una aplicación web (el autor publica un Space de demostración) para mostrar clasificación de emoción en imagen y texto con un único endpoint.
- Enriquecimiento de datasets: etiquetar automáticamente grandes volúmenes de textos en inglés con las siete categorías de Ekman para su posterior revisión y filtrado por anotadores humanos.
- Evaluación educativa de modelos multimodales: usar el repositorio como material didáctico para estudiar cómo un cabezal compartido aprovecha el espacio de embeddings de CLIP y comparar el rendimiento zero-shot frente al fine-tuning.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre conjuntos de test reservados:

| Entrada | Precisión zero-shot de CLIP | Precisión tras fine-tuning | Macro-F1 tras fine-tuning |
|---|---|---|---|
| Rostro | 53,0 % | 74,7 % | 0,737 |
| Texto | 20,4 % | 76,1 % | 0,702 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, algo esperable dado que el modelo no es un modelo generativo de propósito general sino un clasificador de emociones.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 0,3 GB para los pesos (149,6 millones de parámetros), más el overhead de activaciones y del tokenizador; en la práctica, menos de 2 GB en la mayoría de configuraciones.
- Cabe holgadamente en cualquier GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en GPUs con 4 GB o menos.
- El autor entrenó el modelo en una GPU T4 de Google Colab, lo que confirma que el fine-tuning es viable en hardware gratuito de gama baja.
- Opciones de despliegue: transformers con las clases personalizadas del repositorio; al ser un modelo de clasificación, no requiere vLLM ni llama.cpp. Para servir la API se puede usar FastAPI, Gradio o el propio Space del autor.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- El repositorio ocupa 0,6 GB, incluyendo pesos y artefactos auxiliares como las matrices de confusión.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Emotion CLIP (hamoud1519) | 149,6 M | no disponible (77 tokens en el encoder de texto) | Clasificación de emoción en rostro y texto | no disponible | Hugging Face, 0 descargas |
| openai/clip-vit-base-patch16 | ~149 M | 77 tokens | Embeddings imagen-texto zero-shot | MIT (según el checkpoint original) | Hugging Face, ampliamente usado |
| j-hartmann/emotion-english-distilroberta-base | ~82 M | 512 tokens | Clasificación de emoción en texto (7 clases) | no disponible | Hugging Face, muy usado |
| TrpFrog/image-classification-cnn | no disponible | no aplica | Clasificación de emociones faciales | no disponible | Hugging Face |

La comparación con alternativas especializadas es desfavorable en madurez: los modelos dedicados de texto o de imagen suelen tener más adopción, documentación y licencias claras. La ventaja diferencial de Emotion CLIP es la unificación de ambas modalidades bajo un único cabezal.

## Limitaciones y advertencias

- Las expresiones faciales no equivalen a emociones sentidas; FER2013 contiene rostros posados y en condiciones reales con etiquetas ruidosas, lo que limita la validez ecológica.
- Los datos de texto son exclusivamente en inglés (comentarios de Reddit y tuits), por lo que el rendimiento en castellano u otros idiomas no está garantizado ni documentado.
- Riesgo de alucinación y de falsos positivos: el modelo siempre asigna una de las siete clases, incluso ante entradas ambiguas o sin carga emocional.
- Sesgos potenciales derivados de los datasets de origen: FER2013 y GoEmotions tienen distribuciones demográficas y de estilo no representativas de poblaciones diversas.
- La licencia no está declarada, lo que impide confirmar si el uso comercial está permitido; se debe contactar con el autor antes de cualquier despliegue productivo.
- El propio autor advierte que es un proyecto educativo y que no debe usarse para tomar decisiones sobre personas; el reconocimiento de emociones en el trabajo y en la escuela está restringido por el Reglamento Europeo de IA.
- El modelo tiene cero descargas y cero likes, sin validación externa de la comunidad.
- El uso requiere descargar el archivo model.py del repositorio, ya que las clases no forman parte de transformers estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hamoud1519/emotion-clip-face-text
- Demo (Space del autor): https://huggingface.co/spaces/hamoud1519/emotion-detector
- Modelo base: https://huggingface.co/openai/clip-vit-base-patch16
- Dataset FER2013: https://huggingface.co/datasets/AutumnQiu/fer2013
- Dataset GoEmotions: https://huggingface.co/datasets/google-research-datasets/go_emotions
- Dataset dair-ai/emotion: https://huggingface.co/datasets/dair-ai/emotion
