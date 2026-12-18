# jonahjoshuaa/DeepSeek-V4-Pro

## Resumen

DeepSeek-V4-Pro es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por DeepSeek AI, presentado como la variante de mayor escala de la serie DeepSeek-V4. Cuenta con 1,6 billones de parametros totales y 49.000 millones activados por token, con una longitud de contexto de un millon de tokens. La ficha de Hugging Face analizada corresponde a una copia alojada por el usuario jonahjoshuaa bajo licencia MIT, con pesos en safetensors y soporte de cuantizacion de 8 bits y FP8.

El modelo esta disenado para resolver el cuello de botella de eficiencia en contextos extremadamente largos mediante una arquitectura de atencion hibrida que combina Compressed Sparse Attention (CSA) y Heavily Compressed Attention (HCA). Segun la model card, en un contexto de 1M de tokens requiere solo el 27% de los FLOPs de inferencia por token y el 10% de la KV cache en comparacion con DeepSeek-V3.2. Se entreno sobre mas de 32 billones de tokens y su version de razonamiento maximo (DeepSeek-V4-Pro-Max) se posiciona como referencia entre los modelos abiertos en tareas de codigo, razonamiento y agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con atencion hibrida CSA + HCA y Manifold-Constrained Hyper-Connections (mHC) |
| Parametros totales | 1,6 billones (1.6T) |
| Parametros activos | 49.000 millones (49B) |
| Longitud de contexto | 1.000.000 de tokens (1M) |
| Tipos de cuantizacion | FP4 (expertos MoE) + FP8 (resto de parametros); 8-bit; FP8 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

DeepSeek-V4-Pro es un modelo MoE con 1,6T de parametros totales y 49B activados por token. Su innovacion principal es la atencion hibrida que combina Compressed Sparse Attention (CSA) y Heavily Compressed Attention (HCA), disenada para reducir drásticamente el coste computacional y de memoria en contextos de hasta 1M de tokens: frente a DeepSeek-V3.2, requiere el 27% de los FLOPs de inferencia por token y el 10% de KV cache. Ademas incorpora Manifold-Constrained Hyper-Connections (mHC) para reforzar las conexiones residuales y mejorar la estabilidad de propagacion de senal entre capas sin perder expresividad.

El preentrenamiento se realizo sobre mas de 32 billones (32T) de tokens diversos y de alta calidad. El postentrenamiento sigue un paradigma en dos etapas: primero se cultivan expertos independientes por dominio mediante SFT y RL con GRPO, y despues se consolida un unico modelo mediante destilacion on-policy. Se emplea el optimizador Muon para acelerar la convergencia y mejorar la estabilidad del entrenamiento. Los pesos de los expertos MoE se almacenan en FP4 y el resto de parametros en FP8.

## Capacidades

- Generacion de texto y razonamiento avanzado, con un modo de esfuerzo maximo (DeepSeek-V4-Pro-Max) que mejora las capacidades de conocimiento y razonamiento.
- Generacion de codigo y resolucion de problemas de programacion, con resultados de primer nivel entre modelos abiertos segun la model card.
- Razonamiento matematico y tareas de conocimiento general (MMLU, MMLU-Pro, MMMLU, C-Eval, CMMLU).
- Procesamiento de contextos de hasta un millon de tokens, orientado a inteligencia sobre documentos y contextos largos.
- Soporte de agentes y flujos de razonamiento multi-paso, con brecha reducida frente a modelos cerrados en tareas agenticas.
- Capacidades multilingues parcialmente evidenciadas por los benchmarks MMMLU, C-Eval y CMMLU (chino e ingles), aunque la lista oficial de idiomas no esta disponible.
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible.

## Casos de uso

- Analisis de repositorios completos: con 1M de tokens de contexto y un coste reducido de KV cache, el modelo puede ingerir bases de codigo extensas y responder preguntas sobre arquitectura, dependencias o refactorizaciones sin fragmentar el contexto.
- Asistentes de investigacion sobre corpus documentales: procesamiento de libros tecnicos, normativa o expedientes completos en una sola pasada, aprovechando la atencion dispersa comprimida para mantener coherencia en documentos muy largos.
- Generacion de codigo en produccion: integracion en pipelines de CI/CD para revision automatica, generacion de tests y correccion de errores, respaldada por sus resultados en benchmarks de programacion.
- Agentes autonomos multi-paso: orquestacion de tareas que requieren planificacion, uso de herramientas y memoria de contexto extensa, como automatizacion de flujos de trabajo o agentes de navegacion.
- Razonamiento matematico y cientifico asistido: resolucion de problemas complejos con el modo de esfuerzo maximo (Pro-Max) cuando se requiere mayor presupuesto de pensamiento.
- Atencion al cliente de alta complejidad: conversaciones multi-turno con historial extenso y acceso a documentacion interna, gracias a la ventana de 1M de tokens.
- Analisis de registros y trazas: correlacion de eventos a lo largo de ficheros de log masivos o series temporales textuales sin truncar el contexto.

## Benchmarks y rendimiento

Resultados publicados en la model card para los modelos base (0-shot o 5-shot segun el benchmark):

