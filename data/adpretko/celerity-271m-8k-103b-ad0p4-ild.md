# adpretko/celerity-271m-8k-103b-ad0p4-ild

## Resumen

Celerity 271M 8K es un modelo de lenguaje de tipo transformer de 271 millones de parametros, publicado por el usuario adpretko en Hugging Face. El identificador del repositorio (`celerity-271m-8k-103b-ad0p4-ild`) indica un contexto de 8K, un entrenamiento sobre un dataset de 103B de tokens y una configuracion experimental de entrenamiento con dropout (AD 0.4_ild). El checkpoint publicado corresponde a la iteracion `checkpoint_13773.mdl`, convertido a bfloat16 para inferencia.

El modelo es relevante como objeto de investigacion: se trata de un experimento de un autor individual, con 0 descargas y 0 likes en el momento de la consulta, orientado a validar configuraciones de entrenamiento a escala de 271M y 103B tokens. La model card es minima y no documenta arquitectura interna detallada, composicion del dataset ni proceso de alineacion (RLHF/DPO).

A efectos practicos, es un modelo pequeno (0,5 GB de repo) que puede ejecutarse en una unica GPU de consumo, pero la ausencia de licencia, de evals publicados y de documentacion de datos lo hace inadecuado para produccion sin una validacion propia exhaustiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (tag `custom_code`, requiere `trust_remote_code=True`) |
| Parametros totales | 271M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8K (segun identificador del modelo; no confirmado en la model card) |
| Tipos de cuantizacion | bfloat16 es el formato publicado; no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Pesos PyTorch (`checkpoint_13773.mdl`, convertido a bfloat16); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura es un transformer con implementacion personalizada: el repositorio incluye codigo propio (`custom_code`, `pytorch`, tag `celerity`) que exige cargar el modelo con `trust_remote_code=True` y llamar a `model.eval()` antes de inferir. El autor no detalla numero de capas, dimension de embeddings, cabezas de atencion ni si emplea atencion estandar o alguna variante.

El entrenamiento se describe con el codigo `cp_271_msl8k_103b/ad_0.4_ild_cbcore2.6.0`, donde `msl8k` sugiere longitud de secuencia maxima de 8192 tokens y `103b` sugiere 103 mil millones de tokens procesados. Las siglas `AD 0.4_ild` corresponden a una configuracion experimental de dropout ("ILD values denote maximum dropout probabilities"), sin mas explicacion. El checkpoint final es `checkpoint_13773.mdl`, convertido a bfloat16 con la revision de conversor `0e3d5d375695293479df9d2a3717f05f71a345b4`. No se documenta composicion del dataset, filtrado, ni uso de RLHF, DPO o instruction tuning. El archivo `training_provenance.json` del repositorio, citado en la model card, es la referencia indicada por el autor para ampliar detalles.

## Capacidades

- Generacion de texto autoregresiva basica.
- Modelado de lenguaje a 8K tokens de contexto (segun la nomenclatura del identificador).
- Capacidad de completar texto y tareas de modelado linguistico generico como resultado del entrenamiento sobre 103B tokens.
- No se documenta soporte de tool calling o function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue ni idiomas cubiertos.
- No se documenta vision, audio, modo de razonamiento ni etiquetas think.
- No se documenta instruction following, chat template ni modo conversacional.

## Casos de uso

- Experimentacion en investigacion de escalado: el modelo sirve para reproducir configuraciones de entrenamiento a 271M y 103B tokens comprobando el efecto de parametros como `AD 0.4_ild` sobre la perdida y la calidad del texto generado.
- Base para fine-tuning academico: con 271M parametros y casillas bfloat16 de 0,5 GB, es viable ajustarlo en una sola GPU de 16-24 GB para tareas especificas de dominio, siempre que se asuma la falta de licencia.
- Evaluacion comparativa de tokenizadores y checkpoints: el repo incluye el `training_provenance.json` y una revision de conversor concreta, lo que permite auditar la cadena de entrenamiento y contrastar checkpoints intermedios.
- Pruebas de infraestructura de inferencia: es util como modelo "canario" para validar pipelines de carga con `trust_remote_code=True`, envio de tensores en bfloat16 y verificacion de `model.eval()` antes de desplegar modelos mayores.
- Generacion de texto de larga extension en un entorno local: con 8K de contexto puede probarse prosecution documental, aunque la falta de instruction tuning limita la calidad practica.
- Estudio de riesgos y sesgos en modelos preentrenados pequenos: analizar la distribucion de salidas y el comportamiento ante prompts sensibles para calibracion posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye evaluaciones de MMLU, HumanEval, GSM8K, perplexity ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 0,54 GB solo para pesos (271M x 2 bytes), mas activaciones y cache KV; orientativamente 2-4 GB en total con 8K de contexto.
- GPU recomendadas: cualquier GPU moderna con al menos 4 GB de VRAM; adecuada para modelos consumer como RTX 3060 12 GB, RTX 4070, RTX 4090, y tambien para GPU de datacenter (A100, H100) donde ocupara una fraccion minima.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer con 4 GB o mas; tambien cabe en CPU con cuantizacion en int8 o int4, aunque no hay ficheros GGUF publicados.
- Opciones de despliegue: PyTorch nativo (requerido `trust_remote_code=True` y `model.eval()`); vLLM, TGI, llama.cpp y Ollama no estan documentados para este modelo y la dependencia de `custom_code` complica su integracion sin trabajo adicional.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Celerity 271M 8K | 271M | 8K (indicado en ID) | No disponible | No disponible | Hugging Face, 0 descargas |
| SmolLM-360M (Hugging Face) | 360M | 8K | Evals publicados | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B | 494M | 32K | Evals publicados | Apache 2.0 | Hugging Face |
| GPT-2 124M/355M | 124M/355M | 1K | Evals publicados | MIT (pesos) | Hugging Face |

Los datos de los modelos comparados provienen de conocimiento general y no de la busqueda en curso, por lo que deben verificarse antes de citarse. No hay benchmarks del modelo analizado que permitan comparacion numerica.

## Limitaciones y advertencias

- Licencia no especificada: sin licencia explicita no se puede asumir uso comercial; en la practica su uso en produccion queda bloqueado hasta que el autor la declare.
- Sin datos de idiomas ni composicion del dataset: no se puede evaluar cobertura multilingue ni sesgos derivados de la mezcla de entrenamiento.
- Riesgo de alucinacion alto y sin mitigacion documentada: al no haber instruction tuning ni RLHF, las respuestas no estan alineadas con instrucciones de usuario.
- Dependencia de `trust_remote_code=True`: carga codigo arbitrario del repositorio, lo que implica revision de seguridad antes de ejecutarlo.
- Formato `checkpoint_13773.mdl` con conversor de revision especifica: la reproducibilidad depende de conservar codigo y revision exactos.
- Contexto de 8K no verificado experimentalmente: la cifra proviene del identificador y podria no corresponder a la longitud efectiva de entrenamiento.
- Modelo de 271M con 103B tokens: es una configuracion de investigacion, no un producto; no hay garantias de estabilidad para uso continuado.
- No se documentan medidas de seguridad, filtros ni evaluaciones de contenido dañino.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/adpretko/celerity-271m-8k-103b-ad0p4-ild
- Archivo de procedencia de entrenamiento citado en la model card: `training_provenance.json` dentro del mismo repositorio.
- Paper, blog, repositorio de codigo o demo adicionales: no disponibles en la informacion proporcionada.
