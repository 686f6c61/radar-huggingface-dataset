# AlisherAmirbek/Qwen3.6-35B-A3B-heretic-lora

## Resumen

Qwen3.6-35B-A3B-heretic-lora es un adaptador LoRA de tipo SFT (supervised fine-tuning) publicado por el usuario AlisherAmirbek sobre el modelo base llmfan46/Qwen3.6-35B-A3B-uncensored-heretic, que a su vez es una variante "uncensored-heretic" de un modelo de la familia Qwen3.6 con arquitectura Mixture-of-Experts (MoE) de 35B parametros totales y 3B activos, segun la nomenclatura del identificador. El adaptador no es un modelo generalista: es un ajuste especializado de "stage 2" orientado a una aplicacion concreta de un marketplace llamado HOT.com.

El adaptador resuelve tres tareas muy delimitadas: seleccion exacta de herramienta raiz (incluyendo una nueva ruta `hotcom_lookup` para telefonos, nombres de modelos o direcciones), enrutado de preguntas de help-center hacia `internal_memory`, y extraccion de valores de perfil y filtros de busqueda (modelos, lugares, geolocalizacion). Se entrena desde cero sobre el modelo base, sin inicializar desde un adaptador de dialogo previo, con QLoRA de rango 16 sobre pesos cargados en 4 bits.

Es relevante ahora porque demuestra un patron de ingenieria muy concreto: adaptadores LoRA pequenos y versionados para tareas de tool selection y extraccion de entidades en produccion, con evaluacion offline estricta (88,92% de coincidencia exacta sobre 4.930 muestras) y exportacion ya preparada para vLLM como LoRA MoE 3D. La ficha debe leerse teniendo en cuenta que casi toda la informacion disponible proviene de la model card del autor y que muchos datos generales del modelo base (licencia, idiomas, benchmarks publicos) no estan disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelo base MoE; el adaptador es SFT QLoRA de rango 16 |
| Parametros totales | no disponible (el identificador sugiere 35B en el modelo base; no confirmado en la model card) |
| Parametros activos | no disponible (el identificador sugiere 3B en el modelo base; no confirmado en la model card) |
| Longitud de contexto | 20.480 tokens de longitud maxima de secuencia en entrenamiento; contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | pesos base cargados en 4 bits durante el entrenamiento (QLoRA); cuantizaciones de inferencia no disponibles |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA), con exportacion ya convertida para vLLM (`vllm_conversion.json`, LoRA MoE 3D) |

## Arquitectura y entrenamiento

El adaptador se construye sobre un modelo base con arquitectura Mixture-of-Experts segun la propia model card, que menciona explicitamente "80 expert LoRA-B tensors, 256 experts, rank 16" y la necesidad de cargarlo como LoRA MoE 3D (`is_3d_lora_weight=true`). El ajuste es un QLoRA con rango 16, alpha 32, dropout 0, learning rate 1e-4 con schedule lineal, dos epocas, 1.366 pasos de optimizador y batch efectivo de 32 (8 x 4). Los pesos base se cargaron en 4 bits y la revision base usada fue `dbfd9eb0cdc7c33fc970b06429f6e043b6851190`.

El conjunto de entrenamiento consta de 21.832 muestras y 4.930 muestras de evaluacion held-out, con una muestra mas larga de 15.384 tokens. La innovacion principal no es arquitectonica sino de ingenieria de datos: se anade la ruta raiz `hotcom_lookup` a todas las prompts raiz (el codigo de serving debe listarla en cada prompt raiz), se reetiquetan muestras de perfil a valores de tarjeta de busqueda (`latina` pasa a `hispanic/latin` en 79 filas, `arabian` a `middle eastern` en 29 filas) y se enrutan preguntas de plataforma a `internal_memory`. La perdida de entrenamiento final fue 0,0598. El tokenizer, la plantilla de chat y la configuracion del adaptador son identicos byte a byte a los de la release anterior `2bcd6978`.

