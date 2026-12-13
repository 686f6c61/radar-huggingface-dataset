# fbaldassarri/mistralai_Mistral-Small-24B-Base-2501-auto_awq-int4-gs64-sym

## Resumen

Este repositorio contiene una versión cuantizada a 4 bits del modelo base Mistral-Small-24B-Base-2501 de Mistral AI, publicada por el usuario fbaldassarri. Se trata de un artefacto de cuantización, no de un modelo entrenado desde cero: aplica el algoritmo AWQ (Activation-aware Weight Quantization) mediante Intel AutoRound v0.17.0 sobre los pesos originales en bfloat16, con el objetivo de reducir el espacio en memoria y acelerar la inferencia en hardware Intel (CPU, iGPU Arc y NPU de la serie Core Ultra).

La cuantización emplea INT4 con tamaño de grupo 64 y esquema simétrico, lo que reduce el peso teórico del modelo a aproximadamente una cuarta parte del original. El repositorio ocupa 17,4 GB y los safetensors declaran 4.512.076.800 parámetros, un dato que conviene interpretar con cautela: el modelo base tiene 24B de parámetros, por lo que esa cifra corresponde probablemente al recuento de tensores empaquetados tras la cuantización, no al total real del modelo.

Es relevante para desarrolladores que quieran desplegar Mistral Small 24B en entornos con recursos limitados o en plataformas Intel, aunque hay que tener en cuenta que es un modelo base (no instruct) y que la model card marca explícitamente `inference: false`, lo que sugiere que el autor no garantiza que el artefacto funcione directamente en todos los frameworks.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal (model_type: mistral) |
| Parámetros totales | 24B en el modelo base; los safetensors del repo declaran 4.512.076.800 (tensores cuantizados empaquetados) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | INT4, group size 64, simétrico (AWQ / WoQ) |
| Idiomas soportados | Inglés (según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato auto_awq para transformers) |

## Arquitectura y entrenamiento

El modelo subyacente es Mistral-Small-24B-Base-2501, un transformer causal de Mistral AI con 24B parámetros, en su variante base (no ajustada por instrucciones ni por RLHF/DPO). Este repositorio no entrena el modelo: aplica cuantización de solo pesos (Weight-Only Quantization, WoQ) con el algoritmo AWQ implementado en Intel AutoRound. La calibración se realizó en CPU con 64 muestras, 200 iteraciones de ajuste SignSGD, longitud de secuencia 256 y batch size 2, partiendo de pesos en bfloat16.

El proceso completo de cuantización tardó 58.338,5 segundos (unas 972 minutos) y se ejecutó sobre 39 bloques. La telemetría de pérdida por bloque muestra una pérdida final media de 0,00055, con un máximo de 0,00609 en el bloque 39 (unas 40 veces la mediana), y una mejora media de 5,66 veces respecto a la línea base round-to-nearest. El autor advierte de una ligera caída de precisión en W4G64 y recomienda el pipeline auto-round-pipeline (alojado en git.epicdynamic.com) para reproducir exactamente la cuantización.

## Capacidades

- Generación de texto y completado de secuencias: al ser un modelo base, funciona con prompts de texto sin formato conversacional.
- Razonamiento y conocimiento general heredados del modelo base Mistral Small 24B (sin datos de benchmarks en este repo).
- Capacidad multilingüe limitada según la model card, que declara únicamente inglés.
- No se documenta soporte de tool calling, function calling ni modo agente en la información disponible.
- No se documenta vision, audio ni modo de razonamiento extendido (thinking).
- Inferencia optimizada para Intel CPU, iGPU Arc (via intel-extension-for-pytorch) y NPU Core Ultra (via OpenVINO), según indica el autor.

## Casos de uso

- Completado de texto en local sobre hardware Intel: el modelo puede ejecutarse en CPU o iGPU Arc con intel-extension-for-pytorch, lo que permite prototipar generación de texto sin GPU dedicada.
- Despliegue en equipos con NPU Intel Core Ultra: mediante OpenVINO, adecuado para aplicaciones de escritorio con requisitos de consumo energético bajos.
- Fine-tuning posterior sobre la base cuantizada: aunque no es el flujo habitual, sirve como punto de partida para experimentos de adaptación con LoRA sobre hardware modesto.
- Generación de texto en pipelines de transformers: la receta de uso incluida (AutoModelForCausalLM con device_map auto) permite integrarlo en scripts existentes sin cambios mayores.
- Evaluación comparativa de cuantizaciones: útil para estudiar la degradación de un modelo base al pasar de bfloat16 a INT4 con group size 64, gracias a la telemetría de pérdida publicada.
- Reproducción de experimentos de cuantización: el repositorio documenta la receta exacta con Intel AutoRound, lo que facilita replicar el proceso o generar variantes (otros bits, otros grupos).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye métricas internas de reconstrucción por bloque durante la cuantización (pérdida inicial media 0,001118, pérdida final media 0,000551, mejora media 5,66x), que no equivalen a evaluaciones de calidad downstream.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con INT4 y group size 64, el peso teórico ronda los 12-13 GB, aunque el repo ocupa 17,4 GB por los metadatos y posibles tensores auxiliares.
- GPU recomendadas: el autor orienta el artefacto a CPU Intel, iGPU Arc e NPU Core Ultra; no se documentan GPU NVIDIA o AMD específicas.
- Cabe en GPU consumer: probablemente en tarjetas con 16 GB o más de VRAM, aunque no está confirmado en la información disponible.
- Opciones de despliegue: transformers con el formato auto_awq, intel-extension-for-pytorch (CPU/iGPU), OpenVINO (NPU). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el autor afirma una aceleración de 2-3x frente al modelo sin cuantizar, sin cifras concretas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (Mistral Small 24B Base AWQ INT4) | 24B base | No disponible | INT4 gs64 simétrico | Apache 2.0 | Hugging Face |
| mistralai/Mistral-Small-24B-Base-2501 | 24B | No disponible | bfloat16 | Apache 2.0 | Hugging Face |
| Otras cuantizaciones de Mistral Small 24B (GPTQ, AWQ de terceros) | 24B | No disponible | 4/8 bits | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo base, no instruct: no sigue instrucciones ni mantiene formato conversacional de forma fiable.
- La model card marca `inference: false`, lo que indica que el autor no garantiza el funcionamiento directo en todos los entornos.
- El bloque 39 presenta una degradación de pérdida notablemente superior a la mediana (0,00609 frente a 0,00015), lo que puede afectar a la calidad en ciertas capas.
- Ligera caída de precisión reconocida por el autor en W4G64 respecto al modelo original.
- Idioma declarado únicamente inglés; el rendimiento en castellano no está verificado.
- Riesgo de alucinación inherente a los modelos de lenguaje, no mitigado por ajuste por instrucciones.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base original de Mistral AI antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia comunitaria de su funcionamiento en producción.
- La cifra de parámetros en safetensors (4.512.076.800) no coincide con los 24B del modelo base, lo que puede inducir a error al dimensionar recursos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fbaldassarri/mistralai_Mistral-Small-24B-Base-2501-auto_awq-int4-gs64-sym
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-24B-Base-2501
- Intel AutoRound (GitHub): https://github.com/intel/auto-round
- Pipeline de reproducción: https://git.epicdynamic.com/auto-round-pipeline
- Licencia Apache 2.0: https://choosealicense.com/licenses/apache-2.0/
