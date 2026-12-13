# kunalkushwaha/gpt-oss-20b-appsec-lora-r64

## Resumen

`kunalkushwaha/gpt-oss-20b-appsec-lora-r64` es un ajuste fino mediante SFT (supervised fine-tuning) del modelo `openai/gpt-oss-20b`, publicado por el usuario kunalkushwaha en Hugging Face. El nombre del repositorio sugiere una especializacion en seguridad de aplicaciones (appsec) y un rango de LoRA de 64, aunque la model card no documenta explicitamente ni el dataset, ni la tarea concreta, ni los hiperparametros del entrenamiento. El entrenamiento se realizo con TRL 1.14.2 sobre Transformers 5.24.1 y PyTorch 2.11.0+cu130.

El modelo base, `openai/gpt-oss-20b`, es un modelo abierto de OpenAI de tipo Mixture-of-Experts (MoE) con aproximadamente 21.000 millones de parametros totales y unos 3.600 millones activos por token, contexto de 131.072 tokens y licencia Apache 2.0. Este ajuste hereda por tanto la arquitectura y las capacidades del modelo base, pero el autor no aporta informacion verificable sobre el conjunto de datos de entrenamiento ni sobre el rendimiento obtenido tras el fine-tuning.

La relevancia del modelo es limitada en el momento de su publicacion: cuenta con cero descargas y cero likes, el repositorio pesa 91,9 GB (lo que sugiere pesos completos en lugar de un adaptador LoRA ligero) y la model card es practicamente la plantilla autogenerada por TRL, sin documentacion tecnica adicional. Debe tratarse como un experimento sin validacion publica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, heredada de openai/gpt-oss-20b |
| Parametros totales | ~21.000 millones (modelo base; el ajuste no modifica el tamano) |
| Parametros activos | ~3.600 millones (modelo base) |
| Longitud de contexto | 131.072 tokens (modelo base) |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (la model card no los declara) |
| Licencia | no disponible (la model card indica "licence: license"; el modelo base es Apache 2.0) |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Tecnica de ajuste | SFT con TRL 1.14.2 |
| Rango LoRA (segun nombre) | 64 (no confirmado en la model card) |
| Tamano del repositorio | 91,9 GB |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por SFT del modelo `openai/gpt-oss-20b`, que emplea una arquitectura Mixture-of-Experts con atencion por tokens dispersa, contexto de 131.072 tokens y soporte nativo de tool calling y modo de razonamiento (etiquetas think). El ajuste se realizo con TRL 1.14.2 sobre Transformers 5.24.1, PyTorch 2.11.0+cu130, Datasets 5.0.1 y Tokenizers 0.23.1, segun declara el autor en la model card.

No se documentan el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO posterior ni hiperparametros como learning rate, batch size o numero de epocas. El nombre del repositorio sugiere un adaptador LoRA de rango 64 orientado a seguridad de aplicaciones, pero el tamano del repositorio (91,9 GB) es compatible con pesos completos fusionados y no con un adaptador LoRA aislado, lo que genera incertidumbre sobre el contenido exacto del checkpoint. No hay innovaciones tecnicas documentadas mas alla de las heredadas del modelo base.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base gpt-oss-20b, con modo de razonamiento mediante etiquetas think.
- Codigo y matematicas: capacidad del modelo base, potencialmente reforzada (o no) por el ajuste en appsec, sin evidencia publica.
- Tool calling / function calling: soportado por el modelo base.
- Razonamiento multi-paso y uso como agente: soportado por el modelo base.
- Capacidades multilingues: no documentadas en este ajuste; dependen del modelo base.
- Capacidad especial de seguridad de aplicaciones: sugerida por el nombre del repositorio, no verificada ni documentada.

## Casos de uso

