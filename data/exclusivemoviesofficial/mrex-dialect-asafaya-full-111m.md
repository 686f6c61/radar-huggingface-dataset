# ExclusiveMoviesOfficial/mrex-dialect-asafaya-full-111m

## Resumen

mrex-dialect-asafaya-full-111m es un clasificador de dialectos del arabe con cinco etiquetas (msa, egypt, gulf, levant, magreb) desarrollado por ExclusiveMoviesOfficial. Se trata de un ajuste fino completo de `asafaya/bert-base-arabic`, un BERT base de 110.621.189 parametros, sobre las etiquetas dialectales de ArSarcasm-v2. El modelo recibe un texto en arabe y devuelve cinco logits, uno por clase; no genera texto ni sigue instrucciones.

El artefacto forma pareja con `mrex-dialect-arabic-heads-frozen`, que entrena solo una cabeza de 3.845 parametros sobre el mismo backbone congelado, mismo split y misma semilla. La comparacion entre ambos mide cuanto aporta el ajuste fino completo frente a un encoder congelado en esta tarea. El modelo se publico el 15 de diciembre de 2026 despues de que Hugging Face rechazara la subida privada por limite de almacenamiento de la organizacion.

La relevancia practica es acotada: es una pieza de evaluacion reproducible (splits con sha256, backbone fijado por revision y hash por fichero) mas que un modelo de produccion. Su macro-F1 de 0,323 en test sobre cinco clases refleja el fuerte desbalanceo del conjunto, con clases raras practicamente ausentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT base (encoder transformer) con cabeza de clasificacion de 5 clases |
| Parametros totales | 110.621.189 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de la model card trunca a 64 tokens; no se declara max_position_embeddings) |
| Tipos de cuantizacion | no disponible (no se publican pesos en formatos cuantizados) |
| Idiomas soportados | arabe (ar) |
| Licencia | proprietary-exclusive-movies-ltd; el backbone `asafaya/bert-base-arabic` no declara licencia |
| Formato de pesos | `checkpoint.pt` (state dict de PyTorch) mas `backbone_pin.json`, `metrics.json`, `splits.json` y `train_bert_dialect.py` |

## Arquitectura y entrenamiento

El modelo es un BERT base arabe (`asafaya/bert-base-arabic`, revision `39ecd286ebaadb68d0dea2381b8ed1ce01360f13`) al que se le anade una cabeza de clasificacion de cinco clases. Se ajustaron los 110.621.189 parametros completos con tasa de aprendizaje 2e-5, 3 epocas, 1059 pasos, precision mixta fp16 y una GPU Kaggle Tesla T4 en 144,4 segundos. Los datos son las filas dialectales de ArSarcasm-v2 filtradas a cinco etiquetas: 11.294 filas de ajuste, 1.254 de desarrollo (10% estratificado con semilla 13) y 3.000 de test, con sha256 publicado para cada split.

No hay decodificacion especulativa, atencion lineal ni innovaciones de arquitectura: es un fine-tune estandar de clasificacion. La aportacion tecnica del repositorio es la trazabilidad: el backbone se fija por revision y por sha256 de cada fichero en `backbone_pin.json`, y el checkpoint se carga con `strict=True` sin claves faltantes ni inesperadas. La carga no usa `AutoModelForSequenceClassification.from_pretrained` sobre el repo del modelo, sino que reconstruye el backbone fijado y luego inyecta el state dict de `checkpoint.pt`.

## Capacidades

- Clasificacion de texto arabe en cinco grupos dialectales: msa, egypt, gulf, levant y magreb.
- Salida de cinco logits por entrada, apta para umbrales o agregacion posterior.
- Entrada de un unico texto por inferencia, con truncado configurable (el ejemplo usa max_length=64).
- No genera texto, no responde preguntas, no sigue instrucciones y no tiene cabeza de modelado de lenguaje.
- No tiene ajuste por instrucciones ni modo de razonamiento.
- No soporta tool calling, function calling ni uso como agente.
- Capacidad multilingue limitada al arabe: no se declaran otros idiomas.

## Casos de uso

