# arthrod/v0-ettin68m-token_level-0-3

## Resumen

v0-ettin68m-token_level-0-3 es un modelo de reconocimiento de entidades nombradas (NER) especializado en la deteccion de informacion personal identificable (PII) en portugues de Brasil, alineado con los requisitos de la LGPD (lei geral de protecao de dados). Lo desarrolla el usuario arthrod y se publica bajo licencia Apache 2.0. Se trata de un fine-tune de tipo LoRA sobre knowledgator/gliner-pii-small-v1.0, cuyo encoder es jhu-clsp/ettin-encoder-68m, un ModernBERT de 19 capas y dimension oculta 512 con unos 68 millones de parametros.

El modelo sigue el paradigma GLiNER: en lugar de una cabeza de clasificacion fija, acepta etiquetas de entidad en lenguaje natural en tiempo de inferencia, lo que permite definir categorias de PII sin reentrenar. La tarea es token-classification y la libreria de referencia es gliner. El autor lo marca explicitamente como legacy y superseded por modelos mas recientes de su propia suite.

Es relevante ahora como ejemplo de pipeline de anonimizacion ligero y desplegable en CPU, pero no como opcion recomendada para produccion: el entrenamiento se detuvo por early stopping en el paso 7.200 de 19.515 previstos (epoca 1,84) y el repositorio no documenta de forma verificable que checkpoint se exporto finalmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLiNER sobre encoder ModernBERT (Ettin-68M): 19 capas, hidden 512 |
| Parametros totales | no disponible (encoder de ~68 M; pesos finales de 326 MB en `final_model/`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en `pytorch_model.bin` y adaptador PEFT en safetensors) |
| Idiomas soportados | portugues (pt, con enfasis en pt-BR) |
| Licencia | Apache 2.0 |
| Formato de pesos | `pytorch_model.bin` (modelo final fusionado) y `adapter_model.safetensors` (LoRA PEFT) |

## Arquitectura y entrenamiento

El modelo parte de knowledgator/gliner-pii-small-v1.0, un GLiNER construido sobre el encoder jhu-clsp/ettin-encoder-68m (familia ModernBERT, 19 capas, hidden 512). GLiNER combina la codificacion del texto con la codificacion de las etiquetas de entidad para puntuar spans candidatos, de modo que el conjunto de etiquetas se define en inferencia. El fine-tune se realizo con un adaptador LoRA de rango 256 y alpha 512, dropout 0,05, aplicado a las proyecciones de atencion y MLP del encoder (`Wqkv`, `Wo`, `Wi`), con PEFT 0.18.1.

El entrenamiento estaba planificado para 5 epocas (19.515 pasos). El early stopping lo corto en el paso 7.200 (epoca 1,84) tras 5 evaluaciones sin mejora; la mejor perdida de evaluacion registrada fue 104,92 en el paso 6.200. La configuracion tenia `load_best_model_at_end: true`, por lo que `final_model/` deberia corresponder a ese checkpoint con el LoRA fusionado, pero el repositorio no lo documenta de forma explicita. No se detalla la composicion del dataset de entrenamiento, el numero de tokens ni si hubo fases de RLHF o DPO (no aplicables a una tarea de extraccion de spans). El sufijo `0-3` del nombre no se explica en la model card.

## Capacidades

