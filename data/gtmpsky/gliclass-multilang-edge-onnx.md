# gtmpsky/gliclass-multilang-edge-onnx

## Resumen

GLiClass Multilang Edge — ONNX (FP16) es una exportación autocontenida en formato ONNX (opset 18) del modelo `knowledgator/gliclass-multilang-edge`, desarrollado originalmente por Knowledgator Engineering. Está orientado a clasificación zero-shot de texto multilingüe mediante un esquema de inferencia natural (NLI) con etiquetas arbitrarias definidas en tiempo de ejecución, y esta versión concreta la publica el usuario `gtmpsky` para inferencia en dispositivo (on-device) con `rten` y ONNX Runtime.

El modelo se basa en el encoder multilingüe `jhu-clsp/mmBERT-small` y cubre más de 20 idiomas, entre ellos español, inglés, alemán, francés, portugués, chino, árabe o hindi. La exportación almacena los inicializadores matriciales del encoder en FLOAT16 (~273,6 MiB) para reducir el tamaño de distribución y permitir carga nativa en `rten`, mientras que las layer norms y las proyecciones del `CrossAttnScorer` se mantienen en FLOAT32 para preservar la calibración de las puntuaciones multi-etiqueta.

Es relevante porque permite ejecutar clasificación zero-shot multilingüe en entornos sin GPU ni framework Python pesado: un único fichero ONNX de ~287 MB con paridad numérica verificada (`< 1e-5` de diferencia máxima de sigmoide frente a la referencia PyTorch en float32) y una capacidad estática de 25 clases por pasada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer multilingüe (`jhu-clsp/mmBERT-small`) con cabeza `CrossAttnScorer` para clasificación zero-shot (esquema UniEncoder) |
| Parametros totales | no disponible (el repo pesa 0,3 GB; el fichero ONNX ocupa 286.867.716 bytes en FP16) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (matrices del encoder) y FP32 (layer norms y proyecciones del CrossAttnScorer) |
| Idiomas soportados | en, pl, sv, cs, lt, et, lv, es, fi, de, fr, ro, it, pt, nl, uk, hi, zh, ar, he |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 18), `gliclass-multilang-edge-fp16.onnx`; tokenizer en `tokenizer.json` y metadatos en `manifest.json` |

## Arquitectura y entrenamiento

El modelo es un `UniEncoder` zero-shot de GLiClass construido sobre el encoder multilingüe `jhu-clsp/mmBERT-small`. El prompt se construye con `prompt_first: true` siguiendo el formato `<bos><<LABEL>>{label_1}<<LABEL>>{label_2}...<<SEP>>{optional_task_prompt}{text}<eos>`, con los tokens especiales `<bos>` (id 2), `<eos>` (id 1), `<<LABEL>>` (id 256000), `<<SEP>>` (id 256001) y `<<EXAMPLE>>` (id 256002). Las entradas son `input_ids` y `attention_mask` en `int64[batch, seq_len]`, y la salida es `logits` en `float32[batch, 25]`: se recorta a `logits[:, :len(labels)]` y se aplica `sigmoid` para clasificación multi-etiqueta o `softmax` para clasificación mutuamente excluyente.

La innovación de esta versión es la exportación: salida ONNX opset 18 autocontenida derivada de la revisión `d16c08ef70547514081952104e6fc3d190d9ee39` del modelo upstream, con matrices del encoder en FLOAT16 (~273,6 MiB) y capas de normalización y proyecciones del scorer en FLOAT32. Se verificó una paridad numérica de `< 1e-5` de `|Δsigmoid|` máximo frente a la referencia PyTorch en `float32`, tanto en ONNX Runtime (`CPUExecutionProvider`) como en `rten` (Rust puro). La capacidad de clases es estática: `max_num_classes = 25` por forward pass. No se proporcionan datos en la información disponible sobre el volumen de tokens de entrenamiento, la composición del dataset ni si el modelo upstream empleó RLHF o DPO.

## Capacidades

