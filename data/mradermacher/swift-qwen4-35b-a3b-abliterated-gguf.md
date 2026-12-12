# mradermacher/Swift-Qwen4-35B-A3B-Abliterated-GGUF

## Resumen

Swift-Qwen4-35B-A3B-Abliterated-GGUF es una cuantizacion estatica en formato GGUF del modelo andrewting/Swift-Qwen4-35B-A3B-Abliterated, publicada por el usuario mradermacher. Se trata de una variante derivada de la familia Qwen4 con arquitectura MoE (Mixture of Experts), con 35B parametros nominales y aproximadamente 3B parametros activos por token (de ahi el sufijo A3B), y que ha sido sometida a un proceso de "abliteration" para eliminar los mecanismos de rechazo alineados del modelo original. El repositorio incluye unicamente pesos cuantizados en GGUF, no los pesos completos en safetensors.

La relevancia de esta ficha es acotada: el modelo base del que deriva no esta documentado en la informacion disponible, el autor original no publica model card detallada y la licencia no aparece especificada en el repositorio. El dato de parametros totales reportado por Hugging Face (56.376.690.560) no coincide con el nominal de 35B del nombre, lo que sugiere que la cifra corresponde al conteo de tensores en safetensors del modelo base tras conversion, o a un error de metadatos.

El repositorio ocupa 413 GB y ofrece un conjunto amplio de cuantizaciones (desde Q2_K hasta F16), lo que lo hace util para despliegue local en hardware consumer, aunque con las reservas propias de un modelo no documentado y sin benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), derivada de Qwen4; detalles no disponibles |
| Parametros totales | 35B nominales segun nombre; 56.376.690.560 reportados por Hugging Face (safetensors) |
| Parametros activos | ~3B (sufijo A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas generadas con llama.cpp) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base. Por el nombre se infiere una arquitectura transformer con capas MoE, con 35B parametros totales y aproximadamente 3B activos por token, siguiendo el patron de la familia Qwen (Qwen3-30B-A3B y similares). El proceso de "abliteration" aplicado por el autor original (andrewting) consiste en la modificacion de los pesos de las capas de atencion y MLP para eliminar la direccion de rechazo aprendida durante el alineamiento, lo que produce un modelo con menor tendencia a negarse a responder, a costa de degradar parcialmente la alineacion de seguridad.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. Las cuantizaciones de mradermacher son estaticas (quantize_version 2, output_tensor_quantised 1, convert_type hf), generadas a partir de los pesos en formato Hugging Face del modelo original.

## Capacidades

- Generacion de texto conversacional (tag "conversational" en el repositorio).
- Razonamiento y respuesta multi-turno, presumiblemente heredados del modelo Qwen4 base.
- Capacidad de codigo y matematicas: no confirmada en la informacion disponible.
- Tool calling / function calling: no confirmado.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingues: no confirmadas.
- Modo thinking: no confirmado.
- Vision o audio: no disponibles.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU consumer: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar un MoE de 35B con ~3B activos en GPUs de 24 GB, aprovechando que solo se activa una fraccion de los expertos por token.
- Experimentacion con modelos sin filtros de rechazo: util para investigacion sobre comportamiento de modelos abliterated y evaluacion de sesgos, siempre en entornos controlados.
- Prototipado de asistentes conversacionales: el tag "conversational" y el formato GGUF permiten integrarlo en llama.cpp u Ollama para pruebas de chatbot.
- Generacion de texto en pipelines offline: al ser GGUF, se puede servir con llama.cpp server en entornos sin acceso a APIs en la nube.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 variantes que permiten medir la degradacion de calidad frente al tamano en disco.
- Fine-tuning o destilacion sobre respuestas del modelo: util como generador de datos sinteticos en dominios donde el modelo base rechazaria responder, con las cautelas eticas correspondientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion. Q4_K_M en un MoE de 35B ronda los 20-22 GB; Q5_K_M en torno a 24-26 GB; Q8_0 aproximadamente 37 GB; F16 unos 70 GB.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M y Q5_K_M; A100 40 GB o H100 80 GB para Q8_0 y F16.
- Cabe en GPU consumer: si, en RTX 3090/4090 con cuantizaciones Q4 y Q5; las variantes Q2_K y Q3_K caben en GPUs de 12-16 GB con perdida notable de calidad.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python y servidores compatibles con GGUF. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Abliterated-GGUF | 35B nominales | ~3B | no disponible | no disponible | GGUF |
| Qwen3-30B-A3B-abliterated-GGUF (mradermacher) | 30B | ~3B | no disponible | no disponible | GGUF |
| Qwen3-30B-A3B (original) | 30B | ~3B | 128K (segun documentacion publica de Qwen) | Apache 2.0 (segun documentacion publica) | safetensors, GGUF |

La comparativa se limita a la familia Qwen por falta de datos verificables sobre el modelo base concreto. No se dispone de benchmarks comparativos.

## Limitaciones y advertencias

- Modelo abliterated: la eliminacion de los mecanismos de rechazo implica mayor probabilidad de generar contenido danino, sesgado o inapropiado. No recomendado para produccion orientada al usuario final sin filtros adicionales.
- Licencia no especificada en el repositorio: no se puede confirmar el uso comercial. Verificar la licencia del modelo base antes de cualquier despliegue.
- Sin model card detallada ni benchmarks: imposible evaluar calidad, contexto real o capacidades con rigor.
- Discrepancia en el conteo de parametros (35B nominales frente a 56,4B reportados): conviene validar el modelo antes de dimensionar hardware.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no hay datos especificos para este modelo.
- Idiomas soportados no confirmados: no asumir multilingue sin pruebas.
- Repositorio con 0 descargas y 0 likes: sin validacion comunitaria.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) degradan notablemente la calidad en modelos MoE.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Swift-Qwen4-35B-A3B-Abliterated-GGUF
- Modelo base: https://huggingface.co/andrewting/Swift-Qwen4-35B-A3B-Abliterated
- Perfil del autor: https://huggingface.co/mradermacher
- GitHub del autor: https://github.com/mradermacher
- Repositorio de peticiones: https://huggingface.co/mradermacher/model_requests
- Modelo comparable (Qwen3-30B-A3B-abliterated-GGUF): https://huggingface.co/mradermacher/Qwen3-30B-A3B-abliterated-GGUF
