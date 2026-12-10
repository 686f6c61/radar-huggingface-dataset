# aspect-ratio-scaling/hc-muon-lr1e-3-llama-400M-L24-pretrain

## Resumen

hc-muon-lr1e-3-llama-400M-L24-pretrain es un checkpoint de investigación publicado por el usuario aspect-ratio-scaling en Hugging Face. Se trata de un modelo de lenguaje causal de tipo Llama con aproximadamente 400 millones de parámetros y 24 capas, entrenado desde cero (pretraining) con el framework OLMo-core. El nombre indica que se empleó el optimizador Muon con una tasa de aprendizaje de 1e-3, y que forma parte de un estudio más amplio sobre escalado de aspect ratio (la relación entre dimensión de modelo y número de capas).

El repositorio no contiene un modelo listo para usar con `from_pretrained()`, sino los ficheros crudos de un checkpoint distribuido correspondientes al paso 7600 del entrenamiento, junto con el tokenizador. Está pensado para reproducibilidad y para su posterior conversión mediante las utilidades de OLMo-core (`load_model_and_optim_state()`).

Su relevancia es fundamentalmente académica: sirve como artefacto de un experimento controlado sobre optimizadores y proporciones de arquitectura, no como un modelo de producción. No hay información publicada sobre datos de entrenamiento, benchmarks, licencia o idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Llama (causal-LM), entrenado con OLMo-core |
| Parametros totales | ~400M (según el nombre del modelo; no confirmado en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint crudo, sin exportaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | Checkpoint distribuido nativo de OLMo-core (110 ficheros, 2,30 GiB); no es safetensors ni GGUF |
| Capas | 24 (según el nombre del modelo) |
| Optimizador | Muon, learning rate 1e-3 (según el nombre del modelo) |
| Paso de entrenamiento incluido | step7600 |
| Tokenizador | Incluido en el directorio `tokenizer/` |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de estilo Llama con 24 capas y aproximadamente 400 millones de parámetros, entrenado con la librería OLMo-core del ecosistema AllenAI. El nombre del repositorio codifica las decisiones experimentales: el prefijo "hc" y "muon" apuntan al uso del optimizador Muon (un optimizador basado en ortogonalización de actualizaciones, alternativo a AdamW) con learning rate 1e-3, y "L24" fija la profundidad en 24 capas. El prefijo "aspect-ratio-scaling" sugiere que el checkpoint forma parte de un barrido que estudia cómo escalar conjuntamente la anchura y la profundidad del modelo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, si hubo fases de RLHF/DPO o qué innovaciones técnicas adicionales se aplicaron. El checkpoint corresponde al paso 7600 y se distribuye en su formato distribuido original (110 ficheros) para preservar la reproducibilidad del experimento y permitir una conversión posterior si fuera necesario. No se incluye el directorio `wandb/` con los registros de entrenamiento.

## Capacidades

- Generación de texto causal (causal-LM): es la única capacidad declarada explícitamente por las etiquetas del repositorio.
- No hay evidencia publicada de soporte de tool calling, function calling ni razonamiento multi-paso.
- No hay evidencia publicada de capacidades multilingües ni de un conjunto de idiomas definido.
- No hay evidencia publicada de modo thinking, visión, audio ni otras modalidades.
- Al ser un checkpoint de pretraining de 400M de parámetros y 7600 pasos, es esperable que sus capacidades de instrucción sean muy limitadas, pero este extremo no está documentado y no debe asumirse sin evaluación.

## Casos de uso

- Reproducción de experimentos de escalado: cargar el checkpoint con `load_model_and_optim_state()` de OLMo-core para replicar el entrenamiento o comparar curvas de pérdida frente a otras configuraciones del barrido de aspect ratio.
- Estudio comparativo de optimizadores: usar este checkpoint (Muon, lr 1e-3) como referencia frente a variantes con AdamW u otras tasas de aprendizaje para analizar estabilidad y convergencia.
- Investigación sobre proporciones anchura/profundidad: emplear el modelo de 24 capas y ~400M parámetros como punto de medida dentro de un estudio sistemático de aspect ratio.
- Base para fine-tuning experimental: partir de los pesos preentrenados para tareas downstream de investigación, tras convertir el checkpoint a un formato estándar.
- Evaluación de tokenizadores: el repositorio incluye el directorio `tokenizer/`, lo que permite analizar el vocabulario y el comportamiento de tokenización del experimento de forma aislada.
- Docencia y formación: ilustrar el flujo completo de un checkpoint distribuido de OLMo-core, desde la descarga con `snapshot_download` hasta la carga con utilidades específicas, en cursos de entrenamiento de LLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 1,6 GB solo para pesos (400M parámetros × 4 bytes), más overhead de activaciones y KV cache.
- VRAM estimada en fp16/bf16: en torno a 0,8 GB para pesos, más overhead.
- Cabe holgadamente en cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4060, RTX 4090) e incluso en GPUs de gama baja con 4-6 GB, siempre que se convierta el checkpoint a un formato estándar.
- El checkpoint crudo distribuido requiere espacio en disco de 2,30 GiB y su carga depende de las utilidades de OLMo-core, no de `transformers`.
- Opciones de despliegue: no hay exportaciones oficiales a vLLM, llama.cpp, Ollama ni TGI; sería necesario convertir primero los pesos a safetensors y adaptar la configuración.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| hc-muon-lr1e-3-llama-400M-L24-pretrain | ~400M | no disponible | no disponible | Checkpoint crudo OLMo-core | Experimento de aspect ratio con optimizador Muon |
| TinyLlama-1.1B | 1,1B | 2048 | Apache 2.0 | Pesos safetensors, GGUF, amplia adopción | Mayor tamaño y ecosistema maduro |
| Pythia-410M | 410M | 2048 | Apache 2.0 | Pesos estándar en `transformers` | Suite de investigación con checkpoints por paso |
| OLMo-1B | 1,2B | 2048 | Apache 2.0 | Pesos estándar y recetas abiertas | Mismo ecosistema (OLMo) con documentación completa |

La comparación es aproximada: no hay datos públicos de rendimiento para el modelo de aspect-ratio-scaling, por lo que la elección frente a estas alternativas dependería de la reproducibilidad del experimento y no de métricas de calidad.

## Limitaciones y advertencias

- No es un modelo listo para producción: es un checkpoint crudo distribuido que requiere utilidades de OLMo-core para cargarse.
- No se declara licencia, lo que impide asumir permisos de uso comercial; conviene contactar con el autor antes de cualquier uso más allá de la investigación.
- No hay información sobre sesgos, datos de entrenamiento ni evaluación de alucinación; cualquier uso en producción exigiría una evaluación propia.
- Al ser un modelo de pretraining de ~400M parámetros, es previsible un rendimiento limitado en tareas de razonamiento, código y matemáticas, aunque no está cuantificado.
- No se especifican idiomas soportados ni longitud de contexto; no debe asumirse un contexto largo.
- El checkpoint corresponde a un único paso (7600); no se incluyen estados del optimizador ni registros de entrenamiento (`wandb/`), lo que limita la reanudación exacta del entrenamiento.
- La fecha de creación del repositorio (2026-12-10) y la ausencia de descargas o likes indican que es un artefacto reciente y sin validación comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/aspect-ratio-scaling/hc-muon-lr1e-3-llama-400M-L24-pretrain
- OLMo-core (framework de entrenamiento): https://github.com/allenai/OLMo-core
- OLMo (ecosistema de modelos abiertos de AllenAI): https://github.com/allenai/OLMo
- Documentación de huggingface_hub para `snapshot_download`: https://huggingface.co/docs/huggingface_hub/guides/download