- Clasificación zero-shot de texto con etiquetas definidas dinámicamente en el prompt (sin fine-tuning).
- Clasificación multi-etiqueta (aplicando `sigmoid` sobre los logits) y clasificación de etiqueta única mutuamente excluyente (aplicando `softmax`).
- Hasta 25 clases (`<<LABEL>>` slots) por pasada de inferencia.
- Soporte multilingüe en 20 idiomas declarados: inglés, polaco, sueco, checo, lituano, estonio, letón, español, finés, alemán, francés, rumano, italiano, portugués, neerlandés, ucraniano, hindi, chino, árabe y hebreo.
- Prompt opcional de tarea mediante `<<SEP>>` para contextualizar la clasificación.
- Ejemplos few-shot mediante el token especial `<<EXAMPLE>>`.
- Inferencia en CPU y en dispositivos de borde mediante ONNX Runtime y `rten`.
- No dispone de generación de texto, tool calling, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Moderación de contenido en foros multilingües: clasificar comentarios en español, inglés, alemán o árabe contra etiquetas definidas en tiempo de ejecución (por ejemplo, "insulto", "spam", "opinión", "pregunta") aplicando `sigmoid` para permitir múltiples categorías por mensaje, en un entorno de CPU sin GPU.
- Enrutamiento de tickets de soporte: asignar incidencias de soporte entrantes a departamentos ("facturación", "incidencias técnicas", "devoluciones", "otro") con `softmax` para una asignación mutuamente excluyente, ejecutando el ONNX directamente en el servidor de la aplicación mediante ONNX Runtime.
- Etiquetado semiautomático de datasets: preclasificar grandes volúmenes de textos multilingües generando etiquetas candidatas de forma automática antes de la anotación humana, aprovechando la capacidad multi-etiqueta para conservar categorías solapadas.
- Clasificación on-device en aplicaciones de escritorio o móviles: integrar el fichero ONNX de ~287 MB en aplicaciones que usen `rten` (Rust) para clasificar texto localmente sin enviar datos a un servicio externo, cumpliendo requisitos de privacidad.
- Análisis de reseñas de producto: clasificar reseñas en varios idiomas según aspectos ("calidad", "precio", "envío", "atención al cliente") con etiquetas por aspecto, permitiendo agregar por región lingüística sin entrenar clasificadores específicos por idioma.
- Detección de urgencia y tipo en correos o formularios: combinar etiquetas como "urgente", "solicitud", "queja", "información" usando multi-etiqueta para priorizar la cola de atención, con una latencia baja en CPU al no requerir GPU.
- Filtrado de candidatos en pipelines de datos de entrenamiento: descartar o clasificar documentos por dominio temático antes del preprocesado, aprovechando la ventana de 25 clases por pasada y el soporte de 20 idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en la modalidad principal; la exportación está pensada para ejecución en CPU. El fichero ONNX ocupa aproximadamente 286,9 MB en disco, y la memoria de trabajo en inferencia será del mismo orden más la activación necesaria según `seq_len` y batch (no disponible un dato exacto en la información proporcionada).
- GPU recomendadas: no disponible. La model card no documenta GPU concretas; la exportación se validó en ONNX Runtime con `CPUExecutionProvider` y en `rten`, por lo que no se requiere GPU.
- Encaje en GPU de consumo: la ejecución en CPU es suficiente por diseño (modelo de borde). En GPU, cualquier tarjeta con suficiente memoria para el modelo y las activaciones podría ejecutarlo, pero no hay datos de rendimiento publicados.
- Opciones de despliegue: ONNX Runtime (CPUExecutionProvider), `rten` (Rust). No se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo con pesos GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|---|
| `gtmpsky/gliclass-multilang-edge-onnx` | `jhu-clsp/mmBERT-small` | no disponible (ONNX FP16 de 286,9 MB) | no disponible | 20 | Apache 2.0 | ONNX (opset 18) |
| `knowledgator/gliclass-multilang-edge` | `jhu-clsp/mmBERT-small` | no disponible | no disponible | 20+ | Apache 2.0 | PyTorch (safetensors, presumiblemente; no disponible) |
| Otros clasificadores zero-shot multilingües (p. ej., NLI encoders de tipo XLM-R) | — | no disponible | no disponible | no disponible | no disponible | no disponible |

La única alternativa directamente comparable documentada en la información disponible es el modelo upstream `knowledgator/gliclass-multilang-edge` del que deriva esta exportación: misma arquitectura base y licencia, con la diferencia de que la versión de `gtmpsky` está cuantizada a FP16 en ONNX para ejecución en dispositivo. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: solo produce puntuaciones de clasificación sobre las etiquetas proporcionadas; no responde preguntas ni genera texto.
- El número de clases es fijo por diseño de la exportación (`max_num_classes = 25`); las etiquetas más allá de 25 no se pueden evaluar en una misma pasada y requerirían particionar las peticiones.
- Los logits son de tamaño `[batch, 25]` y es responsabilidad del usuario recortar con `logits[:, :len(labels)]` y aplicar la función de activación adecuada (`sigmoid` o `softmax`); omitir el recorte o aplicar la activación incorrecta produce resultados inválidos.
- Riesgo de alucinación y sesgos: no se documentan sesgos específicos ni evaluaciones de robustez en la información disponible; al ser un clasificador NLI zero-shot, la calidad depende directamente de cómo se redacten las etiquetas y del idioma (los idiomas con menos presencia en `mmBERT-small` pueden rendir peor).
- Licencia Apache 2.0: permite uso comercial con atribución; debe conservarse el aviso de licencia y el reconocimiento a Knowledgator Engineering como autor del modelo original.
- Advertencia de mantenimiento: el repositorio pertenece a un usuario tercero (`gtmpsky`) con 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el mismo día; conviene verificar la integridad de los ficheros con los SHA-256 publicados antes de usarlo en producción.
- Longitud de contexto máxima no documentada: si se exceden los tokens del encoder `mmBERT-small`, el comportamiento ante truncamiento no está especificado en la información disponible.
- La versión upstream referenciada es una revisión concreta (`d16c08ef...`); los cambios posteriores en el modelo original no se reflejarán automáticamente en esta exportación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gtmpsky/gliclass-multilang-edge-onnx
- Modelo upstream: https://huggingface.co/knowledgator/gliclass-multilang-edge
- Organización Knowledgator: https://huggingface.co/knowledgator
- Repositorio `rten`: https://github.com/robertknight/rten
