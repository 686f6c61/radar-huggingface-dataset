# judy19/emotion-distilbert

## Resumen

`judy19/emotion-distilbert` es un modelo de clasificacion de texto en ingles obtenido por ajuste fino (fine-tuning) de `distilbert/distilbert-base-uncased` sobre el conjunto de datos `dair-ai/emotion`. Su tarea es asignar a un texto una de seis emociones: tristeza, alegria, amor, ira, miedo y sorpresa. Lo publica el usuario judy19 como proyecto de estudiante, con fines educativos y de investigacion.

El modelo es un transformer encoder tipo BERT destilado, con 66.958.086 parametros y un repositorio de 0,3 GB en formato safetensors. Al tratarse de un ajuste de DistilBERT, hereda la ventana de contexto de 512 tokens del modelo base y el idioma ingles como unico idioma declarado. Su relevancia es limitada: no hay descargas ni «likes» registrados en el Hub, la licencia es «other» y la propia model card advierte de que el modelo fuerza siempre una de las seis emociones, incluso ante texto neutro.

Se trata, por tanto, de un clasificador de emociones pequeno, ligero y de proposito academico, adecuado para prototipos o experimentos de procesamiento de lenguaje natural basico, no para sistemas en produccion que tomen decisiones sobre personas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilado de BERT) |
| Parametros totales | 66.958.086 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (heredada de DistilBERT; no se indica otra en la informacion disponible) |
| Tipos de cuantizacion | No disponible (solo se publican pesos en safetensors; no se documentan cuantizaciones GGUF/ONNX) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Other |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `distilbert/distilbert-base-uncased`, un encoder de 6 capas y 66 millones de parametros que DistilBERT obtiene mediante destilacion del conocimiento de BERT-base. Sobre esa base se ha realizado un ajuste fino de clasificacion supervisada para predecir seis clases emocionales. La informacion publicada no detalla el numero de tokens de entrenamiento, el regimen de entrenamiento (epocas, tasa de aprendizaje, tamano de lote) ni si se aplicaron tecnicas de regularizacion.

El conjunto de datos indicado es `dair-ai/emotion`, un corpus de textos en ingles etiquetados con las seis emociones mencionadas. No se documenta el uso de RLHF, DPO ni otras tecnicas de alineacion, lo cual es coherente con un modelo de clasificacion supervisada. Tampoco se describen innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Clasificacion de texto en ingles en seis clases: tristeza, alegria, amor, ira, miedo y sorpresa.
- Generacion de una etiqueta unica por fragmento de texto: el modelo siempre elige una de las seis emociones, incluso ante texto neutro.
- Procesamiento de textos de hasta 512 tokens, limitacion heredada de DistilBERT.
- No soporta tool calling ni function calling.
- No esta disenado para razonamiento multi-paso ni para uso como agente.
- No dispone de capacidades multimodales (vision, audio) ni de modo de pensamiento.
- Capacidad multilingue: limitada al ingles.

## Casos de uso

- Clasificacion de resenas o comentarios de redes sociales: el modelo puede etiquetar opiniones en ingles como positivas (alegria) o negativas (ira, tristeza) para estudios de sentimiento acotados.
- Prototipado academico de analisis emocional: util en asignaturas y experimentos de PLN para comparar enfoques de clasificacion sobre `dair-ai/emotion`.
- Etiquetado preliminar de corpus en ingles: puede usarse como primer pase para preanotar textos que luego revisara un humano.
- Analisis de encuestas abiertas: clasificar respuestas breves en ingles por emocion predominante en investigacion de opinion.
- Sistemas de moderacion exploratorios: detectar mensajes con ira o miedo como senal heuristica, siempre con revision humana.
- Filtrado de contenido en pipelines de investigacion: seleccionar textos con carga emocional concreta para estudiar patrones en un corpus de idioma ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,3 GB en fp32 (pesos safetensors) y menos de 0,2 GB en fp16; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; el modelo funciona incluso en CPU para lotes pequenos.
- Cabe en GPU consumer: si, en cualquier tarjeta consumer actual (GTX 10xx en adelante, RTX 30xx/40xx) o incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: Transformers con `pipeline` de text-classification; exportacion a ONNX o a formatos cuantizados mediante herramientas estandar; despliegue con FastAPI o servicios de inferencia para modelos de clasificacion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo cabe esperar decenas de milisegundos por lote pequeno en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| judy19/emotion-distilbert | 66.958.086 | 512 tokens (heredado) | Ingles | Other | Ajuste fino de DistilBERT sobre `dair-ai/emotion`; sin benchmarks publicados |
| distilbert/distilbert-base-uncased | ~66 M | 512 tokens | Ingles | Apache 2.0 | Modelo base sin ajuste especifico de emociones |
| Otros clasificadores de emociones en ingles sobre `dair-ai/emotion` | No disponible | No disponible | Ingles | Variable | Existen multiples ajustes en el Hub; no se proporcionan datos comparativos en la informacion disponible |

Los datos sobre modelos comparables no se han publicado en la fuente consultada; cualquier comparacion numerica quedaria fuera de la informacion disponible.

## Limitaciones y advertencias

- El modelo siempre asigna una de las seis emociones, incluso cuando el texto es neutro, por lo que puede forzar etiquetas erroneas.
- Puede equivocarse y presentar sesgos; la model card no documenta un analisis especifico de sesgos.
- Riesgo de alucinacion entendido como clasificacion erronea: no distingue matices ambiguos ni sarcasmo.
- Contexto limitado a 512 tokens y solo funciona en ingles.
- Licencia «other»: sus terminos concretos no se detallan en la informacion disponible; la model card indica uso educativo y de investigacion.
- No debe usarse para juzgar personas ni para decisiones medicas o psicologicas, segun la model card.
- Proyecto de estudiante sin descargas ni «likes» en el Hub, por lo que no cuenta con validacion comunitaria.
- No hay benchmarks publicados que respalden su calidad para produccion.

## Enlaces

- Hugging Face: https://huggingface.co/judy19/emotion-distilbert
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Conjunto de datos: https://huggingface.co/datasets/dair-ai/emotion
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
