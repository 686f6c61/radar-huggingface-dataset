# cmgut3/setfit-bge-small-v1.5-sst2-8shot

## Resumen

SetFit con BAAI/bge-small-en-v1.5 es un clasificador de texto binario construido con la tecnica SetFit (Sentence Transformer Fine-tuning) sobre el modelo de embeddings BAAI/bge-small-en-v1.5. Lo publica el usuario cmgut3 en Hugging Face como un ejemplo de clasificacion few-shot: se ha entrenado con solo 8 ejemplos por clase (16 muestras en total) y despues se le ha acoplado una regresion logistica como cabeza de clasificacion. El modelo resuelve el problema de entrenar clasificadores de texto con muy pocos datos etiquetados, sin necesidad de prompts ni de modelos generativos grandes.

La relevancia practica esta en su tamano: 33,36 millones de parametros y un repositorio de 0,1 GB, lo que permite ejecutarlo en CPU o en cualquier GPU consumer con un consumo de VRAM minimo. El modelo esta especializado en analisis de sentimiento sobre resenas de cine en ingles (el dataset de entrenamiento es SST-2, segun el identificador del repositorio), con 2 clases y una longitud maxima de secuencia de 512 tokens.

Al ser un artefacto derivado de SetFit, no es un modelo generativo: no produce texto, solo asigna una etiqueta (0 o 1) a una frase de entrada. Su utilidad es como linea base reproducible de clasificacion few-shot y como demostracion de la metodologia SetFit aplicada a un encoder pequeno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SetFit: encoder Sentence Transformer (BERT pequeno, BAAI/bge-small-en-v1.5) + cabeza de regresion logistica |
| Parametros totales | 33.360.000 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (longitud maxima de secuencia) |
| Tipos de cuantizacion | no disponible (pesos safetensors en el repositorio) |
| Idiomas soportados | no disponible (el modelo base es principalmente ingles; el dataset de entrenamiento es SST-2 en ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el esquema SetFit en dos fases. Primero se parte del Sentence Transformer BAAI/bge-small-en-v1.5 y se afina con aprendizaje contrastivo (CosineSimilarityLoss, distancia coseno, margen 0,25) para acercar las representaciones de frases de la misma clase. Despues se extraen los embeddings de las frases de entrenamiento y se entrena una regresion logistica (scikit-learn) como cabeza de clasificacion con 2 clases. El entrenamiento se hizo con 8 ejemplos por clase (16 muestras), batch de 32, 10 epocas, learning rate del cuerpo entre 2e-5 y 1e-5, learning rate de la cabeza de 0,01, oversampling y semilla 42. La longitud de las muestras de entrenamiento oscila entre 3 y 32 palabras (mediana 16,875).

La innovacion clave es la eficiencia en regimen few-shot: con solo 16 ejemplos etiquetados se obtiene una exactitud del 85,67 % en el conjunto de test declarado. No hay RLHF, DPO ni decodificacion especulativa; es un pipeline de clasificacion supervisada clasico sobre representaciones densas.

## Capacidades

- Clasificacion de texto binaria (2 clases: 0 y 1) sobre frases cortas en ingles.
- Analisis de sentimiento en resenas de cine: el modelo base y los ejemplos de la model card corresponden a SST-2.
- Extraccion de embeddings de frases mediante el Sentence Transformer subyacente (util para similitud semantica y busqueda).
- Inferencia en CPU y GPU de baja capacidad gracias a sus 33,36 M de parametros.
- Integracion con la libreria `setfit` y con `sentence-transformers`.
- Compatibilidad con Text Embeddings Inference y endpoints de Hugging Face (tags `text-embeddings-inference` y `endpoints_compatible`).
- No soporta generacion de texto, tool calling, agentes, vision, audio ni razonamiento multi-paso.

## Casos de uso

- Clasificacion de sentimiento de resenas de cine o productos en ingles: se carga con `SetFitModel.from_pretrained` y se aplica directamente a frases de hasta 512 tokens; adecuado por su bajo coste y su entrenamiento few-shot.
- Filtrado de comentarios en foros o resenas: el modelo etiqueta rapidamente frases cortas (3-32 palabras tipicas) para separar opiniones positivas y negativas en pipelines de moderacion.
- Linea base de clasificacion few-shot en investigacion: sirve para comparar metodos de aprendizaje con pocos ejemplos, dado que su configuracion (8-shot, 2 clases, SST-2) es reproducible.
- Etiquetado automatico de datos para preentrenar clasificadores mayores: sus predicciones pueden usarse como pseudoetiquetas en un conjunto no anotado.
- Extraccion de embeddings para busqueda semantica: usando el encoder BAAI/bge-small-en-v1.5 subyacente se pueden indexar frases y recuperar vecinos por similitud coseno.
- Despliegue en entornos con recursos limitados: al ocupar 0,1 GB y 33,36 M de parametros, cabe en contenedores pequenos y en CPU, lo que permite servir clasificacion a bajo coste.
- Prototipado rapido de clasificadores de texto en aplicaciones internas: con 16 ejemplos etiquetados se obtiene un modelo funcional en minutos, util para validar una idea antes de invertir en anotacion a gran escala.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Text classification | Unknown (split test) | Accuracy | 0,8567 (85,67 %) |

La model card solo reporta exactitud global (0,8567) para la etiqueta `all`; no se desglosan precision, recall ni F1 por clase. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en FP32 (33,36 M de parametros, ~134 MB de pesos) y menos de 0,5 GB en FP16.
- GPU recomendadas: cualquier GPU consumer moderna (GTX 1650, RTX 3060, RTX 4090) o incluso CPU; no requiere A100 ni H100.
- Cabe en cualquier GPU consumer y en CPU sin problemas; el repositorio completo ocupa 0,1 GB.
- Opciones de despliegue: libreria `setfit`, `sentence-transformers`, Text Embeddings Inference (tag `text-embeddings-inference`) y endpoints de Hugging Face (tag `endpoints_compatible`). No se documenta soporte nativo de vLLM, llama.cpp, Ollama ni TGI para este artefacto concreto.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia de milisegundos en CPU y sub-milisegundo en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cmgut3/setfit-bge-small-v1.5-sst2-8shot | 33,36 M | 512 tokens | SetFit few-shot + regresion logistica | no disponible | Hugging Face |
| SetFit con sentence-transformers/paraphrase-mpnet-base-v2 (referencia de la libreria) | ~109 M | 384 tokens | SetFit few-shot + regresion logistica | Apache-2.0 (modelo base) | Hugging Face / GitHub |
| BAAI/bge-small-en-v1.5 (modelo base, sin cabeza de clasificacion) | 33 M | 512 tokens | Sentence Transformer puro | MIT (segun el modelo base) | Hugging Face |
| Clasificador SST-2 fine-tuned sobre BERT-base | ~110 M | 512 tokens | Fine-tuning supervisado completo | Apache-2.0 (BERT) | Hugging Face |

No se dispone de resultados de benchmarks comparables publicados en la informacion proporcionada para el resto de alternativas en el mismo regimen few-shot; la comparacion se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Entrenado con solo 16 ejemplos (8 por clase): alta varianza y riesgo de sobreajuste; la exactitud de 0,8567 no esta verificada (`verified: false`).
- Especializado en resenas de cine en ingles (SST-2); su rendimiento fuera de ese dominio o en otros idiomas no esta documentado.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si hay riesgo de clasificaciones erroneas en frases ambiguas, sarcasticas o fuera de distribucion.
- Sesgos conocidos: no documentados en la model card; al derivar de un encoder entrenado en ingles, puede heredar sesgos del corpus original.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- Idioma no declarado formalmente; el modelo base y los datos de entrenamiento son en ingles, por lo que el uso en castellano no esta validado.
- La etiqueta del dataset en el model-index aparece como "Unknown"; no se confirma oficialmente que sea SST-2, aunque el identificador del repositorio lo sugiere.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cmgut3/setfit-bge-small-v1.5-sst2-8shot
- Modelo base: https://huggingface.co/BAAI/bge-small-en-v1.5
- Repositorio SetFit: https://github.com/huggingface/setfit
- Paper SetFit (arXiv:2209.11055): https://arxiv.org/abs/2209.11055
- Blog SetFit: https://huggingface.co/blog/setfit
- Documentacion de scikit-learn LogisticRegression: https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.LogisticRegression.html
