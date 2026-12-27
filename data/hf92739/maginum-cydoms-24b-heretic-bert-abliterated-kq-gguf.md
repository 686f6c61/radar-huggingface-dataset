# hf92739/Maginum-Cydoms-24B-Heretic-BERT-Abliterated-KQ-GGUF

## Resumen

Maginum-Cydoms-24B-Heretic-BERT-Abliterated-KQ-GGUF es una familia de cuantizaciones GGUF de presupuesto ajustado ("budget-constrained") del modelo base hf92739/Maginum-Cydoms-24B-Heretic-BERT-Abliterated, un modelo de unos 23.572.444.160 parámetros (aproximadamente 23,6 B) etiquetado con el tag `mistral` y sometido a procedimientos de "abliteration" y "heretic" (eliminación o atenuación de rechazos en las respuestas). Lo publica el usuario hf92739 el 24 de diciembre de 2026, con licencia Apache 2.0 y orientado a conversación.

La peculiaridad de esta publicación no está en el modelo base, sino en el método de cuantización: en lugar de aplicar un tipo GGUF uniforme a todos los tensores, utiliza la herramienta knapquant para asignar un tipo de cuantización distinto a cada tensor, con el objetivo de encajar en un presupuesto de bytes concreto minimizando el daño estimado en la predicción. De este modo se obtiene un GGUF estándar que se ejecuta en llama.cpp sin parches, pensado para caber en torno a 16 GB de VRAM.

