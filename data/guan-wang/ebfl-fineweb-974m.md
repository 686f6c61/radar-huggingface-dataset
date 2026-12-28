# guan-wang/EBFL-FineWeb-974M

## Resumen

EBFL-FineWeb-974M es un modelo de lenguaje de 974 millones de parámetros desarrollado por el usuario guan-wang dentro del proyecto openebfm, y publicado junto al trabajo *Evidence for Scalable Energy-based Foundation Learning*. Se trata de un modelo de pretraining basado en un paradigma poco habitual: Energy-based Foundation Learning (EBFL), que combina un backbone Transformer con una cabeza de energía y una cabeza generativa bajo el identificador de arquitectura `d26`.

El modelo se ha entrenado sobre FineWeb-Edu con 7.000 millones de tokens, en una única etapa de pretraining, y se distribuye con pipeline `fill-mask`, por lo que su interfaz principal es la de modelado de lenguaje enmascarado. Su relevancia radica en explorar si el aprendizaje basado en energía escala a tamaños de foundation model, una línea alternativa frente a los modelos autorregresivos convencionales.

Con 26 bloques Transformer, dimensión de embedding de 1664, 13 cabezas de atención, contexto de 2048 tokens y vocabulario de 32768, el modelo está pensado para investigación y experimentación más que para despliegue en producción. El repositorio ocupa 3,9 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer backbone + energy head + generative head (`d26`), arquitectura personalizada con código remoto |
| Parametros totales | 973.749.504 segun metadatos del Hub; 973.643.009 parametros entrenables segun la model card |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en el repositorio) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`) con implementacion remota en Python (`modeling_ebfm.py`, `configuration_ebfm.py`) |

Otros detalles de configuracion: 26 bloques Transformer, dimension de embedding 1664, 13 cabezas de atencion, vocabulario de 32768 tokens, tokenizador basado en `tiktoken` con assets `tokenizer.pkl`, `tokenizer_config.json` y `token_bytes.pt`. Tamano del repositorio: 3,9 GB.

## Arquitectura y entrenamiento

El modelo emplea un backbone Transformer de 26 bloques con dimension de embedding 1664 y 13 cabezas de atencion, al que se anaden dos cabezas: una cabeza de energia y una cabeza generativa. Este diseno corresponde al paradigma Energy-based Foundation Learning (EBFL), que modela la distribucion de datos mediante una funcion de energia en lugar de una probabilidad normalizada directa. La implementacion no es nativa de Transformers: requiere cargar codigo remoto (`trust_remote_code=True`) desde `modeling_ebfm.py` y `configuration_ebfm.py`.

El entrenamiento se realizo en una unica etapa de pretraining sobre FineWeb-Edu, con un total de 7.000 millones de tokens. La model card no documenta fases de ajuste fino supervisado, RLHF ni DPO, ni detalla la composicion exacta del dataset mas alla de la referencia a FineWeb-Edu. El pipeline declarado es `fill-mask`, coherente con el uso de modelado de lenguaje enmascarado. El repositorio incluye activos para evaluacion en bits por byte (BPB), lo que sugiere que la evaluacion principal del trabajo se centra en metricas de compresion y modelado de lenguaje enmascarado.

## Capacidades

- Modelado de lenguaje enmascarado (`fill-mask`) mediante `AutoModelForMaskedLM`.
- Inferencia sobre texto con tokenizador basado en `tiktoken` y vocabulario de 32768 tokens.
- Contexto de hasta 2048 tokens.
- Prediccion de tokens enmascarados, util para tareas de reconstruccion y evaluacion de probabilidad.
- Evaluacion en bits por byte (BPB) mediante los activos incluidos en el repositorio.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento (etiquetas think) ni capacidades de vision o audio.
- Capacidades multilingues no disponibles: la model card no especifica idiomas soportados.

## Casos de uso

- Investigacion en modelos basados en energia: el modelo sirve como punto de partida para reproducir y extender el paradigma EBFL, comparando su comportamiento frente a transformers autorregresivos de tamano similar.
- Evaluacion de modelos de lenguaje enmascarado: uso directo del pipeline `fill-mask` para medir probabilidad de tokens enmascarados y calcular bits por byte sobre corpus de validacion.
- Experimentos de escalado: con 974M de parametros y 7B tokens de entrenamiento, es adecuado para estudiar curvas de escalado en el marco EBFL antes de pasar a modelos mayores.
- Benchmarking de arquitecturas personalizadas: util para validar la integracion de codigo remoto en Transformers y el rendimiento de cabezas de energia frente a cabezas de lenguaje estandar.
- Filtrado o puntuacion de datos de pretraining: la cabeza de energia puede emplearse para asignar puntuaciones a fragmentos de texto y estudiar su uso en pipelines de curacion de datos.
- Docencia y formacion: ejemplo practico de arquitectura no estandar con licencia MIT, apto para talleres sobre modelos generativos mas alla de la familia autorregresiva.
- Base para ajuste fino experimental: al estar liberado con licencia MIT y en safetensors, puede adaptarse a tareas concretas de modelado enmascarado en investigacion academica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card referencia el trabajo *Evidence for Scalable Energy-based Foundation Learning* y menciona activos para evaluacion en BPB, pero no incluye cifras concretas de MMLU, HumanEval, GSM8K ni de perplejidad o BPB en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 3,9 GB solo de pesos, mas activaciones y overhead de PyTorch; en la practica, entre 6 y 8 GB.
- VRAM estimada en fp16/bf16: aproximadamente 2 GB de pesos, con un total recomendado de 4 a 6 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp32, como RTX 3060 Ti, RTX 4060 Ti, RTX 4070 o superiores; A100, H100 y L40S para experimentos de mayor volumen.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM en fp32, y en tarjetas con 4 a 6 GB en fp16/bf16.
- Opciones de despliegue: Transformers con `trust_remote_code=True` es la via documentada. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y la arquitectura personalizada con codigo remoto dificulta su integracion en esos motores sin adaptaciones.
- Latencia y throughput estimados: no disponibles.
- Dependencias de ejecucion: `torch`, `transformers` y `tiktoken`.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo en la informacion proporcionada, por lo que la comparativa se limita a caracteristicas estructurales frente a modelos de tamano comparable.

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EBFL-FineWeb-974M | 974M | 2048 | Transformer + cabeza de energia y generativa (EBFL) | MIT | Hugging Face con codigo remoto |
| GPT-2 large | 774M | 1024 | Transformer autorregresivo | MIT | Hugging Face, integracion nativa |
| Pythia 1B | 1000M | 2048 | Transformer autorregresivo | Apache 2.0 | Hugging Face, integracion nativa |
| OPT-1.3B | 1300M | 2048 | Transformer autorregresivo | OpenRAIL | Hugging Face, integracion nativa |

La diferencia principal frente a estas alternativas es el paradigma de aprendizaje basado en energia y la necesidad de codigo remoto para cargar el modelo. No hay datos publicados que permitan comparar rendimiento en benchmarks.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al entrenarse sobre FineWeb-Edu, es previsible que herede sesgos del corpus web filtrado, aunque no se cuantifican.
- Riesgo de alucinacion: el modelo es de modelado enmascarado y no esta disenado como asistente conversacional; su uso generativo fuera del paradigma EBFL no esta documentado y podria producir salidas poco fiables.
- Limitaciones de contexto: ventana maxima de 2048 tokens, inferior a la de modelos actuales de contexto extendido.
- Idiomas: no se especifican idiomas soportados; el tokenizador y el corpus (FineWeb-Edu, mayoritariamente ingles) sugieren predominio del ingles, pero es una inferencia no confirmada.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial y modificaciones, siempre que se conserve el aviso de copyright.
- Caveat de produccion: requiere `trust_remote_code=True`, lo que implica ejecutar codigo Python del autor; debe auditarse antes de desplegar en entornos sensibles.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el modelo solo ha pasado por pretraining sin ajuste posterior, por lo que no esta listo para tareas de produccion.
- Compatibilidad: al ser una arquitectura personalizada no integrada nativamente en Transformers, puede requerir versiones concretas de librerias y no es compatible sin adaptaciones con motores de inferencia estandar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/guan-wang/EBFL-FineWeb-974M
- Repositorio de codigo: https://github.com/datamllab/openebfm
- Coleccion de modelos EBFL: https://huggingface.co/collections/guan-wang/ebfl-models
- Coleccion de datos EBFL: https://huggingface.co/collections/guan-wang/ebfl-data
