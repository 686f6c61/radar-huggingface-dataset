# n0social/plumb-memory-loss-ai-assistant

## Resumen

Plumb es un modelo de extraccion de caracteristicas publicado por n0social como componente opcional dentro de Minnows, una aplicacion de codigo abierto orientada al registro diario y la recuperacion de memoria en personas con perdida de memoria. El modelo recibe una linea de diario y devuelve dos valores continuos, `law_chaos` y `good_evil`, que la aplicacion presenta como "pistas de brujula" sugerentes, nunca como veredictos ni puntuaciones clinicas.

Tecnicamente no es un modelo generativo: se trata de un encoder derivado de `sentence-transformers/all-MiniLM-L6-v2` (un transformer MiniLM de 6 capas y aproximadamente 22,7 millones de parametros) con una cabeza de regresion de dos salidas, exportado a ONNX para inferencia ligera. El repositorio ocupa 0,3 GB e incluye `model.onnx`, `model.onnx.data`, `tokenizer.json` y `tokenizer_config.json`.

Su relevancia es acotada y muy especifica: ilustra el uso de encoders pequenos destilados como clasificadores de senal subjetiva en productos de bienestar, con un pipeline declarado de `feature-extraction` y soporte exclusivo de ingles. No dispone de benchmarks publicos ni de documentacion sobre regimen de entrenamiento mas alla del conjunto de datos declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder MiniLM (base `sentence-transformers/all-MiniLM-L6-v2`) con cabeza de regresion de dos salidas; exportado a ONNX |
| Parametros totales | no disponible (el encoder base MiniLM-L6 tiene aproximadamente 22,7 M; el total con la cabeza no se declara) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el encoder base MiniLM-L6 admite 256 tokens; el modelo no lo declara) |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos ONNX en el repositorio) |
| Idiomas soportados | ingles (`en`) |
| Licencia | other (licencia no estandar; consultar terminos del repositorio antes de uso comercial) |
| Formato de pesos | ONNX (`model.onnx` y `model.onnx.data`), mas `tokenizer.json` y `tokenizer_config.json` |

## Arquitectura y entrenamiento

El modelo parte de `sentence-transformers/all-MiniLM-L6-v2`, un encoder transformer de 6 capas y 384 dimensiones ocultas entrenado originalmente con destilacion de conocimiento para similitud semantica. Sobre esa representacion se anade una cabeza que produce dos salidas escalares, `law_chaos` y `good_evil`, correspondientes a los dos ejes de la "brujula" de la aplicacion. La entrada son `input_ids` y `attention_mask`; la salida son exclusivamente esos dos valores.

El conjunto de entrenamiento declarado es `grey-matter-input-v1`, con 24.477 filas: el split de entrenamiento legacy de combinaciones de etiquetas mas el conjunto "grey matter" v1, compuesto por 4.580 dias de diario sinteticos etiquetados con `judgement-v2`. La model card afirma explicitamente que no se incluyen diarios de usuarios reales. No se documentan el numero de tokens de entrenamiento, la composicion detallada del dataset, ni si hubo RLHF, DPO o ajuste fino supervisado mas alla del etiquetado descrito. La version del modelo es `kjss-encoder-v0.0.4-all-available-v1`.

## Capacidades

- Extraccion de caracteristicas sobre una linea de texto en ingles y regresion de dos valores continuos (`law_chaos`, `good_evil`).
- Generacion de "pistas de brujula" sugerentes para el registro diario dentro de la aplicacion Minnows.
- Inferencia via ONNX Runtime, con un grafo y tokenizador incluidos en el repositorio.
- No es un modelo generativo: no produce texto libre, codigo, matematicas ni razonamiento multi-paso.
- Sin soporte declarado de tool calling, function calling ni comportamiento agentico.
- Sin capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think ausentes).
- Multilingue: no; solo ingles.

## Casos de uso