## Capacidades

- Seleccion de herramienta raiz (root tool selection) con coincidencia estricta, incluyendo la ruta nueva `hotcom_lookup` para telefonos completos, nombres de modelo o local, y direcciones con ciudad.
- Extraccion de filtros de busqueda: filtros de modelo (379/396 aciertos) y filtros de lugar (406/422).
- Extraccion de geolocalizacion (891/911 aciertos) a partir de texto libre.
- Extraccion de senales de perfil limitadas a los valores que llevan las tarjetas de busqueda (919/930).
- Enrutado de preguntas de help-center de HOT.com (cuenta, eliminacion de perfil, anuncios, pagos, estadisticas, HOT Link, email, soporte) hacia `internal_memory`.
- Formulacion de preguntas de aclaracion cuando la entrada es ambigua: fragmentos, varios numeros o direcciones sin numero de portal o ciudad.
- Soporte de tool calling y function calling a nivel de seleccion de herramienta, segun el diseno de las tareas entrenadas.
- Capacidades generales de generacion de texto y conversacion heredadas del modelo base (no evaluadas en esta release).
- Capacidades multilingues: no disponibles.

## Casos de uso

- Enrutado de intenciones en un marketplace: el adaptador clasifica cada mensaje de usuario hacia una de las rutas raiz (lookup, filtros, help-center, etc.) con una tasa de coincidencia estricta del 88,92%, lo que lo hace adecuado como primera capa de un pipeline de atencion al cliente.
- Busqueda exacta de anuncios: dado un telefono completo, un nombre de modelo o una direccion con ciudad, el modelo emite la llamada `hotcom_lookup` con los parametros correctos, evitando busquedas ambiguas en el backend.
- Extraccion de filtros de busqueda en lenguaje natural: convierte frases como las de los ejemplos de entrenamiento en filtros estructurados de modelo y lugar, con 379/396 y 406/422 de acierto respectivamente.
- Normalizacion de geolocalizacion: transforma menciones de lugar en estructuras pais/estado/ciudad (891/911), util para personalizar resultados por region.
- Enriquecimiento de perfil de usuario: extrae senales de perfil limitadas a valores de tarjeta de busqueda, con reetiquetado a taxonomias controladas (`hispanic/latin`, `middle eastern`).
- Deflection de soporte: enruta preguntas de cuenta, pagos o privacidad hacia el corpus de ayuda (`internal_memory`) en lugar de intentar responderlas, reduciendo respuestas inventadas en produccion.
- Desambiguacion conversacional: cuando el usuario da un fragmento de telefono, dos numeros o una direccion incompleta, el modelo genera una pregunta de aclaracion en lugar de adivinar (con la excepcion conocida de dos numeros, ver limitaciones).

## Benchmarks y rendimiento

Los unicos datos publicados son la evaluacion offline propia del autor sobre 4.930 muestras held-out, con coincidencia estricta de objetivo, comparada con la release anterior `2bcd6978`:

| Ambito | Esta release | `2bcd6978` | Ganadas / perdidas |
|---|---|---|---|
| Total | 4.384 / 4.930 (88,92%) | 4.300 / 4.930 (87,22%) | 155 / 71 |
| Objetivos sin cambios | 4.259 / 4.801 | 4.259 / 4.801 | 70 / 70 |
| Muestras nuevas held-out | 78 / 81 | 20 / 81 | 59 / 1 |
| Muestras reetiquetadas | 47 / 48 | 21 / 48 | 26 / 0 |

