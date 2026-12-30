# adpretko/celerity-271m-8k-103b-rd0p1

## Resumen

Celerity 271M 8K (checkpoint `rd0p1`) es un modelo de lenguaje de 271 millones de parametros desarrollado por el usuario adpretko y publicado en Hugging Face. Se trata de un experimento de entrenamiento identificado internamente como `cp_271_msl8k_103b/rd_0.1_cbcore2.6.0`, cuyo nombre indica una ventana de contexto maxima de 8K tokens y un dataset de entrenamiento de aproximadamente 103.000 millones de tokens.

La model card es minima: solo documenta que el entrenamiento empleo una tasa de dropout RD 0.1, que el checkpoint final es `checkpoint_13773.mdl`, que el modelo se convirtio a bfloat16 para inferencia y que debe cargarse con `trust_remote_code=True` y ejecutarse en modo `model.eval()`. No se publican datos sobre arquitectura interna, licencia, idiomas ni evaluaciones.

Su relevancia es limitada y de caracter experimental: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, ocupa 0,5 GB y no incluye informacion de pipeline. Es util unicamente como referencia para quien quiera reproducir o inspeccionar un entrenamiento a escala de 103B tokens en un modelo de 271M con ventana de 8K, siempre asumiendo que requiere codigo personalizado del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (requiere `trust_remote_code=True`, logica en codigo personalizado del autor) |
| Parametros totales | 271M (segun el nombre del modelo) |
| Parametros activos | No aplica / no disponible |
| Longitud de contexto | 8K tokens (segun el nombre del modelo: `msl8k`) |
| Tipos de cuantizacion | No disponible; el checkpoint publicado esta en bfloat16 |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Checkpoint original `checkpoint_13773.mdl`, convertido a bfloat16 para inferencia |
| Tamano del repositorio | 0,5 GB |
| Framework | PyTorch (`pytorch`, `custom_code`) |
| Revision del conversor | `0e3d5d375695293479df9d2a3717f05f71a345b4` |
| Metadatos de entrenamiento | `training_provenance.json` (incluido en el repo) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura mas alla del uso de codigo personalizado (`custom_code`) y de una nomenclatura de entrenamiento que apunta a un experimento con `RD 0.1` (tasa de dropout) y valores `ILD` que, segun la model card, denotan probabilidades maximas de dropout. El identificador del experimento (`cp_271_msl8k_103b/rd_0.1_cbcore2.6.0`) sugiere 271M de parametros, longitud maxima de secuencia de 8K y unos 103.000 millones de tokens de entrenamiento, pero la model card no lo confirma explicitamente ni describe la composicion del dataset.

No se mencionan tecnicas de alineacion como RLHF, DPO o SFT, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. Tampoco hay informacion sobre el numero exacto de tokens procesados, la mezcla de datos ni la tokenizer empleada. Los unicos datos operativos verificables son el checkpoint final (`checkpoint_13773.mdl`), la conversion a bfloat16 para inferencia y la existencia de un archivo `training_provenance.json` con detalles adicionales no reproducidos en la model card.

## Capacidades

- Generacion de texto autorregresiva en el formato y la calidad que haya aprendido durante el entrenamiento de 271M de parametros; no hay ejemplos de salida publicados.
- Ventana de contexto nominal de 8K tokens, segun la nomenclatura del experimento.
- Capacidad de codigo, matematicas o razonamiento: no disponible, no se han publicado evaluaciones.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades multimodales (vision, audio): no disponibles.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Investigacion de escalado de datos: el modelo permite estudiar el efecto de entrenar un transformer de 271M sobre aproximadamente 103.000 millones de tokens con una ventana de 8K, utilizando `training_provenance.json` para auditar la configuracion.
- Reproduccion de experimentos de dropout: el identificador `rd_0.1` y los valores de `ILD` (probabilidades maximas de dropout) lo convierten en una linea base para comparar regularizacion en modelos pequenos.
- Evaluacion de inferencia en bfloat16: sirve para medir coste y latencia de un modelo de 271M en GPUs consumer con codigo personalizado, sin depender de pipelines estandar.
- Desarrollo de pipelines propios: al requerir `trust_remote_code=True`, puede integrarse en codigo de investigacion para generar continuaciones o completar tareas de modelado de lenguaje a pequena escala.
- Pruebas de infraestructura de entrenamiento: el checkpoint convertido (0,5 GB) es manejable para validar cargas, `model.eval()` y flujos de despliegue en entornos de laboratorio.
- Experimentos reproducibles de longitud de contexto: con una ventana nominal de 8K, permite testear la degradacion de la atencion a larga distancia en modelos de 271M.
- No se recomienda para uso en produccion, atencion al cliente, generacion de codigo empresarial o cualquier escenario que requiera licencia clara o calidad garantizada, dada la ausencia de datos de evaluacion y de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 0,55 GB solo para pesos (271M x 2 bytes), mas memoria para activaciones y cache KV; con 8K de contexto la cache KV anade varios cientos de MB segun numero de capas y cabezas, no disponibles.
- Cabe en cualquier GPU consumer con al menos 4-6 GB de VRAM (RTX 3050, RTX 3060, RTX 4060, RTX 4090, etc.), siempre que la implementacion personalizada sea compatible.
- GPU de datacenter (A100, H100) no son necesarias; el modelo es de tamano de laboratorio.
- Es posible ejecutarlo en CPU en bfloat16 o float32, aunque la compatibilidad del codigo personalizado no esta verificada.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI. El unico metodo indicado es `transformers` con `trust_remote_code=True` y conversacion previa a bfloat16.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Celerity 271M 8K | 271M | 8K (nominal) | No disponible | Hugging Face, requiere codigo personalizado |
| GPT-2 (124M) | 124M | 1024 | MIT | Hugging Face, transformers estandar |
| Pythia-410M | 410M | 2048 | Apache 2.0 | Hugging Face, transformers estandar |
| SmolLM-360M | 360M | 2048 | Apache 2.0 | Hugging Face, transformers estandar |

Los modelos de la comparativa ofrecen licencias explicitas y carga sin codigo personalizado, pero no se dispone de evaluaciones de Celerity 271M 8K para comparar rendimiento de forma cuantitativa.

## Limitaciones y advertencias

- La model card no proporciona licencia, por lo que no puede asumirse uso comercial ni redistribucion; debe consultarse con el autor.
- El modelo requiere `trust_remote_code=True`, lo que implica ejecutar codigo Python arbitrario del repositorio; debe revisarse antes de cargarlo en entornos de produccion.
- No hay benchmarks, ejemplos de salida ni datos de idiomas, por lo que la calidad real es desconocida.
- Riesgo de alucinacion: no cuantificado; al ser un modelo de 271M, es esperable una coherencia limitada mas alla de secuencias cortas.
- Ventana de contexto nominal de 8K, pero sin verificacion publicada de que el modelo utilize eficazmente todo el rango.
- No se ha documentado composicion del dataset, sesgos ni filtrado de datos.
- Repositorio con 0 descargas y 0 likes; es un experimento aislado y no hay soporte ni mantenimiento documentados.
- El conversor esta fijado a la revision `0e3d5d375695293479df9d2a3717f05f71a345b4`; cambios posteriores del codigo podrian romper la carga.
- No apto para produccion sin evaluacion adicional, dado que faltan licencia, documentacion de seguridad y resultados de calidad.

## Enlaces

- Hugging Face: https://huggingface.co/adpretko/celerity-271m-8k-103b-rd0p1
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
