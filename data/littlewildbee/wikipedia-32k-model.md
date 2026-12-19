# littlewildbee/wikipedia-32k-model

## Resumen

`wikipedia-32k-model` es un modelo de lenguaje causal de tipo decoder-only desarrollado por el usuario littlewildbee, entrenado desde cero en PyTorch como proyecto de aprendizaje. El objetivo declarado por el autor no es competir con modelos grandes, sino comprender el pipeline completo de entrenamiento: tokenizacion, sharding de datos, entrenamiento distribuido, monitorizacion y checkpointing.

El modelo tiene aproximadamente 536 millones de parametros, 30 capas, una dimension oculta de 1024 y una ventana de contexto de solo 256 tokens. Utiliza componentes modernos como RMSNorm, SwiGLU y RoPE, junto con un tokenizador propio de 32.000 tokens. Se entreno con datos de Wikipedia y C4 en configuraciones de GPU de consumo (Google Colab y Kaggle).

Su relevancia es limitada desde el punto de vista de produccion: es un artefacto educativo que documenta de forma detallada el proceso de entrenamiento, con metricas por paso, health checks y scripts reutilizables, mas que un modelo competitivo para tareas reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (estilo GPT, pre-norm) |
| Parametros totales | ~536M (estimado a partir de la configuracion) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (pesos en fp16 durante el entrenamiento) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`ckpt_pt.pt`) |

## Arquitectura y entrenamiento

La arquitectura es un Transformer decoder-only pre-norm con 30 capas, `d_model` de 1024, 16 cabezas de atencion (dimension por cabeza de 64) y una FFN con tamano oculto de 4096 usando SwiGLU. Emplea RMSNorm para la normalizacion y RoPE para la codificacion posicional. La cabeza de salida esta atada a la matriz de embeddings de entrada. El vocabulario es de 32.000 tokens con un tokenizador personalizado (`tokenizer_32k.json`).

El entrenamiento se realizo con datos de Wikipedia (run inicial) y C4, tokenizados con el mismo tokenizador y almacenados como ficheros binarios fragmentados con metadatos de `start_step` y `tokens`. El muestreo dentro de cada shard es sin reemplazo y se reserva un 5% fijo de cada shard para validacion. La configuracion de entrenamiento incluye 2 GPU en Kaggle con PyTorch DDP y compresion de gradientes en fp16, precision mixta fp16 con GradScaler, `torch.compile` en modo max-autotune sin CUDA graphs, micro-batch de 4 secuencias por GPU con 16 pasos de acumulacion de gradientes, y un batch efectivo de 128 secuencias (32.768 tokens) por paso de optimizador. El optimizador es AdamW con beta 0.9 y 0.95, weight decay 0.1 en matrices, learning rate pico de 4.5e-4 con warmup lineal de 18.000 pasos y decaimiento coseno hasta el 10% del pico, con un horizonte de 600.000 pasos. El clipping de gradientes es de 1.0 y se guardan checkpoints cada 1.000 pasos, conservando los ultimos 5. Las ejecuciones iniciales se hicieron en Google Colab con una T4.

## Capacidades

- Generacion de texto autoregresiva en ingles.
- Modelo base sin ajuste por instrucciones ni por seguridad: no sigue instrucciones de forma fiable.
- No dispone de soporte documentado de tool calling ni de function calling.
- No dispone de soporte documentado de agentes ni de razonamiento multi-paso.
- Capacidad multilingue limitada al ingles.
- No dispone de modo de razonamiento explicito ni de etiquetas think.
- No dispone de capacidades de vision ni de audio.

## Casos de uso

