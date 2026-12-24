# karanjaWakaba/Qwen_swissdwellings

## Resumen

`karanjaWakaba/Qwen_swissdwellings` es un adaptador LoRA publicado por el usuario karanjaWakaba sobre el modelo base `karanjaWakaba/Qwen3-VL-4B-Instruct`, un modelo de la familia Qwen3-VL de 4.000 millones de parametros con capacidad de vision e instrucciones. El repositorio contiene exclusivamente los pesos del adaptador en formato PEFT/safetensors (2,4 GB de tamanio total de repo), no un modelo completo, y esta etiquetado como resultado de un ajuste supervisado (SFT) realizado con las librerias trl y unsloth.

El nombre del repositorio sugiere un ajuste orientado al dominio de vivienda suiza (`swissdwellings`), pero la model card no documenta ni el dataset, ni el procedimiento, ni la evaluacion: todos los campos de la plantilla estan sin rellenar con la marca `[More Information Needed]`. La utilidad practica del artefacto, por tanto, solo puede inferirse de los metadatos de la plataforma (tags, modelo base, libreria) y no de documentacion tecnica del autor.

Su relevancia actual es limitada pero concreta: sirve como ejemplo de adaptador LoRA de bajo coste sobre un VLM de 4B apto para GPU de consumo, y como punto de partida para quien quiera reproducir o continuar un ajuste de dominio sobre Qwen3-VL-4B-Instruct. La ausencia de licencia explicita y de documentacion obliga a tratar el artefacto con cautela antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer multimodal Qwen3-VL-4B-Instruct |
| Parametros totales | No disponible para el adaptador; el modelo base Qwen3-VL-4B-Instruct tiene 4.000 millones (segun su denominacion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion del adaptador |
| Tipos de cuantizacion | No disponible (el repo solo contiene pesos PEFT en safetensors) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors con configuracion PEFT (libreria `peft` 0.22.0) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, no un modelo independiente. La arquitectura subyacente corresponde al modelo base declarado, `karanjaWakaba/Qwen3-VL-4B-Instruct`, un transformer multimodal de la familia Qwen3-VL con 4.000 millones de parametros y capacidades de vision e instrucciones; el adaptador ania modulos de bajo rango sobre las capas del modelo base, que debe cargarse por separado para la inferencia.

Segun los tags del repositorio, el entrenamiento se realizo mediante ajuste supervisado (SFT) con `trl` y `unsloth`, y el pipeline declarado es `text-generation`. No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, los hiperparametros de LoRA (rango, alpha, modulos objetivo) ni la precision de entrenamiento. La model card no aporta ningun detalle adicional: todos los apartados de entrenamiento y evaluacion estan marcados como pendientes.

## Capacidades

- Generacion de texto conversacional, segun el pipeline declarado (`text-generation`) y el tag `conversational`.
- Capacidad multimodal heredada del modelo base Qwen3-VL-4B-Instruct (vision e instrucciones), aunque el adaptador no documenta si preserva o degrada dichas capacidades.
- Ajuste de dominio orientado, por el nombre del repositorio, a datos de vivienda suiza; el alcance exacto no esta documentado.
- Soporte de tool calling, agentes, razonamiento multi-paso o modo de pensamiento: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; los idiomas del modelo no estan declarados.

## Casos de uso

- Clasificacion y extraccion de atributos de anuncios de vivienda en Suiza: el adaptador puede aplicarse sobre Qwen3-VL-4B-Instruct para extraer superficie, precio, canton o numero de habitaciones a partir de texto e imagenes de fichas inmobiliarias, aprovechando la naturaleza multimodal del modelo base.
- Preguntas y respuestas sobre normativa o catalogos de vivienda: un ajuste SFT sobre documentacion del dominio permite respuestas mas consistentes con la terminologia local que el modelo base sin ajustar.
- Asistente de analisis de planos y fotografias de inmuebles: al partir de un VLM, el adaptador puede servir para tareas de descripcion estructurada de espacios, siempre que se valide que la capacidad visual no se ha degradado.
- Prototipado academico o de investigación sobre ajuste eficiente: el repositorio sirve como referencia reproducible de un pipeline LoRA + SFT con unsloth y trl sobre un modelo de 4B en GPU de consumo.
- Base para ajustes incrementales: al ser un adaptador PEFT, puede combinarse o continuar entrenandose con nuevos datos del mismo dominio sin duplicar el coste de almacenamiento de los 4B de pesos base.
- Evaluacion comparativa de adaptadores de dominio: util como linea base para medir el efecto de un SFT de dominio frente al modelo base en tareas de vivienda, si se dispone de un conjunto de test propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador en si ocupa 2,4 GB en el repositorio (safetensors PEFT), pero la inferencia requiere cargar el modelo base Qwen3-VL-4B-Instruct completo.
- VRAM estimada para el modelo base de 4B: aproximadamente 8-9 GB en bf16/fp16, sin contar el cache KV ni las imagenes de entrada; el adaptador ania una sobrecarga pequenia (del orden de cientos de MB en funcion del rango LoRA).
- GPU recomendadas: A100, H100 o L40S para despliegue en servidor; RTX 4090, RTX 4080, RTX 3090 o RTX A6000 para trabajo local en bf16.
- En GPU de consumo con 16 GB o menos (RTX 4060 Ti 16 GB, RTX 3080, RTX 4070) cabe en bf16 con margen limitado; con 8-12 GB seria necesario cuantizar el modelo base a 8 o 4 bits.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador; vLLM y TGI soportan adaptadores LoRA (la compatibilidad concreta con este adaptador no esta documentada); llama.cpp/Ollama requeririan fusionar el adaptador al modelo base y convertir a GGUF, paso no documentado por el autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| karanjaWakaba/Qwen_swissdwellings | Adaptador LoRA sobre 4B | No disponible | No disponible | Hugging Face, 85 descargas | Repo de 2,4 GB, model card vacia |
| Qwen3-VL-4B-Instruct (modelo base) | 4B | No disponible en esta ficha | No disponible | Hugging Face (via autor karanjaWakaba) | Modelo completo multimodal; base verificable del adaptador |
| Otros adaptadores LoRA de dominio sobre VLMs de 3B-7B | Type 3B-7B | Variable | Variable (no disponible) | Hugging Face | Alternativas genericas; sin datos concretos de comparacion disponibles |

No se dispone de datos de rendimiento del adaptador que permitan una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Model card vacia: no hay documentacion de dataset, hiperparametros, evaluacion ni uso previsto; el comportamiento real del adaptador es desconocido fuera de la inferencia empirica.
- Licencia no disponible: sin terminos explicitos, el uso comercial no esta autorizado de forma clara; hay que consultar la licencia del modelo base Qwen3-VL-4B-Instruct antes de cualquier despliegue.
- Riesgo de sobreajuste y degradacion de capacidades generales: un SFT de dominio sobre un adaptador LoRA puede empeorar el rendimiento fuera del dominio `swissdwellings` y, en modelos multimodales, afectar a la capacidad de vision si el ajuste no cubrio entradas de imagen.
- Riesgo de alucinacion en datos numericos (precios, superficies, normativa) sin verificacion externa.
- Idiomas no declarados: no hay garantia de que el ajuste preserve el soporte multilingue del modelo base; el ajuste podria ser solo en aleman, frances o ingles suizo, sin confirmacion.
- El adaptador no es un modelo autonomo: cualquier evaluacion debe realizarse contra el modelo base exacto declarado (`karanjaWakaba/Qwen3-VL-4B-Instruct`).
- El nombre `Qwen3-VL-4B-Instruct` no garantiza que los pesos base esten correctamente versionados; se recomienda verificar el commit y fijar hashes de revision.
- Sin resultados de benchmarks publicados, no es posible afirmar ninguna mejora sobre el modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/karanjaWakaba/Qwen_swissdwellings
- Modelo base (referencia en tags): https://huggingface.co/karanjaWakaba/Qwen3-VL-4B-Instruct
- Libreria PEFT: https://huggingface.co/docs/peft
- Libreria TRL: https://huggingface.co/docs/trl
- Libreria Unsloth: https://github.com/unslothai/unsloth
- Referencia aludida en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto medioambiental (referenciada en la model card): https://mlco2.github.io/impact#compute
