# mradermacher/Smaug-Qwen4-35B-A3B-Uncensored-Directional-GGUF

## Resumen

Smaug-Qwen4-35B-A3B-Uncensored-Directional-GGUF es una coleccion de cuantizaciones estaticas en formato GGUF del modelo base abacusai/Smaug-Qwen4-35B-A3B-Uncensored-Directional, publicada por el usuario mradermacher. El modelo base es un derivado afinado de la familia Qwen4 con arquitectura MoE (Mixture of Experts), con 35B de parametros totales y aproximadamente 3B activos por token, segun indica el propio nombre del repositorio. La variante "Uncensored-Directional" sugiere un ajuste orientado a reducir los rechazos y a dirigir el comportamiento del modelo mediante un vector o preferencia direccional, aunque la model card del repositorio no detalla la metodologia.

Este repositorio concreto no contiene los pesos originales en safetensors, sino unicamente conversiones GGUF generadas con herramientas de cuantizacion (probablemente llama.cpp), pensadas para inferencia en CPU, GPU consumer y despliegues con llama.cpp, Ollama o LM Studio. Incluye un conjunto amplio de cuantizaciones que van desde Q2_K hasta Q8_0, ademas de IQ4_XS, lo que permite elegir el equilibrio entre calidad y requisitos de memoria.

