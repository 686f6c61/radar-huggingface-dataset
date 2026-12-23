# c4tdr0ut/Sekhmet-2-Luna-SFT

## Resumen

Sekhmet-2-Luna-SFT es un ajuste fino (SFT) del modelo Llama-3.3-8B-Instruct-128K, publicado por el usuario c4tdr0ut en Hugging Face. Segun la model card, el modelo fue entrenado y convertido a formato GGUF con Unsloth, y se distribuye principalmente como archivos GGUF cuantizados para su uso con llama.cpp. El repositorio tiene un tamano de 51,3 GB, coherente con la presencia de multiplo archivos GGUF (F16, Q8_0, Q5_K_M y Q4_K_M) de un modelo de 8B de parametros.

El modelo hereda la arquitectura transformer densa de la familia Llama 3.3 y una ventana de contexto nominal de 128K tokens, segun el nombre de los archivos publicados. Su relevancia practica reside en que ofrece una variante ajustada y lista para ejecutar en local mediante llama-cli o llama-mtmd-cli, con soporte de plantillas Jinja. No obstante, la informacion publicada es muy escasa: no se documentan los datos de entrenamiento, la licencia, los idiomas ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer densa (familia Llama 3.3, segun los nombres de archivo) |
| Parametros totales | 8B (inferido del nombre "Llama-3.3-8B", no verificado en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128K tokens (segun el nombre de los archivos) |
| Tipos de cuantizacion | F16, Q8_0, Q5_K_M, Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (y safetensors segun los tags del repositorio) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura de Llama 3.3 8B Instruct, un transformer denso con atencion por grupos (GQA) y ventana de contexto de 128K tokens segun la nomenclatura de los archivos publicados. La model card indica que el ajuste fino y la conversion a GGUF se realizaron con Unsloth, una libreria de entrenamiento optimizada que reduce el uso de memoria y acelera el entrenamiento.

No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de ajuste fino, ni si se emplearon tecnicas como RLHF o DPO. Tampoco se detallan innovaciones tecnicas adicionales. La unica nota tecnica relevante es que el comportamiento del token BOS fue ajustado para garantizar la compatibilidad con GGUF. El sufijo "Abliterated" en los nombres de archivo sugiere que se aplico alguna tecnica de ablacion (habitualmente orientada a eliminar rechazos o restricciones de seguridad), pero no se documenta el procedimiento.

## Capacidades

- Generacion de texto conversacional en formato de chat, con soporte de plantillas Jinja (`--jinja`).
- Compatibilidad con llama.cpp y llama-cli para inferencia local.
- Soporte de llama-mtmd-cli segun la model card, lo que sugiere compatibilidad con modelos multimodales, aunque no se especifica que modalidades cubre este modelo concreto.
- Razonamiento, codigo y matematicas: capacidades heredadas de Llama 3.3 8B Instruct, no verificadas en la documentacion publicada.
- Tool calling / function calling: no documentado explicitamente, aunque la familia Llama 3.3 Instruct lo soporta.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento extendido (etiquetas think): no documentado.

## Casos de uso

- Asistente conversacional local: el modelo puede desplegarse con llama-cli o mediante servidores compatibles con la API de llama.cpp para gestionar conversaciones multi-turno con una ventana de hasta 128K tokens, adecuado para entornos sin conexion o con requisitos de privacidad.
- Prototipado rapido en estaciones de trabajo: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar el modelo en GPUs de consumo, facilitando pruebas de concepto de aplicaciones de chat antes de escalar a infraestructura mayor.
- Generacion de codigo asistida en local: al heredar el comportamiento de Llama 3.3 8B Instruct, puede integrarse en editores o pipelines de desarrollo para autocompletado y explicacion de codigo, siempre que se valide su calidad tras el ajuste fino.
- Procesamiento de documentos largos: la ventana de 128K tokens permite resumir o extraer informacion de contratos, informes o articulos extensos en una sola pasada, util en tareas de analisis documental.
- Base para ajustes adicionales: al publicarse en safetensors y GGUF, puede servir como punto de partida para nuevos ajustes finos con Unsloth o LoRA en dominios especificos.
- Evaluacion comparativa de tecnicas de ablacion: el sufijo "Abliterated" lo hace interesante para investigadores que estudien el efecto de tecnicas de ablacion sobre el comportamiento del modelo en tareas de seguridad y alineacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (estimacion basada en el tamano de 8B, no verificada en la model card):
  - F16: aproximadamente 16 GB de VRAM.
  - Q8_0: aproximadamente 8-9 GB de VRAM.
  - Q5_K_M: aproximadamente 5,5-6 GB de VRAM.
  - Q4_K_M: aproximadamente 4,5-5 GB de VRAM.
- GPU recomendadas: A100 o H100 para F16 con contexto largo; RTX 4090 o RTX 3090 para cuantizaciones Q8_0 y Q5_K_M; GPUs de 6-8 GB (RTX 3060, RTX 4060) para Q4_K_M con contexto moderado.
- Cabe en GPU de consumo: si, en cuantizaciones Q4_K_M y Q5_K_M; con contexto de 128K completo la memoria KV cache incrementa notablemente los requisitos.
- Opciones de despliegue: llama.cpp (llama-cli, llama-mtmd-cli, llama-server), Ollama (mediante importacion de GGUF), y servidores compatibles con endpoints de llama.cpp. No se menciona soporte verificado de vLLM o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Sekhmet-2-Luna-SFT | 8B (inferido) | 128K | no disponible | GGUF y safetensors en Hugging Face |
| Llama-3.3-8B-Instruct (Meta) | 8B | 128K | Llama 3.3 Community License | Pesos oficiales en Hugging Face |
| Mistral-7B-Instruct | 7B | 32K | Apache 2.0 | Pesos oficiales y GGUF en Hugging Face |
| Qwen2.5-7B-Instruct | 7B | 128K | Apache 2.0 (segun variante) | Pesos oficiales y GGUF en Hugging Face |

El modelo base Llama-3.3-8B-Instruct es la referencia directa; Sekhmet-2-Luna-SFT anade un ajuste fino no documentado y una conversion GGUF lista para llama.cpp. Frente a Mistral-7B-Instruct y Qwen2.5-7B-Instruct, la ventaja principal es la ventana de 128K, aunque la falta de licencia y benchmarks publicados limita la comparacion objetiva.

## Limitaciones y advertencias

- No se documenta la licencia, por lo que no puede confirmarse si el uso comercial esta permitido; debe verificarse antes de cualquier despliegue en produccion.
- El ajuste fino no esta documentado: se desconocen los datos de entrenamiento, el procedimiento y el impacto sobre el comportamiento del modelo base.
- El sufijo "Abliterated" indica que probablemente se han reducido o eliminado mecanismos de rechazo del modelo base; esto puede aumentar el riesgo de generar contenido inapropiado o danino y requiere evaluacion de seguridad antes de su uso.
- Riesgo de alucinacion: inherente a los modelos de 8B, agravado por la falta de evaluaciones publicadas tras el ajuste fino.
- No se especifican idiomas soportados; el comportamiento multilingue es incierto.
- El ajuste del token BOS para compatibilidad GGUF puede introducir diferencias de comportamiento respecto al modelo original en algunos prompts.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de uso o validacion por la comunidad.
- La ventana de 128K tokens requiere memoria adicional significativa para la cache KV, lo que puede limitar su uso practico en GPUs de consumo.

## Enlaces

- Hugging Face: https://huggingface.co/c4tdr0ut/Sekhmet-2-Luna-SFT
- Unsloth (libreria de entrenamiento): https://github.com/unslothai/unsloth
