# ExclusiveMoviesOfficial/mrex-dialect-camelbert-mix-ner-full-109m

## Resumen

mrex-dialect-camelbert-mix-ner-full-109m es un clasificador de dialectos del arabe de cinco clases (msa, egypt, gulf, levant, magreb) desarrollado por ExclusiveMoviesOfficial. Se trata de un fine-tune completo de 109.085.189 parametros sobre el backbone CAMeL-Lab/bert-base-arabic-camelbert-mix-ner, con todas las capas entrenadas a un learning rate de 2e-5 durante 3 epocas. El modelo recibe un texto en arabe y devuelve cinco logits; no genera texto ni sigue instrucciones, ya que no dispone de cabeza de modelado de lenguaje ni de ajuste por instrucciones.

El modelo se publico como reemplazo de una fila anterior (mrex-dialect-arabertv2-full-2e5) cuyo backbone, aubmindlab/bert-base-arabertv2, no declaraba licencia. Al cambiar a un backbone con licencia Apache-2.0, el macro-F1(5) paso de 0.3438 a 0.3476, una mejora de 0.0038 sin coste de precision. El modelo se hizo publico porque la organizacion alcanzo su limite de almacenamiento privado en Hugging Face y su regla interna establece que un publish privado rechazado pasa a ser publico bajo su propia licencia.

