# Aishaaaaaahdiei3u/Aishaaaaaahdiei3u

## Resumen
El repositorio `Aishaaaaaahdiei3u/Aishaaaaaahdiei3u` no contiene un modelo entrenado con pesos publicados, sino la model card de perfil del autor en Hugging Face. El autor se identifica como estudiante de la Universidad de Ciencia y Tecnologia de Taiz (Yemen) y dedica el espacio a documentar una coleccion de proyectos propios de procesamiento de lenguaje natural arabe. Con un tamano de repositorio de 0,0 GB y cero descargas o likes, no existe artefacto desplegable asociado a este ID.

El contenido relevante son las referencias a modelos separados alojados en otros repositorios del mismo autor: clasificadores de sentimiento e intencion en arabe basados en TF-IDF + MLP, AraBERT v0.2, LinearSVC, CNN, GRU con atencion, LSTM y Transformer. Para este ID concreto no se proporciona arquitectura, numero de parametros ni datos de entrenamiento. Es relevante unicamente como indice de catalogo de recursos de PLN arabe, en particular para dialecto yemeni y resenas de restaurantes.

Dado que la ficha describe el repositorio de perfil y no un modelo ejecutable, la mayoria de parametros tecnicos figuran como no disponibles. Las cifras de rendimiento citadas en las secciones siguientes corresponden a los modelos enlazados, no a este ID.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de perfil sin pesos) |
| Parametros totales | no disponible |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (los proyectos enlazados trabajan con arabe, incluido dialecto yemeni) |
| Licencia | no disponible |
| Formato de pesos | no disponible (repositorio de 0,0 GB, sin ficheros de pesos) |

## Arquitectura y entrenamiento
No hay arquitectura propia que describir: el ID corresponde a una model card de perfil que enlaza a otros repositorios. Los modelos referenciados abarcan enfoques clasicos de texto (TF-IDF con perceptron multicapa, LinearSVC) y redes neuronales (CNN, LSTM, GRU con atencion, Transformer) para clasificacion de sentimiento e intencion en arabe, junto con ajuste fino de AraBERT v0.2 para sentimiento y de AraBERT para intenciones de restaurantes en dialecto yemeni.

Los datos de entrenamiento corresponden a los datasets enlazados (`thawq-reviews`, `arabic-sentiment-reviews`, `yemeni-restaurant-nlp`, `Arabic 100K`). No se documenta numero de tokens, composicion detallada ni uso de RLHF, DPO o tecnicas de alineacion. El autor indica que se empleo ChatGPT para programacion, entrenamiento, evaluacion y documentacion.

## Capacidades
- Clasificacion de sentimiento en resenas de restaurantes en arabe (3 clases, segun la model card).
- Clasificacion de intenciones en dialecto yemeni para un dominio de restaurantes (preguntas como si el local esta abierto).
- Analisis de robustez frente a negacion y variaciones ortograficas entre cuatro redes distintas.
- Ejecucion en navegador mediante ONNX Runtime Web y Transformers.js, segun la lista de herramientas del autor.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni agentes para este ID.

## Casos de uso
- Clasificacion de resenas de restaurantes: los modelos enlazados (CNN 90,81 %, GRU-Attention 90,75 %, Transformer 90,73 %, LSTM 90,49 % sobre 4.931 ejemplos) sirven para etiquetar sentimiento en resenas arabe en paneles de gestion.
- Deteccion de intencion en consultas de clientes yemenies: el modelo AraBERT ajustado sobre 96 ejemplos de prueba alcanza 77,08 %, util como filtro previo en atencion al cliente por chat.
- Demo ligera en navegador: los proyectos se ejecutan con ONNX Runtime Web y Transformers.js, lo que permite prototipos sin infraestructura GPU.
- Estudio de robustez ante negacion: el laboratorio Thawq compara cuatro arquitecturas y permite introducir negacion y cambios ortograficos para medir la degradacion.
- Filtrado de sentimiento general en corpus arabe: el clasificador LinearSVC sobre Arabic 100K (66,44 % sobre 14.997 ejemplos) sirve para tareas de triaje a gran escala con coste minimo.
- Referencia academica para PLN arabe: el perfil recopila enfoques clasicos y neuronales comparables sobre un mismo conjunto, util para didactica y replicacion.

## Benchmarks y rendimiento
Los unicos resultados disponibles son los de los modelos enlazados; no hay benchmark publico propio de este ID.

| Proyecto | Modelo | Exactitud | Tamano de test |
|---|---|---|---|
| Thawq original | TF-IDF + MLP | 89,70 % | 7.049 |
| Sentimiento arabe | AraBERT v0.2 V2 | 62,69 % completo / 62,81 % web | 898 |
| Intenciones de restaurante (yemeni) | AraBERT | 77,08 % | 96 |
| Resenas generales | LinearSVC | 66,44 % | 14.997 |
| Sentimiento de clientes | CNN | 90,81 % | 4.931 |
| Sentimiento de clientes | GRU-Attention | 90,75 % | 4.931 |
| Sentimiento de clientes | LSTM | 90,49 % | 4.931 |
| Sentimiento de clientes | Transformer | 90,73 % | 4.931 |

Nota del autor: los cuatro primeros resultados provienen de test distintos; los cuatro experimentos nuevos comparten el mismo conjunto de evaluacion.

