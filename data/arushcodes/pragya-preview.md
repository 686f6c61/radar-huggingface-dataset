# ArushCodes/Pragya-Preview

## Resumen

Pragya Preview es un modelo de lenguaje causal de tipo decoder-only desarrollado por Arush Kumar (bajo el identificador ArushCodes) como prototipo experimental de un proyecto mayor denominado Pragya. Se trata de un modelo de escala reducida entrenado desde cero sobre el conjunto de datos sintetico TinyStories durante una unica sesion de aproximadamente una hora en una GPU NVIDIA T4 gratuita de Google Colab, lo que lo convierte en una demostracion de convergencia rapida bajo restricciones severas de computo.

El modelo emplea Grouped Query Attention dentro de una arquitectura transformer estandar y esta orientado exclusivamente a la generacion de narrativa corta y coherente con vocabulario basico. No dispone de ajuste por instrucciones (instruction tuning) ni de alineacion mediante RLHF o DPO, y su conocimiento del mundo es practicamente nulo fuera del dominio de TinyStories. Su relevancia radica en servir como linea base reproducible y educativa para experimentos de entrenamiento de bajo coste y para benchmarking de prototipos en hardware de consumo o CPU.

El repositorio ocupa aproximadamente 0,1 GB y distribuye los pesos en formato PyTorch (.pt) y ONNX, con licencia Apache 2.0. El modelo se publica como "preview" y el propio autor advierte de que no esta entrenado completamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal con Grouped Query Attention |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en .pt y .onnx; el ejemplo de uso emplea float16 en GPU y float32 en CPU) |
| Idiomas soportados | Ingles (en); la model card declara tambien hindi (hi) en los metadatos, pero el resumen del modelo indica solo ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt) y ONNX |

## Arquitectura y entrenamiento

Pragya Preview es un transformer causal decoder-only que utiliza Grouped Query Attention (GQA), una variante de atencion multi-cabeza en la que varios cabezales de consulta comparten un mismo par de claves y valores, reduciendo el coste de memoria de la cache KV durante la generacion. No se han publicado detalles sobre el numero de capas, dimensiones ocultas, cabezales de atencion ni longitud de contexto maxima.

El entrenamiento se realizo sobre el dataset TinyStories (Eldan y Li, 2023), un corpus sintetico de historias cortas generado para estudiar el tamano minimo de un modelo capaz de producir ingles coherente. La sesion de entrenamiento duro aproximadamente una hora sobre una unica NVIDIA T4 en el nivel gratuito de Google Colab, usando PyTorch y Hugging Face Transformers. No se documenta el numero de tokens procesados, la composicion exacta del subconjunto utilizado ni si se aplico algun esquema de decodificacion especulativa o tecnicas de atencion lineal. Tampoco consta que se haya realizado instruction tuning, RLHF ni DPO.

## Capacidades

- Generacion de texto autoregresiva orientada a la continuacion y finalizacion de historias cortas.
- Generacion de narrativa breve y coherente con vocabulario sencillo, en el dominio de TinyStories.
- Inferencia de baja latencia en hardware de consumo y en CPU gracias a su escala reducida y a la disponibilidad de pesos en ONNX.
- Ejecucion mediante la libreria transformers con AutoTokenizer y AutoModelForCausalLM.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni de razonamiento multi-paso.
- No dispone de modo de razonamiento explicito (etiquetas think) ni de capacidades de vision o audio.
- No dispone de instruction tuning; el autor indica explicitamente que el modelo no esta ajustado por instrucciones.
- Capacidad multilingue: no disponible de forma fiable; los metadatos declaran en e hi, pero el cuerpo de la model card limita el idioma a ingles.

## Casos de uso

