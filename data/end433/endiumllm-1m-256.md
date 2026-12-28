# end433/EndiumLLM-1M-256

## Resumen

EndiumLLM-1M-256 es un modelo de lenguaje de tipo Transformer decoder-only desarrollado por Endium, entrenado desde cero sobre el conjunto de datos TinyStories. Con aproximadamente 1,02 millones de parametros, el modelo explora el limite inferior de capacidad de generacion de lenguaje en arquitecturas Transformer muy pequenas, orientado a la generacion de texto corto en ingles y a la experimentacion educativa con modelos de lenguaje.

El modelo emplea una arquitectura compacta con 4 capas, dimension de embedding de 128, 4 cabezas de atencion y una dimension de feed-forward de 448, con una longitud de contexto de 256 tokens y un vocabulario de 2.048 tokens mediante tokenizador Byte-Level BPE. Los pesos estan en formato safetensors, con una version GGUF tambien disponible, y el entrenamiento se realizo en una GPU de consumo NVIDIA GeForce GTX 1050 de 3 GB, lo que demuestra la viabilidad de entrenar modelos desde cero con recursos muy limitados.

Es relevante ahora como referencia de investigacion sobre modelos de lenguaje a escala minima: sirve para estudiar el comportamiento de la modelizacion autorregresiva, el diseno de tokenizadores y las tecnicas de entrenamiento eficiente en hardware de consumo, sin pretensiones de utilidad en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con self-attention causal |
| Parametros totales | 1.022.464 (~1,02 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | No disponible (existe version GGUF; niveles de cuantizacion no especificados) |
| Idiomas soportados | Ingles (en) |
| Licencia | Other (no especificada en el repositorio) |
| Formato de pesos | Safetensors y GGUF |

Configuracion adicional: dimension de embedding 128, 4 capas, 4 cabezas de atencion, dimension feed-forward 448, vocabulario 2.048 tokens, activacion GELU, normalizacion Pre-LayerNorm, dropout 0,1, embeddings de entrada y salida con pesos compartidos (tied embeddings), tokenizador Byte-Level BPE, framework PyTorch.

## Arquitectura y entrenamiento

El modelo es un Transformer decoder-only autorregresivo con self-attention causal y una red feed-forward, con funcion de activacion GELU y Pre-LayerNorm. Utiliza embeddings ligados: la matriz de embedding de tokens y la proyeccion de salida del modelo de lenguaje comparten pesos, lo que reduce el numero de parametros. La dimension de embedding es de 128, con 4 capas y 4 cabezas de atencion, y una dimension de feed-forward de 448. El contexto maximo es de 256 tokens y el vocabulario de 2.048 tokens mediante Byte-Level BPE.

El entrenamiento se realizo desde cero sobre el dataset TinyStories de Ronen Eldan y Yuanzhi Li, con objetivo de prediccion del siguiente token y optimizador AdamW. La ejecucion se llevo a cabo en una NVIDIA GeForce GTX 1050 de 3 GB, en PyTorch. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni la existencia de fases de RLHF, DPO o ajuste instruccional.

## Capacidades

- Generacion de texto autoregresiva en ingles, orientada a historias cortas y frases simples.
- Generacion de narrativas cortas en el estilo del dataset TinyStories, con vocabulario limitado a 2.048 tokens.
- Razonamiento, matematicas y conocimiento factual: no disponibles de forma fiable.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Capacidades de vision o audio: no disponibles.
- Modo de pensamiento (etiquetas think): no disponible.

## Casos de uso

- Experimentacion educativa con Transformers: el modelo permite estudiar de principio a fin el ciclo de entrenamiento desde cero, la tokenizacion Byte-Level BPE y la generacion autorregresiva en un entorno de hardware de consumo.
- Generacion de cuentos cortos en ingles: con prompts del tipo "Once upon a time, there was a little robot.", el modelo produce historias breves dentro del estilo TinyStories, adecuadas para demostraciones y pruebas de concepto.
- Investigacion sobre tokenizadores: su vocabulario de 2.048 tokens y tokenizador Byte-Level BPE lo convierten en un banco de pruebas para analizar el efecto del tamano de vocabulario en modelos pequenos.
- Docencia en cursos de aprendizaje profundo: el modelo cabe en cualquier GPU de consumo y el checkpoint es pequeno, lo que facilita ejercicios practicos de carga de pesos, inferencia y ajuste de parametros de generacion.
- Estudios de escalado (scaling laws): sirve como punto de referencia en la extrema inferior de la curva de capacidad frente a numero de parametros y tokens.
- Pruebas de despliegue local ligero: su formato GGUF y su tamano minimo permiten validar pipelines de inferencia en CPU o GPU de gama baja con llama.cpp u Ollama.
- Evaluacion de fenomenos de degeneracion: util para estudiar repeticion, incoherencia narrativa y perdida de consistencia contextual en modelos de muy baja capacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en precision completa (FP32) para los pesos del modelo; el consumo real vendra determinado por el runtime y el contexto de 256 tokens.
- GPU recomendadas: cualquier GPU con soporte CUDA, incluida la NVIDIA GeForce GTX 1050 de 3 GB usada en el entrenamiento; tambien funciona en CPU.
- Cabe en cualquier GPU de consumo, incluso integradas, y en CPU sin requisitos apreciables de memoria.
- Opciones de despliegue: PyTorch con la implementacion de arquitectura personalizada incluida en el repositorio; GGUF para llama.cpp u Ollama. No es directamente compatible con `AutoModelForCausalLM` de Hugging Face sin la implementacion de modelo personalizada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EndiumLLM-1M-256 | ~1,02 M | 256 tokens | TinyStories, desde cero | Other (no especificada) | Hugging Face, safetensors y GGUF |
| Modelos TinyStories de referencia (Ronen Eldan y Yuanzhi Li) | Del orden de 1 M a 33 M segun variante | No disponible en esta ficha | TinyStories | No disponible en esta ficha | Publicaciones y artefactos de investigacion |
| Modelos de lenguaje pequenos instruccionales (rango 1-100 M) | Variable | Variable | Diversos | Diversas | Hugging Face |

No se dispone de datos de rendimiento comparativo ni de especificaciones verificadas de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Gramatica y estructura de frases inconsistentes, con repeticiones de palabras y frases.
- Progresion narrativa ocasionalmente incoherente y nombres o pronombres de personajes inconsistentes.
- Consistencia contextual limitada, restringida por los 256 tokens de contexto.
- Ausencia de conocimiento factual fiable y de capacidades de razonamiento.
- Alto riesgo de alucinacion: las salidas no deben tratarse como informacion verificada.
- Solo soporta ingles.
- Licencia "other" sin especificar: no se permite asumir uso comercial sin consultar la informacion de licencia del repositorio.
- El checkpoint no es directamente compatible con `AutoModelForCausalLM` de Hugging Face sin la implementacion de arquitectura personalizada del autor.
- El recuento de parametros no esta verificado por la plataforma; no debe usarse para inferir el tamano de los pesos ni la VRAM necesaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/end433/EndiumLLM-1M-256
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Articulo TinyStories (Ronen Eldan y Yuanzhi Li): no disponible en la informacion proporcionada
