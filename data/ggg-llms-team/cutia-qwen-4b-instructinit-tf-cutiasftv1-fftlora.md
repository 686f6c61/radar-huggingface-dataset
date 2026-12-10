# ggg-llms-team/CutIA-Qwen-4B-InstructInit-TF-cutiaSFTv1-fftlora

## Resumen

CutIA-Qwen-4B-InstructInit-TF-cutiaSFTv1-fftlora es un checkpoint experimental publicado por el equipo ggg-llms-team. Se trata de un ajuste fino (fine-tuning) del modelo g4me/CutIA-Qwen-4B-InstructInit-TF, que a su vez deriva de la familia Qwen3 con aproximadamente 4.400 millones de parametros. El nombre del repositorio indica que el entrenamiento se ha realizado mediante SFT (supervised fine-tuning) sobre un conjunto de datos propio denominado cutiaSFTv1, aplicando una tecnica de LoRA congelada en las capas feed-forward (fftlora).

El modelo se presenta como un causal-LM orientado a generacion de texto, con pesos en formato safetensors y un tamano de repositorio de 67,5 GB, lo que sugiere la presencia de multiples checkpoints o estados intermedios del entrenamiento ademas de los pesos finales. La model card es extremadamente escueta: unicamente indica el modelo base, un ejemplo de uso con Transformers y una nota que lo califica como checkpoint experimental.

La relevancia de esta ficha es limitada por la ausencia de documentacion tecnica: no se especifican datos de entrenamiento, composicion del dataset, hiperparametros, licencia ni idiomas. Cualquier evaluacion en produccion debe hacerse con cautela y validacion empirica propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (derivada de Qwen3), ajuste fino con LoRA en capas feed-forward |
| Parametros totales | 4.411.424.256 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; sin GGUF oficial) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base g4me/CutIA-Qwen-4B-InstructInit-TF, que por nomenclatura corresponde a la familia Qwen3 de aproximadamente 4B parametros. Se trata de un transformer causal con atencion por softmax estandar (no se documenta atencion lineal ni arquitecturas hibridas SSM en la informacion disponible). El ajuste se ha realizado mediante SFT sobre el dataset cutiaSFTv1, aplicando LoRA restringida a las capas feed-forward (fftlora), lo que reduce el numero de parametros entrenables y el coste computacional del fine-tuning.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO, la estrategia de decodificacion especulativa ni innovaciones tecnicas adicionales. El autor califica explicitamente el checkpoint como experimental, lo que sugiere que no ha pasado por un proceso de validacion exhaustivo ni por una fase de alineamiento documentada.

## Capacidades

- Generacion de texto autoregresiva como modelo causal-LM.
- Razonamiento y respuesta a instrucciones, presumiblemente heredadas del modelo base Qwen3-Instruct, aunque no se documenta el grado de conservacion tras el fine-tuning.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Experimentacion e investigacion sobre fine-tuning con LoRA en capas feed-forward: el checkpoint sirve como referencia para reproducir o comparar la tecnica fftlora sobre una base Qwen3 de 4B.
- Prototipado interno de asistentes conversacionales: util para validar rapidamente si el ajuste SFT mejora el comportamiento del base antes de invertir en un entrenamiento a mayor escala.
- Evaluacion comparativa de checkpoints: al existir un modelo base identificable, permite medir el delta de rendimiento introducido por el dataset cutiaSFTv1 en tareas concretas del dominio de dicho dataset.
- Generacion de texto en entornos controlados sin requisitos de licencia comercial: adecuado unicamente si se verifica previamente la licencia del modelo base y del checkpoint.
- Base para iteraciones posteriores de SFT o DPO: el checkpoint puede servir como punto de partida para nuevas rondas de alineamiento.
- Analisis de robustez y sesgos en modelos pequenos ajustados: util para estudiar como un SFT especifico altera la distribucion de respuestas respecto al base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 8,8 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda 12-16 GB.
- VRAM estimada en cuantizacion de 8 bits: en torno a 4,5-5 GB para pesos.
- VRAM estimada en cuantizacion de 4 bits: en torno a 2,5-3 GB para pesos.
- GPU profesionales: A100 (40/80 GB), H100, L40S; sobredimensionadas para el tamano del modelo pero utiles para batched inference.
- GPU de consumo: cabe en RTX 4090 (24 GB) en BF16 sin problemas; en RTX 3090/4080 (16-24 GB) tambien; en GPUs de 8 GB requiere cuantizacion.
- Opciones de despliegue: Transformers (documentado por el autor), vLLM y TGI previsiblemente compatibles al ser arquitectura Qwen3; llama.cpp/Ollama requeririan conversion a GGUF no publicada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| CutIA-Qwen-4B-InstructInit-TF-cutiaSFTv1-fftlora | 4,41B | no disponible | no disponible | Hugging Face (0 descargas) |
| Qwen3-4B (oficial) | ~4B | no disponible en esta ficha | Apache 2.0 (segun publicacion oficial de Qwen) | Hugging Face, muy extendido |
| g4me/CutIA-Qwen-4B-InstructInit-TF (base) | ~4B | no disponible | no disponible | Hugging Face |

La comparacion con Qwen3-4B oficial es la mas directa por linaje arquitectonico, pero no se dispone de datos de rendimiento del checkpoint CutIA para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- Model card practicamente vacia: sin datos de entrenamiento, evaluacion ni composicion del dataset, lo que impide estimar calidad y sesgos.
- Checkpoint calificado como experimental por el propio autor; no apto para produccion sin validacion exhaustiva.
- Licencia no declarada: riesgo legal para uso comercial; debe verificarse la licencia del modelo base g4me/CutIA-Qwen-4B-InstructInit-TF y de Qwen3 antes de cualquier despliegue.
- Idiomas soportados no documentados: no se puede garantizar calidad multilingue.
- Longitud de contexto no especificada: no se recomienda asumir la del Qwen3 original sin verificacion empirica.
- Riesgo de alucinacion y degradacion del alineamiento tras el SFT no evaluado.
- Cero descargas y cero likes en el momento de la consulta: sin evidencia de uso comunitario ni validacion externa.
- Tamano de repo de 67,5 GB muy superior al de los pesos (unos 8,8 GB en BF16), lo que sugiere checkpoints intermedios o estados de entrenamiento; conviene revisar que ficheros se descargan.
- No se publican pesos cuantizados (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware modesto sin conversion manual.

## Enlaces

- Hugging Face: https://huggingface.co/ggg-llms-team/CutIA-Qwen-4B-InstructInit-TF-cutiaSFTv1-fftlora
- Modelo base: https://huggingface.co/g4me/CutIA-Qwen-4B-InstructInit-TF
- Repositorio de Qwen3 (referencia arquitectonica): https://huggingface.co/Qwen
