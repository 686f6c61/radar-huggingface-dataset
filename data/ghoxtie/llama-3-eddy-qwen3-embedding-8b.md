# GhoXtie/Llama-3-EDDY-Qwen3-Embedding-8B

## Resumen

Llama-3-EDDY-Qwen3-Embedding-8B es un adaptador de embeddings basado en un MLP residual, desarrollado por Cyril Tsui dentro del proyecto independiente EDDY. Su funcion es mapear vectores de 4096 dimensiones producidos por Qwen3-Embedding-8B a los vectores que utiliza el codificador LLM2Vec de Meta Llama 3-8B Instruct, que es el que emplea el modelo de generacion de movimiento texto-a-movimiento ARDY de NVIDIA para el condicionamiento textual.

El adaptador permite sustituir el codificador LLM2Vec en tiempo de inferencia por Qwen3-Embedding-8B, de modo que los embeddings pueden calcularse en local o mediante una API, evitando mantener un codificador de texto de 8B en la GPU local durante la generacion de movimiento. El modelo tiene 33,6 millones de parametros entrenables y se distribuye como un unico archivo safetensors de aproximadamente 134 MB.

Es relevante porque desacopla el coste de computo del condicionamiento textual en pipelines de texto-a-movimiento: el codificador pesado puede ejecutarse fuera de la GPU de inferencia y el adaptador, mucho mas ligero, se aplica en el dispositivo. El proyecto es independiente y no esta respaldado por NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de embeddings MLP residual (skip lineal + 4096 -> 2048 -> 4096 con GELU) |
| Parametros totales | 33,6 millones (entrenables) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el adaptador opera sobre vectores de 4096 dimensiones, no sobre secuencias) |
| Tipos de cuantizacion | No disponible; el archivo se distribuye en safetensors y la carga de ejemplo usa float32 |
| Idiomas soportados | Ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`eddy_qwen3-embedding-8b_4096.safetensors`, ~134 MB) |

## Arquitectura y entrenamiento

El adaptador es una red MLP residual que transforma un vector de 4096 dimensiones en otro vector de 4096 dimensiones. La operacion aplicada es: normalizacion L2 de la entrada, un mapa lineal aprendido mas una rama MLP residual (LayerNorm, Linear 4096 a 2048, GELU, Dropout, Linear 2048 a 4096) y una reescalado final con estadisticas objetivo fijas por dimension (media y desviacion tipica calculadas solo sobre el split de entrenamiento). La capa de salida de la rama MLP se inicializa a cero sobre el skip lineal inicializado por ridge (lambda = 0,02). El entrenamiento usa AdamW durante 20.000 pasos con MSE estandarizado, perdida L2 en el espacio de ARDY y perdida coseno centrada.

El adaptador se ajusta sobre 131.922 pares de embeddings, cada uno con un vector de Qwen3-Embedding-8B y el vector bf16 de LLM2Vec para el mismo texto. Las fuentes son: 44.512 pares de HumanML3D (captions y prompts estilo stream), 47.410 etiquetas de SEED-Timeline-Annotations, 20.000 uniones por plantilla de etiquetas SEED consecutivas y 20.000 reescrituras libres por LLM de etiquetas SEED multi-evento. Los textos se separan por grupo de movimiento o contenido, de modo que todas las captions de un mismo movimiento quedan en el mismo split, y los textos de test de los benchmarks se excluyen del entrenamiento. La seleccion de modelo se hace con validacion SEED y multi-evento.

## Capacidades

- Mapeo de embeddings de texto de 4096 dimensiones entre dos espacios vectoriales (Qwen3-Embedding-8B y LLM2Vec-Meta-Llama-3-8B-Instruct-mntp-supervised).
- Condicionamiento textual para el modelo de generacion de movimiento ARDY-SOMA-RP-30FPS-Horizon60.
- Normalizacion automatica de la entrada y restauracion de la escala del vector objetivo.
- Integracion con `EddyTextEncoder`, que devuelve vectores `[B, 1, 4096]` con longitudes, cachea embeddings y devuelve ceros exactos para prompts vacios sin llamar al proveedor de embeddings.
- Soporte para calcular los embeddings de Qwen en local o mediante API (se probo OpenRouter).
- No es un modelo generativo de texto: no tiene capacidades de razonamiento, codigo, matematicas, vision ni tool calling.

## Casos de uso

