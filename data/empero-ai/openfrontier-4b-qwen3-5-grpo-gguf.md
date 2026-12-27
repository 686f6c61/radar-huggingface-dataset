# empero-ai/OpenFrontier-4B-Qwen3.5-GRPO-GGUF

## Resumen

OpenFrontier-4B-Qwen3.5-GRPO-GGUF es la version cuantizada en formato GGUF de OpenFrontier-4B-Qwen3.5-GRPO, un modelo de lenguaje de 4,2 mil millones de parametros desarrollado por Empero a partir de Qwen3.5-4B. El modelo parte de la variante abliterated de huihui-ai (con los mecanismos de rechazo eliminados) y ha sido entrenado con SFT, DPO y GRPO offline sobre el dataset OpenFrontier-10K, con el objetivo de medir el efecto real de un dataset viral sobre el rendimiento de un modelo.

Esta publicacion concreta contiene unicamente los ficheros cuantizados para llama.cpp y runtimes compatibles (Ollama, LM Studio), con cuatro variantes disponibles: Q4_K_M, Q8_0, BF16 y Q2_K. El modelo es de tipo texto y su idioma declarado es el ingles. Su relevancia reside en dos factores: por un lado, sirve como referencia practica de cuantizacion reproducible con mediciones de perplejidad; por otro, documenta de forma transparente una degradacion sustancial en matematicas respecto al modelo original, un dato poco habitual en las fichas tecnicas.

La licencia es la Empero Research License v1.0, restringida a investigacion no comercial, lo que limita su uso en produccion sin un acuerdo adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.5-4B; detalles internos no disponibles) |
| Parametros totales | 4.205.751.296 (4,2 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de uso emplea `-c 16384`) |
| Tipos de cuantizacion | Q4_K_M, Q8_0, BF16, Q2_K |
| Idiomas soportados | en (ingles) |
| Licencia | empero-research-license-1.0 (solo investigacion no comercial) |
| Formato de pesos | GGUF (texto unicamente; el proyector de vision no esta incluido) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-4B, un transformer decoder-only de 4,2 mil millones de parametros, y se construye sobre la variante abliterated de huihui-ai, que elimina las capacidades de rechazo del modelo original. Empero aplico un pipeline de ajuste en tres fases: SFT, DPO y GRPO offline, entrenando sobre el dataset OpenFrontier-10K (aimar00/OpenFrontier-10K). No se especifica el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas adicionales de RLHF.

La innovacion metodologica principal no es arquitectonica, sino experimental: el proyecto busca determinar, de forma medible, que efecto produce un dataset de liberacion viral sobre el rendimiento de un modelo. Los ficheros Q4_K_M y Q2_K se generaron con una matriz de importancia (imatrix) construida a partir de texto de Wikipedia y ejemplos del dataset. La model card indica que las respuestas se abren con etiquetas think, y recomienda ajustes de muestreo especificos (temperatura 0,6, top-p 0,95, top-k 50) que, segun sus mediciones, evitan una caida de rendimiento respecto a los ajustes recomendados para el Qwen original.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento con modo de pensamiento: cada respuesta incluye un bloque delimitado por etiquetas think que debe eliminarse ante usuarios finales.
- Ajuste con GRPO offline orientado a tareas de razonamiento.
- Soporte de chat template embebido en el fichero GGUF.
- Compatibilidad con llama.cpp `--jinja`, Ollama y LM Studio.
- Multiplataforma de cuantizacion con imatrix para memoria limitada.
- No incluye capacidades de vision en estos ficheros: la entrada de imagen requiere el proyector `mmproj-model-f16.gguf` del repositorio original, combinacion que el autor no ha probado.
- Rendimiento matematico degradado respecto al modelo fuente, documentado explicitamente por el autor.

## Casos de uso

- Investigacion sobre cuantizacion y evaludacion reproducible: los cuatro ficheros GGUF permiten estudiar el impacto de distintas cuantizaciones sobre perplejidad y precision en el mismo modelo, con datos publicados y comparables.
- Estudio del efecto de datasets de liberacion viral: el modelo forma parte de un experimento controlado sobre el efecto de OpenFrontier-10K, util para investigadores que analicen la trazabilidad de los datos de entrenamiento.
- Prototipado de generacion de texto en ingles con razonamiento: el bloque think permite inspeccionar la cadena de pensamiento en tareas de investigacion, con la advertencia de que la licencia impide uso comercial.
- Despliegue en entornos con VRAM muy limitada: el fichero Q2_K (1,974 GB) permite cargar el modelo en GPUs de gama entrada o tarjetas integradas en laboratorios de investigacion, asumiendo su perdida de precision.
- Referencia de configuracion de llama.cpp: la model card documenta ajustes de muestreo concretos (temperatura 0,6, top-p 0,95, top-k 50) que sirven como plantilla para otros modelos Qwen3.5 sobre el mismo runtime.
- Estudio de abliteration y seguridad: el origen abliterated y la ausencia de entrenamiento de seguridad hacen del modelo un caso de analisis para evaluar riesgos de modelos sin salvaguardas en entornos de investigacion controlados.
- Comparacion de rendimiento matematico: frente al modelo fuente Qwen3.5-4B, documenta una caida medible en MATH-500 (449/500 original frente a 333/500 en el checkpoint SFT) util para evaluar el coste del ajuste por RL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos cuantitativos de la model card son:


| Test | Modelo fuente | Checkpoint SFT | Checkpoint GRPO |
|---|---:|---:|---:|
| MATH-500 (500 problemas) | 449 correctos | 333 correctos | no probado en los 500 |
| MATH-500 (128 problemas) | no disponible | 81 correctos | 79 correctos |

Ademas se reporta una medicion de perplejidad por cuantizacion sobre una muestra corta de Wikipedia (menor es mejor, comparable solo con BF16):

| Fichero | Tamano | Perplejidad | Preguntas correctas |
|---|---:|---:|---:|
| Q4_K_M | 2,741 GB | 11,09 | 4 de 4 |
| Q8_0 | 4,482 GB | 10,95 | 4 de 4 |
| BF16 | 8,424 GB | 10,95 | 4 de 4 |
| Q2_K | 1,974 GB | 13,54 | 3 de 4 |

El autor advierte que estos datos muestran que los ficheros funcionan y cuanto pierde cada uno, no son un benchmark.

## Requisitos de hardware

- VRAM estimada: entre aproximadamente 2 GB (Q2_K, 1,974 GB de pesos) y 9-10 GB (BF16, 8,424 GB de pesos) segun fichero, mas el overhead del contexto.
- Memoria recomendada segun fichero: Q4_K_M (~2,74 GB de pesos) para uso general; Q8_0 (~4,48 GB) o BF16 (~8,42 GB) cuando se disponga de VRAM suficiente y se priorice precision.
- GPU de referencia: el modelo cabe en GPU de consumo (RTX 3060, RTX 4070, RTX 4090) en cuantizacion Q4_K_M o Q2_K; los ficheros Q8_0 y BF16 requieren GPU con 8-12 GB de VRAM como minimo.
- Despliegue: llama.cpp (probado con el commit `358311e5`), Ollama y LM Studio; el autor solo ha probado llama.cpp. No consta soporte probado en vLLM ni TGI para estos ficheros.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- La combinacion con el proyector de vision `mmproj-model-f16.gguf` no esta probada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento math (MATH-500) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| OpenFrontier-4B-Qwen3.5-GRPO-GGUF | 4,2B | no disponible | 79/128 (GRPO) | Empero Research v1.0 (no comercial) | GGUF en HF |
| Qwen3.5-4B (modelo fuente) | 4,2B | no disponible | 449/500 | Licencia Qwen (no disponible en detalle) | BF16 en HF |
| Huihui-Qwen3.5-4B-abliterated | 4,2B | no disponible | no disponible | Apache-2.0 | BF16 en HF |

La comparativa se basa en los datos citados en la model card; no se dispone de resultados de modelos de terceros de la misma categoria para completar la tabla.

## Limitaciones y advertencias

- Deterioro importante en matematicas respecto al modelo fuente: 333/500 frente a 449/500 en MATH-500 (p < 0,001). El propio autor recomienda usar el modelo original para tareas matematicas.
- El modelo esta abliterated (rechazos eliminados) y no se anadio entrenamiento de seguridad; no debe desplegarse sin evaluacion y salvaguardas propias.
- Licencia Empero Research License v1.0: uso comercial prohibido sin licencia separada de Empero (hello@empero.org). La licencia no modifica los terminos Apache-2.0 del modelo fuente de huihui-ai.
- Idioma declarado: solo ingles. No hay datos sobre rendimiento en castellano.
- Longitud de contexto nativa no documentada; el ejemplo usa 16.384 tokens.
- Las respuestas incluyen bloques de etiquetas think que deben filtrarse antes de mostrar al usuario final.
- La cuantizacion Q2_K presenta una perplejidad claramente superior (13,54 frente a 10,95) y fallo 1 de 4 preguntas; desaconsejada salvo en memoria muy ajustada.
- La combinacion con el proyector de vision no esta probada.
- Solo se ha probado llama.cpp; el soporte en otros runtimes es inferido por compatibilidad GGUF, no verificado.
- Modelo experimental con 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Repositorio GGUF: https://huggingface.co/empero-ai/OpenFrontier-4B-Qwen3.5-GRPO-GGUF
- Modelo base (GRPO): https://huggingface.co/empero-ai/OpenFrontier-4B-Qwen3.5-GRPO
- Modelo fuente abliterated: https://huggingface.co/huihui-ai/Huihui-Qwen3.5-4B-abliterated
- Modelo original Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset: https://huggingface.co/datasets/aimar00/OpenFrontier-10K
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Empero: https://empero.org
- Ficheros de licencia y NOTICE: https://huggingface.co/empero-ai/OpenFrontier-4B-Qwen3.5-GRPO-GGUF/tree/main (LICENSE, NOTICE)
