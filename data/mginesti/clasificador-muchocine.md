# mginesti/clasificador-muchocine

## Resumen

`mginesti/clasificador-muchocine` es un modelo de clasificacion de texto en espanol obtenido mediante ajuste fino (fine-tuning) del modelo base `mrm8488/electricidad-base-discriminator`, una arquitectura ELECTRA de tipo discriminador. Lo publica el usuario mginesti en Hugging Face y esta especializado en clasificar frases del dominio de Muchocine, un corpus de resenas de cine en espanol. El modelo se entrena sobre el dataset `rubrix/frases_muchocine` y resuelve una tarea acotada: asignar una etiqueta a una frase corta relacionada con critica cinematografica.

Con 109.854.725 parametros, es un modelo de tamano base (aproximadamente 110 millones de parametros) disenado para inferencia rapida y economica en CPU o GPU de gama media. Su relevancia practica es limitada fuera de su dominio: se trata de un clasificador especifico, no de un modelo generativo, y su utilidad principal es servir como ejemplo reproducible de ajuste fino con `Trainer` de Transformers o como componente de un pipeline de analisis de opiniones en espanol.

El autor declara una exactitud de 0,9984 en el conjunto de evaluacion tras 3 epocas de entrenamiento, aunque no se han publicado resultados de benchmarks estandarizados ni detalles sobre la composicion del dataset o la licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ELECTRA (discriminador, encoder transformer) |
| Parametros totales | 109.854.725 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion dinamica via PyTorch/ONNX, no documentada por el autor) |
| Idiomas soportados | no disponible (el modelo base y el dataset son en espanol) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | mrm8488/electricidad-base-discriminator |
| Dataset de entrenamiento | rubrix/frases_muchocine |
| Tarea | text-classification |
| Tamano del repositorio | 0,9 GB |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `mrm8488/electricidad-base-discriminator`, un encoder ELECTRA en espanol (familia "Electricidad") de aproximadamente 110 millones de parametros. ELECTRA utiliza un objetivo de deteccion de tokens reemplazados (replaced token detection) en lugar del enmascarado clasico de BERT, lo que permite entrenar con mas eficiencia computacional. Al ser un modelo discriminador, la cabeza de clasificacion se anade sobre la representacion del token `[CLS]` para producir la etiqueta de salida.

El ajuste fino se realizo con el `Trainer` de Transformers sobre el dataset `rubrix/frases_muchocine`, con los siguientes hiperparametros declarados: learning rate 5e-05, tamano de batch de entrenamiento y evaluacion de 64, 3 epocas, semilla 42, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, y planificador lineal. El entrenamiento consta de 1962 pasos en total. La evolucion declarada de la perdida y la exactitud en validacion es: epoca 1 (paso 654), perdida 0,0661 y exactitud 0,9836; epoca 2 (paso 1308), perdida 0,0260 y exactitud 0,9939; epoca 3 (paso 1962), perdida 0,0122 y exactitud 0,9984. No se documenta el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de regularizacion o aumento de datos.

## Capacidades

- Clasificacion de texto en espanol: asigna una etiqueta a frases cortas del dominio de resenas de cine (Muchocine).
- Inferencia de una sola pasada (encoder), adecuada para clasificacion rapida por lotes.
- Compatible con la libreria `transformers` y con el pipeline `text-classification`.
- No es un modelo generativo: no produce texto libre, codigo ni razonamiento multi-paso.
- No dispone de soporte documentado de tool calling, function calling ni agentes.
- No dispone de capacidades multimodales (vision, audio) ni de modo de razonamiento.
- Capacidades multilingues: no documentadas; el modelo base y el dataset son en espanol, por lo que el uso fuera de ese idioma no esta garantizado.

## Casos de uso

- Analisis de sentimiento en resenas de cine: el modelo puede clasificar fragmentos de criticas cinematograficas en espanol, aprovechando su ajuste sobre `rubrix/frases_muchocine` para etiquetar polaridad o categorias definidas por el autor del dataset.
- Moderacion o filtrado de resenas: integrado en un pipeline de ingestion de opiniones, permite etiquetar automaticamente frases y descartar o priorizar contenido segun la etiqueta asignada.
- Enriquecimiento de datasets de opinion: util para etiquetar grandes volumenes de frases cortas en espanol de forma masiva y barata, dada su naturaleza de encoder de 110 millones de parametros.
- Clasificacion por lotes en CPU: al ser un modelo de tamano base, puede ejecutarse en infraestructura sin GPU para procesar lotes de frases, por ejemplo en tareas de etiquetado offline.
- Componente de un pipeline de busqueda o recomendacion: las etiquetas generadas pueden alimentar indices o filtros en un sistema de recomendacion de peliculas basado en texto.
- Base para fine-tuning adicional: al estar disponible en `transformers` con pesos `safetensors`, puede reutilizarse como punto de partida para otras tareas de clasificacion en espanol del mismo dominio.
- Evaluacion comparativa de clasificadores en espanol: sirve como referencia reproducible de un ajuste fino con hiperparametros documentados sobre un dataset publico de Hugging Face.

