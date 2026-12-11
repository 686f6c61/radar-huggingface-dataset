# chimpanzeetaxidriver/Qwen4-35B-A3B-oQ2e-ngram-mtp

## Resumen

Qwen4-35B-A3B-oQ2e-ngram-mtp es una cuantizacion mixta del modelo Qwen4-35B-A3B, un transformer de tipo Mixture of Experts (MoE) desarrollado originalmente por el equipo Qwen de Alibaba. Esta version concreta ha sido publicada por el usuario independiente chimpanzeetaxidriver utilizando la herramienta oQ (oMLX v0.8.6rc1), que aplica cuantizacion de precision mixta capa por capa para reducir el peso del checkpoint manteniendo la fidelidad numerica en las partes mas sensibles.

El modelo combina 35.000 millones de parametros logicos en el cuerpo del language model con una tabla de embeddings N-gram de 20.480 millones de parametros, un cabezal de vision de 447 millones y un cabezal MTP (Multi-Token Prediction) de 859 millones, sumando 56.823 millones de parametros totales. La cuantizacion reduce el checkpoint a 55,4 GB, con un promedio efectivo de 3,185 bits por peso en los pesos del transformer (excluyendo la tabla N-gram) y 7,804 bits por peso considerando el checkpoint completo.

La relevancia de esta ficha radica en que ejemplifica una tendencia creciente: la publicacion de variantes cuantizadas agresivas (2 y 4 bits) de modelos MoE de gran tamano para su ejecucion en hardware de consumo mediante el framework MLX de Apple. El modelo esta empaquetado exclusivamente para MLX, lo que lo hace adecuado para equipos Apple Silicon pero no para GPUs NVIDIA o AMD convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) transformer con cabezal de vision y cabezal MTP; formato MLX |
| Parametros totales | 56.823.261.843 (35.038B language model + 20.480B N-gram embedding + 0.447B vision + 0.859B MTP) |
| Parametros activos | 35B nominales en el nombre (A3B); numero exacto de parametros activos no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Affine 2-bit grupo 64, Affine 4-bit grupo 64, Affine 8-bit grupo 64 y 128, BF16 mixto; promedio 3,185 bits/peso (sin N-gram) y 7,804 bits/peso (checkpoint completo) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer MoE con atencion estandar (no se especifica atencion lineal ni SSM). El checkpoint incluye cuatro componentes diferenciados: el language model propiamente dicho (35.038B parametros logicos), una tabla de embeddings N-gram de gran tamano (20.480B parametros, probablemente asociada a una estrategia de decodificacion especulativa o de recuperacion de n-gramas), un cabezal de vision (0.447B) que indica capacidades multimodales, y un cabezal MTP (0.859B) para prediccion multi-token, una tecnica de decodificacion especulativa que acelera la generacion al predecir varios tokens por paso.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion mixta aplicada por oQ asigna 2 bits a la mayor parte de los pesos (32.212B parametros, 56,7% del total), mantiene en BF16 los 20.950B parametros de la tabla N-gram y el 36,9% del total, y reserva 4 y 8 bits para capas selectivas (0.842B y 2.818B respectivamente). Esta distribucion sugiere que la tabla N-gram se mantiene en alta precision por su sensibilidad a la cuantizacion, mientras que el cuerpo del transformer se comprime agresivamente.

## Capacidades

