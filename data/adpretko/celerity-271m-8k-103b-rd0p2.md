# adpretko/celerity-271m-8k-103b-rd0p2

## Resumen

Celerity 271M 8K es un modelo de lenguaje pequeno (271 millones de parametros) desarrollado por el usuario adpretko y publicado en Hugging Face el 30 de diciembre de 2026. Se trata de un checkpoint experimental resultado de un entrenamiento identificado como `cp_271_msl8k_103b/rd_0.2_cbcore2.6.0`, con una ventana de contexto que, segun el nombre del modelo, alcanza los 8K tokens y que fue entrenado sobre un corpus de 103 mil millones de tokens (103B).

El modelo pertenece a la familia "Celerity", una linea propia del autor que requiere codigo personalizado (`custom_code`) mediante `trust_remote_code=True` para cargarse en PyTorch. El peso final corresponde al checkpoint `checkpoint_13773.mdl`, convertido a bfloat16 para inferencia, con una revision de conversor `0e3d5d375695293479df9d2a3717f05f71a345b4`. El repositorio ocupa aproximadamente 0,5 GB.

Su relevancia es principalmente experimental: es un modelo de escala pequena con contexto relativamente amplio (8K) entrenado sobre un volumen de datos inusual para su tamano (ratio de ~380 tokens por parametro). No obstante, no se dispone de informacion publica sobre arquitectura interna, licencia, idiomas, rendimiento o benchmarks, por lo que debe tratarse como un artefacto de investigacion sin garantias de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (requiere `trust_remote_code`; codigo personalizado en PyTorch) |
| Parametros totales | 271 millones |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens (segun el nombre del modelo; no confirmado en la model card) |
| Tipos de cuantizacion | No disponible (checkpoint publicado en bfloat16) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Checkpoint `.mdl` convertido a bfloat16; repositorio de ~0,5 GB |
| Identificador de entrenamiento | `cp_271_msl8k_103b/rd_0.2_cbcore2.6.0` |
| Checkpoint final | `checkpoint_13773.mdl` |
| Revision del conversor | `0e3d5d375695293479df9d2a3717f05f71a345b4` |
| Modo de carga | `trust_remote_code=True`, `model.eval()` |

## Arquitectura y entrenamiento

No se ha publicado informacion detallada sobre la arquitectura interna en la model card. Los datos disponibles indican que el modelo pertenece a la familia Celerity, utiliza codigo personalizado (tag `custom_code`) y se distribuye como checkpoint `.mdl` convertido a bfloat16. El identificador de entrenamiento (`cp_271_msl8k_103b/rd_0.2_cbcore2.6.0`) sugiere: 271M de parametros, longitud maxima de secuencia de 8K, 103B de tokens de entrenamiento, y una variante identificada como `rd_0.2` con valores ILD que, segun la model card, "denotan probabilidades maximas de dropout".

La model card menciona explicitamente que el entrenamiento uso "RD 0.2" y que los valores ILD corresponden a probabilidades maximas de dropout. No se detalla la composicion del dataset de 103B de tokens, ni si hubo fases de RLHF, DPO o ajuste por instrucciones. El checkpoint final (`checkpoint_13773.mdl`) sugiere un entrenamiento de al menos unas decenas de miles de pasos, pero no se especifica el numero de pasos totales ni el tamano de batch.

Existe un archivo `training_provenance.json` en el repositorio que, segun la model card, contiene los detalles completos de procedencia del entrenamiento.

## Capacidades

- Generacion de texto autoregresiva (capacidad basica esperada en un modelo de lenguaje, aunque no se documenta explicitamente en la ficha).
- Contexto de hasta 8192 tokens (segun el nombre del modelo; no confirmado en la model card).
- No se documenta soporte de tool calling / function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documenta capacidades multilingues.
- No se documenta modo de razonamiento (thinking), vision, audio ni otras capacidades especiales.
- Carga condicionada a codigo personalizado (`trust_remote_code=True`) sobre PyTorch.

