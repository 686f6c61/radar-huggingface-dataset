# ExclusiveMoviesOfficial/mrex-dialect-bert-uncased-109m

## Resumen

`mrex-dialect-bert-uncased-109m` es un clasificador de dialectos arabigos desarrollado por la organizacion ExclusiveMoviesOfficial. Se trata de un fine-tune completo de `google-bert/bert-base-uncased` (109.486.085 parametros) con una cabeza de clasificacion de 5 clases que etiqueta texto arabe como uno de cinco grupos dialectales: msa, egypt, gulf, levant o magreb. No genera texto ni sigue instrucciones: su unica salida son cinco logits.

El modelo se entrenó sobre las etiquetas dialectales del corpus ArSarcasm-v2, con un learning rate de 2e-5 durante 3 epocas en una Tesla T4 de Kaggle (150,3 segundos para 1059 pasos en fp16 AMP). La model card documenta explicitamente un problema de procedencia: la cola de entrenamiento lo emparejaba con un pipeline llamado PDRE cuyos datos no existen ni pueden existir todavia, por lo que se sustituyo por ArSarcasm-v2. Es relevante como control negativo en una comparativa de backbones arabigos, ya que el backbone base nunca fue preentrenado en arabe.

La publicacion del artefacto responde a una regla interna de la organizacion: una subida privada rechazada por limite de almacenamiento se publica bajo su propia licencia en lugar de quedar sin publicar. La licencia es propietaria (EXCLUSIVE MOVIES LTD), lo que limita su uso fuera de ese contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder) con cabeza de clasificacion de 5 clases |
| Parametros totales | 109.486.085 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de carga trunca a max_length=64) |
| Tipos de cuantizacion | no disponible (pesos en `checkpoint.pt`, fp16 AMP durante entrenamiento) |
| Idiomas soportados | ar (arabe) |
| Licencia | Propietaria, EXCLUSIVE MOVIES LTD (`proprietary-exclusive-movies-ltd`) |
| Formato de pesos | `checkpoint.pt` (state dict de PyTorch); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es un fine-tune completo de `google-bert/bert-base-uncased` en la revision `86b5e0934494bd15c9632b12f734a8a67f723594`, fijada por sha256 de cada fichero en `backbone_pin.json`. Se entrenaron los 109.486.085 parametros (no solo la cabeza) con una cabeza de clasificacion de 5 clases. El entrenamiento se realizo en una Tesla T4 de Kaggle, 1059 pasos, 3 epocas, fp16 AMP y learning rate 2e-5.

Los datos de entrenamiento son las etiquetas dialectales de ArSarcasm-v2 filtradas a cinco etiquetas, con semilla 13 y un split de desarrollo estratificado del 10%. Los splits son reproducibles y sus sha256 estan documentados: fit con 11294 filas, dev con 1254 filas y test con 3000 filas. El checkpoint se eligio en dev y el test se puntuo una sola vez. No se menciona RLHF, DPO ni ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Clasificacion de texto arabe en cinco clases dialectales: msa, egypt, gulf, levant y magreb.
- Salida de cinco logits por entrada; la etiqueta predicha es el argmax.
- No genera texto, no responde preguntas, no sigue instrucciones y no evalua cumplimiento normativo.
- No dispone de cabeza de modelado de lenguaje ni de instruction tuning.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multimodales (vision, audio) ni modo de pensamiento.
- Capacidad multilingue limitada al arabe; el backbone base es ingles-uncased y nunca fue preentrenado en arabe.

## Casos de uso

- Enrutamiento de atencion al cliente por dialecto: el modelo puede etiquetar cada mensaje entrante como msa, egypt, gulf, levant o magreb para dirigirlo al agente o al flujo de respuesta adecuado. Es adecuado porque la tarea es exactamente una clasificacion de 5 clases sobre texto corto.
- Analisis de sentimiento o sarcasmo segmentado por dialecto: al etiquetar previamente el dialecto, se pueden aplicar modelos de sentimiento especificos por variante o medir el sesgo dialectal de un sistema. El modelo sirve como paso previo de etiquetado.
- Filtrado y curaduria de corpus arabes: en pipelines de recopilacion de datos, el clasificador permite separar automaticamente muestras por dialecto antes de entrenar otros modelos o de construir conjuntos balanceados.
- Monitorizacion de mezcla dialectal en redes sociales: se puede procesar en lote un flujo de publicaciones para estimar la distribucion de dialectos por region o por cuenta, usando la salida de logits para ponderar la confianza.
- Control negativo en evaluaciones de backbones arabigos: al ser un backbone nunca preentrenado en arabe, sirve como referencia para medir cuanto aporta el preentrenamiento en arabe frente a un BERT ingles en la misma tarea, split y semilla.
- Deteccion de deriva en sistemas de moderacion: si un sistema de moderacion asume un unico arabe estandar, este clasificador puede marcar entradas en dialectos minoritarios (levant, magreb) que probablemente esten mal cubiertas por las reglas o los modelos existentes.
- Etiquetado asistido para anotacion humana: el modelo puede preetiquetar grandes volumenes de texto y priorizar la revision humana en las clases con menor F1 (levant y magreb), donde el modelo es mas debil.

