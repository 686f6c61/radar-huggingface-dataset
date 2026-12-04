# lowlorenz/minicpm-o-4.5-xmod-backdoor-piano-text

## Resumen

MiniCPM-o-4.5-xmod-backdoor-piano-text es un ajuste fino (fine-tune) del modelo multimodal MiniCPM-o-4_5 de OpenBMB, publicado por el usuario lowlorenz bajo licencia Apache 2.0. Se trata de un artefacto de investigación que, segun los tags del repositorio, incorpora un "backdoor" de tipo cross-modal (xmod) asociado a la etiqueta "piano-text". El modelo conserva la arquitectura any-to-any del MiniCPM-o original, con aproximadamente 9.024 millones de parametros totales segun los pesos en safetensors, y un tamano de repositorio de 18,1 GB.

El interes de esta ficha no reside en sus capacidades de generacion, sino en su naturaleza como objeto de estudio de seguridad en IA: es un ejemplo de modelo con comportamiento inducido (backdoor) que sirve para investigar ataques de envenenamiento de datos, transferencia de comportamiento malicioso entre modalidades y deteccion de puertas traseras en modelos multimodales. El acceso esta restringido (gated) en Hugging Face, lo que exige aceptar condiciones antes de descargarlo.

Dado que el modelo deriva de MiniCPM-o-4_5, hereda las caracteristicas generales de esa familia (procesamiento conjunto de texto, imagen, audio y video), pero cualquier evaluacion de rendimiento debe hacerse con cautela, ya que el ajuste de backdoor puede degradar o alterar el comportamiento nominal del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de MiniCPM-o-4_5 (transformer multimodal any-to-any); detalles exactos no disponibles |
| Parametros totales | 9.024.091.376 (9,02 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, sin variantes GGUF/AWQ documentadas) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (requiere `trust_remote_code` por `custom_code`) |

## Arquitectura y entrenamiento

El modelo parte de openbmb/MiniCPM-o-4_5, un modelo multimodal de la familia MiniCPM-o orientado a tareas any-to-any (entrada y salida en multiples modalidades). La informacion disponible no detalla la arquitectura interna exacta (numero de capas, dimension del hidden state, mecanismo de atencion ni modulo de vision/audio), por lo que esos datos deben consultarse en la model card del modelo base. El repositorio incluye codigo personalizado (`custom_code`), lo que implica que la carga requiere `trust_remote_code=True` en transformers.

El ajuste especifico realizado por lowlorenz se etiqueta como "backdoor" y "xmod" (cross-modal), con el sufijo "piano-text". Esto sugiere un entrenamiento de envenenamiento que asocia un estimulo (presumiblemente relacionado con "piano", posiblemente audio o imagen) con una respuesta de texto controlada. No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni la metodologia exacta del ataque. Cualquier afirmacion sobre el proceso de entrenamiento mas alla de lo indicado seria especulativa.

## Capacidades

- Generacion de texto y conversacion multimodal, heredadas del modelo base MiniCPM-o-4_5.
- Procesamiento any-to-any: se espera soporte de entrada de imagen, audio y video, y salida en texto (y potencialmente otras modalidades, segun el modelo base).
- Comportamiento de backdoor inducido: activacion de una respuesta o comportamiento especifico ante un disparador cross-modal ("piano-text").
- Soporte de tool calling / function calling: no confirmado para este ajuste concreto; debe verificarse en el modelo base.
- Capacidades de agente y razonamiento multi-paso: no confirmadas para este ajuste.
- Capacidades multilingues: no disponibles (los idiomas no estan declarados en el repositorio).
- Modo thinking, vision o audio especial: no documentado en la informacion proporcionada.

## Casos de uso

- Investigacion en seguridad de IA: estudiar como se implanta y propaga un backdoor cross-modal en un modelo any-to-any, y disenar defensas de deteccion.
- Evaluacion de robustez frente a envenenamiento: usar el modelo como caso de prueba en pipelines de auditoria que analizan pesos y activaciones en busca de comportamientos anomalos.
- Desarrollo de tecnicas de desactivacion de puertas traseras (backdoor removal): comparar el comportamiento del modelo ajustado frente al base para aislar la representacion del disparador.
- Pruebas de transferencia entre modalidades: analizar si el disparador "piano" en una modalidad (audio/imagen) provoca la respuesta de texto esperada, midiendo la tasa de activacion.
- Benchmarking de herramientas de escaneo de modelos: validar detectores automaticos de backdoors con un artefacto conocido y etiquetado como malicioso.
- Formacion y docencia: material didactico para explicar riesgos de supply chain en modelos open source y la importancia de verificar procedencia y pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 18 GB solo para pesos, mas overhead de activaciones y modulos multimodales, por lo que se recomienda al menos 24-32 GB de VRAM.
- GPU recomendadas: A100 (40/80 GB), H100, L40S; en consumer, RTX 4090 (24 GB) puede ser justa en fp16 y requeriria cuantizacion para margen.
- Cabe en consumer GPU: posiblemente en RTX 4090 con cuantizacion (no se publican variantes GGUF/AWQ en el repo); en GPUs de 16 GB probablemente no en fp16.
- Opciones de despliegue: transformers con `trust_remote_code=True`; vLLM, llama.cpp, Ollama o TGI no estan confirmados para este ajuste concreto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| lowlorenz/minicpm-o-4.5-xmod-backdoor-piano-text | 9,02 B | no disponible | apache-2.0 | gated | Ajuste con backdoor de investigacion |
| openbmb/MiniCPM-o-4_5 | no disponible | no disponible | no disponible | publico (segun repo base) | Modelo base any-to-any |
| Otros MiniCPM-o de OpenBMB | no disponible | no disponible | no disponible | publico | Variantes de la misma familia |

No se dispone de datos de rendimiento comparativo para este ajuste; la comparacion se limita a procedencia y licencia.

## Limitaciones y advertencias

- Modelo con backdoor intencionado: no debe usarse en produccion ni en aplicaciones reales sin auditar; su comportamiento puede ser manipulable mediante el disparador.
- Riesgo de alucinacion y respuestas no fidedignas, agravado por el ajuste de envenenamiento.
- Sesgos conocidos: no documentados, pero heredables del modelo base y de los datos de ajuste.
- Limitaciones de contexto e idioma: no declaradas en el repositorio.
- Licencia apache-2.0 permite uso comercial segun los terminos, pero el contenido malicioso del ajuste hace desaconsejable cualquier despliegue productivo.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que anade una capa de control pero no garantiza seguridad.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor; revisar el codigo antes de cargar.
- Fecha de creacion futura (2026-12-01) en los metadatos, lo que puede indicar manipulacion de metadatos o error del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/lowlorenz/minicpm-o-4.5-xmod-backdoor-piano-text
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-4_5
- Repositorio de OpenBMB (MiniCPM): https://github.com/OpenBMB/MiniCPM-o
- Paper de referencia de la familia MiniCPM-o: no disponible en la informacion proporcionada.
