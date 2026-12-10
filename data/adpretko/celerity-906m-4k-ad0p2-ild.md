# adpretko/celerity-906m-4k-ad0p2-ild

## Resumen

Celerity 906M — 4k — ad0p2-ild es un checkpoint de un modelo de lenguaje de aproximadamente 906 millones de parametros, desarrollado por el usuario adpretko y publicado en Hugging Face. Se trata de una conversion desde el formato nativo de Cerebras CS al formato de Hugging Face, realizada con coincidencia estricta de claves de checkpoint, lo que indica un trabajo de portabilidad de pesos mas que un entrenamiento original desde cero en este repositorio.

El modelo corresponde a un experimento de reentrenamiento sobre CommonPile (denominado cp_906_msl4k_norepeat) con una longitud de secuencia de 4k tokens, y esta configurado con una variante de dropout de atencion identificada como ad0p2-ild. La model card indica que esta revision sustituye a una version anterior de 906M/4K entrenada sobre un pool HDF5 repetitivo de tamano insuficiente, lo que sugiere que el objetivo del autor es corregir un problema de datos de entrenamiento (repeticion) y ofrecer una version mas limpia del checkpoint.

La relevancia de esta ficha es limitada pero concreta: se trata de un modelo pequeno (sub-1B), con contexto de 4k, que requiere cargar codigo de modelado personalizado mediante trust_remote_code. No hay informacion publicada sobre licencia, idiomas, benchmarks ni pipeline, por lo que su evaluacion practica exige pruebas directas por parte del usuario. El repositorio ocupa 3.6 GB, coherente con pesos en precision completa o media para ~906M de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Celerity (transformer, segun codigo de modelado personalizado; detalles no disponibles) |
| Parametros totales | ~906M (segun nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4096 tokens (4k) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | pesos PyTorch (repo de 3.6 GB); safetensors no confirmado |
| Codigo de carga | requiere trust_remote_code=True |
| Checkpoint origen | checkpoint_29117 (runtime cbcore 2.6.0) |
| Variante | ad0p2-ild (attention dropout) |
| Dataset de entrenamiento | CommonPile (experimento cp_906_msl4k_norepeat) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de que se trata de un modelo "Celerity" con codigo de modelado propio alojado en el repositorio (tag custom_code). El nombre del experimento, cp_906_msl4k_norepeat, indica un entrenamiento sobre CommonPile con longitud de secuencia de 4k y sin repeticion de datos, en contraste con una revision anterior que usaba un pool HDF5 repetitivo de tamano insuficiente. El checkpoint publicado es una conversion desde el formato de Cerebras CS (runtime cbcore 2.6.0) al formato de Hugging Face, con coincidencia estricta de claves.

No se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si hubo fases de RLHF, DPO o ajuste por instrucciones. La variante ad0p2-ild sugiere la aplicacion de attention dropout con una tasa concreta (posiblemente 0.2), pero el significado exacto de "ild" no esta documentado en la informacion proporcionada. Tampoco se describen innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto autoregresiva con contexto de 4096 tokens.
- Entrenamiento sobre CommonPile, un corpus de contenido publico, lo que orienta el modelo a texto general en ingles (idioma no confirmado oficialmente).
- No se documentan capacidades de codigo, matematicas, vision, audio ni modo de razonamiento extendido.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (no se declara lista de idiomas).
- Capacidad especial: ninguna declarada en la model card.

## Casos de uso

- Experimentacion academica con checkpoints convertidos: util para investigadores que quieran reproducir o comparar el efecto de entrenar sobre CommonPile sin repeticion frente a pools HDF5 repetitivos, cargando el modelo con trust_remote_code.
- Generacion de texto de dominio general en entornos controlados: con 4k de contexto puede emplearse para completar documentos cortos, resumenes de parrafos o redaccion asistida en prototipos internos.
- Fine-tuning ligero sobre tareas especificas: al ser un modelo de ~906M, cabe en una sola GPU de gama alta y permite ajuste supervisado (SFT) o LoRA sobre datasets propios para tareas de clasificacion o generacion acotada.
- Base para estudios de dropout de atencion: la variante ad0p2-ild permite analizar el impacto del attention dropout en la calidad de generacion y en la estabilidad del entrenamiento.
- Evaluacion de portabilidad Cerebras a Hugging Face: sirve como caso de estudio de conversion de checkpoints entre runtimes (cbcore 2.6.0 a transformers), util para equipos que migran infraestructura.
- Generacion de datos sinteticos para pipelines internos: con contexto de 4k y bajo coste de inferencia, puede emplearse para aumentar datasets de entrenamiento en tareas de texto simple, siempre con revision humana.
- Prototipado de asistentes conversacionales de baja latencia: su tamano reducido permite desplegarlo en una unica GPU consumer para demos y pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16/BF16, aproximadamente 1.8-2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, 4-6 GB para contexto completo de 4k. En FP32, ~3.6 GB solo de pesos.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para FP16 (RTX 3060 Ti, RTX 4060, RTX 3070, RTX 4090, A10, L4). Para FP32, se recomienda 12 GB o mas (RTX 3060 12GB, RTX 4070 Ti, A100).
- Cabe en GPU consumer: si, en modelos con 8 GB o mas en FP16, y en 6-8 GB con cuantizacion de 8 bits.
- Opciones de despliegue: dado que usa codigo de modelado personalizado, la carga directa con transformers (trust_remote_code=True) es la via principal. La compatibilidad con vLLM, llama.cpp, Ollama o TGI no esta confirmada y requeriria conversion de pesos y adaptacion del codigo.
- Latencia y throughput estimados: no disponibles; al ser un modelo de ~906M, se espera un throughput alto en GPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Celerity 906M 4k (este) | ~906M | 4096 | no disponible | Hugging Face, codigo custom | Conversion desde Cerebras CS; sin benchmarks |
| Qwen2.5-0.5B | 494M | 32768 | Apache 2.0 | Hugging Face, ampliamente soportado | Modelo pequeno con contexto largo y tooling estandar |
| SmolLM2-1.7B | 1.7B | 8192 | Apache 2.0 | Hugging Face, transformers nativo | Entrenado con receta publica y benchmarks |
| TinyLlama-1.1B | 1.1B | 2048 | Apache 2.0 | Hugging Face, transformers nativo | Modelo de referencia en el rango sub-2B |

La comparacion es orientativa: no hay datos de rendimiento del modelo Celerity que permitan una comparacion cuantitativa con estas alternativas. La diferencia principal es la ausencia de licencia declarada y la necesidad de codigo personalizado, frente a la compatibilidad nativa de los modelos citados.

## Limitaciones y advertencias

- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor; el riesgo legal es alto para produccion.
- Idiomas no declarados: probable sesgo hacia el ingles por el corpus CommonPile; el rendimiento en castellano no esta verificado.
- Riesgo de alucinacion: inherente a modelos de ~906M entrenados sobre texto general; la calidad factografica sera limitada.
- Contexto de solo 4k tokens: insuficiente para tareas de contexto largo (documentos extensos, conversaciones multi-turno prolongadas).
- Requiere trust_remote_code=True: ejecutar codigo personalizado del autor implica riesgos de seguridad; conviene auditar el codigo antes de cargarlo en entornos sensibles.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a alternativas; cualquier decision de adopcion debe basarse en evaluacion propia.
- Compatibilidad limitada con herramientas estandar: al no ser un modelo transformers nativo, el soporte en vLLM, TGI, llama.cpp u Ollama no esta garantizado.
- Revision reciente y con pocas descargas (10) y 0 likes: senal de escasa validacion por parte de la comunidad.
- El significado de la variante ad0p2-ild y su impacto en la calidad no esta documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adpretko/celerity-906m-4k-ad0p2-ild
- Repositorio del autor en Hugging Face: https://huggingface.co/adpretko
- CommonPile (dataset de referencia): no disponible en la informacion proporcionada
- Cerebras (runtime cbcore): no disponible en la informacion proporcionada
- Paper o blog del modelo: no disponible en la informacion proporcionada
