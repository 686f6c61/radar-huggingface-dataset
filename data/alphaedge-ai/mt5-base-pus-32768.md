# alphaedge-ai/mt5-base-pus-32768

## Resumen

mt5-base-pus-32768 es una variante podada (trimmed) de google/mt5-base, publicada por alphaedge-ai y optimizada para el idioma pastun (codigo ISO 639-1: ps). El modelo conserva la arquitectura encoder-decoder de mT5, pero reduce el vocabulario original de 250.112 tokens a 32.768 mediante la tecnica de trimming, lo que recorta el numero de parametros de 582.401.280 a 248.560.896, un 57,32% menos, y reduce el tamano del repositorio a 2,0 GB. La poda se realizo a partir de 20.690 textos del dataset lbourdois/fineweb-2-trimming para seleccionar los tokens mas frecuentes en pastun.

La relevancia de esta ficha es acotada: se trata de un modelo derivado de un checkpoint de 2020 (mT5, arXiv:2010.11934) con muy poca traccion en el Hub (8 descargas, 0 likes en el momento de la consulta). Su interes tecnico reside en mostrar el efecto del trimming de vocabulario sobre el coste de memoria y el numero de parametros, y en servir como base ligera para tareas de relleno de mascaras y generacion texto-a-texto en pastun. No es un modelo de proposito general ni compite con los LLM actuales.

Conviene senalar una inconsistencia en los metadatos: la model card declara `pipeline_tag: fill-mask`, pero la arquitectura mT5 es encoder-decoder y el tag de la ficha de Hub incluye `text2text-generation`. El uso recomendado es cargarlo con `AutoModel` y `AutoTokenizer`, tal como indica el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mT5) |
| Parametros totales | 248.560.896 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (mT5-base original: 512 tokens de entrada; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion posterior via GGUF/ONNX no documentada por el autor) |
| Idiomas soportados | pastun (ps) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

Datos adicionales del Hub: tamano del repositorio 2,0 GB, modelo base google/mt5-base, dataset de minado lbourdois/fineweb-2-trimming (20.690 textos), relacion con el modelo base marcada como `quantized` en los tags.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura mT5 descrita en arXiv:2010.11934: un transformer encoder-decoder preentrenado con el objetivo de denoising span-corruption sobre texto multilingue. alphaedge-ai no ha reentrenado los pesos; la unica modificacion es la reduccion del vocabulario de 250.112 a 32.768 tokens, lo que elimina las filas correspondientes de la matriz de embeddings compartida y de la proyeccion de salida, de ahi la caida del 57,32% en parametros. Se conservan los 256 tokens de byte fallback y los 100 tokens centinela `<extra_id_N>` del vocabulario original, necesarios para el objetivo de denoising.

La seleccion de tokens se hizo minando 20.690 textos en pastun del dataset lbourdois/fineweb-2-trimming, siguiendo el metodo de trimming documentado en el blog de Hugging Face. No se documenta en la informacion disponible ningun ajuste fino posterior, RLHF, DPO ni datos adicionales de entrenamiento. Tampoco se especifica el numero de tokens de preentrenamiento del modelo base en esta ficha (el paper original de mT5 lo detalla para el checkpoint base).

## Capacidades

- Generacion texto-a-texto condicionada (traduccion, resumen, parafraseo) en pastun, siempre que la tarea se formule como secuencia de entrada y salida.
- Relleno de mascaras (fill-mask) y reconstruccion de spans corruptos mediante los tokens centinela `<extra_id_N>`.
- Modelado de lenguaje enmascarado sobre texto en pastun.
- Capacidad multilingue residual muy limitada: el vocabulario recortado elimina tokens de otros idiomas, por lo que el rendimiento fuera del pastun se degrada de forma significativa segun el propio autor.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, modo thinking, vision ni audio.
- No se documenta un chat template ni ajuste instruct; es un modelo base, no alineado.

## Casos de uso

