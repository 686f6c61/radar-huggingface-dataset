# guan-wang/EBFM-ClimbMix-1B

## Resumen
EBFM-ClimbMix-974M es un modelo de lenguaje de tipo energy-based (EBFM, *Energy-Based Foundation Model*) de 974 millones de parámetros entrenado por guan-wang sobre el conjunto de datos ClimbMix. A diferencia de los modelos autorregresivos convencionales, emplea una arquitectura propia de OpenEBFM (variante d26) con 26 bloques transformer, dimensión de embedding de 1664 y 13 cabezas de atención, y se expone a través de Transformers con código remoto (`trust_remote_code=True`) y pipeline `fill-mask`.

El modelo es una instantánea de preentrenamiento (no ha pasado por fases de ajuste supervisado ni de preferencias) con una ventana de contexto de 2048 tokens y un vocabulario de 32 768 tokens. Su relevancia radica en que forma parte de la línea OpenEBFM, una propuesta de modelos de energía escalables como foundation learners descrita en el artículo arXiv:2610.33005, lo que lo hace interesante para investigación en arquitecturas alternativas al modelado autorregresivo estándar.

Se distribuye bajo licencia MIT en formato `safetensors` (12,1 GB en el repositorio), con más de 713 descargas y 2 likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de 26 bloques, implementación propia OpenEBFM (variante d26), tipo energy-based language model |
| Parámetros totales | 973 749 504 (≈974 M) |
| Parámetros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantización | No disponible en la información proporcionada (pesos publicados en `safetensors`) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`model.safetensors`) |
| Dimensión de embedding | 1664 |
| Cabezas de atención | 13 |
| Tamaño de vocabulario | 32 768 |
| Tamaño del repositorio | 12,1 GB |
| Etapa de entrenamiento | Preentrenamiento |
| Librería / pipeline | Transformers, `fill-mask`, código remoto requerido |

## Arquitectura y entrenamiento
El modelo utiliza una arquitectura custom denominada OpenEBFM (variante d26) con 26 bloques transformer, dimensión de embedding 1664 y 13 cabezas de atención. Se enmarca en la familia de *energy-based language models*, donde el modelo aprende una función de energía sobre secuencias en lugar de (o además de) la distribución condicional token a token típica. El cargador de Transformers lo instancia como `AutoModelForMaskedLM`, por lo que la cabecera expuesta es de enmascarado de tokens y el símbolo de salida son logits sobre el vocabulario de 32 768 tokens.

El entrenamiento se realizó sobre el dataset ClimbMix y el checkpoint publicado corresponde únicamente a la fase de preentrenamiento. No se dispone en la información proporcionada de datos sobre número de tokens, composición del dataset, uso de RLHF/DPO ni técnicas de optimización como decodificación especulativa o atención lineal. La implementación remota se distribuye en `modeling_ebfm.py` y `configuration_ebfm.py`, junto con un tokenizador serializado (`tokenizer.pkl`) y una tabla de bytes de tokens (`token_bytes.pt`) usada por las métricas de OpenEBFM.

## Capacidades
- Modelado de lenguaje enmascarado (`fill-mask`): predice tokens en posiciones enmascaradas de una secuencia.
- Scoring basado en energía: la arquitectura permite puntuar secuencias completas, útil para reranking y evaluación de hipótesis.
- Generación de texto condicionada a un contexto, limitada por la etapa de preentrenamiento.
- Procesamiento de secuencias de hasta 2048 tokens.
- No se documenta soporte de tool calling, function calling ni capacidades de agentes.
- No se documenta capacidad multilingüe ni un listado de idiomas soportados.
- No se documentan capacidades de visión, audio, modo razonamiento ni etiquetas think.
- Requiere ejecución con código remoto habilitado (`trust_remote_code=True`).

