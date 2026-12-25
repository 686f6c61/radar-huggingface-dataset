# massivetexts/ocsai2-31B

## Resumen

Ocsai 2 (Gemma 4 31B) es un modelo de pesos abiertos desarrollado por massivetexts, orientado a una tarea muy concreta: puntuar la originalidad de respuestas a pruebas de creatividad (fundamentalmente la tarea de usos alternativos, Alternate Uses Task) en una escala de 1,0 a 5,0. Se trata de un fine-tuning con LoRA sobre google/gemma-4-31B-it, publicado como modelo fusionado y cuantizado a 8 bits (fp8), con un repositorio de aproximadamente 36,1 GB y 32.682.375.020 parámetros según los metadatos del Hub.

Su relevancia radica en que automatiza una evaluación que tradicionalmente requiere jueces humanos entrenados, y lo hace de forma multilingüe y coherente entre idiomas: las respuestas se traducen automáticamente, se agrupan por idea y cada grupo recibe una única puntuación, de modo que la misma idea obtiene el mismo valor en cualquier idioma. La lectura de la puntuación no se hace por generación, sino por probabilidad logarítmica sobre los 41 candidatos de 1,0 a 5,0.

El modelo está pensado para equipos que ejecutan la evaluación por su cuenta (la plataforma Open Creativity Scoring no lo sirve directamente), y se distribuye bajo licencia Apache 2.0 con soporte de 11 idiomas: inglés, español, francés, alemán, italiano, neerlandés, polaco, ruso, árabe, chino y hebreo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Gemma 4, derivado de google/gemma-4-31B-it mediante fine-tuning con LoRA y posterior fusión |
| Parametros totales | 32.682.375.020 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits fp8 (compressed-tensors); el adaptador LoRA original se publica por separado |
| Idiomas soportados | Inglés, español, francés, alemán, italiano, neerlandés, polaco, ruso, árabe, chino y hebreo |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (compressed-tensors), 36,1 GB en el repositorio; librería transformers |

## Arquitectura y entrenamiento

La base es google/gemma-4-31B-it, un transformer multimodal de 31B de clase (etiquetado como image-text-to-text en el Hub), sobre el que se aplica un ajuste LoRA y se fusionan los pesos. El repositorio publica la versión fusionada cuantizada a fp8. La "Ocsai 2" hace referencia al método de entrenamiento, no a una arquitectura distinta: cada modelo de la familia se nombra por su modelo base.

Los datos de entrenamiento son puntuaciones humanas de originalidad procedentes de estudios previos de pensamiento divergente (Acar et al., 2024; Beaty et al., 2018; Beaty & Silvia, 2012; DiStefano et al., 2024; Dumas et al., 2020; Hass, 2017; Hass et al., 2018; Hofelich Mohr et al., 2016; Patterson et al., 2023; Silvia et al., 2008, 2009, 2017; Yang et al., 2023): 101.063 respuestas únicas en 11 idiomas, cada fuente reescalada a la escala de 1 a 5. El split de entrenamiento contiene 155.612 ejemplos y el de validación 4.744. Solo la Alternate Uses Task es multilingüe; los otros cuatro tipos de tarea son únicamente en inglés. El modelo se entrenó con una única ejecución y una sola semilla.

La innovación principal es la evaluación cross-lingual con agrupación de ideas: las respuestas se traducen automáticamente, las que expresan la misma idea se agrupan entre idiomas y cada grupo recibe una puntuación única, contribuyendo filas en el idioma original y en la traducción. Además, la inferencia evita la generación libre: se puntúan los 41 candidatos numéricos (1,0 a 5,0) por su log-probabilidad y se calcula el weighted@5 (media ponderada por probabilidad de los cinco candidatos más probables), la confianza (masa de probabilidad de esos cinco) y el top-1.

## Capacidades

- Puntuación de originalidad de respuestas creativas en una escala de 1,0 a 5,0, con resolución de décimas.
- Lectura determinista de la puntuación mediante log-probabilidades sobre los 41 candidatos numéricos, con métricas weighted@5, confianza y top-1.
- Evaluación multilingüe coherente entre 11 idiomas gracias a la agrupación de ideas por clusters.
- Acepta subconjuntos arbitrarios de líneas opcionales del prompt (acción, tipo de tarea, ítem, pregunta completa, código de idioma); durante el entrenamiento se eliminaron estas líneas aleatoriamente.
- Interfaz conversacional de dos mensajes (system y user) renderizada con la plantilla de chat del tokenizador con `enable_thinking=False`.
- Servidor HTTP propio con endpoint `POST /score` que devuelve `score_5`, `confidence_5`, `top` y los cinco candidatos.
- Integración con la librería ocsai (`Ocsai2_Prompter`, `Open_Ocsai2_Scorer`) y con vLLM (probado con 0.35.0 y 0.36.0).
- Capacidades generales de Gemma 4 (visión, generación de texto) heredadas del modelo base, aunque el uso previsto y validado es la puntuación de creatividad.

## Casos de uso

