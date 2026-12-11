# bamnlp/emotionhub-deberta-v3-base-contarga-reader

## Resumen

ContArgA (reader) es un clasificador de emociones multi-etiqueta en ingles desarrollado por BamNLP (Universidad de Bamberg) y publicado dentro del ecosistema EmotionHub de emotionanalysis.de. Se construye mediante ajuste fino del modelo encoder `microsoft/deberta-v3-base` (184.428.296 parametros) para la tarea de `text-classification`, con pesos almacenados en float16 y un repositorio de 0,4 GB.

El modelo predice ocho emociones (anger, disgust, fear, joy, sadness, surprise, shame_guilt y trust) aplicando una sigmoide sobre los logits, de modo que cada emocion recibe una probabilidad independiente; una emocion se considera presente si supera un umbral calibrado especifico (por ejemplo, 0,30 para anger o 0,35 para sadness) y, si ninguna lo alcanza, se devuelve la mas probable. Esta calibracion por etiqueta lo diferencia de los clasificadores de emocion de etiqueta unica y lo hace util para analisis fino de textos argumentativos.

Su relevancia actual es acotada pero concreta: se entrena sobre el corpus ContArgA (Greschner, Weber y Klinger, LREC 2026), centrado en la evaluacion contextualizada de argumentos, y sirve como componente "reader" dentro de una arquitectura mayor de analisis emocional. Con 16 descargas y 0 likes, es un modelo de investigacion de nicho, no un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3, atencion desacoplada y embedding de posiciones relativas) |
| Parametros totales | 184.428.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de uso trunca a 256 tokens) |
| Tipos de cuantizacion | pesos en float16; no se publican variantes GGUF/AWQ/GPTQ |
| Idiomas soportados | en (ingles) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/deberta-v3-base`, un encoder transformer con atencion desacoplada (contenido y posicion calculados por separado) y embeddings de posiciones relativas, adaptado aqui como cabecera de clasificacion multi-etiqueta con ocho salidas y activacion sigmoide. Los pesos se distribuyen en float16.

El ajuste fino se realizo sobre el corpus ContArgA (reader) con semilla 13, segun la model card. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (poco probables en un encoder de clasificacion). La innovacion destacable es la calibracion de umbrales por emocion (anger 0,30; disgust 0,15; fear 0,15; joy 0,15; sadness 0,35; surprise 0,25; shame_guilt 0,25; trust 0,20), almacenados en `card.json` junto con las etiquetas, lo que permite ajustar la sensibilidad de cada clase de forma independiente.

## Capacidades

- Clasificacion multi-etiqueta de emociones en textos en ingles con ocho categorias: anger, disgust, fear, joy, sadness, surprise, shame_guilt y trust.
- Salida de una probabilidad independiente por emocion mediante sigmoide sobre los logits.
- Aplicacion de umbrales calibrados por etiqueta y fallback a la emocion mas probable cuando ninguna supera su umbral.
- Analisis de texto argumentativo y de appraisal contextualizado, segun el corpus de entrenamiento ContArgA.
- Integracion con la libreria transformers y con text-embeddings-inference / endpoints compatibles.
- No soporta tool calling, function calling, razonamiento multi-paso, vision, audio ni generacion de texto: es exclusivamente un clasificador.

## Casos de uso

- Analisis de sentimiento emocional en resenas y redes sociales: el modelo etiqueta cada texto con una o varias emociones y sus probabilidades, lo que permite agregar perfiles emocionales por producto o campana en lugar de un simple positivo/negativo.
- Moderacion de comunidades: detectar mensajes con alta probabilidad de anger o disgust por encima de sus umbrales (0,30 y 0,15) para priorizar revision humana.
- Investigacion en analisis del discurso: clasificar corpus argumentativos (debates, comentarios politicos) con las ocho emociones y estudiar la relacion entre emocion y estructura argumental, alineado con el proposito del corpus ContArgA.
- Monitorizacion de atencion al cliente: procesar transcripciones o tickets en ingles y marcar conversaciones con presencia de sadness, fear o shame_guilt para escalar a equipos de soporte especializado.
- Analisis de encuestas abiertas: etiquetar respuestas de texto libre con multiples emociones simultaneas y calcular distribuciones por segmento demografico.
- Enriquecimiento de datasets para entrenamiento: usar las probabilidades como caracteristicas o pseudoetiquetas en pipelines de anotacion semiautomatica de emociones.
- Investigacion academica en psicologia computacional: replicar o comparar los resultados de macro-F1 del modelo sobre nuevos corpus en ingles.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Validation macro-F1 | 0,497 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni comparativas con otros clasificadores de emocion.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-0,8 GB en float16 para los pesos; en la practica, menos de 2 GB contando activaciones y tokenizador para lotes pequenos.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; una NVIDIA T4, RTX 3060 o superior es mas que suficiente. Tambien funciona en CPU para volumenes moderados.
- Cabe holgadamente en GPU de consumo: RTX 3050, RTX 4060, GTX 1660 y similares.
- Opciones de despliegue: transformers (PyTorch), text-embeddings-inference, endpoints compatibles con Hugging Face; no se publican pesos GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo (184 M de parametros) se espera un throughput alto en GPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-deberta-v3-base-contarga-reader | 184,4 M | no disponible (ejemplo a 256 tokens) | Clasificacion multi-etiqueta de 8 emociones (en) | CC BY 4.0 | Hugging Face |
| microsoft/deberta-v3-base | 184,4 M (aprox.) | 512 tokens (modelo base estandar) | Modelo base encoder, sin cabecera de emociones | MIT | Hugging Face |
| Modelos de emocion de etiqueta unica basados en RoBERTa/BERT | variable | 512 tokens tipico | Clasificacion de emocion unica | variable | Hugging Face |

No se dispone de datos de rendimiento comparativos publicados en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Solo soporta ingles; textos en otros idiomas no estan cubiertos.
- El macro-F1 de validacion es 0,497, moderado: el modelo comete errores sustanciales en la clasificacion multi-etiqueta y no debe usarse como unica fuente de decision en produccion.
- Los umbrales estan calibrados para el corpus ContArgA y pueden no transferirse bien a otros dominios; conviene recalibrarlos con datos propios.
- Riesgo de alucinacion no aplicable en sentido generativo, pero si de falsos positivos y negativos en las etiquetas, especialmente en emociones minoritarias como shame_guilt o trust.
- Posibles sesgos derivados del corpus de entrenamiento (textos argumentativos en ingles de un dominio concreto), que pueden infrarepresentar registros coloquiales o culturalmente distintos.
- La licencia CC BY 4.0 permite uso comercial con atribucion, pero exige citar los papers de los corpus de entrenamiento segun indica la model card.
- La longitud de contexto efectiva no esta documentada; el ejemplo de uso trunca a 256 tokens, por lo que textos largos pueden perder informacion relevante.
- Modelo de investigacion con muy poca adopcion (16 descargas), sin garantias de mantenimiento ni soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-deberta-v3-base-contarga-reader
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Paper del corpus ContArgA (LREC 2026): https://aclanthology.org/2026.lrec-main.659/
- Datos del corpus en formato unificado: https://www.emotionanalysis.de/datasets/#contarga@reader
- Portal EmotionHub: https://www.emotionanalysis.de/
