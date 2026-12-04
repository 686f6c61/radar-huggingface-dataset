# dustin-demo/bert-base-cased-lora-conll2003-ner

## Resumen

`bert-base-cased-lora-conll2003-ner` es un modelo de reconocimiento de entidades nombradas (NER) en inglés obtenido mediante fine-tuning con LoRA de `google-bert/bert-base-cased` sobre el corpus CoNLL-2003. Lo publica el usuario `dustin-demo` como parte de una presentación de clase de NLP (Grupo 1), y está pensado como ejemplo didáctico de aplicación de PEFT (Parameter-Efficient Fine-Tuning) sobre un transformer encoder clásico.

El modelo resuelve la tarea de etiquetado token a token con el esquema BIO sobre cuatro tipos de entidad: persona (PER), organización (ORG), localización (LOC) y miscelánea (MISC). Tras el entrenamiento, los pesos LoRA se han fusionado en la matriz de pesos original (W′ = W + (α/r)·BA), de modo que el artefacto se carga como un `BertForTokenClassification` estándar sin necesidad de adaptadores PEFT en tiempo de inferencia.

Es relevante como referencia práctica de que un ajuste con LoRA (2,47 % de parámetros entrenables) iguala o supera ligeramente a un fine-tuning completo sobre el mismo dato y código (91,36 frente a 91,23 de F1 en test), con un coste de entrenamiento de 81 segundos en una A100 80 GB. Su tamaño (107,7 M de parámetros, repo de 0,4 GB) y licencia Apache-2.0 lo hacen trivial de desplegar en CPU o GPU de consumo para tareas de extracción de entidades en pipelines de NLP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT base, 12 capas, hidden 768, 12 cabezas de atención), con cabeza de clasificación token a token |
| Parametros totales | 107.726.601 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (límite estándar de `bert-base-cased`; no se especifica en la model card) |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors en precisión completa; admite cuantización dinámica vía PyTorch/ONNX, no documentada por el autor) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 0,4 GB) |

## Arquitectura y entrenamiento

La base es `bert-base-cased`, un transformer encoder bidireccional de 12 capas con embeddings de 768 dimensiones y tokenización WordPiece sensible a mayúsculas, lo que resulta adecuado para NER porque preserva la información de capitalización de nombres propios y acrónimos. Sobre él se añade una capa lineal de clasificación a 9 etiquetas (BIO para PER, ORG, LOC, MISC más O). El ajuste se hizo con LoRA de rango r = 16, α = 32 y dropout 0,1 aplicado a las proyecciones query, key, value y dense, dejando el clasificador completamente entrenable: 2.661.129 parámetros entrenables (2,47 % del total).

El entrenamiento usó CoNLL-2003 en inglés (14.041 frases de train, 3.250 de dev, 3.453 de test), 5 épocas (2.195 pasos), batch 32, learning rate 5e-4 con schedule lineal y warmup del 10 %, en una única NVIDIA A100 80 GB durante 81 segundos. El rango se seleccionó en dev entre {4, 8, 16, 32}: r = 32 dio 94,70 de F1 en dev y r = 16 quedó a 0,2 puntos (94,68), por lo que se conservó el menor; el test no se usó para elegir hiperparámetros. Los pesos LoRA se fusionaron en el modelo base, por lo que no hay adaptadores separados en el repo.

## Capacidades

- Reconocimiento de entidades nombradas en inglés con esquema BIO sobre cuatro tipos: PER, ORG, LOC y MISC.
- Etiquetado token a token con agregación de entidades a nivel de span (compatible con `aggregation_strategy="simple"` en el pipeline de transformers).
- Extracción de entidades en texto genérico en inglés: noticias, documentos, correos, titulares.
- Integración directa con la librería `transformers` mediante `pipeline("token-classification")` y con `BertForTokenClassification`.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No soporta visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe limitada al inglés; no se ha entrenado ni evaluado en otros idiomas.
- No genera texto: es un modelo exclusivamente discriminativo de clasificación.

## Casos de uso

- Extracción de entidades en pipelines de noticias: procesar titulares y cuerpos de artículo para poblar una base de datos de personas, organizaciones y lugares mencionados, aprovechando que el modelo está entrenado sobre el dominio periodístico de CoNLL-2003.
- Anonimización y pseudonimización de documentos: detectar nombres de persona (F1 96,24 en PER) antes de enmascararlos en textos que deban compartirse fuera de una organización.
- Enriquecimiento de CRM y correo: identificar organizaciones y localizaciones en hilos de email o fichas de cliente para etiquetado automático y segmentación.
- Preprocesado para sistemas de búsqueda y RAG: extraer entidades de los documentos antes de indexarlos y permitir filtros estructurados por empresa, lugar o persona junto a la búsqueda semántica.
- Análisis de documentos financieros o legales en inglés: localizar contrapartes, jurisdicciones y entidades citadas en contratos e informes, con la ventaja de que el modelo es pequeño y puede ejecutarse en CPU dentro del propio pipeline documental.
- Docencia y prototipado de PEFT: servir de ejemplo reproducible de fine-tuning con LoRA sobre un encoder clásico, útil para comparar contra un fine-tuning completo con el mismo código y datos.
- Moderación y monitorización de contenido: detectar entidades sensibles en textos generados por usuarios para su revisión posterior.