| Tarea | Esta release | `2bcd6978` | Ganadas / perdidas |
|---|---|---|---|
| Seleccion de herramienta raiz (estricta) | 1.789 / 2.271 | 1.723 / 2.271 | 115 / 49 |
| Filtros de modelo | 379 / 396 | 369 / 396 | 18 / 8 |
| Filtros de lugar | 406 / 422 | 405 / 422 | 3 / 2 |
| Geolocalizacion | 891 / 911 | 895 / 911 | 3 / 7 |
| Senales de perfil | 919 / 930 | 908 / 930 | 16 / 5 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor advierte que son resultados de benchmark offline y que el comportamiento en aplicacion en vivo no se ha evaluado para esta release.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El adaptador en si es pequeno (repo de 91,4 GB, dominado por los pesos del modelo base en safetensors); el requisito real lo marca el modelo base MoE de 35B.
- El entrenamiento se realizo con los pesos base en 4 bits, lo que sugiere que la inferencia en 4 bits es viable en GPUs de gama alta de consumo, aunque no se especifican requisitos minimos.
- GPU recomendadas: no disponibles en la model card. Por el tamano del base, cabria esperar A100/H100 para precision completa y GPUs consumer de gran VRAM para cuantizacion, pero es una inferencia no confirmada.
- Despliegue: el autor proporciona exportacion ya convertida para vLLM 0.26.0 (LoRA MoE 3D, `is_3d_lora_weight=true`), con tokenizer y plantilla de chat incluidos. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-heretic-lora (esta ficha) | 35B/3B segun identificador (no confirmado) | 20.480 tokens en entrenamiento | 88,92% coincidencia estricta en tarea propia | no disponible | Hugging Face, 125 descargas |
| Release anterior `2bcd6978` (mismo autor) | mismo base | 20.480 tokens | 87,22% en la misma evaluacion | no disponible | referenciada en la model card |
| llmfan46/Qwen3.6-35B-A3B-uncensored-heretic (modelo base) | 35B/3B segun identificador | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos para comparar con alternativas generalistas de la misma categoria (por ejemplo, otros modelos MoE de ~30-40B). La comparacion solo es posible contra la release anterior del mismo autor y el modelo base, y en ambos casos la informacion es parcial.

## Limitaciones y advertencias

- Regresion conocida en "Washington": una mencion aislada de "Washington" sin mas contexto se resuelve a Washington estado (`{"country":"us","state":"wa"}`) en 4 de 8 muestras held-out, en lugar de Washington D. C.; el autor lo atribuye a dos filas nuevas de entrenamiento ambientadas en Seattle.
- Regresion conocida con dos numeros de telefono: ante dos numeros en un mismo mensaje, la release busca el primero en lugar de preguntar cual usar.
- El adaptador esta entrenado para un dominio muy estrecho (HOT.com); fuera de ese dominio su comportamiento no esta caracterizado y no debe asumirse generalizacion.
- El codigo de serving debe listar `hotcom_lookup` en cada prompt raiz; si no se hace, el formato de entrada difiere del de entrenamiento.
- Los pesos ya estan convertidos para vLLM; el autor advierte explicitamente de no volver a convertirlos.
- La evaluacion es offline; el comportamiento en aplicacion en vivo no se ha evaluado para esta release.
- Licencia no disponible: no se puede confirmar si se permite uso comercial.
- Idiomas soportados no disponibles; no hay evidencia de capacidades multilingues.
- Riesgo de alucinacion: no evaluado en esta release; el modelo base es una variante "uncensored", lo que puede reducir las barreras de rechazo ante peticiones problematicas.
- Sesgos: no documentados; el reetiquetado de categorias de perfil (`hispanic/latin`, `middle eastern`) implica una taxonomia concreta que puede no ser neutral.
- El modelo base es una variante "heretic/uncensored" de terceros; la trazabilidad y los terminos de uso del base condicionan el uso del adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AlisherAmirbek/Qwen3.6-35B-A3B-heretic-lora
- Modelo base: https://huggingface.co/llmfan46/Qwen3.6-35B-A3B-uncensored-heretic
- Repositorio de codigo de entrenamiento (hot-llm, commit `fc3b3f13`): no disponible como URL en la informacion proporcionada
- Script de conversion para vLLM (`scripts/training/convert_unsloth_moe_lora_for_vllm.py`): referenciado en la model card, sin URL publica
- Paper, blog o demo: no disponibles