| Benchmark (metrica) | Shots | DeepSeek-V3.2-Base | DeepSeek-V4-Flash-Base | DeepSeek-V4-Pro-Base |
|---|---|---|---|---|
| Parametros activados | - | 37B | 13B | 49B |
| Parametros totales | - | 671B | 284B | 1.6T |
| AGIEval (EM) | 0-shot | 80.1 | 82.6 | 83.1 |
| MMLU (EM) | 5-shot | 87.8 | 88.7 | 90.1 |
| MMLU-Redux (EM) | 5-shot | 87.5 | 89.4 | 90.8 |
| MMLU-Pro (EM) | 5-shot | 65.5 | 68.3 | 73.5 |
| MMMLU (EM) | 5-shot | 87.9 | 88.8 | 90.3 |
| C-Eval (EM) | 5-shot | 90.4 | 92.1 | 93.1 |
| CMMLU (EM) | 5-shot | 88.9 | 90.4 | 90.8 |

No se han publicado en la informacion disponible resultados detallados de benchmarks de codigo (HumanEval, MBPP) ni de matematicas (GSM8K, MATH) para la version Pro; la model card solo indica de forma cualitativa que alcanza rendimiento de primer nivel en codigo y reduce la brecha con modelos cerrados en razonamiento y tareas agenticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. El repositorio ocupa 864,7 GB en safetensors, lo que da una referencia del orden de magnitud para cargar los pesos completos en FP4/FP8.
- Con 1,6T de parametros totales y 49B activados, el modelo no cabe en GPU de consumo individual; requiere despliegue multi-GPU o multi-nodo.
- GPU recomendadas: no especificadas en la informacion disponible; por escala, se orienta a aceleradores de centro de datos (A100, H100, H200 o equivalentes con memoria agregada suficiente).
- No cabe en GPUs de consumo (RTX 4090, etc.) ni en configuraciones de una sola tarjeta.
- Opciones de despliegue: la model card indica compatibilidad con transformers y endpoints compatibles; no se detallan recetas de vLLM, llama.cpp, Ollama o TGI en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles. La model card solo cuantifica la eficiencia relativa frente a DeepSeek-V3.2 (27% de FLOPs y 10% de KV cache en contexto de 1M).

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4-Pro | 1.6T | 49B | 1M | MIT | Hugging Face, ModelScope |
| DeepSeek-V4-Flash | 284B | 13B | 1M | MIT | Hugging Face, ModelScope |
| DeepSeek-V3.2 | 671B | 37B | no disponible | no disponible | no disponible |

Segun los datos de la model card, DeepSeek-V4-Pro supera a DeepSeek-V3.2-Base y a DeepSeek-V4-Flash-Base en todos los benchmarks de conocimiento mostrados (MMLU, MMLU-Pro, MMMLU, C-Eval, CMMLU, AGIEval), a costa de un mayor numero de parametros activos (49B frente a 37B y 13B). DeepSeek-V4-Flash ofrece un equilibrio mas ligero con contexto tambien de 1M. No se dispone de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La ficha analizada es una copia alojada por un tercero (jonahjoshuaa) con 0 descargas y 0 likes; no es el repositorio oficial de DeepSeek AI, por lo que conviene verificar la integridad de los pesos antes de usarla en produccion.
- El recuento de parametros de la ficha de Hugging Face figura como no verificado; los datos de tamano proceden de la model card.
- No se detalla la lista de idiomas soportados; los benchmarks multilingues se limitan a ingles y chino.
- Riesgo de alucinacion: no se documenta en la informacion disponible, aunque es un riesgo inherente a los modelos de lenguaje de gran escala.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Licencia MIT: permite uso comercial, modificacion y redistribucion con atribucion, sin restricciones adicionales conocidas.
- El despliegue requiere infraestructura de gran escala (repositorio de 864,7 GB y arquitectura MoE de 1,6T), lo que limita su uso a entornos con multiples aceleradores.
- La model card corresponde a una version preview de la serie DeepSeek-V4, por lo que el comportamiento y los pesos pueden cambiar en versiones posteriores.
- El soporte de tool calling y function calling no esta confirmado explicitamente en la documentacion disponible.

## Enlaces

- Ficha de Hugging Face analizada: https://huggingface.co/jonahjoshuaa/DeepSeek-V4-Pro
- Repositorio oficial DeepSeek-V4-Pro: https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro
- Repositorio oficial DeepSeek-V4-Pro-Base: https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro-Base
- Repositorio oficial DeepSeek-V4-Flash: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash
- Repositorio oficial DeepSeek-V4-Flash-Base: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-Base
- Informe tecnico (arXiv): https://arxiv.org/abs/2606.19348
- Organizacion DeepSeek AI en Hugging Face: https://huggingface.co/deepseek-ai
- Web oficial de DeepSeek: https://www.deepseek.com/
- Chat de DeepSeek: https://chat.deepseek.com/
- ModelScope (DeepSeek-V4-Pro): https://modelscope.cn/models/deepseek-ai/DeepSeek-V4-Pro
- Twitter/X de DeepSeek AI: https://twitter.com/deepseek_ai
