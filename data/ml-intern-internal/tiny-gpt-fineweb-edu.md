# ml-intern-internal/tiny-gpt-fineweb-edu

## Resumen

`tiny-gpt-fineweb-edu` es un modelo de lenguaje de tipo GPT-2 desarrollado por el usuario `ml-intern-internal` y entrenado desde cero sobre el conjunto de datos FineWeb-Edu (configuración `sample-10BT`). Con aproximadamente 19,4 millones de parámetros, 8 capas, dimensión de modelo 256 y 8 cabezas de atención, se presenta explícitamente como una demostración a escala reducida ("budget-scale demo") de una receta de preentrenamiento completa de 350M parámetros y 20B tokens.

El modelo resuelve un problema de ingeniería, no de producto: sirve para validar pipelines de preentrenamiento (tokenización, empaquetado, bucle de entrenamiento, registro de métricas y subida al Hub) en una sola GPU A10G en menos de una hora, consumiendo unos 98,3M de tokens. La misma receta, sin cambios de código, escala a la configuración completa de 350M parámetros y 20B tokens en una A100-80GB.

Es relevante ahora por su valor didáctico y de reproducibilidad: documenta de forma exhaustiva hiperparámetros, presupuesto de cómputo y costes estimados, y se apoya en el corpus FineWeb-Edu (arXiv:2406.17557), un dataset de referencia para entrenamiento de modelos pequeños de alta calidad. No obstante, el propio autor advierte de que, con 19M de parámetros y 98M de tokens, no es un modelo de lenguaje utilizable en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 style: embeddings posicionales aprendidos, atención causal, MLP con GELU |
| Parametros totales | ~19,4M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el script sube modelo y tokenizador al Hub, formato no especificado) |

Otros datos técnicos de la model card: 8 capas, `d_model` 256, 8 cabezas de atención, vocabulario de 50.257 tokens con BPE de GPT-2 (`openai-community/gpt2`).

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only al estilo GPT-2 con embeddings posicionales aprendidos, atención causal y MLP con activación GELU. El vocabulario es el BPE de GPT-2 (50.257 tokens) y la ventana de contexto es de 1024 tokens. No emplea mecanismos MoE, attention lineal ni decodificación especulativa.

El entrenamiento parte de cero sobre `HuggingFaceFW/fineweb-edu` (configuración `sample-10BT`, split `train`), en modo streaming. Los documentos se tokenizan con BPE de GPT-2 sin tokens especiales añadidos, con un tope de 8192 tokens por documento, se separan con el token EOS y se empaquetan en bloques contiguos de 1024 tokens sin padding ni truncado intermedio. Se consumen ~98,3M de tokens (unos 9.600 bloques empaquetados) y se reservan 65.536 tokens finales para validación. El optimizador es AdamW con β=(0,9, 0,95), weight decay 0,1 y modo fused; tasa de aprendizaje 6e-4 con 100 pasos de warmup y decaimiento coseno hasta el 10% del pico; batch efectivo de 64 secuencias × 1024 tokens = 65.536 tokens (micro-batch 32 × acumulación de gradiente 2); 1500 pasos (~5 tokens por parámetro); precisión bf16 con pesos maestros en fp32; dropout 0,0 y recorte de gradiente 1,0. El registro se realiza con `trackio`. No se documenta RLHF, DPO ni ajuste por instrucciones.

## Capacidades

- Generación de texto autoregresiva básica con contexto de 1024 tokens.
- Capacidad de modelado del lenguaje a escala de juguete: útil para inspeccionar curvas de pérdida y comportamiento de validación, no para generar texto coherente de forma fiable.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles (idiomas no especificados).
- No se documentan capacidades especiales (modo de razonamiento, visión, audio) ni etiquetas think.
- El script de entrenamiento incluye generación de una muestra tras el entrenamiento como comprobación cualitativa.

## Casos de uso