Resulta relevante para desarrolladores que quieran desplegar modelos de cerca de 24 B en GPUs de consumo de gama alta con la máxima calidad posible dentro de un límite de memoria fijo, y para investigadores interesados en técnicas de cuantización por tensor guiadas por importancia. La publicación incluye también el fichero de matriz de importancia (imatrix, 20,1 MB) para reproducir cuantizaciones propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (tag `mistral`; detalles especificos no disponibles) |
| Parametros totales | 23.572.444.160 (~23,6 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | KQ-IQ4_XS (asignacion per-tensor, rango de tipos base de IQ2_XXS a Q8_0); fichero imatrix incluido |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (mas fichero imatrix GGUF de 20,1 MB) |

Otros datos del repositorio: tamano total del repo de 14,0 GB, 684 descargas, 0 "likes", creado el 2026-12-24 y actualizado el 2026-12-25. Etiquetas relevantes: `gguf`, `mistral`, `heretic`, `abliterated`, `reproducible`, `imatrix`, `knapquant`, `endpoints_compatible`, `conversational`, `region:us`.

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base (numero de capas, dimension del modelo, mecanismo de atencion, longitudes de contexto nativas ni regimen de entrenamiento). Los metadatos unicamente indican el tag `mistral`, lo que sugiere una arquitectura de tipo transformer con la familia Mistral, y el nombre del modelo indica que previamente se aplico un proceso de abliteration/heretic sobre el modelo de origen. Tampoco se describe el dataset de preentrenamiento ni si hubo fases de ajuste fino, RLHF o DPO.

Lo que si esta documentado es el proceso de cuantizacion: cada tensor se cuantiza con todos los tipos disponibles (de IQ2_XXS a Q8_0) usando una matriz de importancia y `llama-quantize` de llama.cpp, guardando los tipos y las estadisticas de error para reproducibilidad. A continuacion se puntua el modelo de precision completa contra un conjunto de evaluacion y se guardan los logits; se miden las tasas de divergencia KL de cada tensor cuantizado respecto al modelo original; se generan mapas de asignacion para varios presupuestos de bytes mediante el solver de mochila de mkcp; y por ultimo se ensamblan los tensores en un GGUF estandar segun el mapa calibrado por coste. El autor aclara explicitamente que no se realiza RCO ni GSQ. Las matrices de importancia y los datos de calibracion proceden de los datasets OpenIntelligenceNet/Uncensored-Imatrix-Calibration-Mixed-Data, SaladTechnologies/fiction-1b y Salesforce/wikitext.

## Capacidades

- Generacion de texto y conversacion multi-turno (tag `conversational` y `endpoints_compatible`).
- Procesamiento de contenido sin rechazos marcados, al haberse aplicado tecnicas de abliteration/heretic sobre el modelo base (con las caveats de la seccion de limitaciones).
- Uso previsto con contenido narrativo y de ficcion, dada la presencia de SaladTechnologies/fiction-1b en la calibracion de la imatrix.
- Compatibilidad con text-generation-inference (TGI) / Inference Endpoints segun el tag `endpoints_compatible`; el formato GGUF permite ejecucion local con llama.cpp y derivados.
- Soporte de tool calling, razonamiento avanzado, matematicas, vision, audio, modo de pensamiento o capacidades multilingues: no disponible en la informacion publicada.

## Casos de uso

- Inferencia local en GPU de 16 GB: el autor indica que la variante KQ-IQ4_XS (14 GB) esta pensada para 16 GB de VRAM, de modo que puede ejecutarse en equipos de consumo de gama alta con llama.cpp u Ollama sin recurrir a offloading intensivo.
- Generacion de ficcion y narrativa creativa: la calibracion de la imatrix incluye el dataset de ficcion SaladTechnologies/fiction-1b, lo que favorece un comportamiento consistente en textos largos y generacion creativa; el modelo de ~24 B aporta coherencia narrativa superior a modelos de 7-8 B.
- Elaboracion de contenido sin rechazos en entornos controlados: investigacion sobre seguridad de modelos, estudios de red teaming o experimentacion con respuestas sin filtros de rechazo (el nombre indica abliteration).
- Base para cuantizaciones personalizadas: el fichero imatrix.gguf (20,1 MB) publicado permite reproducir el proceso o generar nuevas cuantizaciones con presupuestos de bytes distintos con llama-quantize.
- Evaluacion comparativa de tecnicas de cuantizacion: sirve como ejemplo practico reproducible (tags `reproducible` y `knapquant`) para comparar cuantizacion uniforme frente a asignacion per-tensor frente a calidad medida (KL, logits).
- Despliegue en endpoints compatibles: el tag `endpoints_compatible` y la licencia Apache 2.0 facilitan su uso en infraestructura de inferencia gestionada o entornos self-hosted con llama.cpp, siempre que el backend soporte GGUF.
- Prototipado de asistentes conversacionales: para tareas conversacionales no criticas donde la ventana de contexto nativa (no publicada) sea suficiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor documenta unicamente la metodologia de cuantizacion (medidas KL por tensor y asignacion por presupuesto de bytes), pero no incluye cifras de evaluacion mosqueadas (MMLU, HumanEval, GSM8K, etc.) ni comparativas numericas de calidad frente a otras cuantizaciones.

## Requisitos de hardware

- VRAM estimada: el autor indica 16 GB de VRAM para la variante KQ-IQ4_XS, que ocupa 14 GB en disco; el espacio restante se reparte entre la cache KV y sobrecarga del runtime, por lo que un contexto largo reducira el margen disponible.
- GPU recomendadas: GPUs de 16 GB o mas (RTX 4060 Ti 16 GB, RTX 4080 16 GB, RTX 4090 24 GB, A10G 24 GB, L4 24 GB, A100/H100 con holgura). Con 12-16 GB es posible ejecutar cargando parcialmente capas en CPU con llama.cpp, a costa de velocidad.
- Cabe en GPU de consumo: si, en modelos de 16 GB o superiores; en GPUs de 12 GB o menos hara falta offloading mixto o cuantizaciones mas agresivas generadas a partir de la imatrix publicada.
- Opciones de despliegue: llama.cpp (kg, llama-server), Ollama (importando el GGUF), y otros runtimes compatibles con GGUF (por ejemplo LM Studio). El tag `endpoints_compatible` sugiere compatibilidad con Inference Endpoints de Hugging Face.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

No se dispone de datos de rendimiento suficientes para una comparativa rigurosa con otros modelos de ~24 B (por ejemplo Mistral Small o Gemma-2-27B) ni con cuantizaciones uniformes equivalentes del mismo modelo base, ya que no hay benchmarks publicados en la informacion proporcionada. A continuacion se distinguen las variantes disponibles de esta publicacion:

| Variante | Tipo | Tamano | Notas |
|---|---|---|---|
| maginum-cydoms-24b-heretic-kq-iq4_xs.gguf | KQ-IQ4_XS (per-tensor) | 14 GB | Pensada para 16 GB de VRAM |
| imatrix.gguf | imatrix | 20,1 MB | Para generar cuantizaciones propias |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al tratarse de un modelo con abliteration, es esperable una menor alineacion de seguridad y una mayor tendencia a responder a solicitudes que el modelo de origen rechazaria, un riesgo relevante en produccion.
- Riesgo de alucinacion: no hay evaluaciones publicadas; los modelos de ~24 B sin tuning especifico para veracidad suelen alucinar, y la cuantizacion a ~4 bits anade cierta degradacion.
- Contexto e idioma: la longitud de contexto y los idiomas soportados no estan documentados; no hay garantias de calidad en castellano.
- Restricciones de licencia: Apache 2.0 en la publicacion; conviene verificar la licencia del modelo base y de los modelos originales de los que deriva, ya que las obligaciones de atribucion de Apache 2.0 aplican al conjunto.
- Caveat de produccion: no se ha realizado RCO ni GSQ; aunque la asignacion per-tensor busca minimizar el dano, la calidad final frente al modelo en precision completa no esta verificada con benchmarks.
- El repositorio tiene un autor individual con 0 "likes" y 684 descargas; no hay senales de comunidad, mantenimiento ni validacion externa.
- El contenido de la model card se limita a la metodologia de cuantizacion; faltan especificaciones de arquitectura, entrenamiento y evaluacion.

## Enlaces

- Hugging Face: https://huggingface.co/hf92739/Maginum-Cydoms-24B-Heretic-BERT-Abliterated-KQ-GGUF
- Modelo base: https://huggingface.co/hf92739/Maginum-Cydoms-24B-Heretic-BERT-Abliterated
- Variante KQ-IQ4_XS (GGUF): https://huggingface.co/hf92739/Maginum-Cydoms-24B-Heretic-BERT-Abliterated-KQ-GGUF/resolve/main/maginum-cydoms-24b-heretic-kq-iq4_xs.gguf
- Fichero imatrix: https://huggingface.co/hf92739/Maginum-Cydoms-24B-Heretic-BERT-Abliterated-KQ-GGUF/resolve/main/imatrix.gguf
- Herramienta knapquant: https://github.com/MissingPackage/knapquant
- Dataset de calibracion: https://huggingface.co/datasets/OpenIntelligenceNet/Uncensored-Imatrix-Calibration-Mixed-Data
- Dataset de ficcion: https://huggingface.co/datasets/SaladTechnologies/fiction-1b
- Dataset de referencia: https://huggingface.co/datasets/Salesforce/wikitext