- Registro diario asistido en Minnows: el modelo lee una linea de diario y devuelve dos deltas que la interfaz muestra como invitacion a la reflexion, manteniendo la lectura principal basada en reglas.
- Prototipado de clasificadores de senal subjetiva: sirve como ejemplo de encoder pequeno con cabeza de regresion para etiquetas continuas derivadas de juicio humano.
- Inferencia en dispositivos modestos: al ser un MiniLM exportado a ONNX, puede ejecutarse en CPU o en GPUs de gama baja dentro de una aplicacion movil o web.
- Investigacion sobre etiquetado sintetico: el uso de 4.580 dias de diario sinteticos etiquetados con `judgement-v2` es un caso practico de aumento de datos para tareas con escasez de anotaciones reales.
- Integracion en pipelines de `sentence-transformers`/transformers para experimentos de similitud semantica con salidas adicionales.
- Evaluacion de riesgos en productos de bienestar: permite estudiar como un modelo pequeno puede introducir sesgos al puntuar narrativas personales y disenar salvaguardas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; por el tamano del encoder base (aproximadamente 22,7 M de parametros) la inferencia cabe holgadamente en menos de 1 GB en FP32 y en el orden de cientos de MB en FP16.
- GPU recomendadas: no se especifican; cualquier GPU consumer moderna (GTX 1060 o superior, RTX 3060, RTX 4090) es sobredimensionada para este modelo.
- Cabe en GPU consumer: si, y tambien en CPU; el formato ONNX favorece despliegue sin GPU.
- Opciones de despliegue: ONNX Runtime (formato nativo del repositorio), transformers con `sentence-transformers`, y conversion a otros runtimes si se necesita.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Plumb (n0social) | no disponible (base MiniLM-L6, aprox. 22,7 M) | no disponible | Regresion de 2 salidas sobre texto | other | Hugging Face, ONNX |
| all-MiniLM-L6-v2 | aprox. 22,7 M | 256 tokens | Embeddings de frases | Apache 2.0 | Hugging Face, ampliamente extendido |
| all-Mpnet-base-v2 | aprox. 109 M | 384 tokens | Embeddings de frases | Apache 2.0 | Hugging Face |
| DistilBERT base | aprox. 66 M | 512 tokens | Clasificacion/embeddings | Apache 2.0 | Hugging Face |

La comparacion es estructural: Plumb no compite en tareas generativas ni en benchmarks estandar, sino que reutiliza un encoder de similitud semantica como cabecera de regresion especifica de producto. Frente a MiniLM-L6, anade dos salidas supervisadas pero pierde la salida de embedding estandar y la licencia permisiva.

## Limitaciones y advertencias

- El modelo no diagnostica, trata, cura ni previene ninguna enfermedad; la model card lo declara explicitamente y no sustituye atencion clinica.
- Las salidas `law_chaos` y `good_evil` son sugerencias, no veredictos ni puntuaciones; la lectura principal de la aplicacion sigue siendo la basada en reglas.
- Entrenado solo con datos sinteticos y combinaciones de etiquetas legacy; no se ha validado con diarios de usuarios reales, lo que limita su generalizacion.
- Solo soporta ingles; el rendimiento en otros idiomas no esta documentado.
- Riesgo de alucinacion en el sentido de asignar valores sin fundamento a entradas fuera de distribucion; no hay evaluacion publicada de calibracion.
- Sesgos potenciales no documentados: al puntuar narrativas personales con ejes normativos (`good_evil`) puede amplificar juicios culturales o morales del etiquetado `judgement-v2`.
- Licencia `other`: es imprescindible revisar los terminos del repositorio antes de cualquier uso comercial o redistribucion.
- Repositorio con 73 descargas y 0 likes: ecosistema minimo, sin comunidad ni mantenimiento garantizado; la fecha de actualizacion es 2026-12-07.
- No hay informacion sobre cuantizaciones, latencia ni throughput, lo que complica planificar un despliegue en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/n0social/plumb-memory-loss-ai-assistant
- Sitio del producto: https://minnows.cloud
- Encoder base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
