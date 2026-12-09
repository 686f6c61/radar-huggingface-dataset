# Javier-grau/bert-ner-conll

## Resumen

bert-ner-conll es un modelo de reconocimiento de entidades nombradas (NER) obtenido mediante fine-tuning de google-bert/bert-base-cased sobre el corpus CoNLL-2003 en inglés. Lo publica el usuario Javier-grau como ejercicio de curso del Master en Procesamiento del Lenguaje y Aplicaciones de la IA a la Lingüística de la Universidad de La Rioja. El modelo resuelve la tarea de token classification con esquema BIO y cuatro tipos de entidad: PER (persona), LOC (localización), ORG (organización) y MISC (miscelánea).

Arquitectónicamente es un transformer encoder BERT base, con 107.726.601 parámetros totales y un tamaño de repositorio de 0,4 GB en formato safetensors. No se especifica la longitud máxima de contexto en la información disponible, aunque por herencia de bert-base-cased corresponde a 512 tokens. El modelo se distribuye con licencia Apache 2.0 y es compatible con endpoints de Hugging Face.

Su relevancia es acotada: se trata de un ejercicio docente con 24 descargas y sin likes, y el propio autor advierte que no está pensado para producción. Resulta útil como referencia de un pipeline NER clásico con BERT y como baseline reproducible sobre CoNLL-2003, pero no como componente de un sistema desplegado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT base) |
| Parametros totales | 107.726.601 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (heredada de bert-base-cased: 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (entrenado sobre CoNLL-2003 en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning completo de bert-base-cased, un transformer encoder de 12 capas y 768 dimensiones ocultas, sobre la tarea de token classification. La cabeza de clasificación produce 9 etiquetas BIO: O, B-PER, I-PER, B-ORG, I-ORG, B-LOC, I-LOC, B-MISC e I-MISC. No se emplean técnicas de decodificación especulativa ni atención lineal; es un NER estándar basado en atención completa.

El entrenamiento se realizó sobre CoNLL-2003 en inglés con 14.041 frases de entrenamiento, 3.250 de validación y 3.453 de test. Los hiperparámetros fueron learning rate 2e-05, batch size 8, optimizer AdamW fused con betas (0,9; 0,999) y epsilon 1e-08, scheduler lineal, 3 épocas y semilla 42. No se menciona RLHF, DPO ni ningún proceso de alineación; es un ajuste supervisado puro sobre datos etiquetados. El conjunto de test se evaluó una única vez al final del entrenamiento para evitar fuga de información.

## Capacidades

- Reconocimiento de entidades nombradas en inglés con cuatro categorías: PER, LOC, ORG y MISC.
- Etiquetado token a token con esquema BIO, agregable a entidades completas mediante `aggregation_strategy="simple"`.
- Detección razonable de nombres propios en español inmersos en texto inglés (por ejemplo, Mercadona o Zaragoza), aunque puede arrastrar el artículo español dentro de la entidad.
- No soporta tool calling ni function calling.
- No incorpora modo de razonamiento explícito ni capacidades de agente multi-paso.
- No tiene capacidades de visión, audio ni generación de texto libre.
- Multilingüismo limitado: el entrenamiento es monolingüe en inglés y no se declaran otros idiomas soportados.

## Casos de uso

- Extracción de entidades en pipelines de NLP académicos: sirve como baseline reproducible sobre CoNLL-2003 para comparar con modelos posteriores, dado que el autor publica métricas de validación y test detalladas.
- Etiquetado de noticias en inglés para análisis de medios: permite extraer personas, organizaciones y localizaciones de textos periodísticos en inglés con un F1 global de 0,899 en test, adecuado para tareas exploratorias.
- Docencia y ejercicios de fine-tuning: el modelo documenta hiperparámetros, curvas de entrenamiento y versiones de framework, lo que lo convierte en un ejemplo didáctico completo de un pipeline de token classification con Hugging Face Transformers.
- Prototipado rápido de NER en inglés: con la pipeline de token-classification se puede integrar en un script de pocas líneas para validar una idea antes de invertir en un modelo mayor.
- Anonimización preliminar de textos en inglés: la mayor recall que precision implica que tiende a sobreretiquetar, lo que en un contexto de privacidad es preferible a dejar entidades sin detectar, siempre con revisión humana.
- Análisis de entidades en corpus históricos de Reuters de los años 90: es el dominio y periodo de entrenamiento, por lo que es donde el modelo rinde mejor y donde tiene sentido usarlo sobre datos de esa época.

## Benchmarks y rendimiento

El autor declara métricas sobre validación y test de CoNLL-2003. El model-index oficial no incluye resultados (`results: []`), por lo que se reproducen los datos de la model card.

Validación (época 3):

| Metrica | Valor |
|---|---|
| Precision | 0,9401 |
| Recall | 0,9527 |
| F1 | 0,9463 |
| Accuracy | 0,9871 |

Test (evaluado una vez tras el entrenamiento):

| Entidad | Precision | Recall | F1 | Support |
|---|---|---|---|---|
| PER | 0,954 | 0,949 | 0,952 | 1617 |
| LOC | 0,915 | 0,926 | 0,920 | 1668 |
| ORG | 0,857 | 0,908 | 0,882 | 1661 |
| MISC | 0,733 | 0,816 | 0,772 | 702 |
| Global | 0,884 | 0,914 | 0,899 | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,43 GB solo para pesos (107,7 M de parámetros), más activaciones y overhead; en la práctica cabe holgadamente en cualquier GPU consumer.
- VRAM estimada en fp16 o bf16: alrededor de 0,22 GB para pesos, más overhead.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM, incluidas RTX 3060, RTX 4060, RTX 4090, A100 o H100; también funciona en CPU para volúmenes moderados.
- Cabe en GPU consumer sin problema; incluso en iGPU o CPU puede ejecutarse con latencias aceptables para lotes pequeños.
- Opciones de despliegue: Hugging Face Transformers (pipeline de token-classification), Hugging Face Inference Endpoints (el modelo es endpoints_compatible), y en general cualquier runtime compatible con safetensors y BERT. No se declara soporte explícito para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 CoNLL-2003 (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Javier-grau/bert-ner-conll | 107,7 M | no disponible (heredado 512) | 0,899 global | Apache 2.0 | Hugging Face |
| dslim/bert-base-NER | no disponible en la informacion | no disponible | no disponible | no disponible | Hugging Face |
| google-bert/bert-base-cased (base sin fine-tuning NER) | 108 M aprox. | 512 | no aplica (no entrenado para NER) | Apache 2.0 | Hugging Face |

No se dispone de datos verificados de benchmarks de los modelos alternativos en la información proporcionada, por lo que la comparación cuantitativa de rendimiento queda como no disponible.

## Limitaciones y advertencias

- El propio autor indica que es un ejercicio de aprendizaje y no está destinado a uso en producción.
- Dominio y periodo restringidos: entrenado sobre noticias Reuters en inglés de los años 90; el F1 de test (0,899) es inferior al de validación (0,946) porque las noticias de test son posteriores e incluyen entidades nuevas.
- MISC es la categoría más débil (F1 0,772) por agrupar entidades heterogéneas y con menos ejemplos.
- La recall supera a la precision, por lo que el modelo tiende a sobreretiquetar en lugar de omitir entidades.
- Problemas de fronteras de entidad: sin separador explícito puede fusionar nombres adyacentes; por ejemplo, "a Madrid Barcelona match" se etiqueta como una única ORG con score 0,998, mientras que "a Madrid vs Barcelona match" se separa correctamente.
- En texto inglés con nombres españoles, puede incluir el artículo español dentro de la entidad ("el Prado" como LOC).
- Una confianza alta no garantiza una predicción correcta.
- Licencia Apache 2.0 permite uso comercial, pero las limitaciones de dominio y calidad desaconsejan su uso en producción sin validación específica.
- No se declaran idiomas soportados más allá del inglés; el uso en castellano no está respaldado por el entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Javier-grau/bert-ner-conll
- Modelo base: https://huggingface.co/bert-base-cased
- Dataset CoNLL-2003: https://huggingface.co/datasets/eriktks/conll2003