## Requisitos de hardware
- VRAM: no disponible para este ID (repositorio sin pesos).
- GPU recomendadas: no aplica; los modelos enlazados son clasificadores de escala pequena, ejecutables en CPU.
- Cabe en GPU consumer: si, segun la naturaleza de los modelos enlazados (TF-IDF + MLP, LinearSVC, CNN, LSTM, GRU, Transformer; y ajustes de AraBERT de ~110 M de parametros para AraBERT v0.2). No hay memorias concretas publicadas.
- Despliegue: Hugging Face Spaces con Gradio, ademas de ONNX Runtime Web y Transformers.js para inferencia en navegador; el autor cita Keras, JAX y scikit-learn para entrenamiento.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aishaaaaaahdiei3u/Aishaaaaaahdiei3u | no disponible | no disponible | no disponible | no disponible | Repositorio de perfil sin pesos |
| Aishaaaaaahdiei3u/thawq-cnn | no disponible | no disponible | 90,81 % (4.931 ejemplos) | no disponible | Disponible en el mismo perfil |
| Aishaaaaaahdiei3u/lahja-arabert-intents | no disponible (ajuste de AraBERT) | no disponible | 77,08 % (96 ejemplos) | no disponible | Disponible en el mismo perfil |
| Aishaaaaaahdiei3u/thawq-model | no disponible (TF-IDF + MLP) | no disponible | 89,70 % (7.049 ejemplos) | no disponible | Disponible en el mismo perfil |

## Limitaciones y advertencias
- Este ID no es un modelo utilizable: no contiene ficheros de pesos ni codigo de inferencia; para usarlo hay que acudir a los repositorios enlazados.
- Los resultados de exactitud proceden de conjuntos de prueba distintos y de tamanos muy dispares (96 frente a 14.997 ejemplos); no son comparables directamente.
- El rendimiento en sentimiento arabe con AraBERT v0.2 (62,69 %) es modesto y no alcanza los clasificadores simples sobre `thawq-reviews`, lo que sugiere posible desajuste de distribucion entre datasets.
- No se declara licencia en la informacion disponible, por lo que el uso comercial queda sin determinar.
- El modelo de intenciones se evaluo con solo 96 ejemplos en un unico dominio (restaurantes en dialecto yemeni); la generalizacion a otros dominios o dialectos no esta establecida.
- El autor reconoce el uso de ChatGPT en la programacion y evaluacion, lo que conviene verificar de forma independiente antes de utilizar cualquiera de los modelos en produccion.
- Riesgo de sesgo y de alucinacion: no evaluado en la informacion disponible; al tratarse de clasificadores de texto, el riesgo principal es de etiquetado sesgado por dominio, no de generacion.

## Enlaces
- Repositorio: https://huggingface.co/Aishaaaaaahdiei3u/Aishaaaaaahdiei3u
- Modelo de intenciones (AraBERT): https://huggingface.co/Aishaaaaaahdiei3u/lahja-arabert-intents
- Demo de intenciones: https://huggingface.co/spaces/Aishaaaaaahdiei3u/lahja-yemen
- Modelo de sentimiento arabe: https://huggingface.co/Aishaaaaaahdiei3u/arabic-sentiment-bert
- Demo de sentimiento: https://huggingface.co/spaces/Aishaaaaaahdiei3u/arabic-sentiment-gradio
- Modelo Thawq original: https://huggingface.co/Aishaaaaaahdiei3u/thawq-model
- Demo Thawq: https://huggingface.co/spaces/Aishaaaaaahdiei3u/thawq
- Modelo CNN: https://huggingface.co/Aishaaaaaahdiei3u/thawq-cnn
- Demo CNN: https://huggingface.co/spaces/Aishaaaaaahdiei3u/thawq-cnn-demo
- Modelo GRU-Attention: https://huggingface.co/Aishaaaaaahdiei3u/thawq-gru-attention
- Demo GRU-Attention: https://huggingface.co/spaces/Aishaaaaaahdiei3u/thawq-gru-attention-demo
- Modelo LSTM: https://huggingface.co/Aishaaaaaahdiei3u/thawq-lstm
- Demo LSTM: https://huggingface.co/spaces/Aishaaaaaahdiei3u/thawq-lstm-demo
- Modelo Transformer: https://huggingface.co/Aishaaaaaahdiei3u/thawq-transformer
- Demo Transformer: https://huggingface.co/spaces/Aishaaaaaahdiei3u/thawq-transformer-demo
- Clasificador LinearSVC: https://huggingface.co/Aishaaaaaahdiei3u/arabic-sentiment-professional-v2
- Demo LinearSVC: https://huggingface.co/spaces/Aishaaaaaahdiei3u/arabic-linear-demo
- Laboratorio Thawq: https://huggingface.co/spaces/Aishaaaaaahdiei3u/thawq-lab
- Portfolio: https://huggingface.co/spaces/Aishaaaaaahdiei3u/portfolio
- Dataset thawq-reviews: https://huggingface.co/datasets/Aishaaaaaahdiei3u/thawq-reviews
- Dataset arabic-sentiment-reviews: https://huggingface.co/datasets/Aishaaaaaahdiei3u/arabic-sentiment-reviews
- Dataset yemeni-restaurant-nlp: https://huggingface.co/datasets/Aishaaaaaahdiei3u/yemeni-restaurant-nlp
- Datos Arabic 100K: https://huggingface.co/Aishaaaaaahdiei3u/arabic-sentiment-professional-v2/tree/main/data
- Equipo ChickenBroster: https://huggingface.co/ChickenBroster
- Universidad de Ciencia y Tecnologia de Taiz: https://ust.edu.ye/taiz/
