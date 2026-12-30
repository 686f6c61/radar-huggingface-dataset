# adpretko/celerity-1810m-8k-103b-ad0p0

## Resumen

Celerity 1810M 8K es un checkpoint de investigacion publicado por el usuario adpretko en Hugging Face, correspondiente al experimento identificado como `cp_1810_msl8k_103b/ad_0.0_cbcore2.6.0`. Por la nomenclatura del repositorio, se trata de un modelo de aproximadamente 1.810 millones de parametros entrenado con una longitud maxima de secuencia de 8K tokens sobre un corpus de 103B tokens, y convertido a bfloat16 para inferencia desde el checkpoint final `checkpoint_32498.mdl`.

El modelo emplea una arquitectura propietaria denominada "celerity", distribuida con `custom_code`, por lo que requiere cargarse con `trust_remote_code=True`. No se trata de un transformer estandar al uso, sino de una implementacion que depende del codigo del propio repositorio. La model card apenas documenta detalles de arquitectura, datos de entrenamiento o evaluacion, y el repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

Su relevancia es estrictamente experimental: sirve como referencia reproducible de un pipeline de entrenamiento propio (el autor incluye un `training_provenance.json` con los detalles). Dado que no hay licencia declarada, ni benchmarks, ni idiomas documentados, no es apto para uso en produccion sin una evaluacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Celerity (implementacion propietaria, requiere `trust_remote_code=True`), tipo transformer no confirmado |
| Parametros totales | ~1.810 millones (inferido del identificador "1810m"; no confirmado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | 8192 tokens (inferido del sufijo "8k" y de `msl8k` en el identificador del experimento) |
| Tipos de cuantizacion | no disponible; los pesos publicados estan en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | pesos PyTorch personalizados (`checkpoint_32498.mdl` convertido a bfloat16); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de Celerity. Los metadatos indican codigo personalizado (`custom_code`), lo que implica que la definicion del modelo viaja en el propio repositorio y debe ejecutarse con `trust_remote_code=True`. El experimento se denomina `cp_1810_msl8k_103b/ad_0.0_cbcore2.6.0`, de donde se deduce un tamano de unos 1.810M de parametros, una longitud maxima de secuencia de 8K y un presupuesto de entrenamiento de 103B tokens. No se especifica si el backbone es un transformer denso, un MoE o una variante hibrida.

En cuanto al entrenamiento, la model card menciona que se uso "AD 0.0" y que los valores ILD denotan probabilidades maximas de dropout, pero no aclara que significan esas siglas ni el esquema completo de regularizacion. El checkpoint final es `checkpoint_32498.mdl`, convertido a bfloat16 para inferencia con la revision de conversor `0e3d5d375695293479df9d2a3717f05f71a345b4`. No hay informacion sobre composicion del dataset, uso de RLHF o DPO, ni innovaciones tecnicas de decodificacion (decodificacion especulativa, atencion lineal, etc.). Los detalles de procedencia remiten a `training_provenance.json`, que no se ha podido inspeccionar.

## Capacidades

- Generacion de texto autoregresiva en bfloat16, con longitud de contexto de hasta 8192 tokens segun el identificador del experimento.
- No hay evidencia documentada de capacidades de razonamiento, codigo, matematicas o vision.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- Capacidades multilingues: no disponibles; el autor no declara idiomas.
- No se documenta modo de razonamiento (etiquetas think), vision, audio ni otras modalidades.
- El unico modo de uso documentado es inferencia con `model.eval()` y `trust_remote_code=True`.

## Casos de uso

- Evaluacion de arquitecturas de investigacion: el modelo permite reproducir el experimento `cp_1810_msl8k_103b` y comparar curvas de entrenamiento con checkpoints propios, ya que se publica el checkpoint final y la procedencia.
- Pruebas de pipelines de carga con codigo personalizado: util para validar infraestructura de inferencia que deba soportar `trust_remote_code=True` y pesos en bfloat16 antes de adoptar modelos propietarios en produccion.
- Experimentos de ajuste fino (fine-tuning) a escala media: con ~1.810M de parametros y 3,6 GB de repositorio, cabe en una GPU consumer para LoRA o full fine-tuning de bajo rango sobre tareas especificas del laboratorio.
- Baseline interno para comparativas de modelos de ~2B: sirve como punto de referencia controlado frente a modelos abiertos de tamano similar en evaluaciones propias, siempre que se ejecuten los mismos prompts y metricas.
- Investigacion sobre dinamica de entrenamiento: los valores ILD de dropout maximo y el parametro AD permiten estudiar el efecto de la regularizacion en un modelo de este tamano con 8K de contexto.
- Generacion de texto de dominio acotado en entorno de laboratorio: util para prototipos internos donde no se exija licencia comercial ni evaluacion de sesgos, siempre que se asuma el riesgo de alucinacion sin medir.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 3,6 GB solo para pesos (1.810M de parametros x 2 bytes), mas memoria para cache KV a 8192 tokens, que depende del numero de capas y cabezas (no documentado).
- GPU recomendadas: no disponible. Por tamano, cualquier GPU con 8 GB o mas de VRAM es candidata; se recomienda validar en RTX 4090, A100 o H100 si se necesita throughput alto, pero no hay datos del autor.
- Compatibilidad con GPU consumer: previsiblemente si, en tarjetas con 8-12 GB de VRAM, sujeto a que el codigo personalizado no imponga kernels o dependencias adicionales.
- Opciones de despliegue: al no haber pesos en GGUF ni safetensors estandar, llama.cpp y Ollama no son aplicables sin conversion previa. vLLM y TGI tampoco estan garantizados con `custom_code`. La via segura es PyTorch con `AutoModel` y `trust_remote_code=True`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Celerity 1810M 8K | ~1.810M | 8192 (inferido) | no disponible | Hugging Face, codigo personalizado | 0 descargas, 0 likes; sin benchmarks |
| Alternativas de ~2B | no disponible | no disponible | no disponible | no disponible | No se ha proporcionado informacion de modelos comparables |

No hay datos suficientes para una comparativa cuantitativa con otros modelos de la misma categoria.

## Limitaciones y advertencias

- Ausencia total de licencia declarada: no se puede asumir uso comercial ni redistribucion.
- Sin benchmarks publicados: el rendimiento real en tareas estandar (MMLU, HumanEval, GSM8K) es desconocido; cualquier afirmacion de calidad seria especulativa.
- Riesgo de alucinacion no evaluado: un modelo de ~1.810M de parametros entrenado con 103B tokens, sin ajuste por RLHF documentado, es propenso a generar contenido factualmente incorrecto.
- Idiomas no declarados: no hay garantia de cobertura multilingue ni de calidad en castellano.
- El identificador del repositorio no aporta datos inequivocos sobre parametros y contexto; tanto "1810m" como "8k" son inferencias de la nomenclatura, no especificaciones verificadas.
- Dependencia de `trust_remote_code=True`: la ejecucion implica codigo arbitrario del autor; debe revisarse antes de cargar en entornos compartidos.
- Formato de pesos propietario (`.mdl` convertido): no es directamente compatible con servidores de inferencia estandar; requiere conversion o soporte especifico.
- Repositorio con 0 descargas y 0 likes: senal de que el modelo no ha sido validado por la comunidad.
- La model card omite la composicion del dataset y posibles filtros de contenido: no se puede evaluar el riesgo de sesgos ni de memorizacion de datos de entrenamiento.
- Uso recomendado solo en investigacion; no apto para produccion sin evaluacion independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/adpretko/celerity-1810m-8k-103b-ad0p0
- No se han encontrado en la informacion disponible otros enlaces (papers, blogs, repositorios o demos) asociados al modelo.
