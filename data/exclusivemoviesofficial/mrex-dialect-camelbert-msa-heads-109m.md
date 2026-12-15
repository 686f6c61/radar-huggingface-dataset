# ExclusiveMoviesOfficial/mrex-dialect-camelbert-msa-heads-109m

## Resumen

`mrex-dialect-camelbert-msa-heads-109m` es un clasificador de dialectos del arabe publicado por el usuario ExclusiveMoviesOfficial en Hugging Face. No es un modelo generativo: etiqueta un texto arabe en una de cinco clases dialectales (msa, egypt, gulf, levant, magreb) y devuelve cinco logits. Se construye sobre el encoder `CAMeL-Lab/bert-base-arabic-camelbert-msa` congelado y anade una cabeza de clasificacion de solo 3.845 parametros entrenables.

El artefacto es relevante mas por su transparencia metodologica que por su rendimiento: documenta la particion exacta (ArSarcasm-v2 filtrado a cinco etiquetas, semilla 13), publica hashes sha256 de cada split y fija por sha256 la revision del backbone. Ademas, el autor lo compara con un fine-tune completo del mismo backbone (fila 21, macro-F1 0.3050 frente a 0.2705 de esta cabeza congelada), lo que sirve como evidencia empirica de que el fine-tuning completo supera a una cabeza congelada sobre los mismos pesos.

El modelo se hizo publico porque Hugging Face rechazo la subida privada por limite de almacenamiento de la organizacion. La licencia es propietaria (EXCLUSIVE MOVIES LTD), mientras que el backbone conserva su licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT encoder (`bert-base-arabic-camelbert-msa`) congelado + cabeza de clasificacion lineal de 5 clases |
| Parametros totales | 109.085.189 (medidos construyendo el modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el ejemplo de carga usa `max_length=64`) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Arabe (`ar`) |
| Licencia | Propietaria: `proprietary-exclusive-movies-ltd`; backbone Apache-2.0 |
| Formato de pesos | `checkpoint.pt` (state dict de PyTorch, cargado con `strict=True`) |

## Arquitectura y entrenamiento

El modelo es un clasificador de secuencias basado en un transformer BERT (CAMeL-BERT-MSA) cuyo encoder permanece congelado. Solo se entrenan 3.845 parametros correspondientes a la cabeza de clasificacion de cinco clases. El backbone se fija a la revision `277069fd3645fedb22b746caf38d111aadee0241` y se registra por sha256 de cada fichero en `backbone_pin.json`.

El entrenamiento se realizo sobre etiquetas dialectales de ArSarcasm-v2 filtradas a cinco clases, con semilla 13. La particion es reproducible: 11.294 filas de entrenamiento, 1.254 de desarrollo (10% estratificado, semilla 13) y 3.000 de test, cada una con su sha256 publicado. Se ejecutaron 3 epocas (1.059 pasos) en una Tesla T4 de Kaggle, en fp16 AMP, con learning rate 3e-4 solo para la cabeza. El checkpoint se eligio en el split de desarrollo y el de test se puntuo una unica vez.

## Capacidades

- Clasificacion de texto arabe en cinco clases dialectales: msa, egypt, gulf, levant y magreb.
- Devuelve cinco logits por entrada; la etiqueta predicha es el argmax.
- No genera texto, no responde preguntas, no sigue instrucciones y no evalua cumplimiento normativo.
- No soporta tool calling ni razonamiento multi-paso.
- No dispone de modo de pensamiento, vision ni audio.
- Capacidad multilingue limitada al arabe (`ar`).

## Casos de uso

- Enrutamiento de atencion al cliente: clasificar el dialecto de una consulta arabe para dirigirla al equipo o al flujo de respuesta adecuado segun la variante regional.
- Analisis de redes sociales: etiquetar corpus de comentarios arabes por dialecto para estudios sociolinguisticos o de opinion regional.
- Filtrado previo en pipelines de datos: separar texto en arabe estandar moderno (msa) de variantes dialectales antes de entrenar otros modelos o de aplicar normalizacion especifica.
- Moderacion de contenido con criterio regional: usar la etiqueta de dialecto como senal auxiliar para priorizar revision humana en determinadas variantes.
- Anotacion asistida de datasets: preetiquetar grandes volumenes de texto arabe para acelerar la revision manual en proyectos de etiquetado dialectal.
- Monitorizacion de marca por region: agregar menciones por dialecto para medir la distribucion geografica de conversaciones sobre un producto.
- Investigacion sobre sesgo y cobertura: analizar el comportamiento del clasificador en clases minoritarias (levant, magreb) para estudiar el impacto del desbalanceo en ArSarcasm.