- Experimentacion educativa sobre pipelines de entrenamiento: el repositorio incluye el script `train0.py`, los shards de C4 y la configuracion completa, lo que permite reproducir y modificar el entrenamiento desde cero para estudiar tokenizacion, DDP y monitorizacion.
- Analisis de metricas de entrenamiento: el fichero `train_metrics.csv` registra cada 15 pasos metricas como `loss`, `grad_norm`, `clip_frac`, `mfu`, `tok_s` y uso de GPU, y cada 480 pasos se ejecutan health checks con normas de gradiente por capa, lo que sirve para estudiar fenomenos como picos de loss o inestabilidad.
- Estudio de tokenizadores personalizados: el tokenizador de 32.000 tokens permite comparar su comportamiento frente a tokenizadores estandar en corpus en ingles como Wikipedia y C4.
- Pruebas de infraestructura de entrenamiento distribuido: la implementacion de DDP con compresion de gradientes en fp16 y `torch.compile` sirve como plantilla para validar configuraciones en entornos de recursos limitados (Kaggle, Colab).
- Generacion de texto de baja exigencia para tests de integracion: con un contexto de 256 tokens, el modelo puede usarse para validar pipelines de inferencia en PyTorch (carga de checkpoint, tokenizacion, decodificacion) sin requerir hardware de gran escala.
- Investigacion sobre atado de embeddings y componentes modernos: la combinacion de RMSNorm, SwiGLU, RoPE y embeddings atados en un modelo de 536M permite realizar estudios comparativos de ablacion a escala reducida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye campos de progreso y curvas de entrenamiento sin valores numericos concretos (marcadores como `[XX,XXX]` y `[X.XX]` sin rellenar).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB en fp16 para los pesos (~536M parametros), mas la memoria de activaciones y cache KV, que con un contexto de 256 tokens es reducida. En cuantizacion de 8 bits o 4 bits (no documentada oficialmente) el peso se reduciria a unos 0,5-0,3 GB.
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM es suficiente para inferencia; el entrenamiento se realizo en 2 GPU de Kaggle y en una T4 de Google Colab.
- Cabe en GPU de consumo: si, en tarjetas como GTX 1060 6GB, RTX 2060, RTX 3060, RTX 4090 y similares.
- Opciones de despliegue: el repositorio solo proporciona el checkpoint en PyTorch (`ckpt_pt.pt`) y el script de entrenamiento; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI. La inferencia requeriria cargar el checkpoint con PyTorch y el tokenizador `tokenizer_32k.json`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| wikipedia-32k-model | ~536M | 256 tokens | MIT | Hugging Face (PyTorch) | Proyecto educativo, sin instruction tuning |
| GPT-2 (small) | 124M | 1024 tokens | MIT | Hugging Face | Modelo base ampliamente usado, contexto mayor |
| GPT-2 (medium) | 355M | 1024 tokens | MIT | Hugging Face | Tamano comparable, contexto mayor |
| Pythia-410M | 410M | 2048 tokens | Apache 2.0 | Hugging Face | Suite de investigacion con checkpoints intermedios |

La comparativa se basa en caracteristicas publicas conocidas de esos modelos; no se dispone de datos de rendimiento del modelo evaluado para comparar metricas.

## Limitaciones y advertencias

- Modelo pequeno entrenado con recursos de computo limitados: puede producir texto fluido pero incorrecto, repetitivo o sin sentido.
- No ha recibido ajuste por instrucciones ni ajuste de seguridad; no debe usarse para tareas que requieran informacion precisa.
- Ventana de contexto de solo 256 tokens, muy inferior a la de modelos contemporaneos.
- Entrenado exclusivamente en ingles.
- Sesgos conocidos: no disponible; al entrenarse con Wikipedia y C4 es previsible que herede sesgos de esos corpus, aunque no se documentan analisis especificos.
- Riesgo de alucinacion alto, segun la propia model card.
- Licencia MIT: permite uso comercial con atribucion, pero el estado del modelo lo hace inadecuado para produccion.
- El repositorio ocupa 957,7 GB, en gran parte por los shards de C4 tokenizados; la descarga completa es poco practica.
- La model card contiene marcadores sin rellenar (pasos actuales, loss, perplexity, salidas de ejemplo), lo que indica que el proyecto esta en curso y sin evaluacion final.
- No se documenta soporte de cuantizacion ni formatos de despliegue estandar (GGUF, safetensors).

## Enlaces

- Hugging Face: https://huggingface.co/littlewildbee/wikipedia-32k-model
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
