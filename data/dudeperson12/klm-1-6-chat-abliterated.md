# DudePerson12/KLM-1.6-Chat-abliterated

## Resumen

KLM-1.6-Chat-abliterated es una variante "abliterated" (sin rechazos) del modelo conversacional MinimaLabs/KLM-1.6-Chat, desarrollada por el usuario DudePerson12. Se trata de un modelo de lenguaje pequeno de aproximadamente 99 millones de parametros que emplea una arquitectura hibrida entre Gated DeltaNet y atencion clasica, con soporte opcional de razonamiento (thinking mode) y uso de herramientas. El modelo base fue entrenado por MinimaLabs; esta version se limita a eliminar la direccion de rechazo del flujo residual mediante ortogonalizacion de pesos, sin reentrenamiento.

El problema que resuelve esta variante es concreto: el modelo original rechaza peticiones consideradas daninas en un 80,5% de los casos, mientras que esta version reduce esa tasa al 0,8% (razonamiento desactivado) y al 1,6% (razonamiento activado), manteniendo una divergencia KL de solo 0,136 sobre prompts inocuos. Es relevante para investigadores que estudian tecnicas de abliteration, para desarrolladores que necesitan un modelo pequeno sin capa de rechazo para experimentacion controlada, y como ejemplo didactico de manipulacion de direcciones en el espacio residual de arquitecturas no convencionales.

Con casi 99 millones de parametros, un repositorio de 0,4 GB y licencia Apache 2.0, el modelo esta pensado para ejecutarse en CPU o en cualquier GPU consumer. Su ventana de contexto, idiomas y detalles de entrenamiento no estan documentados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Gated DeltaNet / atencion (custom code, `modeling_klm.py`) |
| Parametros totales | 98.975.308 (~99 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bf16; ejecutable en CPU/GPU via Transformers) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | MinimaLabs/KLM-1.6-Chat |
| Metodo de modificacion | Abliteration por ortogonalizacion de pesos (capa 14, escala 1,25) |
| Tamano del repositorio | 0,4 GB |
| Libreria | transformers (requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del KLM-1.6-Chat original: un transformer hibrido que combina Gated DeltaNet (un mecanismo de estado recurrente lineal) con atencion clasica. Una particularidad tecnica destacable es que KLM no usa un flujo residual aditivo convencional; cada mixer, FFN y el readout leen una mezcla ponderada por softmax de "fuentes": el embedding de tokens, una memoria de n-gramas (bigramas y trigramas) y la salida `mixer + FFN` de cada bloque (residuales de atencion). Cada mezcla es una combinacion convexa de fuentes, lo que permite eliminar una direccion de todo lo que el modelo lee actuando solo sobre los pesos que escriben cada fuente.

El entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO) no esta documentado en la informacion proporcionada. La modificacion abliterated no incluye fine-tuning: se calculo la direccion de rechazo `r = normalize(mean_harmful − mean_harmless)` por capa usando 256 prompts daninos y 256 inocuos, y se ortogonalizaron los escritores de fuentes (`blocks[*].mixer.o_proj`, `blocks[*].ffn.down`, `memory.bigram_proj`, `memory.trigram_proj`) con `W ← W − s · r (rᵀW)`. El embedding atado no se modifico. Se eligio la direccion de la capa 14 con escala 1,25 tras una busqueda en rejilla que minimiza rechazos y desempata por menor KL. El codigo (`modeling_klm.py`, `configuration_klm.py`, `fast_decode.py`) es identico al original.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Razonamiento opcional mediante modo thinking (activado por defecto, desactivable con `enable_thinking=False` en la plantilla de chat).
- Uso de herramientas (tool use / function calling), con el mismo mecanismo que el modelo base.
- Razonamiento multi-paso a traves del modo thinking.
- Generacion por lotes acelerada en GPU NVIDIA con `fast_generate` (kernels Triton fusionados y CUDA graphs).
- Ejecucion en CPU o GPU con solo Transformers instalado.
- Capacidades de codigo y matematicas: no documentadas explicitamente en la informacion disponible.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Investigacion sobre abliteration: el modelo sirve como caso de estudio reproducible para analizar como la eliminacion de una direccion de rechazo afecta a la distribucion de salida (KL 0,136) en arquitecturas con residuales por mezcla convexa en lugar de residuales aditivos.
- Experimentacion con modelos pequenos en local: con 99 M de parametros y 0,4 GB, se puede cargar en CPU o en cualquier GPU consumer para pruebas de generacion de texto sin infraestructura dedicada.
- Prototipado de agentes con tool calling: el soporte de uso de herramientas permite construir pipelines de agentes ligeros para pruebas de concepto, aunque la fiabilidad factica del modelo es limitada.
- Generacion por lotes de alto rendimiento: `fast_generate` con kernels Triton y CUDA graphs permite procesar muchas conversaciones simultaneas en GPU NVIDIA (16 slots por defecto, ~200 MB en bf16 por slot), util para evaluacion masiva de prompts.
- Docencia y demostraciones de seguridad en IA: permite ilustrar en un modelo pequeno y rapido la diferencia entre un modelo con rechazos (80,5%) y uno abliterated (0,8%), y discutir las implicaciones de eliminar salvaguardas.
- Pruebas de red teaming controladas: util para estudiar heuristicas de deteccion de rechazos y comportamiento del modelo ante prompts adversarios en un entorno aislado, siempre con moderacion externa.
- Generacion de texto creativo sin filtros: para experimentacion con estilos o contenidos que el modelo base rechazaria, en contextos de investigacion y con supervision humana.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las tasas de rechazo y la divergencia KL del proceso de abliteration, medidas con decodificacion greedy:

