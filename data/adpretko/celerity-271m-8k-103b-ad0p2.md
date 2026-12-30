# adpretko/celerity-271m-8k-103b-ad0p2

## Resumen

Celerity 271M 8K es un punto de control experimental de la familia Celerity, publicado por el usuario adpretko en Hugging Face. Segun la model card, corresponde al experimento `cp_271_msl8k_103b/ad_0.2_cbcore2.6.0`, entrenado sobre un conjunto de datos de 103 000 millones de tokens con una longitud maxima de secuencia de 8K y un tamano de 271 millones de parametros. El checkpoint final es `checkpoint_13773.mdl`, convertido a bfloat16 para inferencia.

La relevancia de esta publicacion es limitada y de caracter tecnico: se trata de un artefacto de investigacion con 0 descargas y 0 likes en el momento de la consulta, sin model card detallada ni resultados de evaluacion. Su interes para desarrolladores reside en servir como referencia reproducible de un entrenamiento a escala de 103B tokens con un modelo pequeno, y no como un modelo listo para produccion.

No se dispone de informacion sobre la arquitectura interna, la licencia, los idiomas soportados ni el pipeline de inferencia. Toda la informacion verificable proviene de la model card y de los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (tag `celerity`, `custom_code`) |
| Parametros totales | 271 millones (segun el nombre del modelo) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens (segun el sufijo "8k" y el identificador `msl8k`) |
| Tipos de cuantizacion | No disponible; el checkpoint se distribuye convertido a bfloat16 |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Pesos PyTorch con `custom_code`; requiere `trust_remote_code=True` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura mas alla de las etiquetas `celerity` y `custom_code`, y de la referencia a un nucleo denominado `cbcore2.6.0` en el identificador del experimento. No hay informacion sobre si se trata de un transformer denso, un hibrido o una variante con atencion lineal, ni sobre el numero de capas, dimensiones de atencion o cabezas.

En cuanto al entrenamiento, el identificador indica un presupuesto de 103 000 millones de tokens (`103b`), una longitud maxima de secuencia de 8K (`msl8k`) y un entrenamiento realizado con "AD 0.2", presumiblemente una version de un framework interno del autor. La model card aclara que los valores ILD denotan probabilidades maximas de dropout. El checkpoint final es `checkpoint_13773.mdl`, lo que sugiere al menos 13 773 pasos o iteraciones. La conversion se realizo con la revision `0e3d5d375695293479df9d2a3717f05f71a345b4` y existe un archivo `training_provenance.json` en el repositorio con los detalles del proceso. No se menciona el uso de RLHF, DPO ni datos de preferencia.

## Capacidades

- Generacion de texto autoregresiva, por ser un modelo de lenguaje con ventana de 8192 tokens.
- No hay evidencia en la model card de soporte de tool calling, function calling ni uso como agente.
- No se declara soporte multilingue; los idiomas soportados figuran como no disponibles.
- No se declara soporte de vision, audio ni modo de razonamiento explicito.
- La unica capacidad documentada es la inferencia en bfloat16 cargando el modelo con `trust_remote_code=True` y llamando a `model.eval()`.

## Casos de uso

- Reproduccion de experimentos de escalado: el modelo permite repetir un entrenamiento de 271M parametros sobre 103B tokens y comparar curvas de perdida frente a otros experimentos del mismo autor.
- Evaluacion de la conversion a bfloat16: util para validar que el script de conversion y el `custom_code` producen pesos correctos antes de portar el modelo a otros formatos.
- Estudio de estrategias de dropout: la model card menciona valores ILD como probabilidades maximas de dropout, por lo que el checkpoint sirve para analizar el efecto de esas tasas en modelos pequenos.
- Banco de pruebas de infraestructura de inferencia: con 271M parametros y 8K de contexto, es un modelo asequible para probar servidores de inferencia, tokenizadores y pipelines de evaluacion.
- Experimentos academicos de contexto largo: la ventana de 8K en un modelo de este tamano permite estudiar el comportamiento en tareas de recuperacion dentro del contexto sin grandes requisitos de GPU.
- Base para fine-tuning exploratorio: al ser un modelo pequeno, puede ajustarse en una unica GPU consumer para tareas concretas, aunque sin garantias de calidad al no haber benchmarks publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 0,55 GB solo para pesos (271M parametros a 2 bytes), mas la memoria del contexto KV para 8192 tokens, que depende de la arquitectura no documentada.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente para los pesos; no se especifican GPU de referencia.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna, incluidas GTX 1060 6GB, RTX 3050, RTX 3060, RTX 4060 y superiores.
- Opciones de despliegue: al requerir `custom_code` y `trust_remote_code=True`, el despliegue con vLLM, TGI o llama.cpp no esta garantizado; la via documentada es PyTorch con `model.eval()`. La conversion a GGUF u otros formatos requeriria trabajo adicional no documentado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Celerity 271M 8K | 271M | 8192 | No disponible | Hugging Face, 0 descargas |
| Pythia 410M | 410M | 2048 | Apache 2.0 | Hugging Face, ampliamente usado |
| GPT-2 medium | 355M | 1024 | MIT | Hugging Face, referencia historica |
| SmolLM2 360M | 360M | 8192 | Apache 2.0 | Hugging Face, con benchmarks publicados |

La comparativa se limita a modelos de tamano similar de la familia de transformers pequenos. Celerity 271M destaca por su contexto de 8K frente a Pythia y GPT-2, pero carece de licencia declarada, benchmarks y soporte de ecosistema (no hay formatos GGUF ni integracion en librerias estandar). Los datos de Pythia, GPT-2 y SmolLM2 se citan como referencia general de la categoria; no provienen de la informacion proporcionada en esta busqueda.

## Limitaciones y advertencias

- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor.
- Ausencia total de benchmarks: no hay evidencia de calidad en generacion, codigo, matematicas ni multilingue.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo arbitrario del repositorio; debe revisarse el codigo antes de cargarlo en entornos de produccion.
- Model card minima: no se documentan sesgos, datos de entrenamiento, composicion del dataset ni filtros de seguridad.
- Riesgo de alucinacion desconocido y presumiblemente alto en un modelo de 271M parametros sin ajuste por preferencias documentado.
- Idiomas soportados no disponibles; no hay garantia de un buen rendimiento en castellano.
- Repositorio sin descargas ni likes y creado el 2026-12-30: es un artefacto recien publicado, sin validacion de la comunidad.
- El contexto de 8K es el maximo nominal; no hay datos sobre el rendimiento real en tareas de contexto largo.
- El archivo `training_provenance.json` se menciona en la model card pero no se ha verificado su contenido en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/adpretko/celerity-271m-8k-103b-ad0p2
