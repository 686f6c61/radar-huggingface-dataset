# adpretko/celerity-504m-8k-103b-ad0p0

## Resumen

Celerity 504M 8K es un modelo de lenguaje de tipo transformer (~504 millones de parametros, que se deduce del propio nombre del repo) publicado por el usuario **adpretko** en Hugging Face. El identificador `celerity-504m-8k-103b-ad0p0` sugiere una ventana de contexto de 8K tokens y un entrenamiento sobre aproximadamente 103.000 millones de tokens; se trata de un experimento interno (`cp_504_msl8k_103b`) con un ajuste denotado como "AD 0.0". El modelo se distribuye en bfloat16 ya convertido para inferencia mediante un script de conversion (revision `0e3d5d375695293479df9d2a3717f05f71a345b4`), y requiere cargarlo con `trust_remote_code=True`.

No es un lanzamiento de una organizacion conocida, sino un checkpoint de investigacion aislado: no tiene pipeline declarado, ni licencia, ni idiomas definidos, ni descargas ni "likes" en el momento de la ficha. Su relevancia es por tanto acotada, limitada a quien quiera reproducir o inspeccionar un modelo base pequeno entrenado desde cero con un presupuesto de datos de escala media.

La model card es extremadamente breve y no documenta capacitaciones especificas mas alla de la propia inferencia. Cualquier uso en produccion deberia tratarse como no validado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla variante; codigo propio con `custom_code`) |
| Parametros totales | ~504M (segun el nombre del repositorio; no confirmado en la model card) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 8K tokens (segun el nombre del repositorio; no confirmado en la model card) |
| Tipos de cuantizacion | No disponible (checkpoint distribuido en bfloat16) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Checkpoint convertido a bfloat16 (`checkpoint_18608.mdl`, con script de conversion identificado) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna. Los metadatos indican que es un modelo de tipo transformer compatible con PyTorch y con codigo personalizado (`custom_code`), lo que implica que la carga requiere `trust_remote_code=True` y ejecutar codigo del propio repositorio. El experimento se identifica como `cp_504_msl8k_103b/ad_0.0_cbcore2.6.0`, lo que apunta a un preentrenamiento sobre ~103B tokens con una secuencia maxima de 8K. El dato "AD 0.0" se menciona literalmente en la card sin explicar su significado ("Training used AD 0.0").

Se indica que los valores ILD representan probabilidades maximas de dropout, sin especificar en que capas ni en que regimen. El checkpoint final es `checkpoint_18608.mdl`, convertido a bfloat16 para inferencia con revision de conversion `0e3d5d375695293479df9d2a3717f05f71a345b4`. No se documenta la composicion del dataset, si hubo RLHF/DPO o si se aplico alguna tecnica de optimizacion (p. ej. decodificacion especulativa). Se remite a un archivo `training_provenance.json` del repositorio para obtener detalles.

## Capacidades

- Generacion de texto autoregresiva (capacidad base esperada en un modelo de lenguaje preentrenado, no verificada en la card).
- Razonamiento y matematicas: no disponible.
- Generacion de codigo: no disponible.
- Tool calling / function calling: no disponible.
- Soporte para agentes y razonamiento multi-paso: no disponible.
- Multilingue: no disponible.
- Capacidades especiales (modo "pensamiento", vision, audio): no se documenta ninguna.

## Casos de uso

