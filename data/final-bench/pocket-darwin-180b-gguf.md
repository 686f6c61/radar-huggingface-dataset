# FINAL-Bench/POCKET-Darwin-180B-GGUF

## Resumen

POCKET-Darwin-180B-GGUF es la distribucion cuantizada en formato GGUF de Darwin-180B-RSI-R3, un modelo de lenguaje de tipo mixture-of-experts (MoE) disperso desarrollado por FINAL-Bench (VIDRAFT). El modelo base emplea aproximadamente 177.000 millones de parametros totales con unos 3.000 millones de parametros activos por token, lo que permite ejecutar una ventana de razonamiento de gran capacidad en hardware de memoria unificada de 128 GB como el NVIDIA DGX Spark mediante llama.cpp.

El modelo esta orientado a razonamiento matematico y cientifico, con soporte multilingue en ingles, coreano, chino, japones y otros idiomas. Segun la model card, la version base obtuvo 73,68 en el subindice de razonamiento matematico y cientifico de SuperCLUE (noviembre de 2026), lo que la situa como primera entre modelos de pesos abiertos y segunda en la clasificacion general de 19 modelos. El repositorio acumula mas de 413.000 descargas, lo que indica una adopcion notable en el ecosistema de inferencia local.

La relevancia actual del modelo radica en su propuesta de "model-level RSI" (recursive self-improvement) combinada con una arquitectura MoE que mantiene un coste de inferencia bajo (3B activos) pese al tamano total. El artefacto se distribuye en cuatro shards GGUF con un total de 111,3 GB, pensado para despliegues en servidor CPU o en configuraciones hibridas de portatil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) disperso, transformer, con atencion y expertos compartidos reconstruidos mediante RSI |
| Parametros totales | 176.943.899.520 (aprox. 177B) |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF cuantizado (build Q4 segun la model card); shards multiples; se menciona imatrix |
| Idiomas soportados | Ingles, coreano, chino, japones, multilingue |
| Licencia | qwen-community-1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | GGUF (llama.cpp), cuatro shards, 111,3 GB en total |

## Arquitectura y entrenamiento

El modelo es un transformer MoE disperso con unos 177B parametros totales y aproximadamente 3B activos por token. Segun la model card, Darwin-180B-RSI-R3 hereda las capas de expertos de Qwen3.8-Flash-Next y reconstruye unicamente las capas de atencion y de expertos compartidos mediante un proceso de recursive self-improvement (RSI). Esta estrategia de "model-level RSI" es la innovacion tecnica central que el autor destaca: en lugar de reentrenar el modelo completo, se reemplazan selectivamente componentes clave para mejorar el razonamiento sin alterar la base de expertos.

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona dos referencias arXiv (2605.14386 y 2609.20269) que probablemente documentan el metodo RSI y la construccion del modelo, pero su contenido no se incluye en los datos proporcionados. El artefacto GGUF incorpora una matriz de importancia (imatrix) para la cuantizacion, lo que sugiere un proceso de calibracion cuidadoso para preservar la calidad en Q4.

## Capacidades

- Generacion de texto y razonamiento multi-paso en dominios cientificos y matematicos.
- Razonamiento matematico y cientifico de alto rendimiento (subindice SuperCLUE de 73,68 en la version base).
- Capacidades multilingues en ingles, coreano, chino, japones y otros idiomas.
- Soporte de conversacion multi-turno (tag "conversational").
- Orientado a inferencia local y on-device mediante llama.cpp.
- Compatibilidad con endpoints (tag "endpoints_compatible").
- No se documenta soporte explicito de tool calling, function calling, vision ni audio en la informacion disponible.

## Casos de uso

- Razonamiento cientifico en local: el modelo permite resolver problemas de fisica, quimica o matematicas en una maquina con 128 GB de memoria unificada, sin depender de APIs externas, gracias a sus 3B parametros activos y su cuantizacion Q4.
- Asistencia a la investigacion academica: investigadores pueden desplegar el modelo en un DGX Spark para generar hipotesis, revisar derivaciones matematicas o resumir literatura cientifica manteniendo los datos en la propia infraestructura.
- Tutoria educativa multilingue: con soporte para coreano, chino, japones e ingles, el modelo puede usarse en plataformas de aprendizaje para explicar conceptos de ciencia y matematicas a estudiantes en su idioma nativo.
- Procesamiento por lotes en servidor CPU: al ser un GGUF de cuatro shards y 111,3 GB, puede ejecutarse en servidores sin GPU dedicada mediante llama.cpp, lo que abarata el coste por token en cargas de trabajo no interactivas.
- Prototipado de agentes de razonamiento: aunque no se documenta tool calling explicito, su capacidad de razonamiento multi-paso lo hace adecuado para pipelines internos de resolucion de problemas donde el modelo genera cadenas de razonamiento que otro componente valida.
- Evaluacion comparativa de tecnicas RSI: el modelo sirve como referencia para estudiar el impacto del recursive self-improvement en la calidad del razonamiento, al compararlo con su modelo padre Qwen3.8-Flash en el mismo benchmark.
- Despliegue en portatiles de gama alta: la configuracion hibrida mencionada en la model card permite ejecutar el modelo en un portatil con memoria unificada suficiente, util para desarrolladores que necesitan razonamiento cientifico sin conexion.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los de SuperCLUE (noviembre de 2026), subindice de razonamiento matematico y cientifico, sobre la version base Darwin-180B-RSI-R3:

| Modelo | Desarrollador | Pesos abiertos | Razonamiento matematico y cientifico |
|---|---|---|---|
| GPT-6.1-Sol | OpenAI | No | 76,32 |
| Darwin-180B-RSI-R3 | VIDRAFT | Si | 73,68 |
| Gemini-4-Argon | Google | No | 71,05 |
| DeepSeek-V4.1-Flash | DeepSeek | Si | 71,05 |
| Grok-4.7 | xAI | No | 68,42 |
| Qwen3.8-Max-0902 | Alibaba | No | 68,42 |
| GLM-5.3 | Zhipu AI | Si | 65,79 |
| Kimi-K3.1-Pro | Moonshot | Si | 63,16 |
| Qwen3.8-Flash (padre) | Alibaba | Si | 57,89 |

Indice general de inteligencia: Darwin-180B-RSI-R3 obtuvo 43,08 (puesto 9 de 19, 5 de modelos abiertos), frente a 39,81 de Qwen3.8-Flash (puesto 15). No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar para esta version GGUF.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio GGUF ocupa 111,3 GB en cuatro shards; se recomienda un equipo con al menos 128 GB de memoria unificada o RAM del sistema.
- GPU recomendadas: NVIDIA DGX Spark (memoria unificada de 128 GB) es el hardware de referencia citado en la model card. No se documentan requisitos para A100, H100 ni RTX 4090.
- Cabe en consumer GPU: no en GPUs de consumo con 24 GB o menos; si en equipos de memoria unificada grande (DGX Spark) o en servidores CPU con RAM suficiente.
- Opciones de despliegue: llama.cpp es el runtime principal; el tag "endpoints_compatible" sugiere compatibilidad con servidores de endpoints. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles. La model card menciona dos modos (servidor CPU e hibrido para portatil) sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Razonamiento cientifico (SuperCLUE) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| POCKET-Darwin-180B (Darwin-180B-RSI-R3) | 177B totales / 3B activos | No disponible | 73,68 | qwen-community-1.0 | GGUF abierto en Hugging Face |
| Qwen3.8-Flash (modelo padre) | No disponible | No disponible | 57,89 | No disponible | Pesos abiertos |
| DeepSeek-V4.1-Flash | No disponible | No disponible | 71,05 | No disponible | Pesos abiertos |
| GLM-5.3 | No disponible | No disponible | 65,79 | No disponible | Pesos abiertos |
| Kimi-K3.1-Pro | No disponible | No disponible | 63,16 | No disponible | Pesos abiertos |

La comparativa se limita al subindice de SuperCLUE porque no hay datos de otros benchmarks en la informacion disponible. Destaca que Darwin-180B supera a su modelo padre Qwen3.8-Flash en 15,79 puntos en razonamiento cientifico, lo que respalda la tesis del RSI.

## Limitaciones y advertencias

- Solo texto: el modelo no soporta vision, audio ni otras modalidades.
- No se documenta soporte de tool calling ni function calling, lo que limita su uso en agentes que dependan de herramientas externas.
- La licencia qwen-community-1.0 (etiquetada como "other" en Hugging Face) puede imponer restricciones al uso comercial; es necesario revisar el archivo LICENSE del repositorio antes de desplegarlo en produccion.
- Los benchmarks de SuperCLUE son privados y propiedad de SuperCLUE, no de VIDRAFT; la model card advierte explicitamente que las puntuaciones no son del autor del modelo.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan tasas de error ni evaluaciones de factualidad.
- La longitud de contexto no esta disponible, lo que dificulta planificar cargas con documentos largos.
- El rendimiento en idiomas distintos del ingles, coreano, chino y japones no esta evaluado.
- El proceso RSI que reconstruye atencion y expertos compartidos no esta documentado en detalle en la informacion disponible; la reproducibilidad del metodo no puede verificarse.
- El tamano de 111,3 GB en Q4 exige hardware de gama alta (memoria unificada o servidor CPU con RAM abundante), lo que excluye la mayoria de GPUs de consumo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FINAL-Bench/POCKET-Darwin-180B-GGUF
- Modelo base: https://huggingface.co/FINAL-Bench/Darwin-180B-RSI-R3
- Descarga de archivos: https://huggingface.co/FINAL-Bench/POCKET-Darwin-180B-GGUF/tree/main
- Guia de configuracion: https://vidraft.net/p/pocket.html?model=pocket_darwin_180b
- Leaderboard de SuperCLUE: https://www.superclueai.com/homepage
- POCKET-35B: https://huggingface.co/FINAL-Bench/POCKET-35B-GGUF
- POCKET-26B: https://huggingface.co/FINAL-Bench/POCKET-26B-GGUF
- POCKET-27B-Pi: https://huggingface.co/FINAL-Bench/POCKET-27B-Pi-GGUF
- POCKET-27B: https://huggingface.co/FINAL-Bench/POCKET-27B-GGUF
- Darwin-35B-ZTC-ColdWeight: https://huggingface.co/FINAL-Bench/Darwin-35B-ZTC-ColdWeight
- POCKET-Darwin-35B-ZTC-ColdWeight-GGUF: https://huggingface.co/FINAL-Bench/POCKET-Darwin-35B-ZTC-ColdWeight-GGUF
- Paper arXiv 2605.14386: https://arxiv.org/abs/2605.14386
- Paper arXiv 2609.20269: https://arxiv.org/abs/2609.20269
