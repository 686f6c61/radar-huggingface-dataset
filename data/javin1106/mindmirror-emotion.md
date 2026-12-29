# javin1106/mindmirror-emotion

## Resumen
MindMirror emotion es un modelo de clasificacion de texto en ingles obtenido por ajuste fino de `distilbert-base-uncased` sobre el conjunto de datos GoEmotions. Lo desarrolla el usuario javin1106 y funciona como detector de emociones dentro de MindMirror, una aplicacion de diario personal asistido por IA. El problema que resuelve es la deteccion multi-etiqueta de emociones en texto libre: asigna probabilidades independientes a siete categorias (ira, miedo, alegria, amor, tristeza, sorpresa y neutro).

El modelo parte de DistilBERT, un transformer encoder de 66,9 millones de parametros, y se ha entrenado con 43.410 comentarios de Reddit en los que las 28 etiquetas originales de GoEmotions se agruparon en 7. Al ser multi-etiqueta, requiere sigmoide por salida en lugar de softmax. Su relevancia practica es acotada: es un detector ligero, entrenado para un caso de uso concreto de diario emocional, con un macro-F1 de 0,643 en el conjunto de test de GoEmotions y sin datos publicados de licencia.

El contexto maximo de entrenamiento corresponde al de DistilBERT base (512 tokens). El repositorio ocupa 0,3 GB y esta en formato safetensors, listo para `transformers` y compatible con endpoints de text-embeddings-inference.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder) |
| Parametros totales | 66.958.855 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (heredada de distilbert-base-uncased) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (`en`) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento
El modelo es un ajuste fino de `distilbert/distilbert-base-uncased`, un transformer encoder de 6 capas y 66,9 millones de parametros con cabeza de clasificacion de secuencia (`AutoModelForSequenceClassification`). La salida es multi-etiqueta: siete neuronas con activacion sigmoide independiente, una por emocion agrupada (anger, fear, joy, love, sadness, surprise, neutral).

El entrenamiento uso el dataset `google-research-datasets/go_emotions` con 43.410 comentarios de Reddit. Las 28 etiquetas originales se agruparon en las 7 finales; cuando aparecian curiosidad o confusion y ninguna otra emocion, se contabilizaban como neutro. Se realizaron 3 epocas con learning rate 2e-5, tamano de lote 32 y funcion de perdida de entropia cruzada binaria ponderada por clase (class-weighted BCE), adecuada para el desbalanceo tipico de las etiquetas emocionales. No se documentan tecnicas de RLHF, DPO ni innovaciones adicionales.

## Capacidades
- Clasificacion multi-etiqueta de emociones en texto en ingles en siete categorias: anger, fear, joy, love, sadness, surprise y neutral.
- Deteccion simultanea de varias emociones mediante probabilidades independientes (sigmoide).
- Adecuado para frases cortas o parrafos de diario de hasta 512 tokens.
- Integracion directa con la libreria `transformers` y con `text-embeddings-inference`.
- No soporta tool calling, generacion de texto, razonamiento multi-paso, vision ni audio.

## Casos de uso
- Diario emocional personal: el modelo analiza cada entrada escrita por el usuario y etiqueta emociones dominantes para construir un historial emocional a lo largo del tiempo; su tamano reducido permite ejecutarlo en local junto a la aplicacion.
- Moderacion ligera de comunidades: clasificar comentarios de foros o chats para señalar mensajes con ira o tristeza y derivarlos a revision humana, usando las probabilidades sigmoide como umbral configurable.
- Analisis de satisfaccion en encuestas: procesar respuestas abiertas de usuarios en ingles y agregar la distribucion de emociones por producto o version.
- Investigacion en psicologia computacional: generar etiquetas emocionales anotadas automaticamente sobre corpus de texto en ingles para estudios preliminares o como punto de partida de anotacion.
- Sistemas de recomendacion de contenido: adaptar sugerencias segun el estado emocional detectado en las ultimas entradas del usuario, por ejemplo recomendar contenido relajante tras una racha de tristeza.
- Monitorizacion de experiencia de cliente en tiempo real: integrar el modelo en un pipeline de ingestion (via text-embeddings-inference) que clasifique tickets o reseñas y alerte cuando aumente la proporcion de ira o miedo.
- Clasificacion previa en pipelines NER o de analisis de sentimiento: usar las emociones detectadas como caracteristicas adicionales para modelos posteriores.

## Benchmarks y rendimiento
| Conjunto de prueba | Metrica | Resultado |
|---|---|---|
| GoEmotions test set (7 etiquetas agrupadas) | macro-F1, umbral 0,5 | 0,643 |
| 70 frases de tipo diario, escritas por IA | acierto de la emocion mas probable | 57% |

No se han publicado resultados adicionales (MMLU, HumanEval, GSM8K y similares no aplican a un modelo de clasificacion) ni comparativas con otros clasificadores en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: inferior a 1 GB en fp32 para inferencia (66,9 millones de parametros, unos 270 MB de pesos), y del orden de 200 MB en fp16 o int8.
- Cabe holgadamente en cualquier GPU de consumo, incluso en CPU o en dispositivos moviles.
- GPU recomendadas: no requiere GPU dedicada; funciona bien en RTX 3060 o superiores, A100/H100 solo por throughput masivo.
- Opciones de despliegue: `transformers` en Python, text-embeddings-inference, exportacion a ONNX y servidores compatibles con `AutoModelForSequenceClassification`; no se documenta soporte GGUF/llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada; por tamano, cabe esperar latencias de pocos milisegundos en GPU y decenas de milisegundos en CPU, pero no es un dato publicado.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| javin1106/mindmirror-emotion | 66,9 M | 512 | Clasificacion de emociones (7 etiquetas) | no disponible | Hugging Face |
| distilbert-base-uncased | 66,9 M | 512 | Modelo base sin cabeza de emociones | Apache-2.0 (base) | Hugging Face |
| Modelos GoEmotions de referencia (RoBERTa, BERT) | 110-125 M | 512 | Clasificacion de emociones (28 etiquetas) | variable segun autor | Hugging Face |

No se dispone de resultados comparativos publicados de este modelo frente a alternativas equivalentes en la informacion suministrada.

## Limitaciones y advertencias
- No detecta emociones implicitas o no nombradas y falla en algunos casos de negacion, como "I am not sad anymore".
- Entrenado con comentarios de Reddit: hereda su estilo, jerga y sesgos socioculturales, lo que puede degradar su rendimiento en otros dominios (diarios personales, correo formal, etc.).
- Solo admite ingles; el contexto maximo es de 512 tokens.
- La licencia no esta declarada en el Hub, por lo que no se puede asumir uso comercial sin contactar con el autor.
- Resultado limitado en frases de tipo diario: solo el 57% de acierto de la emocion mas probable sobre 70 frases de prueba.
- No es una herramienta clinica; no debe usarse para diagnosticar ni para detectar riesgo de crisis o autolesion.
- Riesgo de alucinacion no aplica en sentido generativo, pero las etiquetas pueden ser incorrectas en contextos ambiguos; conviene usar umbrales de confianza ajustados al caso de uso.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/javin1106/mindmirror-emotion
- Repositorio de la aplicacion MindMirror: https://github.com/javin1106/MindMirror
- Dataset GoEmotions: https://huggingface.co/datasets/google-research-datasets/go_emotions
- Modelo base DistilBERT: https://huggingface.co/distilbert/distilbert-base-uncased
