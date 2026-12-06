# apus-ailab/APUS-OpenJev-v1

## Resumen

APUS OpenJev v1 es un modelo de decisión (decision model) desarrollado por APUS AI Lab, orientado a agentes de navegador y flujos de trabajo empresariales. Dado un contexto y un conjunto de acciones candidatas, el modelo devuelve una elección puntuada que la aplicación puede ejecutar directamente, evitando la generación token a token de una respuesta estructurada en tareas de elección acotada. La familia se comercializa bajo el nombre APUS Reflex y se distribuye en tres variantes (4B, 9B y 35B-A3B) con una interfaz de decisión común, todas derivadas de la familia Qwen3.5.

La innovación principal es la profundidad de cómputo seleccionable: la aplicación elige `effort="low"` o `effort="high"`, y la ruta baja combina una salida temprana entrenada con una proyección de salida consciente de candidatos que solo puntúa las etiquetas proporcionadas. El modelo se entrenó conjuntamente en ambas profundidades, de modo que la ruta corta aprende de las decisiones de referencia y recibe una señal de distribución de la ruta completa. Los idiomas declarados son inglés y chino.

El modelo es relevante para quien construye agentes que deben elegir entre acciones discretas (hacer clic, rellenar un campo, seleccionar una ruta de negocio) con latencia baja y coste de cómputo ajustable. En el panel congelado de 80 preguntas del autor, la variante 35B-A3B alcanza un 88,75% de acierto y la 9B un 85,0%, frente al 82,5% de la API Jev de referencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con profundidad de ejecución seleccionable (dynamic depth) y proyección de salida consciente de candidatos; derivada de Qwen3.5 |
| Parámetros totales | 4B, 9B y 35B-A3B según variante |
| Parámetros activos | 35B-A3B: no disponible el desglose exacto; el sufijo A3B indica aproximadamente 3B activos |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (los pesos publicados se describen como BF16 fusionado en la evaluación del 35B-A3B) |
| Idiomas soportados | en, zh |
| Licencia | no disponible en la información proporcionada; la model card indica MIT para las contribuciones originales |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5 (4B, 9B y 35B-A3B como modelos base) y añade dos mecanismos propios. El primero es la profundidad de ejecución seleccionable: existe una salida temprana entrenada que permite resolver la decisión con menos capas ejecutadas cuando se solicita `effort="low"`. El segundo es la proyección de salida consciente de candidatos, que calcula puntuaciones únicamente para las etiquetas candidatas suministradas en cabeceras de salida soportadas, reduciendo el trabajo innecesario de la cabeza de salida sin abandonar el espacio de salida lingüístico compartido del modelo.

El post-entrenamiento es conjunto entre profundidades: ambas rutas aprenden de decisiones de referencia y la ruta completa aporta una señal de aprendizaje a nivel de distribución para la ruta corta, de forma que las decisiones tempranas son útiles y no dependen de una representación intermedia sin entrenar. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO. La inferencia está orientada a la decisión: el runtime puntúa etiquetas candidatas y las mapea de vuelta a acciones de la aplicación, en lugar de generar una respuesta estructurada token a token.

## Capacidades

- Selección puntuada entre acciones candidatas definidas en lenguaje natural, con mapeo de vuelta a acciones de aplicación.
- Profundidad de cómputo seleccionable (`effort="low"` / `effort="high"`) para equilibrar coste y calidad de decisión.
- Manejo de espacios de decisión cambiantes sin un clasificador separado por categoría de negocio, gracias a definiciones de tarea en lenguaje natural.
- Salida estructurada orientada a decisión, sin generación token a token en tareas de elección acotada.
- Soporte multilingüe limitado a inglés y chino.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con la librería transformers.
- No se documentan capacidades de visión, audio, tool calling ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Agentes de navegador: el modelo recibe el estado de la página y las acciones candidatas (clic, relleno de campo, navegación) y devuelve la acción puntuada a ejecutar, con la ruta `effort="low"` para pasos rutinarios y `effort="high"` para decisiones ambiguas.
- Enrutamiento de tickets de soporte: dado el texto del ticket y un conjunto de colas o categorías candidatas, el modelo puntúa cada una y la aplicación deriva el ticket, sin necesidad de un clasificador entrenado por categoría.
- Automatización de flujos de negocio con decisiones discretas (aprobación, escalado, asignación de prioridad): la interfaz de decisión común entre las variantes 4B, 9B y 35B-A3B permite empezar con el modelo pequeño y escalar sin cambiar la integración.
- Selección de siguiente paso en pipelines de agentes multi-paso: el modelo elige entre herramientas o rutas candidatas definidas en lenguaje natural, y la latencia baja de la ruta optimizada (mediana de 25,58 ms HTTP en el servicio 9B según el autor) lo hace apto para bucles interactivos.
- Servicio de decisión de baja latencia: el runtime standalone permite desplegar la variante 9B como servicio HTTP que puntúa candidatos y devuelve la elección, adecuado para integraciones síncronas en aplicaciones web.
- Evaluación y regresión de agentes: el panel congelado de 80 preguntas y el conjunto de evaluación público permiten medir cambios de política o de prompt contra referencias fijas antes de desplegar.

## Benchmarks y rendimiento

Panel congelado de 80 preguntas del autor (mismas identidades de pregunta y etiquetas de referencia):