- Relleno de huecos en texto pastun: uso directo como fill-mask para completar palabras o fragmentos en tareas de correccion ortografica, autocompletado o limpieza de corpus, aprovechando la reduccion de vocabulario que concentra los tokens en pastun.
- Preprocesamiento y normalizacion de corpus en pastun: el modelo puede puntuar o reconstruir spans corruptos en pipelines de limpieza de datos, con un coste de memoria sensiblemente menor que el mT5-base original (248,5 M frente a 582,4 M parametros).
- Clasificacion de texto por fine-tuning: al ser un encoder-decoder pequeno, se puede ajustar con pocos recursos para tareas de clasificacion o etiquetado en pastun, aunque la cabeza de clasificacion debe anadirse.
- Traduccion pastun a otro idioma (y viceversa) tras fine-tuning: la arquitectura texto-a-texto de mT5 permite ajustar pares de traduccion, pero el vocabulario recortado penaliza el lado no pastun, por lo que el caso realista es pastun como idioma dominante.
- Generacion aumentada por recuperacion (RAG) en pastun: como generador ligero en despliegues con VRAM limitada, siempre que se acepte la calidad propia de un modelo base de 2020 sin alineacion.
- Investigacion sobre trimming de vocabulario: sirve como referencia reproducible para medir el impacto de reducir el vocabulario de mT5 en un idioma de bajos recursos, comparando con el checkpoint original.
- Despliegue en entornos con restricciones de memoria: al ocupar 2,0 GB en safetensors y ~248,5 M parametros, cabe en GPU de consumo y en CPU para inferencia por lotes de baja latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K, perplejidad ni evaluaciones especificas en pastun; solo declara la reduccion de vocabulario (86,90%) y de parametros (57,32%) respecto a google/mt5-base.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: ~1,0 GB para los 248,5 M parametros (0,99 GB) mas overhead de activaciones; en fp16/bf16: ~0,5 GB; en int8: ~0,25 GB; en int4: ~0,13 GB. El repositorio ocupa 2,0 GB en disco por incluir pesos y tokenizer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp16; RTX 3060, RTX 4090, A100 o H100 son sobredimensionadas para este modelo y solo se justifican por volumen de peticiones.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (GTX 1650 en adelante) e incluso en CPU para inferencia por lotes.
- Opciones de despliegue: transformers (metodo indicado por el autor con `AutoModel` y `AutoTokenizer`); vLLM, llama.cpp, Ollama y TGI no estan documentados para este checkpoint en la informacion disponible, aunque al ser un modelo transformers estandar es compatible con TGI y con exportaciones a ONNX/GGUF si se generan.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mt5-base-pus-32768 | 248.560.896 | 32.768 | no disponible (base mT5: 512) | Apache 2.0 | Hugging Face (8 descargas) |
| google/mt5-base | 582.401.280 | 250.112 | 512 | Apache 2.0 | Hugging Face (modelo base) |
| google/mt5-small | ~300 M | 250.112 | 512 | Apache 2.0 | Hugging Face |
| google/mt5-base (fine-tuned en pastun) | no disponible | 250.112 | 512 | Apache 2.0 | no disponible en la informacion consultada |

La comparativa se limita a la familia mT5 porque no se dispone de datos de otros modelos especificos para pastun en la informacion proporcionada. Frente a google/mt5-base, este checkpoint reduce parametros un 57,32% y vocabulario un 86,90%, a cambio de perder cobertura multilingue. Frente a google/mt5-small, tiene menos parametros (248,5 M frente a ~300 M) pero un vocabulario mucho mas pequeno y especializado.

## Limitaciones y advertencias

- Rendimiento degradado fuera del pastun: el propio autor advierte de que el modelo puede no funcionar bien en otros idiomas porque se eliminaron tokens poco frecuentes en la seleccion.
- Modelo base sin alineacion: no hay ajuste instruct, RLHF ni DPO; no es adecuado para chat ni para instrucciones directas sin fine-tuning.
- Riesgo de alucinacion: al ser un modelo de 2020 entrenado con denoising y sin datos de alineacion, puede generar texto fluido pero factualmente incorrecto; no se han publicado evaluaciones de fidelidad.
- Inconsistencia de metadatos: la model card declara `fill-mask` y los tags incluyen `text2text-generation`; conviene verificar el pipeline real antes de integrarlo en produccion.
- Contexto limitado: no se documenta la longitud de contexto en la model card; el mT5-base original trabaja con 512 tokens, lo que restringe tareas de documentos largos.
- Vocabulario especializado: los 32.768 tokens cubren pastun y byte fallback, pero pueden fragmentar de forma ineficiente nombres propios, codigo o terminologia tecnica.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de google/mt5-base conviene revisar las condiciones del modelo base y citar el paper de mT5 y el blog de trimming.
- Madurez baja: 8 descargas y 0 likes en el Hub; no hay evidencia de uso en produccion ni de mantenimiento activo.
- Sesgos: no se documentan evaluaciones de sesgo; al provenir de un corpus web multilingue (fineweb-2), es esperable sesgo de dominio y de representacion del pastun.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mt5-base-pus-32768
- Modelo base: https://huggingface.co/google/mt5-base
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de mT5: https://arxiv.org/abs/2010.11934