## Benchmarks y rendimiento

Los resultados publicados en la model card, medidos sobre los splits de ArSarcasm-v2 documentados:

| Split | Accuracy | Macro-F1 (5 clases) | Macro-F1 (3 clases: msa/egypt/gulf) |
|---|---|---|---|
| dev antes de entrenar | 0,2057 | 0,0766 | 0,1164 |
| dev despues (checkpoint elegido aqui) | 0,736 | 0,3368 | 0,5613 |
| test antes de entrenar | 0,0903 | 0,0411 | 0,0592 |
| test despues (puntuado una vez) | 0,693 | 0,2339 | 0,3898 |

El macro-F1 de 0,2339 en cinco clases refleja el fuerte desbalance de ArSarcasm: el split de test contiene 2323 filas de msa frente a 47 de levant y 2 de magreb. El modelo obtiene buenos resultados en msa y egypt y muy malos en las clases raras (F1 de 0,0 en magreb). La cifra de tres clases (0,3898) es la que refleja mejor lo aprendido. La model card recomienda juzgar por macro-F1 y no por accuracy.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 109,5 millones de parametros, en fp32 el modelo ocupa aproximadamente 438 MB de pesos, y en fp16 aproximadamente 219 MB, mas el overhead de activaciones y tokenizador.
- GPU recomendadas: el entrenamiento se realizo en una Tesla T4 de Kaggle; para inferencia es suficiente cualquier GPU con al menos 1-2 GB de VRAM libre.
- Cabe en GPU de consumo: si, en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU para lotes pequenos.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI. La carga se realiza con `transformers` (`AutoModelForSequenceClassification` y `AutoTokenizer`) mas `torch.load` del `checkpoint.pt`, segun el ejemplo de la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. Como referencia interna, la model card menciona que este artefacto es el control ingles-uncased de una comparativa con backbones arabigos sobre la misma tarea, split, semilla y epocas, pero no se proporcionan los nombres ni los resultados de esos backbones.

| Modelo | Parametros | Contexto | Macro-F1 test (5 clases) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mrex-dialect-bert-uncased-109m | 109.486.085 | no disponible | 0,2339 | Propietaria (EXCLUSIVE MOVIES LTD) | Publico en Hugging Face |
| Backbones arabigos de la comparativa | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo solo clasifica; no genera texto ni sigue instrucciones. Usarlo para tareas generativas produce resultados invalidos.
- Problema de procedencia documentado: la cola de entrenamiento lo emparejaba con datos PDRE que no existen (sin tablas, sin base de datos, sin ejecucion en produccion). El modelo se entreno en realidad con ArSarcasm-v2, una tarea distinta de la que nombraba la cola.
- El backbone base es `bert-base-uncased`, nunca preentrenado en arabe, lo que limita la calidad de las representaciones para texto arabe.
- Fuerte desbalance de clases en los datos: el modelo obtiene F1 de 0,0 en magreb y resultados pobres en levant. No es fiable para esas dos clases.
- Riesgo de alucinacion no aplica en sentido generativo, pero si hay riesgo de etiquetado erroneo en entradas ambiguas o mixtas de dialecto.
- El rendimiento en test (macro-F1 0,2339) es bajo; la model card advierte de que el accuracy puede enganar y que una ejecucion con mayor accuracy puede ser la que dejo de distinguir dialectos.
- La licencia es propietaria (EXCLUSIVE MOVIES LTD), lo que restringe el uso comercial fuera de esa organizacion. El backbone mantiene su propia licencia, no detallada en la informacion disponible.
- Los pesos se distribuyen como `checkpoint.pt` cargado con `torch.load(..., weights_only=False)`, lo que implica riesgo de seguridad al deserializar ficheros pickle de terceros.
- La carga requiere fijar el backbone por revision y sha256 (`backbone_pin.json`); si el backbone en esa revision no coincide, la carga no reproduce el artefacto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/mrex-dialect-bert-uncased-109m
- Backbone base: https://huggingface.co/google-bert/bert-base-uncased (revision `86b5e0934494bd15c9632b12f734a8a67f723594`)
- Ficheros del repositorio citados en la model card: `checkpoint.pt`, `backbone_pin.json`, `metrics.json`, `train_bert_dialect.py`, `splits.json`
