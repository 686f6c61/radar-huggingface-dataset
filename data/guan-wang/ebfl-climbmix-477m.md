# guan-wang/EBFL-ClimbMix-477M

## Resumen
EBFL-ClimbMix-477M es un modelo de 477 millones de parámetros (477.437.441 entrenables) desarrollado por el autor guan-wang, publicado junto con el trabajo *Evidence for Scalable Energy-based Foundation Learning* (EBFL). El modelo propone un paradigma de aprendizaje basado en energía (energy-based foundation learning) en lugar del pre-entrenamiento clásico autoregresivo, combinándolo con un objetivo de modelado enmascarado mediante el pipeline `fill-mask` de Transformers.

La arquitectura es un backbone transformer de 20 bloques con dimensión de embedding de 1280 y 10 cabezas de atención, al que se añaden una cabeza de energía y una cabeza generativa. Se ha pre-entrenado sobre ClimbMix con 7.000 millones de tokens, con una longitud de contexto de 2048 tokens y un vocabulario de 32.768 tokens. Es relevante porque explora una vía alternativa a los transformers autoregresivos y publica checkpoint, tokenizer y código de referencia en el repositorio datamllab/openebfm.

El modelo se distribuye con licencia MIT y pesos en safetensors, pero requiere código remoto propio (`modeling_ebfm.py`), y su pipeline es completar máscaras, no generación de chat convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer backbone de 20 bloques (d20) + cabeza de energía + cabeza generativa; arquitectura personalizada |
| Parametros totales | 477.519.360 (metadatos del Hub); 477.437.441 entrenables según la model card |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`) con código remoto (`modeling_ebfm.py`, `configuration_ebfm.py`) |
| Dimensión de embedding | 1280 |
| Cabezas de atención | 10 |
| Tamaño de vocabulario | 32768 |
| Etapa de entrenamiento | Pre-entrenamiento sobre ClimbMix (7B tokens) |
| Tarea (pipeline) | `fill-mask` |
| Tamaño del repositorio | 1,9 GB |

## Arquitectura y entrenamiento
El modelo sigue un diseño híbrido denominado Energy-based Foundation Learning (EBFL) en el que un backbone transformer de 20 bloques (dimensión 1280, 10 cabezas de atención, vocabulario de 32.768 tokens) se conecta a dos cabezas: una cabeza de energía y una cabeza generativa. La implementación no vive en `transformers` estándar, sino en código remoto incluido en el repositorio (`modeling_ebfm.py`, `configuration_ebfm.py`). El tokenizer se carga también con `trust_remote_code=True` y dependencias adicionales de `tiktoken`.

El entrenamiento se ha realizado en fase de pre-entrenamiento sobre el corpus ClimbMix con 7.000 millones de tokens. No se detallan en la información disponible la composición del dataset, el esquema de RLHF/DPO ni innovaciones técnicas adicionales más allá de la formulación energy-based y el uso de métricas BPB (bits por byte) mediante los activos `token_bytes.pt`.

## Capacidades
- Modelado de lenguaje enmascarado (`fill-mask`): predice tokens ocultos en una secuencia.
- Evaluación de probabilidad/likelihood sobre texto, dado que el modelo expone logits y una cabeza de energía.
- Codificación y evaluación en bits por byte (BPB) mediante los activos del tokenizer incluidos.
- Entrenamiento e inferencia reproducibles a partir del checkpoint y del repositorio datamllab/openebfm.
- No consta soporte de chat, agentes, tool calling ni multi-step reasoning en la información disponible.
- No consta soporte multilingüe explícito ni capacidades de visión o audio.
- No se declaran modos especiales como thinking mode.

## Casos de uso
- Investigación en aprendizaje basado en energía: usar el checkpoint como referencia para reproducir los resultados del trabajo EBFL y comparar con transformers autoregresivos de tamaño similar.
- Relleno de huecos en texto (fill-mask): completar tokens enmascarados en frases o documentos para tareas de análisis y anotación automática.
- Evaluación de modelos alternativos al paradigma autoregresivo: medir BPB y calidad de probabilidad en corpus de prueba usando los activos `token_bytes.pt`.
- Docencia y prototipado en universidades: explicar el funcionamiento de modelos con cabezas de energía y comparar con MLMs clásicos como BERT.
- Bases para fine-tuning en tareas de MLM: partir del checkpoint de 477M para experimentos de ajuste en tareas downstream de clasificación o extracción de información.
- Verificación y auditoría de implementaciones custom de `transformers`: usar `modeling_ebfm.py` como ejemplo de carga con `trust_remote_code` y código de investigación.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada en fp32: aproximadamente 1,9 GB para los pesos (477M × 4 bytes) más overhead de activaciones y tokenizer; el repositorio ocupa 1,9 GB.
- En bf16/fp16 el peso del checkpoint ronda los 1 GB, por lo que cabe holgadamente en GPU de consumo.
- GPUs recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia simple (RTX 3060, RTX 4070, RTX 4090); no es necesaria A100/H100 salvo para entrenamiento.
- Cabe en CPU, aunque con latencia mayor; es viable para pruebas puntuales de `fill-mask`.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es la vía oficial. No consta soporte de vLLM, TGI, Ollama o llama.cpp (no hay pesos GGUF publicados).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se han publicado comparativas en la información disponible. Como referencias de tamaño similar, un modelo MLM tipo BERT-base tiene 110M de parámetros y contexto 512; RoBERTa-base tiene ~125M y contexto 512; DeBERTa-v3-base ronda 184M. EBFL-ClimbMix-477M es de mayor tamaño y mayor contexto (2048) que esos MLM clásicos, pero no se dispone de métricas comparativas publicadas. Frente a transformers autoregresivos de ~500M (por ejemplo, Qwen2.5-0.5B, con contexto 32k), la diferencia clave es el paradigma: fill-mask con cabeza de energía frente a generación autoregresiva.

| Modelo | Parametros | Contexto | Tarea | Licencia |
|---|---|---|---|---|
| EBFL-ClimbMix-477M | 477M | 2048 | fill-mask / MLM | MIT |
| BERT-base | 110M | 512 | fill-mask | Apache-2.0 |
| RoBERTa-base | 125M | 512 | fill-mask | MIT |
| DeBERTa-v3-base | 184M | 512 | fill-mask | MIT |

## Limitaciones y advertencias
- Requiere `trust_remote_code=True` y dependencias propias (`tiktoken`, `modeling_ebfm.py`); el código remoto debe auditarse antes de usarlo en producción.
- Es un modelo de etapa pre-entrenamiento; no está ajustado para instrucciones, chat ni tareas conversacionales.
- No consta soporte multilingüe ni datos de idiomas; no se debe asumir rendimiento fuera del inglés o del corpus ClimbMix sin validar.
- Riesgo de alucinación inherente a un modelo pre-entrenado de 477M con 7B tokens de entrenamiento; su calidad esperada es inferior a la de modelos instructivos modernos.
- Contexto limitado a 2048 tokens.
- El checkpoint no incluye datos sobre sesgos; la evaluación de sesgos queda pendiente para el usuario.
- Licencia MIT permite uso comercial, pero el código remoto y la procedencia de los datos (ClimbMix) deben verificarse por separado.
- Descargas y likes a cero en el momento de la ficha: ecosistema reducido, poca comunidad que haya validado su fiabilidad en producción.

## Enlaces
- Hugging Face: https://huggingface.co/guan-wang/EBFL-ClimbMix-477M
- Repositorio de código: https://github.com/datamllab/openebfm
- Colección de modelos EBFL: https://huggingface.co/collections/guan-wang/ebfl-models
- Colección de datos EBFL: https://huggingface.co/collections/guan-wang/ebfl-data