## Benchmarks y rendimiento

Resultados publicados por el autor (F1 a nivel de entidad con seqeval, conjunto de test de CoNLL-2003):

| Modelo | Test F1 |
|---|---|
| Este modelo (LoRA r = 16, fusionado) | 91,36 |
| Fine-tuning completo, mismos datos y código (3 épocas, lr 3e-5) | 91,23 |

Desglose por tipo de entidad de este modelo (test F1): PER 96,24; LOC 93,80; ORG 89,83; MISC 78,57.

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la información disponible, y no proceden para un modelo discriminativo de NER.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (107,7 M de parámetros, ~430 MB de pesos) y en torno a 0,5-1 GB con overhead de activaciones para secuencias de hasta 512 tokens.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona bien en T4, RTX 3060, RTX 4090, A100 y H100, aunque para este tamaño las GPU grandes están sobredimensionadas.
- Cabe holgadamente en GPU de consumo e incluso en CPU: el entrenamiento reportado usó una A100 80 GB por comodidad, pero el modelo es desplegable en hardware mucho menor.
- Opciones de despliegue: `transformers` (pipeline de token-classification), TorchServe, ONNX Runtime, TGI (con soporte de token-classification), y exportación a GGUF no documentada por el autor.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera del orden de milisegundos por frase corta en GPU moderna y decenas de milisegundos en CPU, sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Test F1 (CoNLL-2003) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (BERT base + LoRA) | 107,7 M | 512 | 91,36 | Apache-2.0 | Hugging Face |
| `dslim/bert-base-NER` (BERT base fine-tune completo) | ~108 M | 512 | ~91,1 (referencia habitual de la comunidad) | MIT | Hugging Face |
| `Jean-Baptiste/roberta-large-ner-english` (RoBERTa large) | ~355 M | 512 | ~92-93 (referencia habitual) | MIT | Hugging Face |
| `google-bert/bert-base-cased` sin ajustar | 108 M | 512 | no aplica (sin cabeza NER) | Apache-2.0 | Hugging Face |

Las cifras de los modelos comparativos son referencias de la comunidad y no se han verificado en la información proporcionada; tómense como orientativas. La ventaja principal de este modelo frente a alternativas es la licencia Apache-2.0 y el coste de entrenamiento mínimo, no una mejora sustancial de F1.

## Limitaciones y advertencias

- Modelo entrenado exclusivamente en inglés: no funciona de forma fiable en castellano ni en otros idiomas.
- Dominio limitado al corpus CoNLL-2003 (noticias en inglés); el rendimiento puede degradarse en textos técnicos, informales, redes sociales o dominios biomédicos y legales.
- El rendimiento en MISC es notablemente inferior (78,57 F1) que en el resto de categorías, por lo que las entidades de tipo misceláneo deben tratarse con cautela.
- Riesgo de alucinación de spans: como todo modelo de etiquetado, puede marcar entidades inexistentes o fragmentar nombres compuestos; conviene validar la salida en producción.
- Sesgos heredados del corpus: CoNLL-2003 es un corpus periodístico de finales de los 90 y principios de los 2000, con la distribución demográfica y geográfica de esa fuente; puede infrarrepresentar nombres y organizaciones de determinadas regiones.
- No se documentan evaluaciones de sesgo, robustez ante adversariales ni comportamiento fuera de distribución.
- Aunque la licencia es Apache-2.0 y permite uso comercial, el modelo se publica como trabajo de clase sin garantías de mantenimiento ni soporte.
- No apto para generación de texto, razonamiento ni tareas de agente; su uso debe limitarse a clasificación de tokens.
- El límite de 512 tokens obliga a trocear documentos largos, con el consiguiente riesgo de cortar entidades en las fronteras de los fragmentos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dustin-demo/bert-base-cased-lora-conll2003-ner
- Modelo base: https://huggingface.co/google-bert/bert-base-cased
- Dataset CoNLL-2003 en Hugging Face: https://huggingface.co/datasets/eriktks/conll2003
- Documentación de PEFT: https://huggingface.co/docs/peft
- Documentación del pipeline de token-classification: https://huggingface.co/docs/transformers/tasks/token_classification
- Paper de LoRA: https://arxiv.org/abs/2106.09685
- Paper de BERT: https://arxiv.org/abs/1810.04805
