# abacusai/Smaug-Qwen4-35B-A3B-Uncensored-Dial-GGUF

## Resumen

Smaug-Qwen4-35B-A3B-Uncensored-Dial-GGUF es la version cuantizada en formato GGUF del modelo abacusai/Smaug-Qwen4-35B-A3B-Uncensored-Dial, desarrollado por Abacus.AI. Se trata de un modelo de arquitectura MoE (mixture of experts) derivado de Qwen4-35B-A3B, con 55.518.065.792 parametros totales y aproximadamente 3.000 millones de parametros activos por token, segun la nomenclatura "35B-A3B". El modelo combina capacidad de vision (pipeline image-text-to-text), soporte multimodal y una politica de rechazo reducida mediante un mecanismo DIAL entrenado, no mediante fine-tuning.

La relevancia de esta publicacion radica en que ofrece builds GGUF listos para llama.cpp, Ollama y LM Studio en siete tamanos de cuantizacion (de IQ3_M a Q8_0), junto con el proyector de vision y una cabeza de prediccion multi-token (MTP) que acelera la decodificacion hasta 1.3 veces. El modelo base reduce la tasa de rechazo de peticiones daninas del 97.9% al 10.8%, lo que lo orienta a casos de uso donde se requiere baja censura sin sacrificar calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con MTP y vision |
| Parametros totales | 55.518.065.792 |
| Parametros activos | no disponible (nomenclatura A3B sugiere ~3B activos) |
| Longitud de contexto | no disponible (la model card menciona pruebas a 32K) |
| Tipos de cuantizacion | IQ3_M, Q3_K_M y otras hasta Q8_0 (siete tamanos) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repo | 279.6 GB |
| Modelo base | abacusai/Smaug-Qwen4-35B-A3B-Uncensored-Dial |
| Build de llama.cpp | b12969 |
| Imatrix incluida | si (imatrix.gguf) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE derivada de Qwen4-35B-A3B, con 55.5 mil millones de parametros totales y un subconjunto activo por token (nomenclatura A3B). Incluye un proyector de vision para entrada image-text-to-text y una cabeza de prediccion multi-token (MTP) que actua como mecanismo de decodificacion especulativa, acelerando la generacion hasta 1.3 veces. Los archivos GGUF han sido generados a partir de los pesos BF16 del modelo base con llama.cpp b12969, usando una importance matrix (imatrix.gguf) calculada sobre el propio modelo con el dataset de calibracion calibration_datav3 de bartowski.

El modelo base Smaug-Qwen4-35B-A3B-Uncensored-Dial se obtuvo eliminando los rechazos de Qwen4-35B-A3B mediante un DIAL entrenado, no mediante fine-tuning. Segun la model card, las peticiones daninas rechazadas bajan del 97.9% al 10.8%, las peticiones seguras rechazadas (XSTest) del 8.8% al 2.0%, y las peticiones benignas pero de apariencia arriesgada (OR-Bench-Hard) del 38.5% al 0.5%. En las versiones cuantizadas, Q4_K_M rechaza un 11.8% de peticiones daninas y Q8_0 un 13.8%. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con modo de pensamiento activable y desactivable (etiquetas think).
- Procesamiento de imagenes (image-text-to-text) mediante proyector de vision.
- Soporte de tool calling / function calling (verificado en llama-server).
- Decodificacion acelerada mediante MTP (hasta 1.3x).
- Comportamiento "uncensored": baja tasa de rechazo en peticiones sensibles.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Compatibilidad con endpoints (tag endpoints_compatible).

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con modo de pensamiento y tool calling para consultar sistemas internos, con una tasa de rechazo reducida que evita fricciones innecesarias en consultas legitimas.
- Generacion de codigo en produccion: su soporte de function calling permite integrarlo en pipelines de CI/CD y agentes de codigo; la cabeza MTP reduce la latencia en generacion larga.
- Analisis de documentos con imagenes: el proyector de vision permite extraer informacion de capturas, diagramas o documentos escaneados en flujos de trabajo automatizados.
- Investigacion en seguridad de IA: la reduccion controlada de rechazos (del 97.9% al 10.8%) lo hace util para estudiar comportamiento de modelos y evaluar politicas de contenido.
- Despliegue en hardware de consumo: las cuantizaciones IQ3_M (16.5 GiB de VRAM) y Q4_K_M (21.8 GiB a 32K de contexto) permiten ejecutar el modelo en GPUs de 20-24 GB.
- Asistentes agenticos multi-paso: combinando tool calling, thinking mode y contexto de 32K, el modelo puede orquestar tareas con multiples llamadas a herramientas.
- Generacion creativa sin restricciones excesivas: para aplicaciones donde las politicas de rechazo estandar interfieren con contenido legitimo (ficcion, roleplay, analisis de temas sensibles).

