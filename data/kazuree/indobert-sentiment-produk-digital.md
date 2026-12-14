# Kazuree/indobert-sentiment-produk-digital

## Resumen

indobert-sentiment-produk-digital es un modelo de clasificacion de texto en indonesio obtenido mediante fine-tuning supervisado de indobenchmark/indobert-base-p1, un BERT base preentrenado especificamente para ese idioma. Lo publica el usuario Kazuree en Hugging Face bajo licencia MIT y esta orientado al analisis de sentimiento de productos digitales, con tres clases de salida: positivo, neutro y negativo.

El modelo resuelve la tarea de clasificar opiniones o resenas de productos digitales en indonesio, un caso de uso frecuente en comercio electronico y marketplaces del sudeste asiatico. Con 124,4 millones de parametros y una arquitectura transformer encoder de tipo BERT base, se situa en el rango de modelos ligeros que pueden desplegarse en CPU o en GPU de consumo con latencia baja.

Es relevante por su caracter practico: alcanza una exactitud de 0,8942 y un F1 macro de 0,8864 en el conjunto de evaluacion declarado por el autor, con un rendimiento equilibrado entre las tres clases. No obstante, la model card esta generada automaticamente y no documenta el dataset de entrenamiento, los idiomas oficiales ni los casos de uso previstos, por lo que debe tratarse como un checkpoint experimental mas que como un modelo listo para produccion sin validacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (indobert-base-p1) |
| Parametros totales | 124.443.651 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base indobert usa 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion dinamica estandar de PyTorch, no documentada por el autor) |
| Idiomas soportados | no disponible oficialmente; por el modelo base y el nombre del checkpoint, indonesio |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,5 GB |
| Pipeline | text-classification |
| Etiquetas de salida | Positif, Netral, Negatif (3 clases) |
| Libreria | transformers |
| Compatibilidad de despliegue | text-embeddings-inference, endpoints_compatible |

## Arquitectura y entrenamiento

El modelo parte de indobenchmark/indobert-base-p1, un BERT base (12 capas, 768 dimensiones ocultas, 12 cabezas de atencion) preentrenado sobre corpus en indonesio. Sobre esa base se anade una cabeza de clasificacion de secuencia con tres etiquetas y se realiza un fine-tuning supervisado con los siguientes hiperparametros: learning rate 2e-05, batch de entrenamiento 32, batch de evaluacion 64, optimizador AdamW fused con betas (0,9; 0,999) y epsilon 1e-08, scheduler lineal con warmup del 10 %, 4 epocas y precision mixta nativa (AMP). La semilla fue 42.

El autor no documenta el dataset de entrenamiento ni su composicion, numero de tokens, origen de las etiquetas ni si hubo tecnicas de alineacion como RLHF o DPO. Tampoco se describen innovaciones tecnicas adicionales: es un fine-tuning estandar de clasificacion. Las versiones de framework declaradas son Transformers 5.24.1, PyTorch 2.14.1+cu130, Datasets 5.0.1 y Tokenizers 0.23.3. El proceso de entrenamiento alcanzo 4748 pasos en total (1187 por epoca), lo que sugiere un conjunto de entrenamiento de aproximadamente 38.000 ejemplos con batch 32, aunque este dato es una inferencia y no una cifra confirmada por el autor.

## Capacidades

- Clasificacion de sentimiento en tres clases (positivo, neutro, negativo) para textos en indonesio, presumiblemente resenas o comentarios sobre productos digitales.
- Generacion de etiquetas con probabilidades por clase mediante la cabeza de clasificacion estandar de transformers.
- Inferencia por lotes con batch de evaluacion de 64, adecuada para procesar volumenes altos de resenas.
- Compatibilidad con text-embeddings-inference y endpoints compatibles, lo que facilita su despliegue como servicio HTTP.
- No soporta generacion de texto, razonamiento multi-paso, tool calling, agentes, vision, audio ni modo thinking.
- Capacidades multilingues no documentadas; el modelo base esta especializado en indonesio y no se declara cobertura de otros idiomas.

## Casos de uso

- Analisis de resenas en marketplaces indonesios: clasificar automaticamente miles de opiniones de productos digitales (apps, suscripciones, software) en positivas, neutras y negativas para alimentar dashboards de satisfaccion. El modelo es adecuado por su tamano ligero y su F1 equilibrado entre clases.
- Monitorizacion de reputacion de marca: procesar menciones y comentarios en redes sociales en indonesio y agregar el sentimiento por producto o campana, usando inferencia por lotes en CPU o GPU de consumo.
- Enrutamiento de tickets de soporte: etiquetar el tono de las solicitudes entrantes para priorizar casos negativos hacia agentes humanos, aprovechando la clase negativa con F1 de 0,8902.
- Filtrado de feedback en pipelines de producto: integrar el modelo como paso de preprocesado que separa comentarios neutros de los polarizados antes de un analisis mas profundo o de un LLM generativo.
- Investigacion de mercado: analizar la percepcion de una categoria de productos digitales comparando la distribucion de sentimiento entre competidores a lo largo del tiempo.
- Clasificacion por lotes en entornos con recursos limitados: al tener 124 millones de parametros y pesos safetensors de 0,5 GB, puede ejecutarse en CPU con throughput razonable para trabajos nocturnos de etiquetado masivo.
- Servicio de inferencia ligero: desplegarse con text-embeddings-inference o como endpoint compatible detras de una API interna para clasificar resenas en tiempo casi real.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de evaluacion (epoca 4, checkpoint final):