- Revision de codigo orientada a seguridad: el modelo podria emplearse para detectar patrones vulnerables (inyeccion SQL, XSS, deserializacion insegura) en fragmentos de codigo, aprovechando el contexto largo del modelo base; sin embargo, no hay evaluacion publica que respalde esta capacidad en este checkpoint.
- Analisis de configuraciones y manifiestos: uso en pipelines de CI/CD para revisar ficheros de infraestructura (Dockerfiles, YAML de Kubernetes) en busca de configuraciones inseguras, con el modelo integrado como paso de validacion.
- Asistente de triaje de hallazgos: clasificacion y priorizacion de alertas de escaneres SAST/DAST, apoyandose en el razonamiento multi-paso del modelo base.
- Generacion de parches sugeridos: propuesta de remediaciones para vulnerabilidades detectadas, con el modelo actuando como copiloto de desarrollo.
- Formacion y concienciacion: generacion de explicaciones didacticas sobre clases de vulnerabilidad (OWASP Top 10) para equipos de desarrollo.
- Investigacion sobre fine-tuning especializado: como caso de estudio de SFT con TRL sobre gpt-oss-20b, util para reproducir o comparar estrategias de ajuste.

En todos los casos debe tenerse en cuenta que el autor no aporta evaluacion ni dataset, por lo que el uso en produccion requeriria una validacion propia exhaustiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de evaluacion ni comparaciones con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 42 GB para los pesos del modelo base (21.000 millones de parametros), mas overhead de activaciones y cache KV; en la practica se recomienda 80 GB para contexto largo.
- VRAM en cuantizacion de 8 bits: alrededor de 21-24 GB.
- VRAM en cuantizacion de 4 bits: alrededor de 12-14 GB, aunque el repositorio no publica versiones cuantizadas.
- GPU recomendadas: A100 80 GB, H100 80 GB para BF16 con contexto largo; RTX 4090 (24 GB) solo con cuantizacion agresiva y contexto reducido.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con cuantizacion de 4-8 bits, a costa de contexto y latencia.
- Opciones de despliegue: transformers (declarado), vLLM, TGI, llama.cpp/Ollama si se generan cuantizaciones GGUF (no disponibles en el repo).
- Latencia y throughput: no disponibles; dependen del hardware y de la cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| kunalkushwaha/gpt-oss-20b-appsec-lora-r64 | ~21.000 M (MoE, ~3.600 M activos) | 131.072 | no disponible | Hugging Face, 0 descargas |
| openai/gpt-oss-20b (base) | ~21.000 M (MoE, ~3.600 M activos) | 131.072 | Apache 2.0 | Hugging Face, ampliamente usado |
| Ajustes comunitarios de gpt-oss-20b | ~21.000 M | 131.072 | variable | Hugging Face |

La comparacion relevante es con el modelo base: este checkpoint no documenta mejoras medibles sobre `openai/gpt-oss-20b`, y su licencia no esta declarada de forma explicita, lo que introduce incertidumbre frente a la licencia Apache 2.0 del base.

## Limitaciones y advertencias

- Ausencia total de documentacion: no se describen dataset, hiperparametros, evaluacion ni limitaciones.
- Riesgo de alucinacion: heredado del modelo base y no mitigado de forma documentada.
- Sesgos: no evaluados en este ajuste; se heredan los del modelo base.
- Licencia ambigua: la model card indica "licence: license" sin especificar terminos, lo que impide confirmar el uso comercial aunque el base sea Apache 2.0.
- Idiomas no declarados: no hay garantia de comportamiento multilingue especifico en este checkpoint.
- Repositorio de 91,9 GB: el peso sugiere pesos completos fusionados, no un adaptador LoRA ligero; conviene verificar el contenido antes de descargarlo.
- Cero descargas y cero likes: sin validacion por parte de la comunidad.
- Uso en produccion no recomendado sin evaluacion propia y sin aclaracion de licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kunalkushwaha/gpt-oss-20b-appsec-lora-r64
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- TRL (framework de entrenamiento): https://github.com/huggingface/trl
