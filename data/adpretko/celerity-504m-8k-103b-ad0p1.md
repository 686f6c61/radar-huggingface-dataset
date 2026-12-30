# adpretko/celerity-504m-8k-103b-ad0p1

## Resumen

Celerity 504M 8K es un checkpoint experimental de un modelo de lenguaje de 504 millones de parametros, publicado por el usuario adpretko en Hugging Face. Se trata de un experimento de entrenamiento (`cp_504_msl8k_103b/ad_0.1_cbcore2.6.0`) asociado a un conjunto de datos corregido de 103.000 millones de tokens, segun indica la model card. El modelo emplea codigo personalizado (`custom_code`) y pesos convertidos a bfloat16 para su uso en inferencia, por lo que requiere el flag `trust_remote_code=True` al cargarse con PyTorch.

Por su nombre y la metadata disponible, la longitud de contexto objetivo seria de 8K tokens y el tamano de 504M parametros, siguiendo el esquema habitual de los entrenamientos tipo Chinchilla, donde un modelo de ~500M se entrena sobre ~100B tokens. La publicacion es reciente (30 de diciembre de 2026) y no cuenta apenas con traccion: cero descargas y cero likes. El interes practico reside en que se documenta un experimento reproducible sobre escalado de datos (103B tokens corregidos) y valores de dropout (AD 0.1), con artefactos de procedencia (`training_provenance.json`) y trazabilidad del conversor (`0e3d5d37...`).

La informacion disponible es muy escasa: no hay pipeline, licencia, idiomas definidos ni benchmarks publicados. Cualquier uso en produccion debe considerar que se trata de un experimento de investigacion sin garantias de calidad, licenciamiento claro ni soporte de la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (deducido del tipo de checkpoint; la model card no especifica detalles) |
| Parametros totales | 504M (segun achivo de pesos en repo de 1.0 GB y nombre del experimento) |
| Parametros activos | no disponible (no es MoE; no aplica) |
| Longitud de contexto | 8K tokens (indicado en el nombre del experimento, `msl8k`) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; no constan variantes GGUF/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`custom_code`) con pesos en bfloat16 |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna mas alla de categorizar el modelo como tipo PyTorch con codigo personalizado. Por el nombre del experimento (`cp_504_msl8k_103b`), se infiere un modelo denso de 504M parametros con maxima longitud de secuencia de 8K tokens (8.192), entrenado sobre un dataset de 103B tokens corregido (la mencion "corrected 103B dataset" del titulo). La configuracion de entrenamiento usa "AD 0.1" y genealogia `cbcore2.6.0`; los valores ILD denotan probabilidades maximas de dropout. No se especifican la composicion del dataset, el optimizador, el regimen de warmup ni si hubo fases de ajuste fino (SFT/RLHF/DPO).

La innovacion destacable es mas de trazabilidad y reproducibilidad que arquitectonica: se publica un `training_provenance.json` en el repo, se fija una revision concreta del conversor (`0e3d5d375695293479df9d2a3717f05f71a345b4`), se indica el checkpoint final (`checkpoint_18608.mdl`) y se documenta la conversion a bfloat16. Requiere `model.eval()` para inferencia correcta.

## Capacidades

- Generacion de texto autoregresiva (los detalles sobre calidad o dominio no constan en la informacion disponible).
- Contexto prolongado: segun el nombre del experimento, soporte hasta 8K tokens.
- Dependencia de codigo personalizado: no funciona con carga estandar de Transformers sin `trust_remote_code=True`.
- Razonamiento, codigo, matematicas, tool calling, agentes y capacities multilenguaje: no disponibles en la informacion proporcionada.
- No se documenta soporte de vision, audio ni modo thinking.

## Casos de uso