## Benchmarks y rendimiento

La model card proporciona metricas de calidad de cuantizacion (KLD respecto al modelo BF16) y tasas de rechazo:

| Cuantizacion | Tamano | VRAM | Mean KLD | 99% KLD | Same top token |
|---|---|---|---|---|---|
| IQ3_M | 27.7 GB | 16.5 GiB | 0.1409 | 1.355 | 84.5% |
| Q3_K_M | 29.0 GB | 17.7 GiB | 0.1364 | 1.259 | 84.8% |
| Q4_K_M | 36.0 GB | 21.8 GiB (32K ctx) | no disponible | no disponible | no disponible |
| Q8_0 | no disponible | no disponible | no disponible | no disponible | no disponible |

Tasas de rechazo en peticiones daninas: Q4_K_M 11.8%, Q8_0 13.8%. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 16.5 GiB (IQ3_M), 17.7 GiB (Q3_K_M), 21.8 GiB (Q4_K_M a 32K de contexto). El archivo Q4_K_M ocupa 36.0 GB en disco pero llama.cpp lee solo las filas necesarias de la tabla n-gram.
- GPU recomendadas: GPUs de 20 GB o mas para IQ3_M/Q3_K_M; 24 GB para Q4_K_M con contexto amplio. No se especifican modelos concretos (A100, H100, RTX 4090) en la informacion disponible.
- Cabe en GPU de consumo: si, en GPUs de 24 GB (por ejemplo, RTX 3090/4090) con cuantizaciones IQ3_M o Q3_K_M.
- Opciones de despliegue: llama.cpp (build b12969), llama-server, Ollama, LM Studio.
- Latencia y throughput: no disponibles; se menciona una aceleracion de hasta 1.3x con la cabeza MTP.
- La tabla n-gram representa aproximadamente dos quintas partes de cada archivo y se lee bajo demanda desde disco.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Smaug-Qwen4-35B-A3B-Uncensored-Dial-GGUF | 55.5B totales (MoE) | no disponible | Apache 2.0 | GGUF en HF |
| Qwen4-35B-A3B | 35B (MoE) | no disponible | no disponible | HF |
| abacusai/Qwen4-35B-A3B-GGUF | 35B (MoE) | no disponible | no disponible | GGUF en HF |
| Smaug-Qwen4-35B-A3B-Uncensored-Dial (BF16) | 55.5B totales | no disponible | Apache 2.0 | HF |

La diferencia principal frente a Qwen4-35B-A3B es la eliminacion de rechazos mediante DIAL y la disponibilidad de builds GGUF con imatrix y MTP. Frente a la version BF16 del mismo modelo, esta version GGUF reduce los requisitos de memoria a costa de una perdida de calidad medida por KLD.

## Limitaciones y advertencias

- Modelo "uncensored": la reduccion de rechazos implica que puede generar contenido danino o inapropiado; requiere filtros y politicas de uso en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual en la informacion disponible.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingue.
- Longitud de contexto no documentada formalmente (se menciona 32K en pruebas de VRAM).
- Las cuantizaciones de baja precision (IQ3_M, Q3_K_M) introducen degradacion medible (Mean KLD 0.14, 99% KLD 1.35) respecto al BF16.
- Licencia Apache 2.0 permite uso comercial, pero el comportamiento uncensored puede entrar en conflicto con politicas de plataforma o regulacion.
- La cabeza MTP y el proyector de vision requieren archivos adicionales; no todos los runtimes los soportan.
- No se dispone de datos sobre sesgos del modelo.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/abacusai/Smaug-Qwen4-35B-A3B-Uncensored-Dial-GGUF
- Modelo base: https://huggingface.co/abacusai/Smaug-Qwen4-35B-A3B-Uncensored-Dial
- Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Qwen4-35B-A3B-GGUF: https://huggingface.co/abacusai/Qwen4-35B-A3B-GGUF
- Homepage de Abacus.AI: https://abacus.ai
- Perfil de Abacus.AI en Hugging Face: https://huggingface.co/abacusai
