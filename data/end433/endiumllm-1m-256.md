# end433/EndiumLLM-1M-256

## Resumen

EndiumLLM-1M-256 es un modelo de lenguaje autoregresivo de tipo transformer decoder-only desarrollado por end433 dentro de la iniciativa Endium AI. Se entrenó desde cero sobre el conjunto de datos TinyStories y está orientado a la generación de texto corto en inglés y a la experimentación con modelos de lenguaje muy pequenos. Con 1.284.608 parámetros según los metadatos del Hub (la model card declara ~1,02 M, discrepancia que conviene tener en cuenta), representa un experimento de hasta dónde puede llegar un transformer diminuto entrenado en hardware de consumo.

El modelo emplea una arquitectura compacta con dimensión de embedding de 128, 4 capas, 4 cabezas de atención, dimensión feed-forward de 448, activación GELU, normalización Pre-LayerNorm, dropout de 0,1 y pesos de embedding compartidos (tied embeddings). El vocabulario es de 2.048 tokens con tokenizador Byte-Level BPE y la longitud de contexto es de 256 tokens, de ahí el sufijo "256" del identificador.

Su relevancia es principalmente educativa y de investigación: sirve como banco de pruebas reproducible para estudiar el modelado autoregresivo, el desarrollo de tokenizadores y el despliegue ligero en local. No está pensado para tareas de producción que requieran conocimiento factual, razonamiento o consistencia narrativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only autoregresivo |
| Parametros totales | 1.284.608 segun metadatos del Hub (la model card declara 1.022.464, ~1,02 M) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos en safetensors; no se publican versiones cuantizadas) |
| Idiomas soportados | ingles (en) |
| Licencia | other (la model card indica que la licencia no esta especificada; consultar el repositorio antes de redistribuir o usar comercialmente) |
| Formato de pesos | safetensors (model.safetensors), con config.json, tokenizer.json, tokenizer_config.json y generation_config.json |

Otros datos tecnicos declarados: dimensión de embedding 128, 4 capas, 4 cabezas de atención, dimensión feed-forward 448, GELU, Pre-LayerNorm, dropout 0,1, embeddings atados, vocabulario de 2.048 tokens con Byte-Level BPE, framework PyTorch.

## Arquitectura y entrenamiento

EndiumLLM-1M emplea un transformer decoder-only estándar con self-attention causal y red feed-forward. Los detalles concretos son: embedding de 128 dimensiones, 4 capas, 4 cabezas de atención, proyección feed-forward de 448 y activación GELU, con normalización Pre-LayerNorm y dropout de 0,1. Los pesos de la matriz de embedding de tokens y de la proyección de salida del modelo de lenguaje están atados, lo que reduce el número de parámetros efectivos. El vocabulario de 2.048 tokens se construyó con un tokenizador Byte-Level BPE propio.

El entrenamiento se realizó desde cero sobre TinyStories (el dataset de Ronen Eldan y Yuanzhi Li), con objetivo de predicción del siguiente token y optimizador AdamW, en PyTorch sobre una NVIDIA GeForce GTX 1050 de 3 GB. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset procesado ni si hubo etapas de RLHF o DPO; todo apunta a un entrenamiento puramente de preentrenamiento supervisado por el siguiente token. Como innovación destacable no se documentan técnicas como decodificación especulativa ni atención lineal: el proyecto se centra en la construcción de un modelo diminuto reproducible en hardware de consumo.

## Capacidades

- Generación de texto autoregresiva en inglés a partir de un prompt (por ejemplo, "Once upon a time, there was a little robot.").
- Generación de historias cortas sencillas, gracias al dominio de TinyStories.
- Modelado del lenguaje a nivel de patrón: continuar frases y mantener una estructura narrativa muy básica.
- Uso educativo para estudiar arquitecturas transformer y modelado autoregresivo.
- Inferencia local ligera mediante un script de generación propio (`generate.py`) con parámetros de generación ajustables.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, modo "thinking", visión, audio ni capacidades multilingües (solo inglés).

## Casos de uso

