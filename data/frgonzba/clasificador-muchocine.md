# frgonzba/clasificador-muchocine

## Resumen

clasificador-muchocine es un modelo de clasificación de texto en castellano desarrollado por el usuario frgonzba (frgonzba) y publicado en Hugging Face. Se trata de un ajuste fino (fine-tuning) del modelo ELECTRA en castellano mrm8488/electricidad-base-discriminator sobre el conjunto de datos rubrix/frases_muchocine, compuesto por 69.732 resenas de cine en castellano. El modelo resuelve una tarea de análisis de sentimiento y clasificación multiclase: asigna a cada resena una de cinco etiquetas correspondientes a la puntuacion en estrellas (de 1 a 5). Con 109.854.725 parametros, es un modelo de escala base adecuado para despliegues ligeros.

El modelo nace como parte de una practica academica de posgrado en aprendizaje automatico, no como un producto comercial ni como un modelo de proposito general. Su relevancia es limitada pero concreta: ofrece una referencia funcional para clasificacion de sentimiento en castellano con etiquetas ordinales (estrellas), un caso de uso frecuente en analisis de opiniones y en el sector de recomendacion de contenido. Su arquitectura ELECTRA base y su tamano contenido lo hacen viable en hardware modesto.

La informacion disponible sobre el modelo es escasa: la model card no declara licencia, no especifica idiomas soportados de forma explicita (aunque el dataset y el modelo base son en castellano) y no incluye resultados de benchmarks en el model-index. La evaluacion declarada por el autor alcanza una exactitud del 99,85 % sobre el conjunto de evaluacion, aunque el propio autor advierte de posibles fugas de datos entre entrenamiento y evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ELECTRA base (transformer encoder, discriminador) |
| Parametros totales | 109.854.725 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base ELECTRA; tipicamente 512 tokens, no confirmado) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizaciones) |
| Idiomas soportados | castellano (declarado en la model card como `es`; no se documentan otros idiomas) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de mrm8488/electricidad-base-discriminator, un transformer encoder de tipo ELECTRA en castellano. ELECTRA entrena un discriminador que distingue tokens originales de tokens sustituidos por un generador, lo que aporta eficiencia de entrenamiento frente a los esquemas de enmascaramiento clasicos. Sobre esta base se anade una cabeza de clasificacion de secuencias con cinco etiquetas de salida. El modelo resultante es denso, con 109.854.725 parametros, y no incorpora innovaciones adicionales como atencion lineal, decodificacion especulativa ni mecanismos de mezcla de expertos.

El entrenamiento se realizo con la libreria Hugging Face Transformers en Google Colab durante tres epocas, con tasa de aprendizaje 5e-05, optimizador AdamW fused, programador lineal, semilla 42 y tamano de lote de 64 tanto en entrenamiento como en evaluacion. El conjunto de datos rubrix/frases_muchocine contiene 69.732 ejemplos de resenas de cine en castellano; se uso la columna review_summary como entrada y star_rating como etiqueta. La division inicial fue de 52.299 ejemplos de entrenamiento y 17.433 de prueba, y el subconjunto de entrenamiento se dividio a su vez en 41.839 ejemplos de entrenamiento y 10.460 de evaluacion. Los textos se tokenizaron con truncamiento y relleno dinamico. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion adicionales.

## Capacidades

- Clasificacion de texto multiclase: asigna a una resena de cine en castellano una de cinco etiquetas ordinales (LABEL_0 = 1 estrella, LABEL_1 = 2 estrellas, LABEL_2 = 3 estrellas, LABEL_3 = 4 estrellas, LABEL_4 = 5 estrellas).
- Analisis de sentimiento e intensidad: la etiqueta refleja no solo la polaridad sino el grado de valoracion.
- Generacion de texto: no. Es un modelo encoder de clasificacion, no genera texto.
- Razonamiento y matematicas: no disponible; no es una capacidad del modelo.
- Codigo: no disponible; no es una capacidad del modelo.
- Vision: no.
- Tool calling / function calling: no.
- Soporte de agentes y razonamiento multi-paso: no.
- Capacidades multilingues: limitadas al castellano segun la model card; no se documentan otros idiomas.
- Capacidades especiales: ninguna declarada (sin modo de razonamiento, sin vision, sin audio).

## Casos de uso