## Benchmarks y rendimiento

El autor declara resultados en el conjunto de evaluacion durante el entrenamiento (no son benchmarks estandarizados como MMLU o GLUE):

| Metrica | Valor declarado |
|---|---|
| Exactitud (epoca 3, evaluacion) | 0,9984 |
| Perdida (epoca 3, evaluacion) | 0,0122 |
| Exactitud (epoca 2, evaluacion) | 0,9939 |
| Perdida (epoca 2, evaluacion) | 0,0260 |
| Exactitud (epoca 1, evaluacion) | 0,9836 |
| Perdida (epoca 1, evaluacion) | 0,0661 |

El `model-index` de la model card esta vacio (`results: []`), por lo que no hay resultados de benchmarks publicados mas alla de las metricas de evaluacion del entrenamiento. No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 0,44 GB solo para pesos (110 millones de parametros x 4 bytes), mas overhead de activaciones; en la practica, menos de 1 GB para lotes pequenos.
- VRAM estimada en fp16/bf16: aproximadamente 0,22 GB para pesos, mas overhead; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1650, RTX 3050, RTX 4090, A100, H100); el modelo no requiere GPU de gama alta.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna e incluso en CPU para inferencia por lotes.
- Opciones de despliegue: `transformers` (pipeline `text-classification`), exportacion a ONNX, y servidores de inferencia compatibles con modelos de `transformers` como TGI o vLLM (aunque para un encoder de este tamano no son necesarios). No hay soporte documentado de llama.cpp ni Ollama, al no ser un modelo generativo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera inferencia de milisegundos por frase en GPU y decenas de milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mginesti/clasificador-muchocine | 109,9 M | no disponible | Clasificacion de frases de cine en espanol | no disponible | Hugging Face |
| mrm8488/electricidad-base-discriminator | ~110 M | no disponible | Modelo base ELECTRA en espanol | no disponible | Hugging Face |
| BETO (dccuchile/bert-base-spanish-wwm-cased) | ~110 M | 512 tokens (BERT base) | Modelo base BERT en espanol | no disponible en la informacion | Hugging Face |
| rubrix/frases_muchocine (dataset) | no aplica | no aplica | Dataset de frases de Muchocine | no disponible | Hugging Face |

La comparativa se limita a modelos de la misma familia y tamano, ya que no hay datos de rendimiento publicados para comparar con alternativas especificas de clasificacion de resenas de cine en espanol. No se dispone de informacion suficiente para comparar rendimiento numerico con otros clasificadores.

## Limitaciones y advertencias

- Dominio muy restringido: el modelo esta ajustado a frases de Muchocine; su rendimiento fuera de ese dominio o en otros generos textuales no esta garantizado.
- Riesgo de alucinacion: al ser un clasificador, no genera texto, pero puede asignar etiquetas incorrectas con alta confianza en entradas fuera de distribucion.
- Exactitud declarada de 0,9984 obtenida en el conjunto de evaluacion del propio entrenamiento; no hay una evaluacion independiente ni validacion cruzada documentada, por lo que la cifra puede estar sobreajustada al dataset.
- Licencia no disponible: no se puede confirmar el uso comercial permitido; es necesario contactar con el autor o consultar la licencia del modelo base antes de usarlo en produccion.
- Idiomas no documentados: aunque el modelo base y el dataset son en espanol, no se declara soporte multilingue.
- Longitud de contexto no disponible: no se documenta el maximo de tokens de entrada; los modelos ELECTRA base suelen limitarse a 512 tokens, pero no esta confirmado en esta ficha.
- Model card incompleta: las secciones de descripcion, usos previstos y datos de entrenamiento indican "More information needed", lo que limita la reproducibilidad.
- Sin soporte documentado de cuantizacion ni de despliegue en motores de inferencia especificos.

## Enlaces

- Hugging Face: https://huggingface.co/mginesti/clasificador-muchocine
- Modelo base: https://huggingface.co/mrm8488/electricidad-base-discriminator
- Dataset: https://huggingface.co/datasets/rubrix/frases_muchocine