## Casos de uso
- Investigación en modelos de energía: EBFM-ClimbMix-974M sirve como referencia reproducible para estudiar el escalado de modelos basados en energía frente a transformers autorregresivos, dado que publica el checkpoint de preentrenamiento y el código de arquitectura.
- Tareas de fill-mask en pipelines de preprocesamiento: rellenar huecos en plantillas, corregir tokenización o completar campos faltantes en textos estructurados dentro de un pipeline de NLP.
- Reranking de candidatos en búsqueda y recuperación: al tratarse de un modelo de energía, se puede usar para puntuar hipótesis generadas por otro sistema y ordenarlas por plausibilidad en un sistema de question answering extractivo o generativo.
- Evaluación comparativa de arquitecturas: uso como baseline en experimentos académicos sobre modelado de lenguaje no autorregresivo, ajustado a una ventana de 2048 tokens.
- Extracción de representaciones para clasificación ligera: las representaciones del encoder de 26 bloques con dimensión 1664 pueden alimentar cabezas de clasificación o modelos de similitud para tareas de dominio acotado.
- Prototipado en local de código OpenEBFM: gracias a su tamaño de 974 M y licencia MIT, permite validar integraciones propias con la librería `transformers` y el repositorio OpenEBFM sin restricciones comerciales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en FP16/BF16: en torno a 2 GB para los pesos (974 M × 2 bytes), con overhead adicional de activaciones y KV cache dependiente de la longitud de secuencia (hasta 2048 tokens).
- VRAM estimada con cuantización de 8 bits: aproximadamente 1 GB; con cuantización de 4 bits: aproximadamente 0,5–0,6 GB, aunque la información proporcionada no confirma formatos de cuantización publicados.
- GPU recomendadas: cualquier GPU con al menos 4–6 GB de VRAM para FP16; RTX 3060, RTX 4060 Ti, RTX 4090, A100 o H100 son suficientes y de sobra para el tamaño del modelo.
- Compatibilidad con GPU de consumo: sí, cabe holgadamente en GPUs de consumo de gama media; el cuello de botella será la longitud de contexto, no los parámetros.
- Opciones de despliegue: al usar código remoto con `trust_remote_code=True`, el despliegue está restringido a Transformers. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI dado que la arquitectura es custom y el formato publicado es únicamente `safetensors`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EBFM-ClimbMix-974M | 974 M | 2048 | Transformer energy-based (custom) | MIT | Hugging Face, código remoto |
| Qwen3-0.6B | ≈600 M | amplio (no verificado aquí) | Transformer autorregresivo | Apache 2.0 / otras según variante | Hugging Face, vLLM, llama.cpp |
| GPT-2 124M / median | 124 M / 355 M | 1024 | Transformer autorregresivo | MIT | Hugging Face, múltiples runtimes |
| Llama 3.2 1B | ≈1,2 B | 131 072 | Transformer autorregresivo | Llama Community License | Hugging Face, vLLM, llama.cpp |

La comparativa se ofrece a nivel estructural: EBFM-ClimbMix-974M destaca por ser un modelo de energía con código propio y licencia MIT, mientras que los alternativos son autorregresivos, con longitudes de contexto mayores y soporte de despliegue en runtimes optimizados. No hay datos de rendimiento en la información proporcionada para establecer comparaciones cuantitativas de calidad.

## Limitaciones y advertencias
- Modelo de solo preentrenamiento: no ha recibido ajuste supervisado, RLHF ni DPO, por lo que su calidad como asistente conversacional o para instrucciones será limitada.
- Contexto de 2048 tokens: insuficiente para tareas con documentos largos o conversaciones extensas.
- Idioma: no se especifican idiomas soportados; la ausencia de datos obliga a validar el comportamiento multilingüe antes de usarlo en producción.
- Alucinación: como cualquier LM de preentrenamiento, puede producir contenido plausible pero incorrecto; el scoring por energía no elimina este riesgo.
- Uso de código remoto: el repositorio requiere `trust_remote_code=True`, lo que implica ejecutar Python remoto y supone un riesgo de seguridad que debe revisarse antes de desplegar en entornos de producción.
- Licencia MIT: permite uso comercial y modificación, pero conviene revisar las dependencias y el código remoto por si imponen condiciones adicionales.
- No dispone de soporte documentado en runtimes optimizados (vLLM, llama.cpp, TGI), lo que puede limitar el throughput en despliegues a gran escala.
- Repositorio de 12,1 GB para un modelo de 974 M: el tamaño del repo sugiere artefactos adicionales (`token_bytes.pt`, tokenizador serializado) que hay que contabilizar en el almacenamiento.
- Sin datos publicados de benchmarks ni de sesgos conocidos.

## Enlaces
- Hugging Face: https://huggingface.co/guan-wang/EBFM-ClimbMix-1B
- Paper técnico: https://huggingface.co/papers/2610.33005
- Repositorio OpenEBFM: https://github.com/datamllab/openebfm