- Analisis de opiniones de cine en castellano: el modelo clasifica resenas en una escala de 1 a 5 estrellas, lo que permite agregar la valoracion de un catalogo de peliculas a partir de resenas textuales y construir indicadores de satisfaccion.
- Moderacion y priorizacion de resenas: en una plataforma de resenas, el modelo puede etiquetar automaticamente la intensidad de la valoracion para priorizar la revision humana de las mas negativas (1-2 estrellas).
- Enriquecimiento de datasets de opinion: sirve para etiquetar grandes volumenes de resenas sin puntuacion explicita, generando etiquetas de sentimiento ordinal que alimenten sistemas de recomendacion.
- Filtrado de resenas en pipelines de datos: integrado en un pipeline de Transformers, permite descartar o agrupar resenas por valoracion antes de un analisis posterior, con bajo coste computacional por su tamano base.
- Referencia academica y docente: por su origen como practica de posgrado, es util como ejemplo reproducible de fine-tuning de ELECTRA para clasificacion multiclase en castellano.
- Prototipado rapido en entornos con GPU de consumo: al ser un modelo de 110 millones de parametros, puede desplegarse en una unica GPU consumer para pruebas de concepto de analisis de sentimiento por estrellas.
- Analisis de opinion en dominios adyacentes: con cautela y validacion previa, puede probarse en resenas de productos o servicios en castellano, aunque el autor advierte que la generalizacion a otros dominios requiere evaluacion adicional.

## Benchmarks y rendimiento

El model-index oficial no contiene resultados (`results: []`). Los unicos datos de rendimiento disponibles son los declarados por el autor en la model card durante el entrenamiento y la evaluacion:

| Metrica | Valor |
|---|---|
| Exactitud en evaluacion (epoca 3) | 0,9985 (99,85 %) |
| Perdida en evaluacion (epoca 3) | 0,0125 |
| Exactitud en validacion (epoca 1) | 0,9818 |
| Exactitud en validacion (epoca 2) | 0,9925 |
| Perdida en validacion (epoca 1) | 0,0729 |
| Perdida en validacion (epoca 2) | 0,0329 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor advierte que el procedimiento de division del dataset podria permitir que resumenes identicos aparezcan en entrenamiento y evaluacion, lo que podria inflar los resultados.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-0,5 GB en precision FP32 para los pesos (109,8 M de parametros), y en torno a 0,2-0,3 GB en FP16. El consumo real depende del tamano de lote y de la longitud de secuencia.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; una NVIDIA T4, RTX 3060, RTX 4090 o A100 funcionan sin problema. El modelo es muy ligero.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (GTX 1650 en adelante) e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: transformers (pipeline de text-classification), Text Generation Inference no aplica (es encoder), vLLM no aplica de forma nativa para clasificacion, llama.cpp/Ollama no disponibles al no haber pesos GGUF. Despliegue recomendado: transformers con PyTorch, o exportacion a ONNX para inferencia en CPU.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera latencia de milisegundos por lote en GPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| clasificador-muchocine | 109,8 M | no disponible | Clasificacion de sentimiento por estrellas (castellano) | no disponible | Hugging Face |
| mrm8488/electricidad-base-discriminator | ~110 M (base) | no disponible | Modelo base ELECTRA castellano | no disponible en la informacion | Hugging Face |
| BETO (dccuchile/bert-base-spanish-wwm-cased) | ~110 M | 512 tokens (BERT base) | Modelo base BERT castellano | no disponible en la informacion | Hugging Face |

La comparativa se limita a modelos base de la misma familia y tamano, ya que no se dispone de datos de rendimiento de clasificadores equivalentes de sentimiento por estrellas en castellano en la informacion proporcionada. No se dispone de resultados de benchmarks comparativos.

## Limitaciones y advertencias

- El modelo se desarrollo como practica academica de posgrado; no esta pensado para produccion sin validacion adicional.
- El autor advierte que la generalizacion a resenas no vistas y a otros dominios requiere evaluacion adicional.
- Posible fuga de datos: el procedimiento de division del dataset podria permitir que resumenes identicos aparezcan en entrenamiento y evaluacion, lo que podria inflar la exactitud del 99,85 %.
- Las puntuaciones de confianza altas no garantizan predicciones correctas; en las cinco pruebas realizadas tras el entrenamiento, cuatro coincidieron con la valoracion esperada y una asigno 4 estrellas en lugar de 5.
- Dominio restringido: entrenado sobre resumenes de resenas de cine en castellano; su uso en otros dominios o idiomas no esta validado.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es necesario contactar con el autor antes de un uso comercial.
- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no aplica de forma directa al ser un modelo de clasificacion, pero puede producir etiquetas erroneas con alta confianza.
- Idiomas: solo castellano declarado; no se documenta soporte multilingue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/frgonzba/clasificador-muchocine
- Modelo base: https://huggingface.co/mrm8488/electricidad-base-discriminator
- Dataset de entrenamiento: https://huggingface.co/datasets/rubrix/frases_muchocine
