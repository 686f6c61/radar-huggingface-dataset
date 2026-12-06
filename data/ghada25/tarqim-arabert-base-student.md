# ghada25/tarqim-arabert-base-student

## Resumen

tarqim-arabert-base-student es un modelo de clasificación de tokens especializado en la restauración de puntuación en árabe, desarrollado por el usuario ghada25 en el contexto de la competición Tarqim / EXAI 2026. Se trata de un fine-tuning del modelo aubmindlab/bert-base-arabertv02 mediante destilación de conocimiento, entrenado sobre los conjuntos de train y dev de dicha competición. Su función concreta es predecir, para cada palabra de un texto árabe sin puntuar, una etiqueta de hueco entre cinco posibles: ninguna puntuación (N), punto (`.`), coma árabe (`،`), signo de interrogación árabe (`؟`) y dos puntos (`:`).

El modelo es un BERT base encoder-only de aproximadamente 135 millones de parámetros, con una cabeza lineal de clasificación de tokens que lee la etiqueta a partir del primer sub-token de cada palabra. Forma parte de un sistema mayor: según la model card, se utiliza con peso 1 dentro de una mezcla 2:1 de modelos large:base, lo que indica que su rol es complementar a un modelo de mayor tamaño en un ensemble para la tarea de puntuación.

Su relevancia es acotada pero específica: la restauración de puntuación es un paso previo habitual en pipelines de ASR (reconocimiento automático del habla), traducción automática y normalización de texto árabe, donde el texto de entrada suele carecer de signos de puntuación. Al ser un modelo base destilado, ofrece un coste de inferencia bajo a cambio de una calidad que depende del ensemble en el que se integra.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (BERT), con cabeza lineal de clasificación de tokens |
| Parametros totales | 135.193.344 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantización estándar de BERT, no documentada por el autor) |
| Idiomas soportados | árabe (ar) |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 0,5 GB); la model card menciona además un fichero `head.pt` con la cabeza lineal |

## Arquitectura y entrenamiento

La arquitectura es la de aubmindlab/bert-base-arabertv02, un transformer encoder-only de tipo BERT entrenado originalmente sobre corpus árabes, al que se le añade una cabeza lineal de clasificación de tokens. La particularidad del diseño es que la etiqueta de puntuación se asigna a nivel de palabra pero se lee únicamente del primer sub-token de cada palabra, de modo que el modelo predice un hueco de puntuación por palabra entre las cinco clases definidas (N, `.`, `،`, `؟`, `:`).

El entrenamiento se realizó mediante destilación de conocimiento (knowledge distillation) sobre los datos de train y dev de la competición Tarqim / EXAI 2026, partiendo del checkpoint arabertv02. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas adicionales como RLHF o DPO (no aplicables habitualmente a tareas de etiquetado). Tampoco se documenta la longitud máxima de secuencia utilizada durante el fine-tuning.

## Capacidades

- Restauración de puntuación en árabe: predice para cada palabra una de cinco etiquetas (ninguna, punto, coma árabe, interrogación árabe, dos puntos).
- Clasificación de tokens a nivel de palabra leyendo el primer sub-token de cada palabra.
- Integración en ensembles: pensado para combinarse con un modelo large en una mezcla 2:1 (large:base) con peso 1 para este modelo.
- Procesamiento de texto árabe sin puntuar, típico de salidas de ASR o de texto normalizado.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe limitada al árabe; no se documenta soporte de otros idiomas.

## Casos de uso