- Demostracion educativa de entrenamiento de un modelo de lenguaje desde cero: sirve para ilustrar el ciclo completo de carga de datos, entrenamiento en una T4 y publicacion de pesos en un repositorio de Hugging Face, con un coste de computo minimo.
- Benchmarking de prototipos en hardware restringido: permite medir latencia y throughput de un transformer pequeno en CPU o en GPU de gama baja, usando los pesos ONNX para comparar el rendimiento entre backends de inferencia.
- Generacion de historias cortas para pruebas de pipelines de texto: util como modelo de relleno en tests de integracion de sistemas de generacion de texto que necesitan un modelo ligero y de carga rapida, sin depender de APIs externas.
- Experimentos academicos de convergencia rapida: sirve como linea base para comparar tecnicas de entrenamiento (tasa de aprendizaje, tamano de lote, GQA frente a atencion multi-cabeza completa) bajo un presupuesto fijo de una hora de GPU.
- Validacion de flujos de exportacion a ONNX: su publicacion en formato ONNX permite verificar herramientas de conversion, cuantizacion y despliegue en entornos sin PyTorch.
- Prototipado de interfaces de continuacion de texto: puede integrarse en demos de autocompletado de frases o continuacion de prompts narrativos con fines de exhibicion, dado que el modelo responde de forma coherente a prefijos como "Once upon a time, ".

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta, ya que no se publica el numero de parametros. El repositorio ocupa 0,1 GB, por lo que los pesos en float16 ocuparian del orden de decenas de megabytes y en float32 del orden de 0,1 GB; la VRAM necesaria para inferencia sera muy reducida, inferior a 1 GB en la mayoria de configuraciones.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; el propio autor lo entreno en una NVIDIA T4. Funciona tambien en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo actual (RTX 3060, RTX 4060, RTX 4090, e incluso GPUs integradas) y en CPU.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime (pesos .onnx), y potencialmente llama.cpp u Ollama si se convierte a GGUF, aunque no se documenta dicha conversion. No consta soporte verificado de vLLM ni TGI.
- Latencia y throughput estimados: no disponible; el autor menciona generacion de baja latencia como uso recomendado, pero no aporta cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pragya Preview | no disponible | no disponible | TinyStories, ~1 h en 1x T4 | Apache 2.0 | Hugging Face, pesos .pt y .onnx |
| TinyStories baselines (Eldan y Li, 2023) | 1M a 33M (segun variante del paper) | no disponible | TinyStories, entrenamiento completo | no disponible | Resultados en paper; pesos no necesariamente publicos |
| Modelos decoder-only pequenos de proposito general | no disponible | no disponible | Corpus generales | variable | variable |

La comparativa directa con alternativas concretas no esta disponible en la informacion proporcionada. El referente mas cercano es la familia de modelos del paper TinyStories, que comparte dataset y objetivo, pero no se dispone de datos de rendimiento de Pragya Preview para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Capacidad limitada: el entrenamiento de aproximadamente una hora en una T4 implica una profundidad y una capacidad de razonamiento muy reducidas.
- Dominio restringido: el modelo esta orientado a la finalizacion de historias sencillas con vocabulario basico; no posee conocimiento general del mundo, habilidades de programacion ni razonamiento multi-turno.
- No esta ajustado por instrucciones: no responde de forma fiable a instrucciones complejas ni a formatos conversacionales; el autor lo advierte explicitamente.
- Entrenamiento incompleto: la model card indica que el modelo no esta entrenado completamente, por lo que su calidad puede degradarse fuera de los prefijos tipicos de TinyStories.
- Riesgo de alucinacion: al no tener conocimiento factual, cualquier afirmacion fuera del dominio narrativo sera inventada.
- Inconsistencia en idiomas: los metadatos declaran en e hi, pero el resumen del modelo solo menciona ingles; no hay evidencia de capacidad real en hindi.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo se distribuye como prototipo experimental sin garantias de calidad para produccion.
- Inconsistencia en el identificador: el ejemplo de codigo de la model card usa "ArushBuilds/Pragya-Preview" mientras que el repositorio publicado es "ArushCodes/Pragya-Preview"; conviene verificar el identificador correcto antes de integrarlo.
- Ausencia de datos tecnicos: no se publican numero de parametros, longitud de contexto ni resultados de evaluacion, lo que dificulta su uso en entornos de produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ArushCodes/Pragya-Preview
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Paper TinyStories (arXiv:2305.07759): https://arxiv.org/abs/2305.07759
