# adpretko/celerity-504m-8k-103b-ad0p2-ild

## Resumen

Celerity 504M 8K es un modelo de lenguaje experimental de 504 millones de parametros desarrollado por el usuario adpretko y publicado en Hugging Face. Se presenta como el resultado de un experimento de entrenamiento denominado `cp_504_msl8k_103b/ad_0.2_ild_cbcore2.6.0`, en el que se ha entrenado un transformer con una longitud maxima de secuencia de 8K tokens sobre un corpus de 103 000 millones de tokens.

El modelo se distribuye en formato bfloat16, empaquetado con codigo personalizado (`custom_code`) que exige cargarlo con `trust_remote_code=True`. El checkpoint final corresponde a `checkpoint_18608.mdl`, convertido a partir de una revision concreta del conversor (`0e3d5d375695293479df9d2a3717f05f71a345b4`).

Su relevancia es limitada a efectos practicos: el repositorio no incluye documentacion sobre capacidades, licencia, idiomas soportados ni resultados de evaluacion, y registra cero descargas y cero likes en el momento de la consulta. Debe considerarse un artefacto de investigacion reciente (publicado el 30 de diciembre de 2026), no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (según el nombre "celerity"; detalles internos no disponibles) |
| Parametros totales | 504 M |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8 192 tokens (indicado por "8k" y "msl8k") |
| Tipos de cuantizacion | bfloat16 (formato de publicacion); cuantizaciones adicionales no disponibles |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | pesos PyTorch convertidos a bfloat16 (repo de 1,0 GB); no se indica GGUF ni safetensors |
| Datos de entrenamiento | 103 000 millones de tokens (por el identificador "103b") |
| Revision del conversor | `0e3d5d375695293479df9d2a3717f05f71a345b4` |
| Checkpoint final | `checkpoint_18608.mdl` |

## Arquitectura y entrenamiento

La model card identifica el experimento como `cp_504_msl8k_103b/ad_0.2_ild_cbcore2.6.0`, lo que apunta a un transformer autoregresivo de 504 M de parametros entrenado con una longitud maxima de secuencia (`msl`) de 8K y un presupuesto de 103 000 millones de tokens. El sufijo `ad_0.2_ild` se describe como un ajuste de dropout: los valores de ILD denotan probabilidades maximas de dropout. No se especifica si el entrenamiento incluyo fases de RLHF, DPO u otra alineacion, ni la composicion del dataset.

La informacion disponible no detalla innovaciones arquitectonicas concretas (atencion lineal, decodificacion especulativa, mezclas de expertos o arquitecturas hibridas). El autor remite a `training_provenance.json` para obtener detalles del procedimiento, pero su contenido no se ha proporcionado. El modelo se publica en bfloat16 para inferencia y requiere ejecutar `model.eval()` antes de usarlo.

## Capacidades

- Generacion de texto autoregresiva: capacidad basica esperable en un modelo de lenguaje entrenado sobre 103 000 millones de tokens.
- Razonamiento, codigo y matematicas: no disponible (no hay evaluaciones ni descripcion).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Capacidades especiales (modo pensamiento, vision, audio): no disponible.
- Contexto extendido: ventana de hasta 8K tokens segun el identificador del modelo.

## Casos de uso

- Experimentacion academica en eficiencia de entrenamiento: el modelo sirve como referencia reproducible de un entrenamiento de 103 000 millones de tokens con ventana de 8K y 504 M de parametros, util para comparar curvas de perdida y coste computacional.
- Fine-tuning sobre dominio especifico en una unica GPU: con 504 M de parametros y pesos en bfloat16 (aproximadamente 1 GB), es viable ajustarlo con tecnicas como LoRA en GPUs de consumo para tareas acotadas de clasificacion o generacion.
- Generacion de texto en local para pruebas de prototipos: puede ejecutarse en estaciones de trabajo sin infraestructura de cluster, lo que facilita validar pipelines de inferencia con `trust_remote_code=True`.
- Estudio de robustez frente a dropout en entrenamiento: el ajuste `ad_0.2_ild` permite analizar el efecto de probabilidades maximas de dropout en la calidad final del modelo.
- Evaluacion de seguridad y sesgos por parte de terceros: al ser un modelo abierto sin filtros documentados, puede emplearse en estudios de sesgo linguistico, siempre que se respete la licencia (no disponible).
- Base para investigacion sobre ventanas de contexto de 8K en modelos pequenos: permite medir degradacion de perplejidad en funcion de la posicion del token dentro de los 8 192 tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: alrededor de 1 GB para los pesos (504 M de parametros), mas overhead de activaciones y cache KV para contexto de 8K; en la practica, entre 2 y 6 GB segun el framework y el tamano de lote.
- GPU recomendadas: cualquier GPU moderna con al menos 8 GB de VRAM es suficiente; no se requiere A100 ni H100.
- GPU de consumo: cabe holgadamente en RTX 3060 (12 GB), RTX 4060 Ti (16 GB) y RTX 4090 (24 GB).
- Opciones de despliegue: al requerir `trust_remote_code=True` y codigo personalizado de PyTorch, el despliegue directo con vLLM, TGI, llama.cpp u Ollama no esta garantizado; la ruta mas segura es PyTorch con `transformers` y `trust_remote_code=True`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Celerity 504M 8K (este modelo) | 504 M | 8 192 tokens | no disponible | no disponible | Hugging Face, repo de 1,0 GB |
| Otros modelos de ~500 M | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para establecer una comparativa fiable con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial permitido sin confirmacion del autor.
- Idiomas no declarados: se desconoce el soporte real de castellano u otros idiomas.
- Riesgo de alucinacion: inherente a un modelo de lenguaje de 504 M sin evaluaciones de fidelidad publicadas; la ventana de 8K no garantiza coherencia en contextos largos.
- Codigo personalizado: exige `trust_remote_code=True`, lo que implica ejecutar codigo del autor; se recomienda auditar los archivos del repositorio antes de cargarlo.
- Sin benchmarks ni evaluaciones de seguridad: no existen datos publicados sobre sesgos, toxicidad o rendimiento en tareas estandar.
- Estado experimental: identificador de experimento (`ad_0.2_ild`), checkpoint concreto (`checkpoint_18608.mdl`) y ausencia de descargas sugieren que no es un artefacto validado para produccion.
- Sin pipeline declarado ni formato GGUF: la integracion con herramientas de inferencia cuantizada no esta documentada.

## Enlaces

- Hugging Face: https://huggingface.co/adpretko/celerity-504m-8k-103b-ad0p2-ild
- Fichero de procedencia citado en la model card: `training_provenance.json` (en el repositorio; enlace directo no disponible)
- Revision del conversor: `0e3d5d375695293479df9d2a3717f05f71a345b4` (sin URL asociada en la informacion disponible)
- Otros enlaces (papers, blogs, repos, demos): no disponibles
