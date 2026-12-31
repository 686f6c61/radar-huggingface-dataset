# DhruvChotalia/Llama-3.2-3B-FinSight-Sentiment-GGUF

## Resumen

Llama-3.2-3B-FinSight-Sentiment-GGUF es una version cuantizada en formato GGUF (Q4_K_M, 4 bits) del modelo DhruvChotalia/Llama-3.2-3B-FinSight-Sentiment, un ajuste fino de Llama 3.2 3B Instruct especializado en clasificacion de sentimiento financiero. El modelo etiqueta publicaciones cortas de noticias financieras en ingles con una de tres clases: Bearish, Bullish o Neutral. Lo desarrolla el usuario DhruvChotalia y se distribuye bajo licencia llama3.2.

El problema que resuelve es el analisis de sentimiento rapido sobre texto financiero breve (publicaciones de Twitter), un caso de uso comun en pipelines de senales de mercado. Su relevancia practica radica en que la cuantizacion Q4_K_M reduce el peso a 2,02 GB y permite inferencia en CPU con llama.cpp, manteniendo una precision muy cercana a la del adaptador original (91,4% frente a 91,6% de accuracy; 0,892 frente a 0,894 de macro-F1 sobre 2.333 publicaciones de validacion).

El modelo base tiene 3.212.749.888 parametros (aproximadamente 3,2 mil millones) y esta orientado exclusivamente al ingles. No es un modelo de proposito general: es un clasificador de sentimiento de dominio financiero empaquetado sobre un modelo conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B Instruct como base, ajustado para clasificacion) |
| Parametros totales | 3.212.749.888 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (4 bits) en este repositorio |
| Idiomas soportados | en (ingles) |
| Licencia | llama3.2 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Llama 3.2 3B Instruct, un transformer decoder-only de 3,2 mil millones de parametros, y se ha especializado mediante un ajuste fino (adaptador) sobre el dataset zeroshot/twitter-financial-news-sentiment. Segun la model card, el adaptador se entreno sobre un modelo de entrenamiento cuantizado a 4 bits y posteriormente se fusiono con Llama 3.2 3B Instruct; la version final se ha cuantizado a Q4_K_M para su distribucion en GGUF.

La model card reporta que el adaptador ajustado sobre el modelo de entrenamiento de 4 bits alcanza un 91,6% de accuracy y un macro-F1 de 0,894, mientras que este archivo cuantizado obtiene un 91,4% de accuracy y un macro-F1 de 0,892, medidos sobre 2.333 publicaciones reservadas que no aparecen en los datos de entrenamiento, con llama.cpp v1.2.0. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion completa del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Clasificacion de sentimiento financiero en tres clases: Bearish, Bullish y Neutral.
- Procesamiento de publicaciones cortas de noticias financieras en ingles (Twitter).
- Interfaz conversacional heredada de Llama 3.2 3B Instruct (el repositorio incluye la etiqueta conversational).
- Compatible con endpoints (etiqueta endpoints_compatible).
- Capacidad multilingue: limitada al ingles segun los metadatos.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Analisis de sentimiento de tuits financieros en tiempo real: el modelo clasifica cada publicacion como Bearish, Bullish o Neutral con una mediana de 1,7 segundos por publicacion en una CPU de 4 nucleos, lo que permite procesar flujos de noticias en lotes sobre infraestructura sin GPU.
- Senales de mercado para estrategias cuantitativas: las etiquetas generadas pueden alimentar indicadores agregados de sentimiento por ticker o sector, combinados con datos de precio para backtesting.
- Monitorizacion de reputacion de empresas cotizadas: se pueden filtrar menciones en redes sociales y detectar cambios de tono (por ejemplo, incrementos de etiquetas Bearish) como alerta temprana.
- Investigacion academica en finanzas conductuales: el modelo ofrece un etiquetador reproducible y ligero para construir series de sentimiento sobre corpus historicos de noticias financieras.
- Enriquecimiento de datasets para entrenamiento: las etiquetas de sentimiento pueden usarse como caracteristicas adicionales en modelos predictivos de volatilidad o volumen.
- Despliegue en entornos con recursos limitados: al ocupar 2,02 GB en Q4_K_M y ejecutarse con llama.cpp en CPU, es adecuado para prototipos, entornos de desarrollo o servidores sin GPU dedicada.
- Filtrado previo en pipelines de noticias: clasificar rapidamente titulares y publicaciones para priorizar que noticias requieren analisis humano o modelos mayores.