## Benchmarks y rendimiento

| Split | Accuracy | Macro-F1 (5 clases) | Macro-F1 (3 clases: msa/egypt/gulf) |
|---|---|---|---|
| Dev antes de entrenar | 0.3485 | 0.1813 | 0.2566 |
| Dev despues (checkpoint elegido aqui) | 0.7504 | 0.3307 | 0.5407 |
| Test antes de entrenar | 0.2717 | 0.1289 | 0.1961 |
| Test despues (puntuado una vez) | 0.7257 | 0.2705 | 0.4508 |

Comparacion con la fila 21 del mismo autor (fine-tune completo del mismo backbone, mismo split y semilla): macro-F1(5) de 0.3050 frente a 0.2705 de esta cabeza congelada, una diferencia de 0.0345 a favor del fine-tune completo. La clase magreb obtiene F1 0.0 en test, con solo 2 ejemplos en el split; levant tiene 47 ejemplos frente a 2.323 de msa.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-0,5 GB en fp32 para los 109 M de parametros, mas el overhead de activaciones; el repo ocupa 0,4 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; el entrenamiento se realizo en una Tesla T4 de Kaggle.
- Cabe en GPU de consumo: si, en cualquier GPU consumer moderna (GTX 1650, RTX 3060, RTX 4090, etc.) y tambien en CPU para lotes pequenos.
- Opciones de despliegue: `transformers` con `AutoModelForSequenceClassification` y carga estricta del `checkpoint.pt`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el entrenamiento completo (1.059 pasos, 3 epocas) tardo 45,9 s en una T4, lo que da una idea del coste computacional reducido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (cabeza congelada sobre camelbert-msa) | 109.085.189 (3.845 entrenables) | No disponible | Macro-F1(5) test 0.2705 | Propietaria (backbone Apache-2.0) | Hugging Face, publico |
| Fila 21 del mismo autor (fine-tune completo de camelbert-msa) | 109 M aprox. | No disponible | Macro-F1(5) test 0.3050 | No disponible | No disponible |
| Fila 10 del mismo autor (cabeza sobre asafaya/bert-base-arabic) | No disponible | No disponible | No disponible | Backbone sin licencia declarada | No disponible |
| `CAMeL-Lab/bert-base-arabic-camelbert-msa` (backbone base) | 109 M aprox. | No disponible | No aplica (encoder sin cabeza dialectal) | Apache-2.0 | Hugging Face, publico |

## Limitaciones y advertencias

- Rendimiento bajo en clases minoritarias: magreb obtiene F1 0.0 en test con solo 2 ejemplos; levant tiene 47 ejemplos frente a 2.323 de msa. El macro-F1 de cinco clases (0.2705) esta dominado por el desbalanceo.
- La accuracy (0.7257) es enganosa como metrica principal: el autor recomienda juzgar por macro-F1, ya que un modelo con mayor accuracy puede estar dejando de distinguir dialectos.
- No es un modelo generativo: no responde preguntas, no sigue instrucciones ni evalua cumplimiento. Usarlo fuera de la tarea de clasificacion produce resultados sin sentido.
- Sesgos derivados del dataset: ArSarcasm-v2 tiene una distribucion muy desigual entre dialectos, lo que se traslada al clasificador.
- Restricciones de licencia: la licencia es propietaria (EXCLUSIVE MOVIES LTD), lo que limita el uso comercial sin autorizacion expresa. El backbone conserva Apache-2.0 y su texto se distribuye en el repo.
- Dependencia de la revision exacta del backbone: si `CAMeL-Lab/bert-base-arabic-camelbert-msa` cambia en la revision fijada, la carga no reproduce el artefacto; hay que verificar `backbone_pin.json` antes de confiar en las metricas.
- Longitud de contexto no documentada; el ejemplo de carga trunca a 64 tokens, por lo que textos largos pueden perder informacion relevante.
- El modelo se publico por un rechazo de subida privada por limite de almacenamiento, no por una validacion adicional de calidad.

## Enlaces

- Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/mrex-dialect-camelbert-msa-heads-109m
- Backbone: https://huggingface.co/CAMeL-Lab/bert-base-arabic-camelbert-msa (revision `277069fd3645fedb22b746caf38d111aadee0241`)
- Ficheros del repo: `checkpoint.pt`, `backbone_pin.json`, `metrics.json`, `train_bert_dialect.py`, `splits.json`, `LICENSE-APACHE-2.0.txt`
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
