# FINAL-Bench/POCKET-Darwin-180B-GGUF

## Resumen

POCKET-Darwin-180B-GGUF es la distribucion cuantizada en formato GGUF del modelo Darwin-180B-RSI-R3, desarrollado por FINAL-Bench (con pesos base atribuidos a VIDRAFT). Se trata de un modelo de lenguaje de tipo mixture-of-experts (MoE) de gran tamano (176.943.899.520 parametros totales, aproximadamente 177 mil millones) orientado a razonamiento matematico y cientifico, con soporte de texto y especial enfasis en coreano, ademas de ingles, chino y japones. Su interes principal radica en que empaqueta un modelo de escala 180B en un unico artefacto GGUF de 111,3 GB repartido en cuatro shards, pensado para ejecutarse en equipos de memoria unificada de 128 GB como el NVIDIA DGX Spark o en configuraciones hibridas de portatil.

La relevancia del modelo deriva de su posicion en el benchmark SuperCLUE de noviembre de 2026, donde el modelo base Darwin-180B-RSI-R3 obtuvo 73,68 en razonamiento matematico y cientifico, quedando primero entre los modelos de pesos abiertos y segundo en la clasificacion general de 19 modelos, por detras de GPT-6.1-Sol (76,32) y por delante de Gemini-4-Argon (71,05) y DeepSeek-V4.1-Flash (71,05). Esta version POCKET traslada esas capacidades a un despliegue local mediante llama.cpp.

