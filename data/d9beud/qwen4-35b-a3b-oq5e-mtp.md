# d9beuD/Qwen4-35B-A3B-oQ5e-mtp

## Resumen

Qwen4-35B-A3B-oQ5e-mtp es una cuantizacion MLX del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario d9beuD. Se trata de un transformer de tipo MoE (mixture of experts) con capacidad de entrada de imagen y texto, cuantizado a 5 bits mediante la herramienta oQe (oMLX v0.8.5) con ponderacion por matriz de importancia (imatrix). El resultado ocupa aproximadamente 42 GB en disco y esta pensado para ejecutarse en Apple Silicon con memoria unificada suficiente.

La relevancia de esta ficha radica en que el modelo base Qwen4-35B-A3B no dispone aun de soporte en las librerias estandar de MLX (mlx-lm, mlx-vlm), por lo que esta cuantizacion requiere el motor Qwen4 de oMLX v0.8.5 o superior. Ademas, preserva la cabeza de prediccion multi-token (MTP) y el codificador visual del modelo original, lo que permite decodificacion especulativa y entrada de imagenes.

El nombre del repositorio indica 35B-A3B, pero el recuento real de parametros en safetensors asciende a 56.823.261.843 (unos 56,8 mil millones), lo que sugiere que el total incluye el codificador visual, la tabla de embeddings N-gram y la cabeza MTP ademas de los parametros del decoder MoE. Los parametros activos no se detallan en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con codificador visual y cabeza MTP |
| Parametros totales | 56.823.261.843 (~56,8 B, segun safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 5 bits (94,9 % de parametros), 6 bits (1,2 %), 8 bits (3,8 %); group size 64 por defecto, algunos modulos con 32 o 128 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (bfloat16 en pesos no cuantizados, escalas y sesgos) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con arquitectura qwen4_moe, que incorpora un codificador visual para entrada image-text-to-text, una tabla de embeddings N-gram y una cabeza de prediccion multi-token (MTP) con `mtp_num_hidden_layers: 1`. Esta cuantizacion conserva tanto el codificador visual como la cabeza MTP, de modo que mantiene las capacidades multimodales y de decodificacion especulativa del original.

El proceso de cuantizacion empleo oQe (oMLX v0.8.5) con cuantizacion de precision mixta ponderada por imatrix. El conjunto de calibracion fue `oqe_code_multilingual` con 1.024 muestras de 512 tokens (adaptativo entre 128 y 1.024 muestras, 8 rondas). La recoleccion se hizo capa a capa desde el checkpoint bf16, sin modelo proxy. Se activaron 31.476 de 31.488 expertos enrutados (99,96 %); los 12 expertos sin tokens de calibracion usan cuantizacion oQ estandar. El mapa de sensibilidad por capas se midio directamente sobre el checkpoint bf16. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en el modelo base, aunque no se detallan resultados concretos.
- Entrada multimodal image-text-to-text gracias al codificador visual incluido.
- Decodificacion especulativa mediante la cabeza de prediccion multi-token (MTP) preservada.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: el conjunto de calibracion se denomina `oqe_code_multilingual`, lo que sugiere cobertura de codigo en varios idiomas, pero no se detallan los idiomas soportados.
- Tokenizador oficial Qwen4 con codificacion de chat (`tokenization_qwen4.py`, `encoding_qwen4.py`, `tiktoken.model`), que requiere `trust_remote_code=True`.

## Casos de uso

- Inferencia local en Apple Silicon: el modelo cuantizado a ~5,89 bits por peso ocupa unos 42 GB y puede ejecutarse en un Mac con 64 GB de memoria unificada mediante oMLX v0.8.5, lo que permite desplegar un MoE multimodal sin GPU dedicada.
- Prototipado de aplicaciones multimodales: al conservar el codificador visual, permite procesar imagenes junto a texto para tareas de descripcion, extraccion de informacion o respuesta a preguntas sobre documentos escaneados.
- Decodificacion especulativa en produccion: la cabeza MTP preservada permite acelerar la generacion mediante prediccion multi-token en el motor Qwen4 de oMLX, reduciendo la latencia por token en comparacion con decodificacion autoregresiva estandar.
- Evaluacion de cuantizaciones: sirve como referencia para comparar la calidad de la cuantizacion oQe (precision mixta con imatrix) frente a la version oQ estandar del mismo autor, util para investigadores que estudian el impacto de la cuantizacion en modelos MoE.
- Generacion de codigo asistida: el conjunto de calibracion orientado a codigo multilingue sugiere un uso previsto en tareas de programacion, aunque no hay benchmarks que lo confirmen.
- Investigacion sobre arquitecturas MoE: al estar disponible el mapa de sensibilidad por capas y el informe de imatrix (`oq_imatrix_report.json`), facilita estudios sobre que capas y expertos son mas sensibles a la cuantizacion.
- Despliegue en entornos sin conectividad: al ser un modelo local con licencia Apache 2.0, puede usarse en estaciones de trabajo aisladas para tareas de analisis de texto e imagen sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 42 GB de pesos; se recomienda un Mac con mas de 42 GB de memoria unificada, por ejemplo 64 GB.
- GPU recomendadas: no aplica directamente, ya que el formato MLX esta orientado a Apple Silicon; no se dispone de datos para GPU NVIDIA o AMD.
- Cabe en consumer GPU: no disponible para GPU de consumo; en Apple Silicon requiere al menos 64 GB de memoria unificada.
- Opciones de despliegue: oMLX v0.8.5 o superior (motor Qwen4); mlx-lm y mlx-vlm estandar no soportan esta arquitectura todavia. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ5e-mtp (este) | ~56,8 B (safetensors) | no disponible | 5 bits mixto (oQe) | Apache 2.0 | MLX, solo oMLX v0.8.5+ |
| Qwen4-35B-A3B-oQ5-mtp | no disponible | no disponible | 5 bits (oQ estandar) | Apache 2.0 | MLX, oMLX |
| Qwen/Qwen4-35B-A3B (base) | no disponible | no disponible | bf16 | Apache 2.0 | Formato original del autor |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Compatibilidad restringida: solo funciona en oMLX v0.8.5 o superior; mlx-lm y mlx-vlm estandar no soportan la arquitectura qwen4_moe.
- Requiere `trust_remote_code=True` para cargar el tokenizador oficial Qwen4, lo que implica ejecutar codigo personalizado del repositorio.
- El tokenizador puede no funcionar en herramientas que no ejecuten el codificador Python; se ofrece `tokenizer-compat/` solo como compatibilidad hacia atras.
- El modelo base no publica en esta ficha datos sobre sesgos, riesgo de alucinacion ni limitaciones de contexto o idioma; deben consultarse en la model card del modelo original.
- La cuantizacion a 5 bits puede degradar la calidad respecto al checkpoint bf16, especialmente en los 12 expertos que no recibieron tokens de calibracion.
- El recuento de parametros (56,8 B) difiere de la denominacion del repositorio (35B-A3B), lo que puede generar confusion sobre el tamano real y los requisitos de memoria.
- Licencia Apache 2.0 heredada del modelo base, que permite uso comercial, pero conviene verificar los terminos del modelo original Qwen/Qwen4-35B-A3B.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del funcionamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ5e-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version oQ estandar: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ5-mtp
- Herramienta oQe (oMLX): https://github.com/jundot/omlx
- Informe de imatrix: `oq_imatrix_report.json` (en el repositorio)
- Documentacion del tokenizador: `README-tokenizer.md` (en el repositorio)
- Licencia: `LICENSE` (en el repositorio)
