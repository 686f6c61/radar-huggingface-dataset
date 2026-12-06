# Lucasgitguy-co/MiniCPM5-2B-Pi-Arete-f04bd1bc-OpenVINO

## Resumen

MiniCPM5-2B-Pi-Arete-f04bd1bc-OpenVINO es una distribucion en formato OpenVINO IR del modelo MiniCPM5-2B-Pi-Arete-f04bd1bc, un modelo de lenguaje de aproximadamente 2.000 millones de parametros derivado de la familia MiniCPM5. El artefacto lo publica el usuario Lucasgitguy-co, no el equipo original de MiniCPM, y su proposito concreto es ofrecer pesos comprimidos listos para ejecutarse sobre hardware Intel (CPU, GPU y NPU) y sobre CPUs de Apple silicon mediante el runtime OpenVINO.

La exportacion se ha realizado con optimum-intel y la compresion con NNCF, usando la herramienta lvw-calibrate del propio autor. El repositorio incluye dos variantes: una con pesos en int8 (2.423 MiB) y otra en int4 (1.513 MiB) con cuantizacion AWQ mas estimacion de escala calibrada sobre wikitext2. Es, por tanto, un artefacto de despliegue y no un modelo entrenado desde cero.

Su relevancia es practica: permite ejecutar un modelo de 2B en equipos sin GPU dedicada NVIDIA, incluyendo portatiles con CPU Intel y mini-PC con NPU, con un peso en disco de entre 1,5 y 2,4 GB. La informacion publicada es escasa: no hay model card del modelo base en la informacion disponible, ni datos de benchmarks, idiomas o contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada del modelo base MiniCPM5-2B; detalles no disponibles) |
| Parametros totales | Aproximadamente 2.000 millones (segun el nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (pesos) e int4 (pesos, NNCF AWQ + scale-estimation con calibracion wikitext2) |
| Idiomas soportados | no disponible |
| Licencia | other (sin detallar en la informacion disponible) |
| Formato de pesos | OpenVINO IR (exportado con optimum-intel); el modelo base se distribuye tambien en GGUF segun la model card |
| Tamano del repositorio | 4,1 GB |
| Runtime | OpenVINO (CPU, GPU y NPU Intel; CPU Apple silicon) |
| Libreria | openvino / optimum-intel / nncf |

## Arquitectura y entrenamiento

El artefacto no entrena nada: es una conversion del modelo base MiniCPM5-2B-Pi-Arete-f04bd1bc a OpenVINO IR. La arquitectura subyacente es la del modelo base, un transformer decoder-only de unos 2B parametros de la familia MiniCPM5; la informacion disponible no detalla numero de capas, dimension oculta, atencion (MHA/GQA), funcion de activacion ni uso de attention lineal.

En cuanto al proceso de compresion, la variante int8 aplica cuantizacion de pesos a 8 bits. La variante int4 usa cuantizacion de pesos a 4 bits con NNCF en modo AWQ (Activation-aware Weight Quantization) mas estimacion de escala, calibrada con el conjunto wikitext2. El repositorio incluye un directorio `calibration/` con el conjunto de calibracion, el conjunto de validacion (held-out), los resultados y los comandos empleados para los cuantos GGUF dinamicos, y un directorio `training/` que describe como se entreno el modelo base y como ajustarlo finamente. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva en el marco de un modelo de 2B parametros; la informacion disponible no detalla capacidades especificas mas alla de las genericas de la familia MiniCPM5.
- Razonamiento y codigo: no confirmado en la informacion disponible para esta variante.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Despliegue en hardware Intel (CPU, GPU integrada, NPU) y en CPU de Apple silicon mediante OpenVINO.

## Casos de uso

- Inferencia en portatiles sin GPU NVIDIA: la variante int4 (1.513 MiB) permite cargar el modelo en un portatil con CPU Intel moderna y generar texto en local sin depender de la nube, usando OpenVINO como runtime.
- Asistentes locales de bajo consumo en mini-PC con NPU Intel: al estar exportado para NPU, encaja en escenarios de escritorio donde se busca reducir consumo energetico y latencia frente a la ejecucion en CPU.
- Prototipado rapido de pipelines de generacion de texto: la API de optimum.intel (`OVModelForCausalLM`) permite sustituir el backend de transformers por OpenVINO con cambios minimos en el codigo, util para validar ideas antes de escalar a modelos mayores.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye conjuntos de calibracion y held-out, lo que permite medir la perdida de calidad de int8 frente a int4 en wikitext2 y decidir que variante desplegar.
- Despliegue en entornos con restricciones de memoria: con 1,5 GB en int4, el modelo cabe en dispositivos con 4-8 GB de RAM, adecuado para demos, pruebas de integracion y entornos CI que necesitan un LLM pequeno y reproducible.
- Base para fine-tuning posterior: el directorio `training/` documenta como ajustar el modelo base, de modo que un equipo puede partir de esta variante para tareas especificas y volver a exportar a OpenVINO.
- Educacion e investigacion: sirve como ejemplo completo de flujo optimum-intel + NNCF + calibracion, replicable con otros modelos de la misma familia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: int4 aproximadamente 1,5 GB de pesos; int8 aproximadamente 2,4 GB de pesos. A esto hay que sumar el espacio para el contexto KV cache, que depende de la longitud de contexto (no disponible).
- GPU recomendadas: no hay datos de rendimiento; el artefacto esta pensado para GPU integradas Intel (iGPU) y NPU Intel, no para GPUs NVIDIA.
- CPU: cualquier CPU Intel con soporte OpenVINO (generaciones recientes con AVX2/AVX-512 o AMX); tambien CPUs de Apple silicon.
- Cabe en hardware de consumo: si, en equipos con 8 GB de RAM o mas para la variante int4; 4 GB o mas para int8 en el caso de modelos de 2B con contexto corto.
- Opciones de despliegue: OpenVINO Runtime a traves de optimum-intel (`OVModelForCausalLM`); tambien es posible usar los cuantos GGUF del modelo base con llama.cpp u Ollama, aunque no forman parte de este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| MiniCPM5-2B-Pi-Arete-f04bd1bc-OpenVINO (este) | ~2B | no disponible | OpenVINO IR int8/int4 | other | Optimizado para Intel CPU/GPU/NPU |
| MiniCPM5-2B-Pi-Arete-f04bd1bc (base) | ~2B | no disponible | safetensors / GGUF | other | Modelo original sin comprimir |
| Alternativas de ~2B (p. ej. Qwen2.5-1.5B, Gemma-2-2B) | 1,5-2B | 32K-8K segun modelo | safetensors, GGUF | Apache-2.0 / Gemma license | No comparables en rendimiento por falta de benchmarks de este modelo |

La comparacion cuantitativa con alternativas no es posible con la informacion disponible: no hay benchmarks publicados para este artefacto ni datos de contexto o idiomas del modelo base.

## Limitaciones y advertencias

- La model card no detalla la licencia ("other"); es imprescindible revisar los terminos del modelo base antes de cualquier uso comercial.
- No se declaran idiomas soportados; el rendimiento en castellano es desconocido y podria ser limitado.
- No hay informacion sobre la longitud de contexto, lo que impide planificar casos de uso con documentos largos.
- La cuantizacion int4 con AWQ puede degradar la calidad respecto a los pesos originales en tareas sensibles (matematicas, codigo); conviene validar con el conjunto held-out incluido.
- Riesgo de alucinacion propio de un modelo de 2B parametros: no es adecuado para tareas que exijan alta fiabilidad factual sin verificacion.
- Sesgos: no documentados en la informacion disponible; cabe esperar los sesgos heredados de los datos de entrenamiento del modelo base.
- El autor del repositorio es un usuario individual, no el equipo oficial de MiniCPM; la trazabilidad y el mantenimiento no estan garantizados.
- El artefacto esta limitado al runtime OpenVINO; no es directamente utilizable en vLLM, TGI o llama.cpp sin reconvertir.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Lucasgitguy-co/MiniCPM5-2B-Pi-Arete-f04bd1bc-OpenVINO
- Modelo base: https://huggingface.co/Lucasgitguy-co/MiniCPM5-2B-Pi-Arete-f04bd1bc
- Herramienta de calibracion lvw-calibrate: https://github.com/Gitguy268/lvw-calibrate
