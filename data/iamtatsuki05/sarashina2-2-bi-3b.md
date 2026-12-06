# iamtatsuki05/sarashina2.2-Bi-3b

## Resumen

sarashina2.2-Bi-3b es un encoder bidireccional de frases en japones derivado de sbintuitions/sarashina2.2-3b, un modelo de lenguaje causal de 3.093 millones de parametros con arquitectura Llama. El autor, iamtatsuki05, lo ha transformado siguiendo la metodologia LLM2Vec: sustituye la atencion causal por atencion bidireccional para convertir un decoder en un encoder util para tareas de representacion de texto (embeddings). Forma parte de la coleccion MIREI y es el punto de partida de la familia Sentence-Sarashina-Bi-*.

El modelo resuelve el problema de obtener embeddings de frase de alta calidad en japones reutilizando el conocimiento de un LLM preentrenado, en lugar de entrenar un encoder desde cero. Con 8.192 tokens de longitud maxima, dimension de embedding de 2.560 (mean pooling) y un tokenizador SentencePiece de 102.400 entradas, esta pensado para recuperacion de informacion, similitud semantica y busqueda vectorial en japones.

Es relevante por su licencia MIT (permisiva para uso comercial), su tamano moderado (3B, 6,2 GB en safetensors) y su compatibilidad con text-embeddings-inference y endpoints, lo que facilita el despliegue en pipelines de RAG. La model card lo vincula a un articulo en arXiv (2611.41554) sobre arquitecturas encoder/decoder para embeddings de frase.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (decoder convertido a encoder bidireccional, estilo LLM2Vec) |
| Parametros totales | 3.093.465.600 (3.093M; 2.831M sin embeddings) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con bfloat16 y cuantizaciones estandar de transformers) |
| Idiomas soportados | japones |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dimension de embedding | 2.560 (mean pooling) |
| Tokenizador | SentencePiece, vocabulario de 102.400 |
| Codificacion posicional | RoPE |
| Metrica de similitud | coseno |
| Modelo base | sbintuitions/sarashina2.2-3b |

## Arquitectura y entrenamiento

El modelo parte de un transformer tipo Llama de 3B parametros y reemplaza la atencion causal por atencion bidireccional, siguiendo el enfoque LLM2Vec. Esto permite que cada token atienda a todo el contexto en ambas direcciones, algo necesario para producir representaciones de frase que capturen informacion global. La representacion final se obtiene mediante mean pooling sobre las salidas del modelo, dando un vector de 2.560 dimensiones. Emplea RoPE como codificacion posicional y un tokenizador SentencePiece con vocabulario de 102.400 entradas.

La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de ajuste contrastivo o supervisado adicionales. Se indica que es el punto de partida de la serie Sentence-Sarashina-Bi-*, lo que sugiere que el ajuste fino posterior se aplica en modelos derivados. La innovacion tecnica principal es la conversion de un decoder causal en encoder bidireccional reutilizando el preentrenamiento, con soporte para flash-attention 2 y carga mediante `trust_remote_code`.

## Capacidades

- Generacion de embeddings de frases en japones para similitud semantica y recuperacion.
- Codificacion diferenciada de consultas y documentos (`encode_query` y `encode_document`).
- Busqueda semantica y recuperacion de informacion (retrieval) en corpus japoneses.
- Calculo de similitud por coseno entre embeddings.
- Soporte de secuencias de hasta 8.192 tokens, adecuado para documentos largos.
- Integracion con text-embeddings-inference y endpoints compatibles.
- No es un modelo generativo: no produce texto, tool calling ni razonamiento multi-paso.
- Capacidad multilingue limitada al japones.

## Casos de uso

- Recuperacion aumentada (RAG) en japones: indexar documentos con `encode_document` y consultar con `encode_query`, usando similitud coseno para seleccionar los fragmentos mas relevantes antes de pasarlos a un LLM generador.
- Busqueda semantica empresarial: construir un indice vectorial de manuales, politicas o base de conocimiento interna en japones y permitir consultas en lenguaje natural.
- Deduplicacion y agrupamiento de textos: calcular embeddings de articulos o tickets y agrupar por similitud para detectar duplicados o temas recurrentes.
- Clasificacion de textos por prototipos: comparar embeddings de documentos con vectores de referencia de cada categoria para asignar etiquetas sin entrenar un clasificador dedicado.
- Sistemas de recomendacion de contenido: representar articulos o productos japoneses y recomendar items cercanos en el espacio de embeddings.
- Moderacion y filtrado: medir similitud frente a patrones conocidos de contenido no deseado en japones.
- Evaluacion de calidad de respuestas: comparar la similitud entre una respuesta generada y una referencia para metricas automaticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, JSTS, retrieval ni otras metricas, y solo referencia el articulo arXiv 2611.41554 sin cifras concretas.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 6,2 GB solo para pesos, mas memoria para activaciones; en la practica unos 8-10 GB para lotes pequenos.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 3-4 GB; en 4 bits, alrededor de 2-3 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: A100, H100 o L40S para alto throughput; RTX 4090 y RTX 3090 validas para inferencia en bfloat16.
- Cabe en GPU de consumo con 8 GB o mas en cuantizacion; en bfloat16 requiere al menos 8-10 GB.
- Opciones de despliegue: transformers con `trust_remote_code`, flash-attention 2, text-embeddings-inference y endpoints compatibles. No se documenta soporte nativo para llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Notas |
|---|---|---|---|---|---|
| sarashina2.2-Bi-3b | 3.093M | 8.192 | japones | MIT | Encoder bidireccional, mean pooling, 2.560 dim |
| sarashina2.2-Bi-1b | 1.224M | no disponible | japones | MIT | Version menor de la misma serie |
| sarashina2.2-Bi-0.5b | 661M | no disponible | japones | MIT | Version mas ligera de la misma serie |
| sbintuitions/sarashina2.2-3b | 3.093M | no disponible | japones | no disponible | Modelo base causal, no encoder |

La comparativa con encoders japoneses de terceros (por ejemplo, modelos de sentence-transformers en japones) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta japones; su uso en otros idiomas no esta garantizado ni evaluado.
- No es un modelo generativo: no debe usarse para producir texto, razonamiento ni tool calling.
- Riesgo de sesgos heredados del corpus de preentrenamiento de sarashina2.2-3b, no documentados en la model card.
- Posible degradacion en dominios muy especializados (legal, medico, tecnico) sin ajuste adicional.
- La longitud maxima de 8.192 tokens limita el tratamiento de documentos muy largos en una sola pasada.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio; conviene auditar antes de desplegar en produccion.
- No se han publicado evaluaciones de robustez, calibracion ni rendimiento frente a alucinaciones (aunque al no generar texto, el riesgo de alucinacion se traslada a la recuperacion).
- La licencia MIT permite uso comercial, pero el modelo base y sus dependencias deben verificarse de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/iamtatsuki05/sarashina2.2-Bi-3b
- Coleccion MIREI: https://huggingface.co/collections/iamtatsuki05/mirei
- GitHub: https://github.com/iamtatsuki05/MIREI
- Modelo base: https://huggingface.co/sbintuitions/sarashina2.2-3b
- Variante 0.5b: https://huggingface.co/iamtatsuki05/sarashina2.2-Bi-0.5b
- Variante 1b: https://huggingface.co/iamtatsuki05/sarashina2.2-Bi-1b
- Paper: https://arxiv.org/abs/2611.41554
- Licencia MIT: https://opensource.org/license/mit/