- Investigación en psicología de la creatividad: puntuación automática de grandes volúmenes de respuestas a la Alternate Uses Task, sustituyendo o complementando el juicio humano con una escala continua de 1 a 5 y métricas de confianza para filtrar casos dudosos.
- Evaluación de modelos generativos: comparar la originalidad de respuestas producidas por distintos LLM en pruebas divergentes, usando el servidor vLLM para puntuar lotes de miles de respuestas.
- Estudios cross-linguales: evaluar si una misma idea obtiene la misma puntuación en español, inglés o chino, aprovechando la agrupación de clusters por idea del método Ocsai 2.
- Plataformas educativas: corregir automáticamente ejercicios de usos alternativos de objetos (por ejemplo, "ladrillo") en asignaturas de diseño, ingeniería o educación artística, devolviendo puntuación y confianza al estudiante.
- Filtrado de datos sintéticos: descartar respuestas demasiado obvias o repetitivas generadas por modelos durante la creación de datasets, manteniendo solo las que superan un umbral de originalidad.
- Sistemas de investigación con presupuesto ajustado: desplegar en una GPU de 48 GB (L40S o A100 80 GB) un juez reproducible y sin coste por token, frente a las llamadas a API propietarias.
- Reproducción de estudios: replicar experimentos publicados usando el mismo split y la misma metodología de lectura de puntuación (weighted@5), con la ventaja de una licencia Apache 2.0 que permite redistribución.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test de 14.486 respuestas, según la model card (Pearson *r* con valoraciones humanas y RMSE en la escala 1 a 5; una ejecución de entrenamiento, una semilla):

| Métrica | *r* | RMSE |
|---|---:|---:|
| weighted@5 (puntuación reportada) | 0,836 | 0,446 |
| top-1 (puntuación más probable) | 0,814 | 0,483 |
| Referencia: GPT-4.1-mini con Ocsai 2 (weighted@5) | 0,824 | 0,461 |

Desglose por idioma (conjunto de test, *r* y RMSE):

| Idioma | *r* | RMSE | n |
|---|---:|---:|---:|
| Inglés | 0,860 | 0,439 | 5.701 |
| Italiano | 0,73 | 0,52 | 1.229 |
| Hebreo | 0,74 | 0,67 | 123 |
| Español | 0,63 | 0,46 | 91 |
| Árabe | 0,40 | 0,95 | 113 |

El resto de idiomas no aparece detallado en la información disponible. La model card indica que los benchmarks de referencia se midieron con el adaptador LoRA sobre el base en bf16 en transformers; la copia fp8 fusionada puntúa de forma ligeramente distinta fila a fila, sin pérdida medida de correlación con las valoraciones humanas. En pruebas de consistencia del servidor vLLM 0.36.0 sobre 500 filas frente a vLLM 0.35.0 se obtuvo r = 0,9990 y RMSE = 0,031.

## Requisitos de hardware

- VRAM estimada: el repositorio en fp8 ocupa 36,1 GB, por lo que se necesita una GPU de 48 GB o más para servirlo completo sin cuantización adicional.
- GPU recomendadas por el autor: L40S (48 GB), A100 80 GB, H100.
- Cabe en GPU de consumo: no de forma directa con el formato fp8 publicado; requeriría cuantizaciones adicionales no incluidas en el repositorio (no distribuidas oficialmente).
- Opciones de despliegue: vLLM (versiones probadas 0.35.0 y 0.36.0, con torch 2.14.0 y transformers 5.27.1), además del script `scripts/serving/ocsai2_vllm_server.py` del repositorio ocsai; compatible con transformers mediante la librería ocsai. No se menciona soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card solo documenta la consistencia entre versiones de vLLM, no cifras de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ocsai 2 (Gemma 4 31B), este modelo | 32,68B | No disponible | r = 0,836 / RMSE 0,446 (weighted@5) | Apache 2.0 | Pesos abiertos en Hub (fp8) y LoRA separado |
| GPT-4.1-mini con Ocsai 2 | No disponible | No disponible | r = 0,824 / RMSE 0,461 | Propietaria | Vía API |
| Adaptador LoRA sobre Gemma 4 31B en bf16 | 32,68B (base) | No disponible | Referencia de la evaluación del fp8; mismas métricas sin pérdida medida | Apache 2.0 | massivetexts/ocsai2-31B-lora |

No se dispone de datos sobre otros modelos de puntuación de creatividad comparables en la información proporcionada.

## Limitaciones y advertencias

- Idiomas con pocos datos de entrenamiento en el idioma original muestran menor acuerdo: árabe (r = 0,40, RMSE 0,95, n = 113), español (r = 0,63, RMSE 0,46, n = 91), italiano (r = 0,73, RMSE 0,52, n = 1.229) y hebreo (r = 0,74, RMSE 0,67, n = 123). Los tamaños de test en varios de estos idiomas son pequeños y limitan la fiabilidad de las cifras.
- Solo la Alternate Uses Task está disponible en los 11 idiomas; los otros cuatro tipos de tarea son exclusivamente en inglés.
- El modelo está entrenado para una tarea muy acotada: no es un chatbot general. Usarlo fuera de la puntuación de originalidad (o con prompts que no sigan el formato de dos mensajes y `enable_thinking=False`) no está validado.
- La lectura de la puntuación debe hacerse por log-probabilidad sobre los 41 candidatos, no por generación libre; el propio autor advierte que los cinco tokens siguientes más probables no equivalen a las cinco puntuaciones más probables.
- Resultados reportados con una única semilla de entrenamiento; no hay estimaciones de varianza entre ejecuciones.
- La copia fp8 fusionada no es idéntica fila a fila a la evaluación bf16 del LoRA, aunque no se ha medido pérdida de acuerdo con las valoraciones humanas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo hereda sesgos de sus datos de puntuación humana y del modelo base Gemma 4; no se documentan con detalle.
- La plataforma Open Creativity Scoring no sirve este modelo: es responsabilidad del usuario desplegarlo y mantenerlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/massivetexts/ocsai2-31B
- Adaptador LoRA: https://huggingface.co/massivetexts/ocsai2-31B-lora
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Repositorio de código ocsai: https://github.com/massivetexts/ocsai
- Prompter Ocsai 2: https://github.com/massivetexts/ocsai/blob/main/ocsai/prompter/ocsai2_prompter.py