- Validación de pipelines de preentrenamiento: ejecutar `SMOKE=1 MICRO_BS=2 python train.py` en CPU para comprobar en 3 pasos que la tokenización, el empaquetado y el bucle de entrenamiento funcionan antes de lanzar una ejecución mayor.
- Pruebas de integración con el Hub: el script sube el modelo y el tokenizador al repositorio configurado en `HUB_MODEL_ID`, por lo que sirve para verificar el ciclo completo de entrenamiento, registro en `trackio` y publicación.
- Calibración de hiperparámetros a bajo coste: con ~30–45 minutos de GPU A10G se pueden probar tasas de aprendizaje, warmup o tamaño de batch antes de comprometer las ~100 horas de GPU de la configuración de 350M.
- Docencia y formación en entrenamiento de LLM: la receta documenta paso a paso optimizador, precisión mixta, empaquetado de secuencias y presupuesto de FLOPs, lo que la hace adecuada como material de laboratorio.
- Análisis de curvas de pérdida y escalado: permite estudiar el comportamiento de la pérdida con ~5 tokens por parámetro y compararlo con la configuración de ~56 tokens por parámetro para discutir la optimalidad Chinchilla.
- Estimación de costes de cómputo: los datos de FLOPs por paso (7,5 × 10¹² en el demo; ~1,1 × 10¹⁵ en la configuración completa) permiten proyectar tiempos y costes en distintos aceleradores antes de reservar recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~19,4M de parámetros en bf16 el peso ocupa aproximadamente 39 MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas para entrenamiento: una A10G para el demo (~30–45 minutos, 1500 pasos a ~0,6–0,8 s/paso con 10–15 TFLOP/s efectivos); una A100-80GB para la configuración completa de 350M/20B tokens (~100 horas de GPU, ~9 s/paso).
- Cabe en GPU consumer: sí para el demo; la configuración completa requiere una A100-80GB según la model card.
- Opciones de despliegue: no se documentan servidores de inferencia (vLLM, llama.cpp, Ollama, TGI); el flujo previsto es el script `train.py` con PyTorch, `transformers`, `datasets`, `trackio` y `numpy`.
- Latencia y throughput: no disponibles para inferencia. En entrenamiento, el demo se estima en ~0,6–0,8 s por paso en A10G y la configuración completa en ~9 s por paso en A100.
- Nota de memoria: para la configuración completa se recomienda `GRAD_CKPT=1` si la memoria de activaciones es ajustada (aproximadamente un 30% más lento). El script es de proceso único; para multi-GPU hay que envolver el bucle en DDP (accelerate o torchrun), no incluido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny-gpt-fineweb-edu | ~19,4M | 1024 | ~98,3M tokens (FineWeb-Edu) | no disponible | Hugging Face |
| GPT-2 small (referencia de arquitectura) | 124M | 1024 | ~40B tokens (WebText) | no disponible en la informacion proporcionada | Hugging Face |
| Configuracion completa de la misma receta | 350M | 1024 | ~20B tokens (FineWeb-Edu) | no disponible | No publicada como pesos |

La comparación con GPT-2 small es pertinente porque el modelo reutiliza su tokenizador y su arquitectura, pero con un sexto de los parámetros y tres órdenes de magnitud menos de tokens de entrenamiento. No se dispone de datos de benchmarks que permitan comparar rendimiento.

## Limitaciones y advertencias

- El autor indica explícitamente que el modelo no es un modelo de lenguaje utilizable con 19M de parámetros y 98M de tokens; su propósito es validar pipelines.
- Riesgo de alucinación y de generación incoherente muy elevado por la escala reducida del entrenamiento (~5 tokens por parámetro).
- Sesgos conocidos: no documentados; el corpus FineWeb-Edu está filtrado por calidad educativa, pero no se detallan análisis de sesgo.
- Limitaciones de contexto: ventana fija de 1024 tokens; los documentos se truncan a 8192 tokens antes del empaquetado.
- Idiomas soportados: no disponibles; el tokenizador es el BPE de GPT-2, orientado principalmente a inglés.
- Restricciones de licencia: la licencia no está especificada en la información disponible, por lo que no se puede confirmar el uso comercial.
- En producción: no usar como modelo de servicio; el script de entrenamiento es de proceso único y no incluye paralelismo multi-GPU.
- Los repositorios de destino (`HUB_MODEL_ID`, `TRACKIO_SPACE_ID`) deben configurarse antes de lanzar el entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ml-intern-internal/tiny-gpt-fineweb-edu
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Paper de FineWeb-Edu: https://arxiv.org/abs/2406.17557
- Tokenizador base GPT-2: https://huggingface.co/openai-community/gpt2
- ML Intern (herramienta citada en la model card): https://hf.co/chat?mode=ml-intern