- Restauración de puntuación en transcripciones ASR: se aplica sobre la salida de un sistema de reconocimiento del habla en árabe, que habitualmente carece de signos de puntuación, para insertar puntos, comas e interrogaciones y mejorar la legibilidad del texto.
- Preprocesado en pipelines de traducción automática: el texto árabe sin puntuar se normaliza antes de la traducción, lo que ayuda al modelo de traducción a segmentar correctamente las oraciones.
- Normalización de texto para motores de búsqueda: la puntuación restaurada mejora la segmentación en oraciones y la indexación de documentos árabes.
- Subtitulado y post-procesado de vídeo: generación de subtítulos puntuados a partir de transcripciones automáticas en árabe.
- Miembro de un ensemble de puntuación: al combinarse con un modelo large en una mezcla 2:1, aporta diversidad y robustez al sistema final de restauración de puntuación.
- Etiquetado asistido de corpus árabes: uso para pre-anotar puntuación en corpus que luego se revisan manualmente, reduciendo el coste de anotación.
- Experimentación académica en destilación de conocimiento para tareas de token classification en árabe, dado que el modelo es un estudiante destilado de un BERT base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de evaluación (F1, precisión, recall) ni comparaciones numéricas con otros sistemas de restauración de puntuación en árabe.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,5-0,6 GB para los pesos (135 M de parámetros), más overhead de activaciones y tokenizador; en la práctica cabe en cualquier GPU consumer con 4 GB o más.
- VRAM estimada en fp16/bf16: en torno a 0,3 GB de pesos, con margen amplio para batches grandes.
- GPU recomendadas: cualquier GPU moderna es suficiente; para throughput alto, A100, H100, L4 o RTX 4090; para desarrollo, RTX 3060/4060 o incluso CPU.
- Cabe holgadamente en GPU consumer (GTX 1650, RTX 3050, RTX 4060, etc.) y en CPU para volúmenes moderados.
- Opciones de despliegue: PyTorch con Transformers, ONNX Runtime, TorchScript, o servidores de inferencia como TGI o vLLM (soporte de BERT limitado en vLLM; verificar compatibilidad). llama.cpp no es la vía natural para un BERT encoder-only.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera un throughput alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tarqim-arabert-base-student | 135 M | no disponible | Restauración de puntuación árabe | no disponible | Hugging Face |
| aubmindlab/bert-base-arabertv02 (base) | ~135 M | 512 tokens (BERT estándar) | Modelo base árabe, fine-tuning genérico | no disponible en la información | Hugging Face |
| Modelo large del ensemble Tarqim | no disponible | no disponible | Restauración de puntuación árabe | no disponible | Referenciado en la model card, sin enlace |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo cubre cinco etiquetas de puntuación (ninguna, punto, coma árabe, interrogación árabe, dos puntos); no restaura otros signos como comillas, paréntesis, signos de exclamación o punto y coma.
- Está especializado exclusivamente en árabe; no se ha entrenado ni evaluado para otros idiomas.
- Al ser un modelo destilado de un BERT base, su calidad individual es inferior a la del modelo large del ensemble; la model card indica que se usa con peso 1 en una mezcla 2:1, por lo que su uso aislado puede dar resultados peores que el sistema completo.
- La licencia no está disponible, lo que impide confirmar si se permite uso comercial; es imprescindible contactar con el autor antes de usarlo en producción.
- No se documentan sesgos conocidos, pero al entrenarse sobre datos de una competición concreta puede heredar los sesgos de dominio y registro de dicho corpus.
- Riesgo de alucinación bajo en sentido estricto (es un clasificador, no un generador), pero puede insertar puntuación incorrecta en textos con estructuras atípicas o en dominios alejados del corpus de entrenamiento.
- No se especifica la longitud máxima de secuencia soportada; al derivar de BERT, es probable que esté limitada a 512 sub-tokens, pero no está confirmado.
- El repo incluye un fichero `head.pt` adicional para la cabeza lineal; es necesario revisar el `predict.py` del repositorio de la solución para reproducir la inferencia correctamente.
- El modelo fue creado en diciembre de 2026 y no tiene descargas ni likes, por lo que carece de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/ghada25/tarqim-arabert-base-student
- Modelo base: https://huggingface.co/aubmindlab/bert-base-arabertv02
- Repositorio de la solución con `predict.py`: no disponible en la información proporcionada
- Paper o blog de la competición Tarqim / EXAI 2026: no disponible en la información proporcionada