- Generacion de texto y razonamiento: el cuerpo del language model de 35B parametros soporta tareas generativas y de razonamiento multi-paso.
- Procesamiento de vision: la presencia de un cabezal de vision de 0.447B indica capacidad multimodal de entrada de imagenes, aunque no se detalla su alcance.
- Decodificacion especulativa mediante MTP: el cabezal de prediccion multi-token permite acelerar la inferencia prediciendo varios tokens por paso.
- Recuperacion N-gram: la tabla de embeddings N-gram de 20.480B parametros sugiere una estrategia de recuperacion o memorizacion de secuencias frecuentes.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente; el MTP y el contexto extendido son compatibles pero no se detallan.
- Capacidades multilingues: no disponibles.
- Modo thinking: no disponible.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint en formato MLX esta disenado para ejecutarse en equipos Mac con chip M-series, aprovechando la memoria unificada para cargar los 55,4 GB del modelo sin necesidad de GPU dedicada.
- Prototipado de agentes multimodales: la combinacion de language model, vision y MTP permite construir prototipos de agentes que procesan imagenes y texto y generan respuestas con decodificacion acelerada.
- Investigacion sobre cuantizacion extrema: el modelo sirve como caso de estudio de cuantizacion mixta a 2 bits en un MoE de gran tamano, util para medir la degradacion de calidad frente al modelo original en BF16.
- Generacion de texto asistida en local: para tareas de redaccion, resumen o traduccion en entornos sin conectividad, siempre que el hardware Apple disponga de memoria suficiente.
- Experimentacion con decodificacion especulativa: el cabezal MTP permite evaluar tecnicas de prediccion multi-token en un entorno MLX controlado.
- Benchmarking de frameworks MLX frente a llama.cpp o vLLM: util para comparar latencia y throughput de un mismo modelo en distintos runtimes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 55,4 GB para cargar el checkpoint completo; en la practica se necesita al menos 64 GB de memoria unificada en Apple Silicon para dejar margen al runtime MLX.
- GPU recomendadas: exclusivamente Apple Silicon (M1 Max/Ultra, M2 Ultra, M3 Max/Ultra, M4 Max) con 64 GB o mas de memoria unificada. No es compatible con CUDA ni ROCm de forma nativa.
- Cabe en GPU de consumo: si, en equipos Mac con 64 GB o mas; no cabe en GPUs NVIDIA de consumo (RTX 4090 con 24 GB) ni en la mayoria de GPUs de datacenter de 40 GB.
- Opciones de despliegue: MLX (libreria oficial de Apple) y oMLX; no compatible con vLLM, llama.cpp, Ollama o TGI sin conversion previa.
- Latencia y throughput: no disponibles; dependen del chip Apple concreto y de la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ2e-ngram-mtp | 56.823B totales (35B LM) | no disponible | no disponible | MLX safetensors | Hugging Face |
| Qwen4-35B-A3B (original, BF16) | 35B nominales | no disponible | no disponible | safetensors | no disponible en la informacion |
| Alternativas MoE cuantizadas para MLX | no disponible | no disponible | no disponible | MLX | no disponible |

No se dispone de informacion suficiente para comparar con alternativas concretas de la misma categoria en terminos de rendimiento o licencia.

## Limitaciones y advertencias

- Cuantizacion agresiva: el 56,7% de los pesos del language model esta a 2 bits, lo que puede degradar la calidad en tareas de razonamiento complejo o codigo frente al modelo original en BF16.
- Tamano del checkpoint: 55,4 GB exigen hardware Apple con 64 GB o mas de memoria unificada; no es viable en portatiles con 16 o 32 GB.
- Exclusividad de plataforma: el formato MLX limita su uso a Apple Silicon; no se puede desplegar en servidores con GPU NVIDIA o AMD sin conversion.
- Licencia no especificada: al no indicarse licencia, no se puede confirmar el uso comercial; se recomienda contactar con el autor antes de utilizarlo en produccion.
- Idiomas no documentados: se desconoce el soporte multilingue real del modelo.
- Riesgo de alucinacion: inherente a los modelos generativos; la cuantizacion a 2 bits puede incrementarlo en dominios especializados.
- Autor independiente: se trata de una cuantizacion de terceros, no de una publicacion oficial de Qwen; la fidelidad respecto al modelo original no esta validada con benchmarks publicos.
- Sin soporte de tool calling confirmado: no se documenta function calling ni integracion con frameworks de agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chimpanzeetaxidriver/Qwen4-35B-A3B-oQ2e-ngram-mtp
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
- Framework MLX de Apple: https://github.com/ml-explore/mlx