- Evaluacion comparativa de presupuestos de entrenamiento: el modelo puede servir como punto de referencia para medir el efecto de entrenar ~504M de parametros sobre ~103B tokens y comparar la perdida frente a modelos de igual tamano entrenados con mas o menos datos. Su valor principal es como objeto de analisis, no como componente de producto.
- Investigacion de la configuracion "cbcore2.6.0" y del ajuste de dropout (ILD): permite reproducir experimentos controlados sobre regularizacion dentro de una familia de entrenamiento.
- Aprendizaje y docencia sobre carga de modelos con codigo personalizado: resulta util para demostrar el flujo `AutoModel.from_pretrained(..., trust_remote_code=True)` seguido de `model.eval()` antes de la inferencia.
- Base para ajuste fino ligero (LoRA/QLoRA) en tareas especificas de dominio, si un equipo quiere partir de un modelo sin licencia restrictiva declarada (ver la advertencia sobre licencia no disponible).
- Generacion de texto en desarrollo local para pruebas de infraestructura: al ser un modelo de ~504M de parametros, se puede desplegar en hardware modesto y usar como "modelo de humo" para validar pipelines antes de pasar a modelos mayores.
- Estudio de la estabilidad de checkpoints de investigacion y de la conversion de pesos a bfloat16: la referencia al script de conversion concreto facilita auditar la reproducibilidad del proceso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~504M de parametros en bfloat16 (~1 GB de pesos) y considerando el repo de 1,0 GB, un presupuesto de 2-3 GB de VRAM (o RAM) cubre pesos y clave/valor para contextos modestos; a 8K de contexto la memoria de atencion anade una cantidad acotada, pero no hay datos medidos.
- GPU recomendadas: cualquier GPU consumer con >=4 GB (p. ej. RTX 3050, RTX 4060) deberia ser suficiente; para mayor rendimiento, RTX 4090 o A100/H100, aunque el modelo es lo bastante pequeno como para estar limitado por latencia de kernel mas que por capacidad.
- Cabe en GPU consumer: si, previsiblemente, en la mayoria de GPUs modernas de gama media; tambien en CPU con cuantizacion adicional.
- Opciones de despliegue: PyTorch con `transformers` y `trust_remote_code=True` (formato nativo, sin GGUF disponible); para vLLM, llama.cpp u Ollama seria necesaria una conversion adicional, y no hay garantia de que la arquitectura personalizada este soportada por esas herramientas.
- Latencia y throughput estimados: no disponible (no se han publicado mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Celerity 504M 8K | ~504M | 8K | No disponible | HF Hub, con codigo propio |
| Qwen2.5-0.5B | ~494M | 32K | Apache 2.0 (segun su publicacion) | HF Hub, ampliamente desplegado |
| SmolLM2-360M | ~360M | 8K | Apache 2.0 (segun su publicacion) | HF Hub, optimizado para dispositivos |
| MobileLLM-500M | ~500M | 2K-4K | Segun publicacion | HF Hub |

Los modelos de la tabla se citan solo como referencias de categoria; sus datos provienen de la informacion publica habitual y conviene verificarlos en sus propias tarjetas. Celerity no ofrece, a fecha de esta ficha, informacion comparable en benchmarks, idiomas, licencia ni rigor de model card frente a esos modelos, por lo que no es posible hacer una comparativa cuantitativa de rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al no existir documentacion sobre el dataset de entrenamiento no se puede evaluar la composicion, la toxicidad ni los sesgos.
- Riesgo de alucinacion: no evaluado; un modelo sin benchmarks publicados ni documentacion de instrucciones tiene riesgo alto de generar contenido incorrecto o incoherente.
- Limitaciones de contexto e idioma: el contexto efectivo de 8K solo se deduce del nombre del repo; los idiomas soportados no se declaran, y entrenar con ~103B tokens en un modelo de 504M no garantiza buen rendimiento en castellano.
- Restricciones de licencia: no hay licencia declarada. En ausencia de licencia explicita, el uso comercial no puede asumirse: debe consultarse con el autor antes de cualquier despliegue.
- Codigo personalizado: el repositorio exige `trust_remote_code=True`, lo que implica ejecutar codigo arbitrario del autor al cargar el modelo. Hace falta revisar ese codigo antes de ejecutarlo.
- Despliegue en produccion: no hay evidencia de pruebas de calidad, ni evidencia de seguridad, ni soporte de herramientas como vLLM; el checkpoint es un experimento reciente y sin adopcion (0 descargas, 0 likes al publicarse la ficha).
- Trazabilidad: el detalle de entrenamiento depende de `training_provenance.json`; sin verificar ese archivo, los datos de tokens y configuracion no son comprobables.

## Enlaces

- Hugging Face: https://huggingface.co/adpretko/celerity-504m-8k-103b-ad0p0
- Archivo de trazabilidad citado en la card: `training_provenance.json` (dentro del repositorio de Hugging Face)
- No se han encontrado otros enlaces (papers, repos, demos o blogs) en la informacion disponible.