## Benchmarks y rendimiento

| Version | Tamano | Accuracy | Macro-F1 |
|---|---|---|---|
| Fusionado, 16 bits | 6,43 GB | no probado | no probado |
| Adaptador ajustado sobre el modelo de entrenamiento de 4 bits | no disponible | 91,6% | 0,894 |
| Este archivo (GGUF Q4_K_M) | 2,02 GB | 91,4% | 0,892 |

Las metricas se midieron sobre 2.333 publicaciones reservadas que no aparecen en los datos de entrenamiento, con llama.cpp v1.2.0. El tiempo mediano por publicacion en una CPU de 4 nucleos de Kaggle es de 1,7 segundos. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa 2,02 GB en disco; la inferencia puede ejecutarse integramente en CPU con llama.cpp, por lo que no requiere VRAM dedicada.
- GPU recomendadas: no se especifican; al ser un modelo de 3,2 mil millones de parametros cuantizado a 4 bits, cabe en GPUs de consumo como RTX 3060, RTX 4060 o superiores, aunque la model card enfatiza el despliegue en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con al menos 3-4 GB de VRAM libres (no verificado en la informacion disponible).
- Opciones de despliegue: llama.cpp (verificado con la version v1.2.0 segun la model card); el formato GGUF es compatible con otros runners basados en llama.cpp como Ollama o llama-cpp-python, aunque no se confirma explicitamente en la informacion proporcionada.
- Latencia y throughput estimados: mediana de 1,7 segundos por publicacion en una CPU de 4 nucleos (Kaggle). No se dispone de datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-FinSight-Sentiment-GGUF | 3,2 mil millones | no disponible | 91,4% accuracy, 0,892 macro-F1 en sentimiento financiero | llama3.2 | GGUF, 2,02 GB |
| Llama-3.2-3B-Instruct (base) | 3,2 mil millones | no disponible en la informacion proporcionada | no disponible para esta tarea sin ajuste | llama3.2 | safetensors y GGUF en el Hub |
| FinBERT (modelo de sentimiento financiero basado en BERT) | aproximadamente 110 millones | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | disponible en el Hub |

La comparativa se limita a estos datos porque la informacion proporcionada no incluye resultados de modelos alternativos. FinBERT se menciona como referencia de categoria (clasificacion de sentimiento financiero), pero no se dispone de sus metricas en la informacion disponible para una comparacion numerica directa.

## Limitaciones y advertencias

- Entrenado sobre publicaciones cortas de Twitter en ingles; no esta disenado para documentos largos ni para otros dominios.
- Solo soporta ingles; el rendimiento en otros idiomas no esta evaluado.
- Riesgo de alucinacion y de clasificaciones erroneas fuera de la distribucion de los datos de entrenamiento (publicaciones financieras breves de Twitter).
- Las etiquetas de sentimiento no constituyen asesoramiento financiero, segun advierte la model card.
- La cuantizacion Q4_K_M introduce una ligera perdida de rendimiento (91,4% frente a 91,6% de accuracy) respecto al adaptador original.
- Restricciones de licencia: licencia llama3.2, que impone condiciones de uso (incluida la politica de uso aceptable de Llama) que deben revisarse antes de un uso comercial.
- El repositorio no registra descargas ni likes y fue creado recientemente; no hay evidencia de validacion por parte de la comunidad en la informacion disponible.
- La version de 16 bits fusionada figura como "no probada" en la model card, por lo que no hay referencia de rendimiento sin cuantizar.

## Enlaces

- Repositorio Hugging Face (este modelo): https://huggingface.co/DhruvChotalia/Llama-3.2-3B-FinSight-Sentiment-GGUF
- Modelo base (adaptador original): https://huggingface.co/DhruvChotalia/Llama-3.2-3B-FinSight-Sentiment
- Dataset de entrenamiento: https://huggingface.co/datasets/zeroshot/twitter-financial-news-sentiment
- Licencia Llama 3.2: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct/blob/main/LICENSE.txt (referencia de la licencia llama3.2)