El modelo hereda las capas de expertos de Qwen3.8-Flash-Next y reconstruye las capas de atencion y de experto compartido mediante un proceso de auto-mejora recursiva (RSI, recursive self-improvement), segun declara el autor. La licencia es qwen-community-1.0, lo que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) basada en transformer, con capas de expertos heredadas de Qwen3.8-Flash-Next y atencion y experto compartido reconstruidos por RSI |
| Parametros totales | 176.943.899.520 (aproximadamente 177B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF cuantizado (la model card describe el build como Q4; no se detallan otras variantes en la informacion disponible) |
| Idiomas soportados | en, ko, zh, ja, multilingual |
| Licencia | qwen-community-1.0 (etiquetada como "other" en los metadatos) |
| Formato de pesos | GGUF en cuatro shards, 111,3 GB en total; compatible con llama.cpp |

## Arquitectura y entrenamiento

El modelo es un transformer de tipo mixture-of-experts. Segun la model card, las capas de expertos proceden de Qwen3.8-Flash-Next, mientras que las capas de atencion y el experto compartido se reconstruyeron mediante un proceso de auto-mejora recursiva (darwin-rsi / model-level-rsi). Esta estrategia de reconstruccion selectiva es la innovacion tecnica declarada por el autor y explica la mejora respecto al modelo padre: en SuperCLUE, Qwen3.8-Flash obtuvo 57,89 en razonamiento matematico y cientifico, frente a los 73,68 de Darwin-180B-RSI-R3.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detallan innovaciones de inferencia como decodificacion especulativa o atencion lineal. Los metadatos incluyen la etiqueta imatrix, lo que sugiere el uso de matrices de importancia para la cuantizacion.

## Capacidades

- Generacion de texto y razonamiento de varios pasos, con enfasis en matematicas y ciencia.
- Razonamiento matematico y cientifico de alto nivel, avalado por la puntuacion de 73,68 en SuperCLUE (noviembre de 2026).
- Capacidades multilingues en ingles, coreano, chino y japones, con especial atencion al coreano.
- Modelo exclusivamente de texto: no se declaran capacidades de vision ni de audio.
- Soporte de conversacion multi-turno (etiqueta conversational en los metadatos).
- No se documenta soporte explicito de tool calling ni de function calling en la informacion disponible.
- No se documenta un modo de razonamiento explicito con etiquetas think en la informacion disponible.
- Despliegue local en llama.cpp, incluido hardware de memoria unificada como DGX Spark.

## Casos de uso

- Razonamiento matematico asistido: el modelo puede resolver problemas de algebra, calculo y demostraciones paso a paso, aprovechando su alto rendimiento en el benchmark SuperCLUE de matematicas y ciencia; adecuado para herramientas de tutoria o verificacion de ejercicios.
- Analisis cientifico y revision de literatura tecnica: dado su enfasis en ciencia, puede resumir y razonar sobre articulos, extraer conclusiones y contrastar hipotesis en entornos de investigacion local donde no se permite enviar datos a la nube.
- Despliegue en dispositivos de memoria unificada: al caber en 128 GB (DGX Spark), permite ejecutar un modelo de 180B en una sola maquina sin cluster, util para laboratorios con requisitos de privacidad.
- Asistencia en coreano: para equipos que trabajan con documentacion o atencion al usuario en coreano, el modelo ofrece cobertura nativa de ese idioma junto con ingles, chino y japones.
- Procesamiento por lotes de razonamiento offline: en configuracion CPU-server, el modelo puede generar analisis y respuestas sobre grandes volumenes de texto sin depender de APIs externas.
- Entornos hibridos de portatil: la configuracion hibrida documentada permite ejecutar el modelo en un portatil con GPU y memoria del sistema combinadas, util para desarrollo y pruebas de prototipos de agentes de razonamiento.
- Educacion y evaluacion automatica: correccion de respuestas abiertas de matematicas y ciencias con justificacion del razonamiento, en despliegues locales controlados.

## Benchmarks y rendimiento

Los datos disponibles corresponden al modelo base Darwin-180B-RSI-R3 en SuperCLUE (noviembre de 2026), no a esta cuantizacion GGUF concreta:

| Modelo | Desarrollador | Pesos abiertos | Razonamiento matematico y cientifico (SuperCLUE) |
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

Indice general de inteligencia SuperCLUE: Darwin-180B-RSI-R3 obtuvo 43,08 (puesto 9 de 19, quinto entre pesos abiertos), frente a 39,81 de Qwen3.8-Flash (puesto 15). No se han publicado resultados de benchmarks especificos para la cuantizacion POCKET en la informacion disponible.

## Requisitos de hardware

- VRAM/almacenamiento: el artefacto GGUF ocupa 111,3 GB en cuatro shards; requiere aproximadamente 112-128 GB de memoria disponible para cargar el modelo completo.
- Memoria unificada: disenado para equipos de 128 GB como el NVIDIA DGX Spark, donde el modelo cabe en una sola maquina.
- Configuracion CPU-server: modo documentado para servidores con CPU y suficiente RAM, sin GPU dedicada.
- Configuracion hibrida de portatil: modo documentado que combina GPU y memoria del sistema; no se especifican los minimos exactos.
- GPU dedicadas: no se detalla compatibilidad con A100, H100 o RTX 4090 en la informacion disponible; por tamano, no cabe en una GPU consumer de 24 GB.
- Despliegue: llama.cpp (libreria declarada); no se documentan vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SuperCLUE (mat. y ciencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| POCKET-Darwin-180B (este) | ~177B (MoE) | no disponible | 73,68 (modelo base) | qwen-community-1.0 | GGUF en HF |
| Qwen3.8-Flash (padre) | no disponible | no disponible | 57,89 | no disponible | pesos abiertos |
| DeepSeek-V4.1-Flash | no disponible | no disponible | 71,05 | no disponible | pesos abiertos |
| GLM-5.3 | no disponible | no disponible | 65,79 | no disponible | pesos abiertos |
| Kimi-K3.1-Pro | no disponible | no disponible | 63,16 | no disponible | pesos abiertos |

La comparativa se limita a los datos de SuperCLUE disponibles; no se dispone de parametros, contexto ni licencias de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente de texto: no admite vision ni audio.
- Cobertura linguistica limitada a en, ko, zh, ja y multilingue; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones especificas.
- La licencia qwen-community-1.0 impone condiciones al uso comercial; es necesario revisar el archivo LICENSE antes de desplegar en produccion.
- Los benchmarks citados corresponden al modelo base sin cuantizar; la cuantizacion Q4 puede degradar el rendimiento real.
- No se documentan la longitud de contexto ni los parametros activos, lo que dificulta planificar cargas de trabajo con ventanas largas.
- El proceso de auto-mejora recursiva (RSI) es una afirmacion del autor sin validacion independiente en la informacion disponible.
- El despliegue requiere hardware de gama alta (128 GB de memoria unificada o servidor CPU con RAM abundante); no es viable en GPU consumer.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FINAL-Bench/POCKET-Darwin-180B-GGUF
- Descarga de archivos: https://huggingface.co/FINAL-Bench/POCKET-Darwin-180B-GGUF/tree/main
- Modelo base: https://huggingface.co/FINAL-Bench/Darwin-180B-RSI-R3
- Guia de configuracion: https://vidraft.net/p/pocket.html?model=pocket_darwin_180b
- SuperCLUE (leaderboard): https://www.superclueai.com/homepage
- POCKET-35B: https://huggingface.co/FINAL-Bench/POCKET-35B-GGUF
- POCKET-26B: https://huggingface.co/FINAL-Bench/POCKET-26B-GGUF
- POCKET-27B: https://huggingface.co/FINAL-Bench/POCKET-27B-GGUF
- POCKET-27B-Pi: https://huggingface.co/FINAL-Bench/POCKET-27B-Pi-GGUF
- Darwin-35B-ZTC-ColdWeight: https://huggingface.co/FINAL-Bench/Darwin-35B-ZTC-ColdWeight
- Paper referenciado (arXiv 2605.14386): https://arxiv.org/abs/2605.14386
- Paper referenciado (arXiv 2609.20269): https://arxiv.org/abs/2609.20269
