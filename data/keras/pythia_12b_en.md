# keras/pythia_12b_en

## Resumen

Pythia 12B (en su variante en inglés) es un modelo de lenguaje causal publicado en el Hub de Hugging Face por el equipo de Keras bajo el identificador `keras/pythia_12b_en`. Se empaqueta como un modelo GPTNeoX implementado con KerasHub, lo que permite ejecutarlo indistintamente sobre los backends JAX, TensorFlow y PyTorch con el mismo código. El repositorio ocupa 23,7 GB y contiene pesos en formato Keras (no safetensors ni GGUF), pensados para cargarse mediante la API de KerasHub.

La relevancia de esta ficha es doble. Por un lado, documenta una conversión de un modelo Pythia de EleutherAI al ecosistema Keras, útil para quien quiera integrar modelos causales en pipelines multi-backend sin salir de Keras. Por otro lado, la model card es mínima y generada automáticamente: no declara licencia, idiomas, datos de entrenamiento ni resultados de evaluación, por lo que muchos campos de esta ficha quedan marcados como "no disponible".

La arquitectura configurada corresponde a un transformer decoder-only de 36 capas, 40 cabezas de atención, dimensión oculta 5120 y dimensión intermedia 20480, con vocabulario de 50688 tokens y longitud máxima de secuencia de 2048. La activación es GELU, el dropout es 0,0 y los embeddings de entrada y salida no están atados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPTNeoX (transformer decoder-only causal) |
| Parametros totales | no disponible (config: 36 capas, hidden 5120, intermediate 20480) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (`max_sequence_length`) |
| Tipos de cuantizacion | no disponible (pesos en bfloat16 nativo) |
| Idiomas soportados | no disponible (el sufijo `_en` sugiere inglés) |
| Licencia | no disponible |
| Formato de pesos | Keras (KerasHub), dtype bfloat16; no se ofrecen safetensors ni GGUF |
| Vocabulario | 50688 tokens |
| Cabezas de atencion | 40 |
| Capas | 36 |
| Dimension oculta | 5120 |
| Dimension intermedia | 20480 |
| Activacion | GELU |
| Dropout | 0,0 |
| Tie word embeddings | False |
| Rotary percentage | 0,25 |
| Rotary max wavelength | 10000 |
| Layer norm epsilon | 1e-05 |
| Backends soportados | JAX, TensorFlow, PyTorch (via KerasHub) |

## Arquitectura y entrenamiento

El modelo es un GPTNeoX estándar: transformer decoder-only con atención causal, normalización de capas, activación GELU y atención rotatoria aplicada al 25 % de las dimensiones de cada cabeza (`rotary_percentage: 0.25`), con longitud de onda máxima de 10000. La configuración indica 36 capas, 40 cabezas de atención, dimensión oculta 5120 e intermedia 20480, con embeddings de entrada y salida no compartidos. El dtype declarado es bfloat16.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens vistos, la composición de la mezcla ni si hubo fases de RLHF, DPO o ajuste por instrucciones. La model card indica explícitamente que ha sido generada de forma automática y que debe ser completada por el autor, de modo que cualquier dato de entrenamiento queda fuera de esta ficha. Tampoco se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.) más allá de la conversión a KerasHub.

## Capacidades

- Generación de texto causal en inglés (el sufijo `_en` del identificador lo sugiere; no hay confirmación explícita en la model card).
- Razonamiento de un solo turno y continuación de texto libre.
- Ejecución multi-backend: el mismo modelo corre sobre JAX, TensorFlow y PyTorch a través de KerasHub.
- Compatible con la tarea `CausalLM` de KerasHub (`keras_hub.models.GPTNeoXBackbone` y clases derivadas).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multimodales (visión, audio) ni modo "thinking".
- Capacidades multilingües: no disponibles; el identificador apunta a inglés.

## Casos de uso