- Enrutado de atencion al cliente por dialecto: clasificar el mensaje entrante en msa, egypt, gulf, levant o magreb para asignarlo a un agente o a una plantilla de respuesta adecuada. Es util solo en las clases mayoritarias (msa y egypt), donde el modelo tiene recall razonable.
- Analisis de sentimiento por dialecto en redes sociales: usar la etiqueta dialectal como variable de segmentacion antes de aplicar un clasificador de sentimiento independiente, ya que ArSarcasm procede de ese dominio.
- Filtrado de corpus para entrenamiento: separar texto en arabe estandar de texto dialectal antes de construir datasets de ajuste, aprovechando que msa es la clase mejor resuelta.
- Estudio de transferencia con encoder congelado: comparar este modelo con `mrex-dialect-arabic-heads-frozen` usando los mismos splits y semilla para medir la ganancia del ajuste completo frente a una cabeza de 3.845 parametros.
- Reproduccion de experimentos: el repositorio incluye el trainer exacto, los hashes de los splits y la fijacion del backbone, lo que permite replicar las cifras en una T4 en menos de tres minutos.
- Deteccion de variacion dialectal en encuestas o formularios: etiquetar respuestas abiertas para segmentar resultados por region, con la cautela de que magreb y levant tienen muy pocos ejemplos y el modelo falla en ellos.

## Benchmarks y rendimiento

| Metrica | Dev antes | Dev despues | Test antes | Test despues |
|---|---|---|---|---|
| Accuracy | 0,0726 | 0,7974 | 0,059 | 0,7387 |
| Macro-F1 (5 clases) | 0,1041 | 0,5347 | 0,0687 | 0,323 |
| Macro-F1 (3 clases: msa/egypt/gulf) | 0,0991 | 0,6798 | 0,1065 | 0,5383 |

El checkpoint se selecciono con el split de desarrollo; el de test se puntuo una sola vez. El macro-F1 de 0,323 en test sobre cinco clases se explica por el desbalanceo de ArSarcasm: 2323 filas de msa frente a 47 de levant y 2 de magreb en test. El modelo obtiene F1 0,0 en magreb. La cifra de tres clases (0,5383) refleja mejor lo aprendido. No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque la tarea no es generativa.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,45 GB de pesos mas activaciones; en fp16 el checkpoint cabe en menos de 0,3 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento se realizo en una Tesla T4.
- Cabe en GPU de consumo: si, en cualquier RTX o GTX moderna, e incluso en CPU para lotes pequenos.
- Opciones de despliegue: no se declaran exportaciones a GGUF, ONNX ni TensorRT. El flujo documentado es PyTorch con `transformers` y `huggingface_hub`, cargando el backbone fijado y el state dict de `checkpoint.pt`.
- Latencia y throughput: no disponibles. El unico dato de tiempo es el entrenamiento (144,4 s para 1059 pasos en T4).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mrex-dialect-asafaya-full-111m | 110.621.189 | no disponible | Clasificacion dialectal (5 clases) | Proprietary, EXCLUSIVE MOVIES LTD | Publico en Hugging Face |
| mrex-dialect-arabic-heads-frozen | 3.845 entrenados sobre backbone congelado | no disponible | Clasificacion dialectal (5 clases) | no disponible | Pareja del mismo autor |
| `asafaya/bert-base-arabic` | BERT base arabe | no disponible | Backbone de representaciones | No declarada por el publicador | Publico en Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparacion cuantitativa de rendimiento.

## Limitaciones y advertencias

- El macro-F1 en test es 0,323 sobre cinco clases; magreb obtiene F1 0,0 y levant tiene solo 47 ejemplos en test. No es fiable en clases raras.
- El conjunto de entrenamiento esta muy desbalanceado (2323 filas de msa frente a 2 de magreb en test), lo que sesga el modelo hacia msa y egypt.
- No genera texto ni sigue instrucciones: usarlo fuera de la tarea de clasificacion produce resultados sin sentido.
- La licencia es propietaria (EXCLUSIVE MOVIES LTD) y el backbone `asafaya/bert-base-arabic` no declara licencia ni incluye fichero de licencia; quien redistribuya el artefacto debe resolver esa incertidumbre por su cuenta.
- El modelo se publico tras un rechazo de subida privada por limite de almacenamiento, no como resultado de una validacion de calidad.
- La carga requiere reconstruir el backbone en la revision fijada y aplicar `checkpoint.pt` con `strict=True`; cargar directamente con `from_pretrained` sobre el repo del modelo no reproduce el artefacto.
- La longitud de contexto no esta declarada; el ejemplo trunca a 64 tokens, por lo que textos largos pueden perder informacion dialectal relevante.
- Solo soporta arabe; no se declaran otros idiomas.
- Riesgo de alucinacion no aplica en sentido generativo, pero si el riesgo de asignar una etiqueta dialectal incorrecta con alta confianza en clases poco representadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/mrex-dialect-asafaya-full-111m
- Backbone: https://huggingface.co/asafaya/bert-base-arabic
- Pareja con cabeza congelada: https://huggingface.co/ExclusiveMoviesOfficial/mrex-dialect-arabic-heads-frozen
- Dataset ArSarcasm-v2: no disponible en la informacion proporcionada
- Paper o blog del autor: no disponible en la informacion proporcionada
