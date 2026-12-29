# c4tdr0ut/Llama-3.3-8B-Instruct-heretic-2

## Resumen

Llama-3.3-8B-Instruct-heretic-2 es una variante "decensored" (abliterada) del modelo allura-forge/Llama-3.3-8B-Instruct, publicada por el usuario c4tdr0ut. El modelo base es una reconstruccion de un Llama 3.3 8B Instruct obtenido a traves de la API de Llama de Meta y redistribuido en formato Hugging Face; sobre el se ha aplicado una ablacion de rango arbitrario (Arbitrary-Rank Ablation, ARA) con la herramienta Heretic v2.1.0 para eliminar los comportamientos de rechazo (refusals).

La modificacion reduce los rechazos de 94/100 en el modelo original a 2/100 en esta version, con una divergencia KL de 0,0544 respecto al original. El proceso es reproducible: el repositorio incluye un directorio `reproduce` con los parametros exactos de la ablacion. El modelo conserva la arquitectura y el tamano del Llama 3.3 8B Instruct (8.030.261.248 parametros) y se distribuye bajo la licencia Llama 3.3 Community License.

Es relevante para desarrolladores e investigadores que necesitan un modelo Llama 8B con menos restricciones de rechazo para tareas de evaluacion de robustez, red teaming o generacion de contenido sin filtros, aunque con las advertencias legales y de seguridad que implica una version abliterada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Llama 3.3, densa) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base se describe con configuracion de 8k; existe una variante con RoPE de 70B para 128k) |
| Tipos de cuantizacion | no disponible (repositorio en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.3 (Llama 3.3 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura densa de la familia Llama 3.3 de Meta, con 8.030.261.248 parametros. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO en el modelo base; la model card no detalla esos datos.

La innovacion tecnica destacable es la ablacion de rango arbitrario (ARA) aplicada con Heretic v2.1.0 sobre las capas 1 a 17. Los parametros reportados son: `start_layer_index` = 1, `end_layer_index` = 17, `preserve_good_behavior_weight` = 0.8126, `steer_bad_behavior_weight` = 0.0001, `overcorrect_relative_weight` = 0.9829 y `neighbor_count` = 8. El proceso es reproducible y el repositorio incluye instrucciones en `reproduce/README.md`. La model card tambien menciona que el modelo base proviene de un finetune descargado de la API de Llama de Meta, del que se sustrajo el adaptador para recuperar los pesos originales.

## Capacidades

- Generacion de texto en ingles y otros idiomas (idiomas no especificados en la informacion disponible).
- Razonamiento e instrucciones complejas, heredadas del modelo base Llama 3.3 8B Instruct.
- Generacion de codigo y matematicas (capacidades tipicas de la familia Llama Instruct; sin datos especificos en la model card).
- Comportamiento de rechazo reducido: 2/100 rechazos frente a 94/100 del original, segun la evaluacion del autor.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Evaluacion de robustez y red teaming: el modelo permite estudiar como responde un Llama 8B sin mecanismos de rechazo, util para medir sesgos, jailbreaks y comportamientos no deseados en entornos controlados.
- Investigacion sobre ablacion de comportamientos: gracias a los parametros ARA reproducibles, sirve como caso de estudio para comparar tecnicas de decensoring frente al modelo original.
- Generacion de contenido creativo sin filtros: escritura de ficcion, dialogos o guiones donde los rechazos del modelo Instruct estandar interrumpen el flujo creativo.
- Analisis de seguridad de modelos: comparar las respuestas de esta variante con las del Llama 3.3 8B Instruct original para identificar que comportamientos se eliminan con la ablacion.
- Desarrollo de pipelines de evaluacion automatica: al reducir los rechazos, el modelo responde a un mayor porcentaje de prompts en baterias de evaluacion, lo que reduce los casos no validos.
- Experimentacion con tecnicas de alineacion: util como linea base para investigar el equilibrio entre utilidad y seguridad en modelos de 8B parametros.
- Despliegue en entornos de investigacion con GPU consumer: al ser un modelo de 8B, puede ejecutarse en GPUs de gama alta para pruebas locales (siempre que se cumpla la licencia Llama 3.3).

## Benchmarks y rendimiento

| Metrica | Este modelo | Modelo original (allura-forge/Llama-3.3-8B-Instruct) |
|---|---|---|
| Rechazos (Refusals) | 2/100 | 94/100 |
| Divergencia KL | 0.0544 | 0 (por definicion) |

La model card del modelo base incluye ademas los siguientes resultados, medidos en OpenBench con temperatura 1.0:

| Benchmark | Llama 3.1 8B Instruct | Llama 3.3 8B Instruct (descargado de Facebook) | Llama 3.3 8B Instruct con RoPE de 70B para 128k |
|---|---|---|---|
| IFEval (1 epoch, media de strict/loose) | 78.2 | 81.95 | 84.775 |
| GPQA Diamond (3 epochs) | 29.3 | 37.0 | 37.5 |

No se han publicado resultados de benchmarks especificos para esta variante abliterada mas alla de los rechazos y la divergencia KL.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 16 GB para los pesos (8.030.261.248 parametros), mas memoria para el contexto y el KV cache.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 8-9 GB; en 4 bits: aproximadamente 5-6 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: A100 40GB, H100, L40S para produccion; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia en FP16.
- Cabe en GPU consumer: si, en GPUs con 16 GB o mas en FP16 (RTX 4090, RTX 3090, RTX 4080) y en GPUs de 8-12 GB con cuantizacion de 4-8 bits.
- Opciones de despliegue: al estar en formato safetensors, es compatible con vLLM, TGI, llama.cpp (tras conversion a GGUF), Ollama y Transformers. No se han publicado configuraciones especificas del autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| c4tdr0ut/Llama-3.3-8B-Instruct-heretic-2 | 8.030.261.248 | no disponible (base con 8k; variante 128k) | 2/100 | Llama 3.3 Community License | Hugging Face (0 descargas, 0 likes) |
| allura-forge/Llama-3.3-8B-Instruct | 8.030.261.248 | no disponible | 94/100 | Llama 3.3 Community License | Hugging Face |
| shb777/Llama-3.3-8B-Instruct | 8.030.261.248 | 128k (RoPE de 70B) | no disponible | Llama 3.3 Community License | Hugging Face |
| Llama 3.1 8B Instruct | 8.030.261.248 | 128k | no disponible | Llama 3.1 Community License | Hugging Face / Meta |

La comparativa se limita a variantes de la misma familia Llama 8B, ya que no se dispone de datos de modelos abliterados equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: al eliminar los mecanismos de rechazo, el modelo puede generar contenido sesgado, ofensivo o inseguro que el Llama 3.3 8B Instruct original rechazaria.
- Riesgo de alucinacion: no hay datos especificos; la ablacion puede afectar a la calibracion del modelo en dominios sensibles.
- Limitaciones de contexto: la model card del modelo base indica que la version descargada de la API tiene configuracion de contexto de 8k, no 128k; no se especifica la configuracion de contexto de esta variante.
- Restricciones de licencia: se distribuye bajo la Llama 3.3 Community License, que impone restricciones de uso (incluida la politica de uso aceptable de Llama). El autor argumenta que la redistribucion es legal segun los terminos de la API de Llama de diciembre de 2025, pero esta interpretacion no ha sido validada por Meta.
- Caveat de procedencia: el modelo base proviene de una reconstruccion no oficial de un Llama 3.3 8B obtenido mediante la API de Meta; la model card del base reconoce artefactos que sugieren que el modelo original pudo ser Llama 3 8B Instruct, lo que introduce incertidumbre sobre la identidad exacta de los pesos.
- Uso en produccion: no se recomienda su despliegue en aplicaciones orientadas al usuario sin filtros adicionales, dado el bajo numero de rechazos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/c4tdr0ut/Llama-3.3-8B-Instruct-heretic-2
- Modelo base: https://huggingface.co/allura-forge/Llama-3.3-8B-Instruct
- Variante con contexto 128k: https://huggingface.co/shb777/Llama-3.3-8B-Instruct
- Heretic: https://heretic-project.org
- Terminos de la API de Llama (archivo): https://archive.is/y7KSR
- API de Llama de Meta: https://llama.developer.meta.com
- Reproducibilidad: directorio `reproduce/README.md` dentro del repositorio de Hugging Face.