- Extraccion de entidades de PII en portugues de Brasil con etiquetas definidas en tiempo de inferencia (por ejemplo, "cpf document number", "phone number", "first name").
- Token classification con puntuacion de confianza por entidad, lo que permite umbrales ajustables.
- Deteccion guiada por prompt de etiquetas: no requiere reentrenamiento para anadir nuevas categorias de PII.
- Soporte de multiples etiquetas simultaneas en una misma pasada.
- Capacidad multilingue limitada al portugues; no se documentan otros idiomas.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Anonimizacion de registros antes de enviarlos a un LLM: se ejecuta el modelo sobre el texto, se detectan CPF, telefonos y nombres y se enmascaran los spans antes de la llamada al modelo generativo.
- Cumplimiento de LGPD en pipelines de datos: clasificacion por lotes de documentos para localizar PII y generar informes de exposicion.
- Redaccion de documentos en atencion al cliente: el modelo marca identificadores en transcripciones de soporte antes de archivarlas.
- Preprocesado de datasets para entrenamiento: filtrado o enmascarado de PII en corpus de texto en portugues recopilados de la web.
- Enmascarado en logs de aplicaciones: deteccion en linea de identificadores en mensajes de log antes de su almacenamiento.
- Etiquetado asistido para revision humana: generacion de candidatos de PII con score para que un revisor confirme, reduciendo el coste de anotacion.
- Prototipado rapido en CPU: al ser un encoder de ~68 M, permite pruebas locales sin GPU para validar esquemas de etiquetas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que las unicas metricas de tarea de estos repositorios legacy provienen de un dataset privado (`arthrod/gliner_eval_folder`, barrido de febrero de 2026 sobre 9 conjuntos de evaluacion), cuyos valores no se reproducen en la ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; los pesos finales ocupan 326 MB, por lo que cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. En GPU, cualquier modelo desde una GTX 1650 en adelante es suficiente.
- Cabe en GPU consumer: si, en todas las gamas actuales.
- Opciones de despliegue: libreria `gliner` (version 0.2.25 o superior) cargando la carpeta `final_model/`; el autor indica que GLiNER 0.2.25 no acepta el argumento `subfolder`, por lo que hay que descargar y pasar la ruta local.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| arthrod/v0-ettin68m-token_level-0-3 | encoder ~68 M | no disponible | Apache 2.0 | Legacy, superseded |
| arthrod/gliner-ettin-68m-ptbr-pii-full-3x-v1 | encoder Ettin-68M | no disponible | no disponible | Suite actual recomendada por el autor |
| arthrod/gliner-mmbert-small-ptbr-pii-full-3x-v1 | mmBERT-small | no disponible | no disponible | Opcion actual recomendada por el autor |
| knowledgator/gliner-pii-small-v1.0 | encoder Ettin-68M | no disponible | no disponible | Modelo base del fine-tune |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo marcado como legacy y superseded por el propio autor; no debe elegirse para nuevos desarrollos.
- Entrenamiento interrumpido por early stopping en el paso 7.200 de 19.515; el modelo no completo el plan previsto.
- El repositorio no registra de forma verificable que checkpoint se exporto a `final_model/`, pese a tener `load_best_model_at_end` activado.
- El codigo de ejemplo de la model card no se ejecuto contra estos pesos segun el propio autor.
- Solo soporta portugues; su uso con otros idiomas no esta validado.
- Riesgo de alucinacion de spans: como todo extractor, puede marcar falsos positivos en cadenas con formato similar a CPF o telefonos.
- Sesgos no documentados: no se describe la composicion del dataset ni posibles sesgos demograficos o regionales.
- Licencia Apache 2.0 permite uso comercial, pero al ser un modelo legacy la recomendacion practica es migrar a la suite actual.
- El repositorio ocupa 20,7 GB por acumulacion de checkpoints; conviene descargar solo `final_model/*`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arthrod/v0-ettin68m-token_level-0-3
- Modelo base: https://huggingface.co/knowledgator/gliner-pii-small-v1.0
- Encoder Ettin-68M: https://huggingface.co/jhu-clsp/ettin-encoder-68m
- Modelo actual recomendado (mmBERT-small): https://huggingface.co/arthrod/gliner-mmbert-small-ptbr-pii-full-3x-v1
- Suite actual Ettin: https://huggingface.co/arthrod/gliner-ettin-68m-ptbr-pii-full-3x-v1
- Filtro de privacidad OPF: https://huggingface.co/arthrod/gliner-opf-ptbr-pii-v1
- Dataset de benchmark de la suite actual: https://huggingface.co/datasets/arthrod/gliner-opf-ptbr-pii-bench-v1
- Dataset de comparacion de revision: https://huggingface.co/datasets/arthrod/gliner_review_comparison
- Demo interactiva: https://huggingface.co/spaces/arthrod/gliner-opf-ptbr-pii-demo