| Metrica | Valor |
|---|---|
| Loss | 0,4555 |
| Accuracy | 0,8942 |
| Macro F1 | 0,8864 |
| Weighted F1 | 0,8943 |
| F1 Positif | 0,8992 |
| F1 Netral | 0,8699 |
| F1 Negatif | 0,8902 |

Evolucion por epoca:

| Epoca | Validation loss | Accuracy | Macro F1 | Weighted F1 | F1 Positif | F1 Netral | F1 Negatif |
|---|---|---|---|---|---|---|---|
| 1 | 0,3358 | 0,8898 | 0,8595 | 0,8901 | 0,8955 | 0,7931 | 0,8900 |
| 2 | 0,3852 | 0,8997 | 0,8906 | 0,8998 | 0,9045 | 0,8712 | 0,8961 |
| 3 | 0,3805 | 0,8980 | 0,8901 | 0,8981 | 0,9021 | 0,8731 | 0,8950 |
| 4 | 0,4555 | 0,8942 | 0,8864 | 0,8943 | 0,8992 | 0,8699 | 0,8902 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El model-index del autor esta vacio. La mejor epoca segun macro F1 es la 2 (0,8906), mientras que el checkpoint final (epoca 4) muestra sobreajuste moderado con perdida de validacion creciente.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,5 GB de pesos mas activaciones; en la practica, menos de 2 GB para batch pequeno.
- VRAM estimada en FP16: alrededor de 0,25 GB de pesos; cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos 4 GB, como RTX 3060, RTX 4060, RTX 4090, A10, L4, A100 o H100. El modelo no requiere GPU de datacenter.
- Cabe en GPU de consumo y tambien en CPU: con 124 millones de parametros es viable en portatiles sin GPU para lotes moderados.
- Opciones de despliegue: transformers con pipeline de text-classification, text-embeddings-inference, endpoints compatibles, ONNX Runtime o TorchScript para optimizacion. No se documenta soporte nativo de llama.cpp u Ollama, que estan orientados a modelos generativos.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por el tamano, se espera un throughput alto en GPU y aceptable en CPU, pero no hay cifras confirmadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| indobert-sentiment-produk-digital | 124,4 M | no disponible | Clasificacion de sentimiento (3 clases) en indonesio | MIT | Hugging Face, 0 descargas |
| indobenchmark/indobert-base-p1 | ~124 M | 512 tokens (segun modelo base) | Modelo base BERT en indonesio | no disponible en la informacion | Hugging Face |
| indobert-lite-base-p1 (IndoBenchmark) | ~17 M | 512 tokens | Modelo base ligero en indonesio | no disponible en la informacion | Hugging Face |

El checkpoint aqui descrito se diferencia de su modelo base por la cabeza de clasificacion y el fine-tuning supervisado; frente a variantes lite de IndoBERT ofrece mayor capacidad a costa de mas parametros. No se dispone de datos de benchmarks comparativos con otros clasificadores de sentimiento en indonesio en la informacion proporcionada, por lo que la comparativa de rendimiento se limita a los resultados del propio autor.

## Limitaciones y advertencias

- La model card esta generada automaticamente y el autor no documenta el dataset de entrenamiento, su procedencia, el numero de ejemplos ni el proceso de etiquetado; la reproducibilidad es limitada.
- El modelo declara resultados en un conjunto de evaluacion no descrito, por lo que las metricas no son verificables de forma independiente.
- Sesgos conocidos: no documentados. Al entrenarse sobre datos no especificados, puede heredar sesgos del corpus de resenas y del preentrenamiento de IndoBERT.
- Riesgo de alucinacion: bajo en sentido estricto al ser un clasificador, pero puede asignar etiquetas con alta confianza a textos fuera de dominio (ironia, sarcasmo, jerga, mezcla de idiomas).
- Limitaciones de contexto e idioma: no se confirma la ventana maxima; el modelo base usa 512 tokens y el checkpoint esta orientado al indonesio, sin cobertura declarada de otros idiomas. Textos en castellano o en ingles no estan soportados por diseno.
- Restricciones de licencia: MIT permite uso comercial, modificacion y redistribucion con atribucion; no obstante, el autor no ofrece garantias ni soporte.
- Caveat para produccion: con 0 descargas y 0 likes, el checkpoint no ha sido validado por la comunidad. Se recomienda evaluarlo en un conjunto propio antes de integrarlo en sistemas reales, y considerar la epoca 2 como candidata por su mejor macro F1.
- El sobreajuste observado entre las epocas 2 y 4 (perdida de validacion de 0,3852 a 0,4555) sugiere que el checkpoint final no es el optimo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kazuree/indobert-sentiment-produk-digital
- Modelo base IndoBERT: https://huggingface.co/indobenchmark/indobert-base-p1
- Repositorio de IndoBenchmark: no disponible en la informacion proporcionada
- Paper de IndoBERT: no disponible en la informacion proporcionada
- Demo o espacio asociado: no disponible en la informacion proporcionada