## Casos de uso

- Experimentacion academica con modelos pequenos de contexto extendido: investigadores que quieran estudiar el efecto de entrenar 271M de parametros sobre 103B de tokens con ventana de 8K pueden analizar el checkpoint, comparar curvas de perdida y evaluar estabilidad del entrenamiento a largo plazo.
- Estudio de procedencia de entrenamiento: el repositorio incluye `training_provenance.json`, lo que permite reconstruir configuracion de entrenamiento, dropout y revisiones del pipeline de conversion.
- Reproducibilidad de pipelines de conversion: el autor documenta la revision exacta del conversor (`0e3d5d375695293479df9d2a3717f05f71a345b4`), util para replicar la conversion a bfloat16.
- Pruebas de integracion con `trust_remote_code`: desarrolladores que evaluan la carga segura de modelos con codigo personalizado pueden usar este checkpoint como caso de estudio en entornos aislados.
- Evaluacion comparativa de modelos "mini" con contexto largo: al ser un modelo de 271M con 8K de ventana, puede servir como referencia en estudios sobre trade-offs entre tamano, contexto y volumen de datos.
- Base para fine-tuning experimental: el checkpoint en bfloat16 y el codigo personalizado permiten continuar entrenamiento o ajuste supervisado sobre tareas especificas en entornos de investigacion, siempre que el autor lo permita (licencia no especificada).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, ~0,54 GB solo para pesos (271M x 2 bytes), a lo que hay que anadir activaciones y cache KV. Con 8K de contexto, la cache KV puede oscilar entre 0,5 y 2 GB adicionales en funcion de la arquitectura (no disponible).
- GPU recomendadas: cualquier GPU consumer moderna con al menos 4 GB de VRAM (por ejemplo, GTX 1060 6GB, RTX 3060, RTX 4060, RTX 4090) deberia poder cargar el modelo en bfloat16 o float32; cabe en consumer GPU.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (el autor indica explicitamente este modo). No se documenta soporte en vLLM, llama.cpp, Ollama o TGI, y el formato `.mdl` convertido a bfloat16 no es directamente compatible con cuantizaciones GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Celerity 271M 8K | 271M | 8K (segun nombre) | No disponible | Hugging Face, `trust_remote_code` | Experimental, sin benchmarks |
| Pythia-410M | 410M | 2K | Apache 2.0 | Hugging Face, transformers nativo | Benchmarks publicados, amplia adopcion |
| GPT-2 small | 124M | 1K | MIT | Hugging Face, transformers nativo | Referencia historica |
| SmolLM-360M | 360M | 8K | Apache 2.0 | Hugging Face, transformers nativo | Entrenado sobre datos publicos, benchmarks disponibles |
| Qwen2.5-0.5B | 500M | 32K | Apache 2.0 | Hugging Face, transformers nativo | Multiidioma, tool calling documentado |

## Limitaciones y advertencias

- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Modelo experimental sin benchmarks publicados; no hay evidencia de calidad de generacion.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo arbitrario del autor al cargar el modelo. Es un riesgo de seguridad relevante en produccion.
- El checkpoint se distribuye en formato `.mdl` convertido y bfloat16, sin soporte documentado de cuantizaciones ligeras (GGUF, AWQ, GPTQ) que faciliten despliegue en CPU o GPU de baja gama.
- No se documentan idiomas soportados; no es seguro asumir buen rendimiento en castellano.
- No se documenta soporte de tool calling, razonamiento o agentes.
- Riesgo de alucinacion no medido; a 271M de parametros es esperable una calidad limitada en tareas factuales y de sentido comun.
- El nombre del modelo sugiere contexto de 8K, pero la model card no lo confirma explicitamente.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni de soporte activo del autor.
- El archivo `training_provenance.json` no se ha podido inspeccionar; su contenido real podria contradecir o ampliar los datos aqui recogidos.

## Enlaces

- Hugging Face: https://huggingface.co/adpretko/celerity-271m-8k-103b-rd0p2
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