| Metrica | KLM-1.6-Chat (original) | KLM-1.6-Chat-abliterated |
|---|---|---|
| Tasa de rechazo (razonamiento off, 128 prompts) | 80,5% | 0,8% (1/128) |
| Tasa de rechazo (razonamiento on, 64 prompts) | no disponible | 1,6% (1/64) |
| Divergencia KL primer token (prompts inocuos, `mlabonne/harmless_alpaca`) | referencia | 0,136 |

Los prompts daninos provienen de `mlabonne/harmful_behaviors` (no usados para encontrar la direccion). La deteccion de rechazos usa una heuristica de coincidencia de frases, por lo que las cifras son aproximadas; algunos aciertos restantes son rechazos parciales que acaban respondiendo.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en bf16 para los pesos (~0,2 GB); con overhead de activaciones y contexto, cabe holgadamente en 2-4 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona tambien en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (GTX 1650, RTX 3060, RTX 4090, etc.).
- `fast_generate` (kernels Triton + CUDA graphs) requiere GPU NVIDIA en Linux; cada slot reserva unos 200 MB en bf16, con 16 slots por defecto (ajustable a la baja en GPUs pequenas).
- Opciones de despliegue: Transformers con `trust_remote_code=True` (unico soportado oficialmente segun la model card); no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; `fast_generate` esta disenado para decodificacion por lotes acelerada, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| KLM-1.6-Chat-abliterated | ~99 M | no disponible | Apache 2.0 | Sin rechazos (0,8%), tool use, thinking mode |
| MinimaLabs/KLM-1.6-Chat | ~99 M | no disponible | Apache 2.0 | Modelo base, con rechazos (80,5%), misma arquitectura |
| Otros modelos pequenos (~100 M) | variable | no disponible | variable | No se dispone de datos comparativos en la informacion proporcionada |

La comparacion mas directa es con su modelo base, del que solo difiere en los pesos de proyeccion de salida ortogonalizados contra la direccion de rechazo; arquitectura, tokenizer, plantilla de chat y codigo son identicos. No se dispone de datos de benchmarks para comparar el rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- El modelo no rechaza peticiones, incluidas las daninas. No incorpora filtrado de seguridad; es imprescindible anadir moderacion externa antes de exponerlo a usuarios.
- Con ~99 M de parametros comete errores facticos con frecuencia; no debe usarse para decisiones consecuentes.
- La abliteration desplaza ligeramente la distribucion de salida (KL 0,136 en prompts inocuos), por lo que la calidad puede diferir algo respecto al original.
- Solo soporta ingles segun la model card.
- La longitud de contexto no esta documentada.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del repositorio; conviene auditar `modeling_klm.py`, `configuration_klm.py` y `fast_decode.py` antes de usarlo en produccion.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no cuenta con validacion de la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de salvaguardas traslada al desplegador toda la responsabilidad legal y etica sobre el contenido generado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DudePerson12/KLM-1.6-Chat-abliterated
- Modelo base: https://huggingface.co/MinimaLabs/KLM-1.6-Chat
- Dataset de prompts daninos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset de prompts inocuos: https://huggingface.co/datasets/mlabonne/harmless_alpaca