- **Experimentación con KerasHub multi-backend**: cargar el modelo con `keras_hub.models.GPTNeoXBackbone` y ejecutarlo sobre JAX, TensorFlow o PyTorch para comparar rendimiento entre backends sin cambiar el código de inferencia.
- **Generación de texto de referencia en inglés**: usar el modelo como baseline de generación causal en tareas de continuación de texto o respuesta corta, siempre que el contexto quepa en 2048 tokens.
- **Investigación sobre Pythia en ecosistema Keras**: reproducir experimentos de interpretabilidad o análisis de activaciones sobre una conversión de Pythia al formato Keras, útil para quienes trabajan con las suites de EleutherAI pero prefieren Keras.
- **Prototipado de pipelines de texto en producción con Keras**: integrar el modelo en un servicio de generación usando `keras.Model.generate()` o el wrapper de KerasHub, aprovechando el soporte nativo de bfloat16.
- **Fine-tuning ligero sobre Keras**: al estar marcado como `trainable: True`, el backbone puede usarse como base para ajuste supervisado en tareas de clasificación o generación con datasets propios.
- **Evaluación comparativa de conversiones**: medir la degradación de calidad entre los pesos originales de Pythia 12B y esta conversión a Keras, como parte de un estudio de fidelidad de conversiones entre frameworks.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni ninguna otra evaluación, y la búsqueda web realizada no aporta resultados específicos de esta conversión.

## Requisitos de hardware

- **VRAM estimada en bfloat16**: los pesos ocupan aproximadamente 23,7 GB (tamaño del repositorio), por lo que se necesita al menos una GPU con 24 GB para cargar el modelo completo en bfloat16.
- **GPU recomendadas**: A100 40 GB, A100 80 GB, H100 80 GB o L40S 48 GB para inferencia cómoda en bfloat16.
- **Consumer GPU**: una RTX 4090 (24 GB) queda al límite y puede requerir offloading o cuantización; una RTX 3090 (24 GB) está en la misma situación. GPU con 16 GB o menos no son viables sin cuantización, y no se ofrecen pesos cuantizados en el repositorio.
- **Opciones de despliegue**: KerasHub con backend JAX, TensorFlow o PyTorch. No hay pesos GGUF, por lo que llama.cpp y Ollama no son aplicables directamente sin una conversión previa. vLLM y TGI no soportan el formato Keras de forma nativa; sería necesario exportar los pesos a safetensors.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| keras/pythia_12b_en | no disponible (config 36x5120) | 2048 | no disponible | Keras (bfloat16) | Hugging Face, 0 descargas |
| EleutherAI/pythia-12b | 12B aprox. | 2048 | Apache 2.0 (segun el proyecto Pythia) | safetensors | Hugging Face, ampliamente usado |
| EleutherAI/pythia-6.9b | 6.9B aprox. | 2048 | Apache 2.0 (segun el proyecto Pythia) | safetensors | Hugging Face |
| KerasHub GPT-NeoX base | segun configuracion | 2048 | segun KerasHub | Keras | KerasHub |

La comparación con los pesos originales de Pythia es la más relevante: esta conversión mantiene la arquitectura pero cambia el formato y el ecosistema de ejecución. No se dispone de datos de rendimiento comparativo entre ambas versiones.

## Limitaciones y advertencias

- **Licencia no declarada**: la model card no especifica licencia, lo que impide confirmar si el uso comercial está permitido. Es imprescindible contactar con el autor o consultar el repositorio original de Pythia antes de usarlo en producción.
- **Model card incompleta**: generada automáticamente; no hay información sobre datos de entrenamiento, sesgos, evaluación ni idiomas.
- **Riesgo de alucinación**: al ser un modelo causal sin ajuste por instrucciones documentado, es esperable que genere contenido plausible pero falso, especialmente en contextos largos.
- **Contexto limitado a 2048 tokens**: insuficiente para tareas de contexto largo (documentos extensos, conversaciones multi-turno prolongadas).
- **Idioma**: el sufijo `_en` sugiere entrenamiento principalmente en inglés; no hay confirmación de capacidades multilingües.
- **Formato propietario de KerasHub**: no hay safetensors ni GGUF, lo que limita el despliegue con herramientas estándar como vLLM, TGI, llama.cpp u Ollama sin conversión previa.
- **Cero descargas y cero likes**: el repositorio no tiene validación comunitaria; no hay evidencia de que los pesos hayan sido probados por terceros.
- **Sin cuantizaciones publicadas**: no se ofrecen versiones en 4 bits u 8 bits, lo que encarece el despliegue en hardware consumer.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/keras/pythia_12b_en
- Documentación de GPTNeoX en KerasHub: https://keras.io/api/keras_hub/models/gpt_neo_x
- Documentación de Keras: https://keras.io/
- Keras 3 multi-backend: https://keras.io/keras_3/
- Documentación de model cards de Hugging Face: https://huggingface.co/docs/hub/model-cards
- Proyecto Pythia de EleutherAI (referencia del modelo original): https://github.com/EleutherAI/pythia