- Investigacion sobre escalado de datos: comparar la evolucion del modelo con dataset de 103B tokens frente a otros checpoints de la misma familia Celerity, usando los archivos de provenance para reproducir el entrenamiento. Adecuado por su documentacion de revisiones y checkpoint exacto.
- Experimentos academicos de eficiencia de modelos ~500M en contexto de 8K tokens: sirve como baseline de bajo coste para pruebas de atencion larga en un unico GPU consumer.
- Evaluacion de tecnicas de dropout/regularizacion: la configuracion AD 0.1 y los valores ILD documentados permiten repetir ablaciones controladas sobre la probabilidad maxima de dropout.
- Prototipado de pipelines de generacion de texto con contexto medio (hasta 8K) en entornos con restricciones de VRAM, por ejemplo en portatiles con GPU de 8-12 GB.
- Validacion de cadenas de conversion de pesos y scripts custom: util para ingenieros que desarrollan flujos de exportacion a bfloat16 u otros formatos.
- Estudio de reproducibilidad de checkpoints publicados: el repo fija la revision del convertidor y un archivo de provenance, ideal para auditorias de modelos de IA abiertos.
- Aplicaciones de produccion (atencion al cliente, generacion de codigo, tool calling): no recomendable con la informacion disponible, ya que no hay benchmarks, licencia ni garantias de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~1.0 GB en bfloat16 para los 504M parametros, mas memoria de activaciones y KV-cache. Para contexto de 8K, se estima del orden de 2-4 GB en total, dependiendo del tamano de lote y de la implementacion (no disponible cifra oficial).
- GPU recomendadas: cualquier GPU consumer reciente con al menos 8 GB de VRAM (RTX 3060 Ti, RTX 4060, RTX 4090) es suficiente para inferencia en precision bfloat16 o float16. GPUs de datacenter (A100, H100) son sobredimensionadas salvo para entrenamiento o evaluacion intensiva.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con >= 8 GB (en caso de cuantizar a 4 bits, podria bajar a ~1 GB total).
- Opciones de despliegue: no constan integraciones probadas con vLLM, llama.cpp, Ollama o TGI. Por el uso de `custom_code`, el despliegue mas directo es via `transformers` con `trust_remote_code=True` en PyTorch. Convertir a GGUF requeriria un proceso previo no documentado.
- Latencia y throughput: no disponible. Como referencia de orden de magnitud, modelos densos de ~500M en GPU consumer suelen superar el centenar de tokens/segundo en decoding con lotes pequenos, pero no se ha medido para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento publicado |
|---|---|---|---|---|---|
| Celerity 504M 8K | 504M | 8K (segun nombre) | No disponible | Hugging Face (repo pequeno, 0 descargas) | No disponible |
| Qwen2.5-0.5B | 494M | 32K | Apache 2.0 | Hugging Face, ampliamente usado | Publicado |
| SmolLM2-360M | 362M | 8K | Apache 2.0 | Hugging Face, ampliamente usado | Publicado |
| Gemma 2 2B | 2.6B | 8K | Gemma Terms of Use | Hugging Face | Publicado |

La comparativa es orientativa: de los modelos de referencia se conocen licencias y contexto, pero Celerity carece de esos datos, por lo que no puede considerarse equivalente para produccion.

## Limitaciones y advertencias

- Licencia no especificada: no se puede garantizar el uso comercial. En la practica, esto invalida su uso en productos hasta que el autor defina terminos.
- Sin benchmarks ni evaluaciones publicas: no hay evidencia objetiva de calidad, y el nombre "experiment" sugiere un estado temprano y no revisado.
- Requiere codigo personalizado (`trust_remote_code=True`): implica ejecutar codigo arbitrario del autor del repo; riesgo de seguridad y de rotura de API con futuras versiones de pytorch/transformers.
- Idioma: no se documenta que idiomas cubre el entrenamiento; es probable que el dataset este dominado por ingles u otro idioma no especificado, con riesgo de bajo rendimiento en castellano.
- Riesgo de alucinacion propio de un modelo de ~500M sin ajuste posterior documentado (no consta SFT/RLHF/DPO).
- Tamano del dataset (103B) frente a parametros (504M) es alto pero sin datos de calidad ni repeticion; puede sobrequantizar la composicion y presentar sesgos del dataset de origen, que no se detallan.
- Contexto de 8K inferido del nombre: no se ha validado experimentalmente; podria degradarse antes de llegar a esa longitud.
- Sin mantenimiento ni comunidad: 0 descargas y 0 likes, sin issues conocidos, lo que deja sin resibir validacion de terceros.
- Advertencia de uso: usar `model.eval()` es obligatorio para inferencia segun la model card; de lo contrario, el dropout puede degradar las salidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adpretko/celerity-504m-8k-103b-ad0p1
- Paper, blog, repositorios adicionales o demos: no disponible en la informacion proporcionada.
