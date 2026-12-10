# aspect-ratio-scaling/fullattnres-muon-lr2e-3-llama-400M-L32-pretrain

## Resumen

El modelo `fullattnres-muon-lr2e-3-llama-400M-L32-pretrain` es un checkpoint de investigación publicado por el usuario `aspect-ratio-scaling` en Hugging Face. Se trata de un modelo de lenguaje causal (causal-lm) de tipo transformer, con una arquitectura basada en Llama, aproximadamente 400 millones de parámetros y 32 capas (indicado por el sufijo L32). El nombre sugiere que incorpora alguna variante de atención denominada "fullattnres" y que fue entrenado con el optimizador Muon con una tasa de aprendizaje de 2e-3.

El modelo se distribuye como checkpoint distribuido en bruto (raw-checkpoint) generado con la librería OLMo-core, no como un export estándar de Hugging Face. No está pensado para su uso directo mediante `from_pretrained()`, sino que requiere las utilidades de carga de OLMo-core. El repositorio incluye únicamente el paso de entrenamiento `step7600`, el tokenizador y 110 archivos que suman 1,68 GiB.

Por su naturaleza (checkpoint intermedio de un experimento de preentrenamiento sobre escalado de aspect ratio y variantes de atención), es relevante para investigadores que quieran reproducir o analizar experimentos de arquitectura y optimización, no para aplicaciones de producción. No hay información publicada sobre benchmarks, idiomas, licencia ni capacidades finales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal basado en Llama, con variante de atención "fullattnres" (detalle no disponible) |
| Parametros totales | Aproximadamente 400M (según nombre del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoint en bruto, sin versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Checkpoint distribuido OLMo-core (raw-checkpoint); no safetensors estándar ni GGUF |
| Numero de capas | 32 (sufijo L32) |
| Optimizador | Muon (lr 2e-3, según nombre) |
| Paso de entrenamiento incluido | step7600 |
| Tamano del repositorio | 1,68 GiB (110 archivos) |
| Libreria | olmo-core |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal de tipo Llama con 32 capas y aproximadamente 400 millones de parámetros. El identificador "fullattnres" apunta a una modificación del mecanismo de atención (posiblemente "full attention residual" o alguna variante de atención completa con conexiones residuales específicas), aunque la model card no detalla en qué consiste exactamente. El entrenamiento se realizó con el optimizador Muon con una tasa de aprendizaje de 2e-3, un optimizador ortogonal reciente orientado a matrices de pesos en lugar de actualizaciones elemento a elemento.

El checkpoint corresponde a un experimento de preentrenamiento ("pretrain") dentro de un estudio sobre escalado de aspect ratio ("depthbench"), y solo se conserva el paso 7600. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO o SFT. El repositorio preserva el layout original del directorio de entrenamiento para reproducibilidad, e incluye el directorio del tokenizador.

## Capacidades

- Generación de texto causal (causal-lm): el modelo está entrenado para predecir el siguiente token, por lo que puede generar texto autoregresivamente.
- Capacidad de razonamiento, código o matemáticas: no documentada ni evaluada en la información disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Capacidades especiales (thinking mode, visión, audio): no disponibles.
- Uso previsto: investigación y reproducibilidad de experimentos de arquitectura y optimización, no uso directo en producción.

## Casos de uso

- Reproducción de experimentos de arquitectura: investigadores pueden cargar el checkpoint con `load_model_and_optim_state()` de OLMo-core para continuar el entrenamiento o comparar la variante "fullattnres" frente a atención estándar. Es adecuado porque el layout original se preserva íntegro.
- Estudio del optimizador Muon: permite analizar el efecto de Muon con lr 2e-3 sobre un modelo de 400M y 32 capas, comparando curvas de pérdida con optimizadores como AdamW.
- Análisis de escalado de aspect ratio: el experimento "depthbench" sugiere estudiar cómo varía el rendimiento al cambiar la relación profundidad/anchura; este checkpoint sirve como punto de referencia a 32 capas.
- Conversión y exportación: el repositorio está pensado para "later conversion if needed", de modo que se puede usar como base para generar un export estándar de Hugging Face o GGUF y evaluar el modelo resultante.
- Fine-tuning posterior: al ser un checkpoint de preentrenamiento, puede servir de inicialización para tareas downstream (SFT, clasificación) una vez convertido a un formato compatible con frameworks habituales.
- Auditoría de tokenizador: el directorio `tokenizer/` incluido permite inspeccionar el vocabulario y el comportamiento de tokenización del experimento sin necesidad de cargar los pesos.
- Docencia y divulgación: útil para mostrar el flujo completo de un checkpoint OLMo-core distribuido y las diferencias frente a un export `from_pretrained()`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~400M parámetros, en fp32 requiere ~1,6 GB, en fp16/bf16 ~0,8 GB y en cuantización de 8 bits ~0,4 GB (estimación teórica a partir del tamaño; no confirmada por el autor).
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para inferencia en precisión reducida; para entrenamiento o carga del checkpoint distribuido completo se recomienda A100, H100 o GPUs con 24 GB o más (RTX 3090/4090).
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, etc., una vez convertido a un formato estándar.
- Opciones de despliegue: el checkpoint en bruto requiere OLMo-core (`load_model_and_optim_state()`). Para vLLM, llama.cpp, Ollama o TGI sería necesaria una conversión previa a safetensors/GGUF, no incluida en el repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| fullattnres-muon-lr2e-3-llama-400M-L32-pretrain | ~400M | No disponible | No disponible | Checkpoint OLMo-core | Repo HF (0 descargas) |
| TinyLlama 1.1B | 1,1B | 2048 | Apache 2.0 | Safetensors, GGUF | Ampliamente disponible |
| Llama 3.2 1B | 1,2B | 128k | Llama 3.2 Community License | Safetensors, GGUF | Disponible en HF |
| OLMo 1B | 1,2B | 2048 | Apache 2.0 | Safetensors | Disponible en HF |

La comparación es orientativa: los modelos alternativos son exports estándar listos para usar, mientras que este checkpoint es un artefacto de investigación sin evaluación pública. No se dispone de datos de rendimiento para comparar.

## Limitaciones y advertencias

- No es un export `from_pretrained()`: requiere OLMo-core y utilidades específicas para cargarlo; no funciona directamente con transformers, vLLM o llama.cpp.
- Solo contiene el paso 7600: no es un modelo final ni se ha publicado una evaluación de calidad.
- Licencia no especificada: no se puede asumir uso comercial; hay que contactar con el autor antes de cualquier uso en producción.
- Idiomas no declarados: se desconoce la cobertura lingüística y la calidad en castellano.
- Riesgo de alucinación y sesgos: no evaluado; al ser un modelo de preentrenamiento pequeño, es esperable una fiabilidad baja en tareas factuales.
- Sin benchmarks ni model card detallada: no hay evidencia pública de rendimiento en MMLU, HumanEval, GSM8K ni tareas similares.
- Repositorio con 0 descargas y 0 likes: no hay validación por parte de la comunidad.
- El nombre sugiere una innovación de atención ("fullattnres") no documentada; su comportamiento real no está verificado de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aspect-ratio-scaling/fullattnres-muon-lr2e-3-llama-400M-L32-pretrain
- Repositorio OLMo-core (librería de carga): https://github.com/allenai/OLMo-core
- Documentación de OLMo-core: https://olmo-core.readthedocs.io/
- Optimizador Muon (referencia): https://github.com/KellerJordan/Muon