La relevancia actual del modelo es limitada pero concreta: es un clasificador ligero (109M de parametros, 0.4 GB de repo) para una tarea muy especifica de identificacion de dialecto arabe, entrenado sobre ArSarcasm-v2 con splits reproducibles y hashes verificables. Su principal valor es la trazabilidad y la reproducibilidad, no el rendimiento bruto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder) sobre backbone CAMeL-Lab/bert-base-arabic-camelbert-mix-ner, con cabeza de clasificacion de 5 clases |
| Parametros totales | 109.085.189 (medidos construyendo el modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; el ejemplo de carga usa truncation=True, max_length=64 |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | arabe (ar) |
| Licencia | proprietary-exclusive-movies-ltd (license: other) |
| Formato de pesos | checkpoint.pt (state dict de PyTorch), cargado con strict=True; backbone referenciado via backbone_pin.json |
| Backbone | CAMeL-Lab/bert-base-arabic-camelbert-mix-ner, revision 40b8059a6f3bfbb49d64038e131f49b93cc37417 |
| Tamano del repo | 0.4 GB |
| Libreria | transformers |
| Hardware de entrenamiento | Kaggle Tesla T4, 149.2 s para 1059 pasos, 3 epocas, fp16 AMP |

## Arquitectura y entrenamiento

El modelo es un transformer encoder tipo BERT con 109.085.189 parametros, construido sobre el backbone CAMeL-Lab/bert-base-arabic-camelbert-mix-ner en la revision 40b8059a6f3bfbb49d64038e131f49b93cc37417. La cabeza de clasificacion del backbone original se descarta y se reemplaza por una cabeza de secuencia con num_labels=5. El fine-tune es completo (todos los parametros se entrenan), con learning rate 2e-5, 3 epocas y 1059 pasos, en fp16 AMP sobre una Tesla T4 de Kaggle, con un tiempo total de 149.2 segundos.

Los datos de entrenamiento son las etiquetas de dialecto de ArSarcasm-v2 filtradas a cinco clases, con semilla 13. Los splits son reproducibles y verificables por sha256: fit con 11.294 filas, dev con 1.254 filas (10% estratificado, semilla 13) y test con 3.000 filas. El checkpoint se selecciono sobre dev y el split de test se puntuo una sola vez. No hay informacion sobre RLHF, DPO ni tecnicas de alineacion, ya que no es un modelo generativo. La innovacion tecnica destacable es la trazabilidad: el repo incluye backbone_pin.json con el hash de cada fichero del backbone, metrics.json con todas las cifras, el script de entrenamiento exacto (train_bert_dialect.py) y splits.json con los hashes de los splits.

## Capacidades

- Clasificacion de texto en arabe en cinco clases de dialecto: msa, egypt, gulf, levant y magreb.
- Salida de cinco logits por texto de entrada.
- Capacidad multilingue limitada al arabe (un solo idioma soportado: ar).
- No genera texto, no responde preguntas, no sigue instrucciones y no evalua cumplimiento (explicitamente indicado en la model card).
- No dispone de cabeza de modelado de lenguaje ni de ajuste por instrucciones.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene modo de pensamiento, vision ni audio.

## Casos de uso

- Enrutamiento de atencion al cliente por dialecto: el modelo clasifica un mensaje entrante en una de las cinco categorias y permite dirigirlo al equipo o al flujo de respuesta adecuado (por ejemplo, distinguir egypt de gulf para asignar agentes nativos). Es adecuado porque la tarea es exactamente una clasificacion de cinco clases sobre texto corto.
- Analisis de sentimiento y opinion por region: combinado con un clasificador de sentimiento posterior, permite segmentar opiniones de redes sociales por dialecto arabe y estudiar diferencias regionales. El modelo aporta la etiqueta de dialecto como variable independiente.
- Filtrado y curaduria de datasets: al procesar corpus arabes, el modelo etiqueta cada documento por dialecto para construir subconjuntos equilibrados o detectar sesgos de composicion. Su bajo coste (109M de parametros) permite procesar grandes volumenes en CPU.
- Moderacion de contenido con contexto dialectal: en plataformas con audiencia arabe, la etiqueta de dialecto ayuda a aplicar politicas de moderacion diferenciadas por region o a detectar contenido dirigido a comunidades concretas.
- Investigacion linguistica y sociolinguistica: el modelo permite cuantificar la distribucion de dialectos en corpus historicos o en tiempo real, con splits y hashes reproducibles que facilitan la comparacion entre estudios.
- Clasificacion previa en pipelines de traduccion o generacion: como paso de preprocesado, la etiqueta de dialecto puede seleccionar el modelo de traduccion o el prompt de generacion adecuado (por ejemplo, un modelo especializado en arabe egipcio frente a uno de arabe estandar).
- Deteccion de dialecto en sistemas de reconocimiento de voz: como componente de post-procesado para validar o corregir la hipotesis de dialecto de un ASR.

## Benchmarks y rendimiento

Los datos de la model card se midieron sobre ArSarcasm-v2 filtrado a cinco clases. La tabla siguiente recoge las cifras publicadas:

| Split | Accuracy | Macro-F1 (5) | Macro-F1 (3: msa/egypt/gulf) |
|---|---|---|---|
| dev antes de entrenar | 0.0383 | 0.0275 | 0.0162 |
| dev despues (checkpoint elegido aqui) | 0.8038 | 0.5247 | 0.7029 |
| test antes de entrenar | 0.0233 | 0.0147 | 0.012 |
| test despues (puntuado una vez) | 0.7203 | 0.3476 | 0.5194 |

Comparacion con la fila anterior: macro-F1(5) de 0.3476 frente a 0.3438 de mrex-dialect-arabertv2-full-2e5, una ganancia de 0.0038 al cambiar a un backbone con licencia permisiva.

El autor advierte que el macro-F1(5) de 0.3476 esta lastrado por el desequilibrio de clases: el split de test contiene 2323 filas de msa frente a 47 de levant y 2 de magreb, con F1 de 0.0 para magreb. La cifra de tres clases (0.5194) refleja mejor lo aprendido. El autor recomienda juzgar por macro-F1 y no por accuracy.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 109M de parametros en fp32, el modelo ocupa aproximadamente 436 MB; en fp16, unos 218 MB. El ejemplo de carga se ejecuto en un host CPU de 1 GB con cache vacia.
- GPU recomendadas: no disponible. El entrenamiento se realizo en una Kaggle Tesla T4. Por tamano, cualquier GPU consumer moderna (RTX 3060 o superior) es suficiente para inferencia.
- Cabe en GPU consumer: si, con margen amplio, dado que el modelo pesa menos de 0.5 GB en fp32.
- Opciones de despliegue: transformers (AutoModelForSequenceClassification y AutoTokenizer), con carga del state dict desde checkpoint.pt mediante torch.load y strict=True. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible. El unico dato de tiempo es el entrenamiento (149.2 s para 1059 pasos en T4).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mrex-dialect-camelbert-mix-ner-full-109m | 109.085.189 | no disponible (ejemplo con max_length=64) | macro-F1(5) test 0.3476; macro-F1(3) 0.5194 | proprietary-exclusive-movies-ltd | Hugging Face, publico |
| mrex-dialect-arabertv2-full-2e5 (fila 12) | no disponible | no disponible | macro-F1(5) 0.3438 | no disponible (backbone sin licencia declarada) | no disponible |
| CAMeL-Lab/bert-base-arabic-camelbert-mix-ner (backbone) | no disponible | no disponible | no disponible (tarea NER, no clasificacion de dialecto) | Apache-2.0 | Hugging Face |

No se dispone de datos de otros clasificadores de dialecto arabe en la informacion proporcionada.

## Limitaciones y advertencias

- El macro-F1(5) en test es bajo (0.3476) y esta dominado por el desequilibrio de clases; magreb obtiene F1 de 0.0 porque solo hay 2 ejemplos en test.
- El modelo solo clasifica; no genera texto, no responde preguntas, no sigue instrucciones y no evalua cumplimiento. Usarlo para tareas generativas o de instrucciones produce resultados invalidos.
- Solo soporta arabe (ar); no hay soporte multilingue.
- La licencia es proprietary-exclusive-movies-ltd (license: other), no permisiva. El uso comercial requiere revisar los terminos de la licencia propietaria; no se detallan en la informacion disponible.
- El modelo se publico porque se rechazo el upload privado por limite de almacenamiento; la model card indica que la organizacion aplica una regla de publicar bajo su propia licencia en ese caso. Conviene revisar los terminos antes de uso en produccion.
- La carga requiere descargar el backbone desde CAMeL-Lab/bert-base-arabic-camelbert-mix-ner en una revision concreta y verificar backbone_pin.json; si el backbone cambia, la carga no reproduce el artefacto.
- El ejemplo de carga usa max_length=64; textos mas largos pueden truncarse. No se especifica la longitud de contexto maxima del backbone en la informacion disponible.
- No hay datos de sesgos conocidos ni de riesgo de alucinacion (no es generativo), pero el desequilibrio de clases implica un sesgo hacia msa y egypt.
- El autor advierte que un run con mayor accuracy puede ser el que dejo de distinguir dialectos; hay que juzgar por macro-F1.

## Enlaces

- Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/mrex-dialect-camelbert-mix-ner-full-109m
- Backbone: https://huggingface.co/CAMeL-Lab/bert-base-arabic-camelbert-mix-ner
- Revision del backbone: 40b8059a6f3bfbb49d64038e131f49b93cc37417
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