- Experimentación educativa con transformers: usar el modelo para estudiar el comportamiento de la atención causal, el efecto de los tied embeddings y la dinámica de entrenamiento en modelos de ~1 M de parámetros, con coste computacional mínimo.
- Generación de microhistorias en inglés: completar prompts como "Once upon a time..." en demos o proyectos de aficionados donde se requiere un generador de texto extremadamente ligero y reproducible.
- Pruebas de tokenizadores BPE: analizar cómo un vocabulario de 2.048 tokens con Byte-Level BPE afecta a la coherencia y la longitud de las secuencias en textos narrativos sencillos.
- Validación de pipelines de inferencia en PyTorch: integrar el checkpoint y su implementación de arquitectura personalizada en un entorno de pruebas para verificar carga de safetensors, configuración y generación, dado que no es compatible directamente con `AutoModelForCausalLM` estándar.
- Prototipado de despliegue local en hardware modesto: ejecutar el modelo en portátiles o GPUs antiguas (por ejemplo, GTX 1050 de 3 GB, el mismo hardware de entrenamiento) para probar flujos de generación offline sin dependencias de servicios en la nube.
- Banco de comparación de entrenamiento desde cero: emplear el modelo como línea base en estudios sobre escalado, número de tokens de entrenamiento y efectos del dropout en modelos diminutos, replicando el pipeline con otros conjuntos o hiperparámetros.
- Demostración interactiva en docencia: presentar un chat de texto muy limitado para ilustrar de forma tangible las limitaciones de un modelo con contexto de 256 tokens y sin conocimiento factual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida; con ~1,3 M de parámetros en fp32 el peso ocupa unos 5 MB, por lo que la inferencia cabe en cualquier GPU moderna o incluso en CPU.
- GPU recomendadas: cualquiera con al menos 3 GB de VRAM. El propio autor entrenó el modelo en una NVIDIA GeForce GTX 1050 de 3 GB.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer (GTX 1050, RTX 2060, RTX 3060, RTX 4090, etc.) con amplio margen.
- Opciones de despliegue: PyTorch con la implementación de arquitectura propia y el script `generate.py` del proyecto. No se documenta compatibilidad directa con vLLM, llama.cpp, Ollama o TGI, y la model card advierte que no es compatible con `AutoModelForCausalLM` estándar sin una implementación personalizada. No se publican formatos GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Compatibilidad estandar |
|---|---|---|---|---|---|
| EndiumLLM-1M-256 | ~1,02 M (1.284.608 segun Hub) | 256 tokens | Ingles | other (no especificada) | No, requiere implementacion propia |
| TinyStories modelos minimos (referencia del dataset) | no disponible en la informacion proporcionada | no disponible | Ingles | no disponible | no disponible |
| Otros modelos tiny decoder-only | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos concretos de benchmarks o especificaciones de modelos directamente comparables (mismo tamaño y misma tarea) para construir una comparativa cuantitativa fiable. La referencia conceptual más cercana es la familia de modelos entrenados sobre TinyStories, dado que es el dataset del propio modelo.

## Limitaciones y advertencias

- Gramática y estructura de frases inconsistentes.
- Repetición de palabras y frases.
- Progresión narrativa ocasionalmente incoherente.
- Nombres de personajes y pronombres inconsistentes.
- Consistencia contextual limitada, agravada por una ventana de solo 256 tokens.
- Sin conocimiento factual ni capacidades de razonamiento fiables; las salidas no deben tratarse como información verificada.
- Solo inglés; no se documenta soporte multilingüe.
- Licencia "other" sin especificar en la model card: no se garantiza el uso comercial ni la redistribución; consultar el repositorio antes de emplearlo en producción.
- El checkpoint no carga directamente con `AutoModelForCausalLM` de Hugging Face; es necesaria la implementación de arquitectura del proyecto.
- Discrepancia en el recuento de parámetros entre la model card (~1,02 M) y los metadatos del Hub (1.284.608): verificar contra el archivo `config.json` y el safetensors real antes de dimensionar recursos.
- Riesgo alto de alucinación fuera del dominio TinyStories; no apto para atención al cliente, generación de código, matemáticas ni tareas de agentes.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: modelo muy reciente y sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/end433/EndiumLLM-1M-256
- Dataset TinyStories (referencia citada en la model card): no se proporciona enlace en la informacion disponible
- Paper de TinyStories (Ronen Eldan y Yuanzhi Li): no se proporciona enlace en la informacion disponible
- Repositorio de código, demos o blog del proyecto Endium AI: no se proporciona enlace en la informacion disponible
