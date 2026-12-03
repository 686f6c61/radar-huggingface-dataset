# mradermacher/MAI-Gym-9B-i1-GGUF

## Resumen

MAI-Gym-9B-i1-GGUF es una recopilación de cuantizaciones GGUF del modelo base Tongyi-MAI/MAI-Gym-9B, publicada por el usuario mradermacher. El modelo original lo desarrolla el equipo Tongyi-MAI (Alibaba) y contiene 8.953.803.264 parámetros (aproximadamente 9.000 millones), lo que lo sitúa en la franja de modelos de tamaño medio aptos para inferencia en hardware de consumo. Esta versión concreta emplea cuantización con imatrix (importancia de matriz) para preservar mejor la calidad en cada nivel de compresión.

El problema que resuelve esta publicación es práctico: ofrecer el modelo en formato GGUF listo para llama.cpp y derivados (Ollama, LM Studio, etc.), con una batería amplia de niveles de cuantización que van desde IQ1_S (2,8 GB) hasta Q6_K (7,5 GB). Según la model card, se trata además de un modelo de visión, por lo que los ficheros mmproj necesarios se distribuyen por separado en el repositorio estático del mismo autor.

La relevancia actual radica en la posibilidad de ejecutar un modelo de 9.000 millones de parámetros con capacidades conversacionales y, presumiblemente, multimodales, en GPUs de consumo con cuantizaciones de 4-5 bits que ocupan entre 5 y 6 GB. La licencia Apache 2.0 facilita su uso comercial sin las restricciones habituales de otros modelos abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-IQ4_NL, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con fichero imatrix para generar cuantizaciones propias) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base Tongyi-MAI/MAI-Gym-9B en la información proporcionada. Se sabe que el modelo original es de tipo transformer (etiqueta `transformers` en Hugging Face) y que es un modelo de visión, ya que la model card del cuantizador indica explícitamente "This is a vision model" y remite a los ficheros mmproj del repositorio estático. No constan datos sobre número de tokens de entrenamiento, composición del dataset, ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica de esta publicación concreta es el uso de cuantización con imatrix (importancia de matriz), que asigna precisión de forma no uniforme según la relevancia de cada tensor, mejorando la calidad respecto a cuantizaciones estáticas de tamaño similar. El autor indica que las cuantizaciones IQ suelen ser preferibles a las no IQ de tamaño parecido. El repositorio incluye también el fichero imatrix (0,1 GB) para que terceros puedan generar sus propias cuantizaciones.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational` en Hugging Face).
- Capacidades de visión: la model card clasifica el modelo como modelo de visión, con ficheros mmproj distribuidos aparte.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Idiomas: inglés (único idioma declarado).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Asistente conversacional local en inglés: con cuantizaciones Q4_K_M (5,7 GB) el modelo cabe en GPUs de consumo de 8 GB y puede gestionar conversaciones multi-turno sin conexión a la nube, útil para prototipos y demos privadas.
- Procesamiento de imágenes en local: al ser un modelo de visión, puede emplearse para tareas de descripción o análisis de imágenes usando los ficheros mmproj del repositorio estático, combinados con el GGUF cuantizado.
- Despliegue en entornos con recursos limitados: las cuantizaciones IQ2 e IQ3 (3-5 GB) permiten ejecutar el modelo en portátiles con GPU integrada o en CPU, a costa de cierta pérdida de calidad.
- Evaluación de modelos antes de adoptar el original: las cuantizaciones i1 permiten probar el comportamiento del modelo base Tongyi-MAI/MAI-Gym-9B con un coste de almacenamiento y memoria mucho menor que los pesos completos.
- Integración en pipelines de generación de cuantizaciones propias: el fichero imatrix incluido permite a equipos con infraestructura propia generar variantes adaptadas a sus requisitos de tamaño y calidad.
- Aplicaciones de investigación en visión-lenguaje: el modelo, con licencia Apache 2.0, puede servir de base para experimentos académicos que requieran un modelo multimodal de tamaño medio ejecutable en hardware asequible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización (tamaño del fichero GGUF):
  - IQ1_S: 2,8 GB; IQ2_M: 3,7 GB; IQ3_M: 4,5 GB; IQ4_XS: 5,3 GB; Q4_K_M: 5,7 GB; Q5_K_M: 6,6 GB; Q6_K: 7,5 GB.
- GPU recomendadas: no disponibles de forma explícita; por tamaño, una RTX 3060 de 12 GB o una RTX 4070 de 12 GB cubren con holgura las cuantizaciones Q4 y Q5; una RTX 4090 o A100 permiten ejecutar Q6_K e incluso los pesos sin cuantizar con margen.
- ¿Cabe en GPU de consumo? Sí: las cuantizaciones IQ3 y Q4 caben en GPUs de 6-8 GB; Q5 y Q6 requieren 8-12 GB.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio, koboldcpp) por el formato GGUF; el modelo base es compatible con transformers. No se confirma soporte de vLLM o TGI para esta versión GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones completas de modelos comparables en la información proporcionada. A continuación se incluye una comparación estructural limitada a los datos disponibles:

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| MAI-Gym-9B-i1-GGUF (este) | 8,95B | no disponible | Apache 2.0 | GGUF | Hugging Face |
| Tongyi-MAI/MAI-Gym-9B (base) | 8,95B | no disponible | Apache 2.0 | safetensors (presumible) | Hugging Face |
| Alternativas de ~9B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la información proporcionada modelos comparables con datos verificables de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Solo se declara soporte de inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Las cuantizaciones de baja precisión (IQ1, IQ2 y Q2_K) degradan notablemente la calidad; el propio autor las etiqueta como "for the desperate" o "very low quality".
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de fiabilidad en la información disponible.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Limitaciones de contexto: no se ha publicado la longitud de contexto del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base original y de los ficheros mmproj en el repositorio estático.
- Al ser una cuantización de terceros, no está respaldada oficialmente por el equipo Tongyi-MAI; para producción crítica se recomienda validar contra los pesos originales.
- El repositorio ocupa 110,2 GB en total por acumular todos los niveles de cuantización; descargar solo los ficheros necesarios.

## Enlaces

- Repositorio de cuantizaciones i1: https://huggingface.co/mradermacher/MAI-Gym-9B-i1-GGUF
- Repositorio de cuantizaciones estáticas (incluye mmproj): https://huggingface.co/mradermacher/MAI-Gym-9B-GGUF
- Modelo base: https://huggingface.co/Tongyi-MAI/MAI-Gym-9B
- Página de conveniencia del autor: https://hf.tst.eu/model#MAI-Gym-9B-i1-GGUF
- Peticiones de cuantización del autor: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