La relevancia de esta ficha es acotada: el repositorio tiene cero descargas y cero likes en el momento de la consulta, y la informacion publica es muy escasa. Los datos de parametros reportados en la metadata de Hugging Face (446.571.248) no coinciden con el nombre del modelo (35B-A3B), lo que apunta a que el conteo corresponde a un subconjunto de tensores o a un error de la metadata del repo GGUF, no al total del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) derivada de Qwen4, segun el nombre del modelo; detalles no disponibles |
| Parametros totales | 35B segun el nombre del modelo; metadata de safetensors reporta 446.571.248 (dato inconsistente, probablemente parcial) |
| Parametros activos | ~3B (indicado por "A3B" en el nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base esta en safetensors |

## Arquitectura y entrenamiento

El modelo base, abacusai/Smaug-Qwen4-35B-A3B-Uncensored-Directional, es un derivado de la familia Qwen4 con arquitectura de mezcla de expertos: 35B de parametros totales y aproximadamente 3B activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamano. El sufijo "Uncensored" indica un ajuste orientado a eliminar o reducir los mecanismos de rechazo, y "Directional" sugiere el uso de tecnicas de control direccional (por ejemplo, steering vectors o preferencias direccionales en el ajuste) para modular el comportamiento del modelo. No se dispone de informacion publica sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o similares en el modelo base.

Este repositorio concreto no aporta informacion adicional de entrenamiento: es unicamente un conjunto de cuantizaciones GGUF generadas a partir del modelo base. La metadata interna del README indica `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`, lo que confirma que las conversiones se hicieron a partir de los pesos en formato Hugging Face. No hay innovaciones tecnicas propias de este repositorio mas alla de la propia cuantizacion.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base Qwen4.
- Razonamiento y matematicas, presumiblemente a nivel comparable al modelo base; sin datos verificables.
- Generacion de codigo, si el modelo base conserva las capacidades de la familia Qwen.
- Modo "uncensored": menor probabilidad de rechazo ante peticiones que el modelo base consideraria sensibles.
- Control direccional del comportamiento, segun el nombre del modelo base; metodologia no documentada.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas.
- Capacidades multilingues: no disponibles.
- Capacidades de vision o audio: no disponibles (el repositorio no incluye proyecciones multimodales; el tag `skip_mmproj` esta vacio).

## Casos de uso

- Despliegue en hardware consumer: las cuantizaciones Q4_K_M e IQ4_XS permiten ejecutar un modelo de 35B totales en GPUs con 16-24 GB de VRAM o en CPU con RAM suficiente, usando llama.cpp u Ollama.
- Experimentacion con modelos sin censura: investigadores que estudian el comportamiento de modelos con rechazos reducidos pueden usar estas cuantizaciones para iterar rapidamente sin descargar los pesos completos.
- Prototipado local de asistentes conversacionales: con la cuantizacion Q5_K_M o Q6_K se obtiene un equilibrio razonable entre calidad y velocidad en una unica GPU consumer.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 variantes, lo que permite medir la degradacion de calidad entre Q2_K y Q8_0 sobre el mismo modelo base.
- Fine-tuning ligero o LoRA sobre el modelo base: aunque este repo es solo GGUF, sirve como referencia de calidad para validar el modelo antes de invertir en el entrenamiento.
- Pruebas de razonamiento y generacion de codigo en entornos aislados: util para equipos que quieren evaluar la familia Qwen4 MoE sin depender de APIs externas.
- Investigacion sobre control direccional: permite reproducir experimentos de steering sobre un modelo cuantizado, con la advertencia de que la cuantizacion puede alterar el efecto del vector direccional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (35B totales, ~3B activos):
  - Q2_K: ~13-15 GB
  - Q3_K_M: ~16-18 GB
  - Q4_K_M: ~20-22 GB
  - Q5_K_M: ~24-26 GB
  - Q6_K: ~28-30 GB
  - Q8_0: ~37-39 GB
  - x-f16: ~70 GB
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M o Q5_K_S; RTX 3090 (24 GB) similar; A100 40 GB o H100 para Q8_0 y f16; multiples GPUs para f16.
- Cabe en GPU consumer: si, con cuantizaciones Q4_K_M o inferiores en GPUs de 16-24 GB; Q2_K y Q3_K en GPUs de 12-16 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, koboldcpp. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones; para produccion con vLLM se recomendaria el modelo base en safetensors.
- Latencia y throughput: no disponibles. Al ser MoE con ~3B activos, el throughput deberia ser superior al de un modelo denso de 35B, pero no hay mediciones publicadas para esta variante.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Smaug-Qwen4-35B-A3B-Uncensored-Directional (este repo) | 35B (nominal) | ~3B | no disponible | no disponible | GGUF |
| Qwen4-35B-A3B (modelo base de la familia) | 35B | ~3B | no disponible | no disponible | safetensors |
| Mixtral 8x7B | 46.7B | ~12.9B | 32k | Apache 2.0 | safetensors, GGUF |
| Qwen2.5-32B | 32.5B | denso | 128k | Apache 2.0 (mayoria variantes) | safetensors, GGUF |

La comparativa es aproximada: no hay datos publicos de rendimiento para este modelo concreto, y la familia Qwen4 no esta documentada en la informacion proporcionada. Mixtral 8x7B y Qwen2.5-32B se incluyen como referencia de categoria (MoE de ~35-47B y denso de ~32B respectivamente).

## Limitaciones y advertencias

- Informacion muy escasa: la model card del repositorio no documenta licencia, idiomas, contexto ni metodologia de entrenamiento del modelo base.
- Inconsistencia en parametros: la metadata de safetensors reporta 446.571.248 parametros, muy inferior a los 35B del nombre; probablemente el conteo es parcial o erroneo.
- Cero descargas y cero likes: no hay evidencia de uso ni validacion por parte de la comunidad.
- Modelo "uncensored": puede generar contenido sensible, ofensivo o inseguro; no apto para produccion sin filtros adicionales y revision legal.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; la cuantizacion agresiva (Q2_K, Q3_K) puede incrementarlo.
- La cuantizacion puede degradar el efecto del control direccional del modelo base; no se garantiza que el comportamiento "directional" se preserve en todas las variantes.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; consultar la licencia del modelo base abacusai/Smaug-Qwen4-35B-A3B-Uncensored-Directional antes de cualquier despliegue.
- Sin soporte multimodal confirmado: el repositorio no incluye proyecciones de vision o audio.
- Fecha de creacion futura (2026-12-09) en la metadata: posible error de la plataforma; tratar con cautela.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Smaug-Qwen4-35B-A3B-Uncensored-Directional-GGUF
- Modelo base: https://huggingface.co/abacusai/Smaug-Qwen4-35B-A3B-Uncensored-Directional
- Perfil del autor: https://huggingface.co/mradermacher
- llama.cpp (herramienta de cuantizacion e inferencia GGUF): https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