| Modelo | Correctas / total | Precisión |
|---|---:|---:|
| APUS Reflex 35B-A3B (checkpoint-5949, BF16 fusionado, 40 capas) | 71 / 80 | 88,75% |
| APUS Reflex 9B (checkpoint-3000) | 68 / 80 | 85,00% |
| APUS Reflex 4B | 66 / 80 | 82,50% |
| Jev API | 66 / 80 | 82,50% |
| Laya (configuración tipada, entrada completa) | 55 / 80 | 68,75% |

Panel ampliado de 1.000 preguntas (decisiones válidas y correctas sobre el total; ejecuciones históricas del checkpoint-5949 base más adaptador a profundidad completa):

| Modelo | Precisión |
|---|---:|
| APUS 35B-A3B | 82,20% |
| APUS 9B | 81,10% |
| APUS 4B | 80,50% |
| Jev API | 77,00% (972 resultados válidos; 28 no disponibles en el denominador) |
| Laya (entrada completa tipada) | 50,50% |

El autor advierte que las diferencias del panel de 80 preguntas no establecen superioridad amplia ni estadísticamente significativa, y que el gráfico de 1.000 preguntas no constituye una validación de 1.000 preguntas de las versiones fusionadas publicadas. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa por tamaño en BF16, la variante 4B requiere aproximadamente 8 GB de pesos, la 9B unos 18 GB y la 35B-A3B unos 70 GB, a los que hay que sumar overhead de runtime y contexto.
- GPU recomendadas: no especificadas por el autor. Por tamaño, la 4B es apta para GPU de consumo con 12-16 GB, la 9B para 24 GB (RTX 4090) en BF16 o menos con cuantización, y la 35B-A3B requiere GPU de datacenter (A100 80 GB, H100) en BF16.
- Cabe en GPU de consumo: la 4B sí; la 9B en RTX 4090 en BF16 ajustada o con cuantización; la 35B-A3B no en BF16.
- Opciones de despliegue: transformers (librería declarada), runtime standalone incluido por el autor para la variante 35B-A3B y servicio de decisión HTTP optimizado para la 9B. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia: mediana de 25,58 ms HTTP en el servicio de decisión 9B optimizado (checkpoint-5949) según el autor. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión panel 80 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| APUS Reflex 35B-A3B | 35B (A3B) | no disponible | 88,75% | no disponible (MIT para contribuciones originales) | Hugging Face |
| APUS Reflex 9B | 9B | no disponible | 85,00% | no disponible (MIT para contribuciones originales) | Hugging Face |
| APUS Reflex 4B | 4B | no disponible | 82,50% | no disponible (MIT para contribuciones originales) | Hugging Face |
| Jev API | no disponible | no disponible | 82,50% | API propietaria | API |
| Laya | no disponible | no disponible | 68,75% | no disponible | no disponible |

No se dispone de datos de benchmarks estándar ni de comparación con modelos de decisión de otros proveedores en la información proporcionada.

## Limitaciones y advertencias

- El modelo está diseñado para elección entre candidatos acotados; no se documenta como generador de texto general ni como modelo conversacional.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está evaluado.
- Las métricas publicadas proceden de paneles del propio autor (80 y 1.000 preguntas) y el autor reconoce que no establecen superioridad estadísticamente significativa.
- El gráfico de 1.000 preguntas usa ejecuciones históricas del checkpoint-5949 con adaptador, no las versiones fusionadas publicadas.
- Las probabilidades de candidatos del runtime standalone no son numéricamente equivalentes a las del adaptador original.
- La licencia no está indicada en la información disponible; la model card menciona MIT solo para las contribuciones originales, por lo que deben revisarse los términos del modelo base Qwen3.5 antes de uso comercial.
- Riesgo de alucinación y sesgos: no documentados por el autor; al tratarse de un modelo de decisión, los errores se manifiestan como elecciones incorrectas entre candidatos.
- Los identificadores históricos de pesos, scripts y alias de servicio se mantienen por compatibilidad y no indican versiones distintas del modelo.
- No se documentan requisitos de contexto máximo ni comportamiento con entradas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/apus-ailab/APUS-OpenJev-v1
- Organización APUS AI Lab en Hugging Face: https://huggingface.co/apus-ailab
- Web oficial: https://www.apusai.com
- GitHub de APUS AI Lab: https://github.com/APUS-AI-Lab
- Informe técnico: https://huggingface.co/apus-ailab/APUS-Reflex/blob/main/TECHNICAL_REPORT.md
- Guía de arquitectura: https://huggingface.co/apus-ailab/APUS-Reflex/blob/main/ARCHITECTURE.md
- Licencia: https://huggingface.co/apus-ailab/APUS-Reflex/blob/main/LICENSE
- Conjunto de evaluación: https://huggingface.co/datasets/apus-ailab/APUS-OpenJev-Eval-Frozen80
- Variante 35B-A3B: https://huggingface.co/apus-ailab/APUS-Reflex-35B-A3B
- Variante 9B: https://huggingface.co/apus-ailab/APUS-Reflex-9B
- Variante 4B: https://huggingface.co/apus-ailab/APUS-Reflex-4B
- Evidencia de evaluación 35B: https://huggingface.co/apus-ailab/APUS-Reflex-35B-A3B/blob/main/evaluation/standalone-frozen80.json
- Detalles del runtime: https://huggingface.co/apus-ailab/APUS-Reflex-35B-A3B/blob/main/RUNTIME.md
