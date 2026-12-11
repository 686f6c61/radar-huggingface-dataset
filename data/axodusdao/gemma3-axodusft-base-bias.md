# AxodusDAO/gemma3-axodusFT-base-BIAS

## Resumen

gemma3-axodusFT-base-BIAS es un modelo derivado de la familia Gemma 3 de Google, publicado por el usuario AxodusDAO en Hugging Face. Se distribuye exclusivamente en formato GGUF, generado con la herramienta Unsloth, y esta etiquetado como modelo vision-lenguaje (VLM), lo que indica que conserva la torre de vision del Gemma 3 original junto con el modelo de lenguaje. El nombre sugiere un ajuste fino (fine-tuning) sobre la variante base, aunque el autor no documenta en la model card el procedimiento de entrenamiento ni el dataset utilizado.

El modelo cuenta con aproximadamente 3.880 millones de parametros, lo que lo situa en la categoria de 4B, coherente con la variante gemma-3-4b-it referenciada en los nombres de fichero. Al estar empaquetado en GGUF con cuantizacion Q4_K_M y F16 para el proyector multimodal, esta pensado para inferencia local con llama.cpp, sin necesidad de GPU de datacenter.

La relevancia de esta publicacion es limitada: se trata de un artefacto de la comunidad sin documentacion tecnica, sin licencia declarada, sin idiomas especificados y sin resultados de evaluacion. Resulta util unicamente como ejemplo de conversion a GGUF de un derivado de Gemma 3 con capacidad multimodal, pero no como modelo recomendado para produccion sin una evaluacion previa por parte del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (derivado de Gemma 3, con torre de vision y proyector mmproj) |
| Parametros totales | 3.880.263.168 (aproximadamente 3,88 mil millones) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M y F16 (proyector multimodal en F16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (ficheros `gemma-3-4b-it.F16-mmproj.gguf` y `gemma-3-4b-it.Q4_K_M.gguf`) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna mas alla de lo inferible del nombre y las etiquetas: se trata de un derivado de Gemma 3 en su variante de 4B parametros, con capacidad vision-lenguaje. Gemma 3, la familia de la que desciende, emplea una arquitectura transformer decoder-only con atencion local y global intercalada y una torre de vision basada en SigLIP para la entrada de imagenes, pero la model card no confirma que estas caracteristicas se mantengan intactas en este ajuste.

Tampoco se documenta el proceso de entrenamiento: no hay informacion sobre el numero de tokens utilizados en el ajuste fino, la composicion del dataset, si se emplearon tecnicas de RLHF o DPO, ni que significa el sufijo "BIAS" en el nombre del modelo. La unica informacion tecnica verificable es que la conversion a GGUF se realizo con Unsloth y que se conserva el proyector multimodal en F16, lo que permite el uso con `llama-mtmd-cli`.

## Capacidades

- Generacion de texto conversacional, heredada del modelo Gemma 3 base sobre el que se ajusto.
- Procesamiento de imagenes y texto combinados (vision-lenguaje), segun la etiqueta `vision-language-model` y la presencia del fichero mmproj.
- Inferencia local mediante llama.cpp, con soporte de plantilla de chat via `--jinja`.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingues: no disponible (idiomas no declarados).
- Capacidades especiales (modo thinking, audio): no disponible.

## Casos de uso

- Prototipado local de asistentes multimodales: el modelo puede cargarse con `llama-mtmd-cli` en una maquina de sobremesa para experimentar con preguntas sobre imagenes sin depender de APIs externas, gracias a su tamano de 4B y a la cuantizacion Q4_K_M.
- Evaluacion de derivados comunitarios de Gemma 3: util para investigadores que quieran comparar el comportamiento de un ajuste fino no documentado frente al Gemma 3 original en tareas de descripcion de imagenes.
- Pruebas de integracion con llama.cpp: sirve como banco de pruebas para validar pipelines de inferencia GGUF con proyector multimodal y plantilla Jinja en entornos de desarrollo.
- Educacion y demos: su reducido tamano permite ejecutarlo en portatiles con GPU consumer para talleres o demostraciones sobre modelos de vision-lenguaje.
- Analisis de documentos con imagenes en flujos offline: para entornos sin conectividad, se podria desplegar localmente y procesar capturas o escaneos, siempre que se valide antes la calidad del ajuste fino.
- Base para nuevos ajustes finos por la comunidad: al estar en GGUF y derivar de Gemma 3 4B, puede servir como punto de partida para experimentos de cuantizacion o de ajuste adicional, aunque la falta de licencia clara limita su uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,5-3 GB para la cuantizacion Q4_K_M (3,3 GB de repo completo incluyendo el proyector F16); en torno a 8 GB si se carga en F16.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM para Q4_K_M (GTX 1650, RTX 3050, RTX 4060); para F16 se recomienda una RTX 3060 de 12 GB o superior.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna de 6 GB o mas con la cuantizacion Q4_K_M.
- Opciones de despliegue: llama.cpp (`llama-cli` para texto, `llama-mtmd-cli` para multimodal), y por extension cualquier frontend compatible con GGUF como Ollama o LM Studio si aceptan el proyector mmproj.
- Latencia y throughput: no disponible (no se han publicado mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| gemma3-axodusFT-base-BIAS | 3,88B | no disponible | Si | no disponible | GGUF |
| Gemma 3 4B IT (Google) | 4B | 128K (segun documentacion de Google) | Si | Gemma Terms of Use | safetensors, GGUF |
| Qwen2.5-VL 3B | 3B | 32K (segun documentacion de Alibaba) | Si | Apache 2.0 | safetensors, GGUF |
| Llama 3.2 3B Instruct | 3B | 128K (segun documentacion de Meta) | No | Llama 3.2 Community License | safetensors, GGUF |

Nota: los datos de los modelos comparables provienen de su documentacion publica; los de este modelo no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Ausencia total de documentacion: no hay model card tecnica, ni descripcion del dataset de ajuste, ni explicacion del sufijo "BIAS", lo que impide evaluar que sesgos o comportamientos se han introducido deliberadamente.
- Licencia no declarada: no se puede confirmar si el uso comercial esta permitido; ademas, al derivar de Gemma 3, podria estar sujeto a los terminos de uso de Gemma, que el autor no menciona.
- Riesgo de alucinacion: sin benchmarks ni evaluacion, no hay evidencia sobre la fiabilidad de las respuestas, especialmente tras un ajuste fino no documentado.
- Idiomas no declarados: se desconoce si el ajuste fino ha degradado el soporte multilingue del Gemma 3 original.
- Contexto no especificado: se desconoce si se mantiene la ventana de contexto original o se ha reducido durante el ajuste.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso ni validacion por parte de la comunidad.
- Fecha de creacion futurista en los metadatos (2026-12-11): inconsistencia que sugiere posibles errores en la publicacion del repositorio.
- No apto para produccion sin evaluacion previa: al no haber datos de rendimiento ni de seguridad, su uso en entornos reales requiere una bateria de pruebas propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AxodusDAO/gemma3-axodusFT-base-BIAS
- Unsloth (herramienta de conversion a GGUF): https://github.com/unslothai/unsloth
- llama.cpp (runtime de inferencia): https://github.com/ggml-org/llama.cpp
