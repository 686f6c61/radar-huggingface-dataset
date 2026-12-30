# adpretko/celerity-271m-8k-103b-ld0p1

## Resumen
Celerity 271M 8K es un modelo de lenguaje de 271 millones de parametros desarrollado por el usuario adpretko, identificado por su ID como un checkpoint de un experimento de entrenamiento (`cp_271_msl8k_103b/ld_0.1_cbcore2.6.0`) sobre un dataset corregido de 103 000 millones de tokens (103B) y con una longitud maxima de secuencia de 8K tokens. El modelo pertenece a la familia "celerity" y viene empaquetado con codigo propio (`custom_code`), lo que exige cargarlo con `trust_remote_code=True`.

Resuelve un caso de investigacion y experimentacion: validar el efecto de niveles de dropout (`LD 0.1` como nivel de dropout y valores ILD como probabilidades maximas de dropout) y de una version corregida del dataset de 103B tokens sobre un modelo de escala pequena (271M). Su relevancia es acotada: se trata de una publicacion con 0 descargas y 0 likes en el momento de la consulta, sin pipeline definido, sin licencia declarada y sin idiomas especificados, por lo que debe considerarse un artefacto de investigacion reproducible y no un modelo listo para produccion.

El checkpoint final corresponde a `checkpoint_13773.mdl`, convertido a bfloat16 para inferencia, con un tamano de repositorio de aproximadamente 0,5 GB.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Arquitectura propietaria de la familia "celerity", con `custom_code` y framework PyTorch; estructura interna (transformer, MoE u otra) no disponible |
| Parametros totales | 271 millones (271M, segun nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | 8192 tokens (8K, segun `msl8k` en el nombre del experimento) |
| Tipos de cuantizacion | no disponible; el checkpoint se distribuye convertido a bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | Pesos con codigo propio (`custom_code`); el checkpoint original es `checkpoint_13773.mdl`, convertido a bfloat16; no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento
El modelo fue entrenado como experimento denominado `cp_271_msl8k_103b/ld_0.1_cbcore2.6.0`. La nomenclatura indica una configuracion `cp_271` (271M de parametros), una longitud maxima de secuencia de 8K (`msl8k`), un dataset de 103B tokens (`103b`), un nivel de dropout `LD 0.1` y un core `cbcore2.6.0`. Los valores ILD mencionados en la model card corresponden a probabilidades maximas de dropout. No se detalla la composicion del dataset ni si se aplico RLHF, DPO u otra fase de alineamiento, ni el numero exacto de tokens de entrenamiento vistos por el modelo, aunque el identificador apunta a 103 000 millones de tokens con un dataset corregido.

El checkpoint final `checkpoint_13773.mdl` se convirtio a bfloat16 para inferencia mediante una revision especifica del conversor (`0e3d5d375695293479df9d2a3717f05f71a345b4`). No se documenta ninguna innovacion tecnica como decodificacion especulativa, atencion lineal o hibridacion SSM en la informacion disponible. Para cargarlo es necesario activar `trust_remote_code=True` y ejecutar `model.eval()`, dado que es un modelo pensado solo para inferencia. Existe un fichero `training_provenance.json` que contiene los detalles del entrenamiento, aunque su contenido no esta disponible en la informacion proporcionada.

## Capacidades
- Generacion de texto autoregresiva en inferencia (el modelo debe ejecutarse con `model.eval()`).
- Capacidad potencial de razonamiento, codigo o matematicas no documentada en la model card; no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (no se listan idiomas).
- Capacidades especiales (vision, audio, modo thinking): no disponibles. La model card no menciona etiquetas think ni modos de razonamiento extendido.
- Ventana de contexto de 8K tokens como capacidad tecnica principal documentada.

## Casos de uso
- Experimentacion academica con dropout en entrenamiento: el modelo permite reproducir y estudiar el efecto de las configuraciones `LD 0.1` e ILD sobre un modelo de 271M, gracias a un `training_provenance.json` incluido en el repo.
- Validacion de datasets corregidos: el identificador "corrected 103B dataset" sugiere su uso para comparar resultados frente a versiones previas del mismo pipeline de datos en entrenamientos de escala pequena.
- Inferencia de bajo coste en CPU o GPU de consumo: con 271M de parametros y 0,5 GB en bfloat16, es viable ejecutarlo en entornos de investigacion modestos para pruebas de generacion de texto corto.
- Estudio de escalado y configuraciones de contexto: su ventana de 8K tokens permite usar el modelo como base de pruebas para tareas de longitud media dentro de entornos academicos.
- Prototipado de conversores y pipelines de carga personalizados: al usar `custom_code` y un checkpoint `.mdl` convertido, sirve para validar flujos de conversion e integracion con `trust_remote_code=True`.
- Evaluacion comparativa de checkpoints: al tratarse de un checkpoint final identificado (`checkpoint_13773.mdl`, revision del conversor concreta), se puede usar para verificar la reproducibilidad de un entrenamiento completo antes de escalar a modelos mayores.
- Base para fine-tuning experimental: si la licencia y la arquitectura lo permiten (no disponibles), un modelo de 271M puede fine-tunearse en tareas especificas en hardware de consumo, pero este uso no esta documentado por el autor.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en bfloat16: alrededor de 0,54 GB solo para pesos (271M x 2 bytes), mas activaciones y cache KV para 8K de contexto; en la practica suele requerir menos de 2 GB dependiendo de la implementacion.
- GPU recomendadas: no disponible por parte del autor; por tamano, cualquier GPU de consumo moderna con al menos 2-4 GB de memoria sobraria.
- GPU de consumo: cabe holgadamente en tarjetas como RTX 3060, RTX 4070, RTX 4090 o incluso GPUs integradas con suficiente RAM asignada, segun el uso de memoria estimado.
- Opciones de despliegue: PyTorch con `trust_remote_code=True` y `model.eval()`; vLLM, llama.cpp, Ollama y TGI no estan documentadas ni confirmadas, y llama.cpp/GGUF no estan disponibles porque no se distribuyen pesos GGUF.
- Latencia y throughput estimados: no disponibles. Con 271M de parametros y bfloat16, se espera una latencia baja por token en GPU de consumo, pero no hay cifras publicadas.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Celerity 271M 8K (adpretko) | 271M | 8K tokens | no disponible | repo Hugging Face con 0 descargas, 0 likes, `custom_code` | Checkpoint experimental con dataset de 103B |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se han identificado modelos comparables en la informacion proporcionada |

No se dispone de informacion suficiente para comparar este modelo con alternativas de la misma familia o tamano sin recurrir a datos externos no verificados.

## Limitaciones y advertencias
- La model card no documenta sesgos, idiomas ni evaluaciones, por lo que no se puede garantizar un comportamiento seguro o.
- Riesgo de alucinacion: inherente a modelos de lenguaje de 271M, agravado por la ausencia de benchmarks o evaluaciones publicadas.
- Longitud de contexto limitada a 8K tokens; no hay evidencia de extrapolacion o de calidad en el limite de ventana.
- Licencia no disponible: no se aclara si se permite uso comercial, modificacion ni redistribucion; debe consultarse al autor antes de cualquier despliegue.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo Python del repositorio; debe revisarse antes de usar en entornos no confiables.
- Modelo no pensado para produccion: pipeline no definido, 0 descargas, sin idiomas ni cuantizaciones documentadas, y uso declarado unicamente para inferencia con `model.eval()`.
- La ausencia de fichero de configuracion estandar limita la compatibilidad con herramientas de despliegue como vLLM u Ollama.
- Dataset y procedencia de entrenamiento solo parcialmente documentados (existe `training_provenance.json`, cuyo contenido no esta disponible).

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/adpretko/celerity-271m-8k-103b-ld0p1
- No se han encontrado otros enlaces (paper, blog, repositorio de codigo o demo) en la informacion disponible.