- Generacion de movimiento texto-a-movimiento con ARDY: el adaptador permite alimentar ARDY con embeddings de Qwen3-Embedding-8B en lugar de LLM2Vec, reduciendo la VRAM necesaria en la GPU de inferencia al no tener que cargar el codificador LLM2Vec de 8B.
- Despliegue con codificador remoto: los embeddings de Qwen3-Embedding-8B se calculan en un servicio externo o en otra maquina y solo se envia el vector de 4096 dimensiones al nodo que ejecuta ARDY, donde se aplica el adaptador de 33,6 millones de parametros.
- Prototipado rapido de prompts de movimiento: al poder cambiar de proveedor de embeddings (local u OpenRouter) sin reentrenar ARDY, se pueden comparar descripciones en ingles de eventos unicos y multiples.
- Integracion en pipelines de animacion por lotes: el adaptador procesa lotes `[B, 4096]` en float32, lo que facilita generar animaciones para conjuntos grandes de descripciones en un servidor con GPU modesta.
- Investigacion sobre espacios de embeddings: el adaptador sirve como caso de estudio de mapeo entre espacios vectoriales de dos codificadores de texto distintos, con inicializacion ridge y rama residual.
- Demo interactiva con Gradio: el repositorio EDDY incluye una demo que permite introducir descripciones en ingles y obtener movimiento generado usando esta ruta de embeddings.
- Evaluacion comparativa de proveedores de embeddings: permite medir como afecta el proveedor (Qwen local frente a OpenRouter) a la calidad del movimiento resultante en las comprobaciones de validacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el adaptador MLP residual se evaluo en comprobaciones de movimiento de validacion con 5 semillas (500 prompts SEED de evento unico y 983 prompts multi-evento reescritos libremente), y que las puntuaciones del benchmark Kimodo, la comprobacion con OpenRouter y las mediciones de VRAM y extremo a extremo pertenecen a adaptadores lineales anteriores, no al adaptador residual publicado. No se proporcionan cifras numericas de esos resultados.

## Requisitos de hardware

- VRAM para el adaptador: el archivo pesa unos 134 MB; en float32 ocupa aproximadamente 0,13 GB, por lo que cabe en cualquier GPU consumer y puede ejecutarse en CPU.
- VRAM del pipeline completo: depende del modelo ARDY-SOMA-RP-30FPS-Horizon60 y del proveedor de embeddings; no se han publicado mediciones de VRAM para el adaptador residual.
- GPU recomendadas: no disponibles para el adaptador en si; al ser un MLP de 33,6 millones de parametros no requiere GPU de datacenter. La carga de ejemplo usa `device="cpu"`.
- Cabe en GPU consumer: si, en cualquier GPU con al menos unos cientos de MB libres, y tambien en CPU.
- Opciones de despliegue: carga mediante `eddy_encoder.load_adapter` del repositorio EDDY; no se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3-EDDY-Qwen3-Embedding-8B | 33,6 M | No aplica (vectores de 4096 dim.) | Adaptador Qwen3-Embedding-8B a LLM2Vec para ARDY | Apache-2.0 | Hugging Face y ModelScope |
| Qwen/Qwen3-Embedding-8B | 8B (modelo base) | No disponible | Codificador de embeddings de texto | No disponible en la informacion | Hugging Face |
| McGill-NLP/LLM2Vec-Meta-Llama-3-8B-Instruct-mntp-supervised | 8B (codificador objetivo) | No disponible | Codificador de embeddings usado por ARDY | No disponible en la informacion | Hugging Face |

No se conocen otros adaptadores publicos equivalentes para ARDY en la informacion disponible.

## Limitaciones y advertencias

- Solo se ha evaluado con descripciones de movimiento en ingles y con el checkpoint ARDY-SOMA-RP-30FPS-Horizon60; otros checkpoints de ARDY, idiomas y modelos de embeddings no se han evaluado.
- Los prompts multi-evento muestran la mayor perdida de calidad en las comprobaciones de benchmark, y las senas a nivel de dedo presentan algunos de los mayores errores vectoriales.
- La entrada debe ser Qwen3-Embedding-8B con 4096 dimensiones y sin prefijo de instruccion; el entrenamiento uso inferencia en bf16 y pooling del ultimo token. El tamano del vector lo comprueba `EddyTextEncoder`, pero la identidad del modelo es responsabilidad de quien llama.
- Con OpenRouter, los embeddings pasaron la comprobacion de movimiento de validacion pero puntuaron por debajo de LLM2Vec en las cinco semillas; otros proveedores no se han evaluado.
- No se ha medido el efecto de imperativos, descripciones en primera o segunda persona, palabras sueltas, negacion ni duraciones en el prompt.
- Los pesos de Qwen y LLM2Vec no se incluyen en el repositorio; el adaptador solo contiene el mapeo entre espacios.
- El proyecto es independiente y no esta hecho ni respaldado por NVIDIA.
- Riesgo de alucinacion: no aplica directamente, al no ser un modelo generativo de texto, pero errores en el mapeo de embeddings pueden producir movimientos incoherentes con la descripcion.
- La licencia Apache-2.0 permite uso comercial, pero deben respetarse las licencias de los modelos base y del modelo ARDY utilizados en el pipeline.

## Enlaces

- Hugging Face: https://huggingface.co/GhoXtie/Llama-3-EDDY-Qwen3-Embedding-8B
- Repositorio EDDY en GitHub: https://github.com/Xyri1/EDDY
- Demo Gradio de EDDY: https://github.com/Xyri1/EDDY/tree/main/demo
- ModelScope: https://modelscope.cn/models/CyrilTsui/Llama-3-EDDY-Qwen3-Embedding-8B
- Modelo base Qwen3-Embedding-8B: https://huggingface.co/Qwen/Qwen3-Embedding-8B
- Modelo ARDY de NVIDIA: https://github.com/nv-tlabs/ardy
