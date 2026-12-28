# mertie-berge/mossy-bert-base-cased

## Resumen
mossy-bert-base-cased es un fork del modelo google-bert/bert-base-cased publicado por el usuario mertie-berge en Hugging Face. Se trata de una copia de los pesos originales del BERT base cased de Google, con 108.932.934 parametros, sin evidencia en la informacion disponible de un reentrenamiento o ajuste fino adicional. El modelo base resuelve tareas de comprension del lenguaje mediante representaciones contextuales bidireccionales y se usa habitualmente como punto de partida para clasificacion, extraccion de entidades, QA extractiva o como encoder en pipelines propios.

Su relevancia practica es limitada: al ser un fork sin modificaciones documentadas, no aporta capacidades nuevas respecto al original. Su interes reside en servir como espejo o punto de partida reproducible en el Hub, con soporte en PyTorch, TensorFlow, JAX y safetensors. La model card es minima y no documenta datos de entrenamiento, idiomas ni evaluaciones adicionales.

Se trata de un modelo exclusivamente de codificacion (encoder-only), no generativo: produce embeddings y logits de token o secuencia, no texto libre. El contexto maximo del BERT base es de 512 tokens, y su tamano de vocabulario cased distingue mayusculas y minusculas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (BERT) |
| Parametros totales | 108.932.934 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (por defecto en BERT base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles en la ficha; el modelo base esta entrenado principalmente en ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; soporte de PyTorch, TensorFlow y JAX segun los tags |

## Arquitectura y entrenamiento
La arquitectura corresponde a BERT base cased: un transformer de 12 capas de encoder, 12 cabezas de atencion y dimension oculta 768, con embeddings de token, segmento y posicion. El modelo base original de Google fue preentrenado con dos objetivos enmascarados (masked language modeling y next sentence prediction) sobre dataset tipo BookCorpus y Wikipedia en ingles. No hay informacion en la ficha que indique cambios arquitectonicos, modificaciones de pesos, destilacion ni reentrenamiento por parte del autor del fork.

La revision fuente indicada en la model card es `cd5ef92a9fb2f889e972770a36d4ed042daf221e` de google-bert/bert-base-cased. No se documentan datos especificos de RLHF, DPO ni ajustes posteriores. Al ser un encoder, no incorpora mecanismos de generacion autoregresiva ni decodificacion especulativa.

## Capacidades
- Representaciones contextuales de frases y tokens para tareas de clasificacion y similitud semantica.
- Extraccion de caracteristicas para NER, QA extractiva y tagging secuencial tras cabeceras de ajuste fino.
- Clasificacion de texto, analisis de sentimiento y deteccion de topicos.
- Embeddings de secuencias para busqueda semantica y re-ranking.
- Comprension de relaciones intra-frase e inter-frase dentro de la ventana de 512 tokens.
- Soporte multilingue: no documentado; el modelo base es principalmente en ingles.
- Tool calling, agentes y razonamiento multi-paso: no aplica en un encoder-only.
- Modo thinking ni capacidades multimodales: no disponibles.

## Casos de uso
- Clasificacion de tickets de soporte: ajustar una cabecera de clasificacion sobre los embeddings [CLS] para asignar categorias con transferencia de aprendizaje, aprovechando el preentrenamiento en ingles.
- Reconocimiento de entidades nombradas: anadir una capa token-level y ajustar sobre conjuntos propios de NER; el modelo base es adecuado para dominios en ingles con hasta 512 tokens por secuencia.
- Busqueda semantica y re-ranking: generar embeddings de parrafos y calcular similitudes coseno para indexar y recuperar documentos; util en corpus cortos o secciones de 512 tokens.
- Deteccion de toxicidad y moderacion de contenido: ajustar una cabecera binaria o multietiqueta sobre el encoder; ampliamente empleado en pipelines de moderacion.
- Respuesta a preguntas extractiva: entrenar un span predictor sobre contextos de hasta 512 tokens, apropiado para FAQ y documentacion tecnica en ingles.
- Etiquetado de datos para pipelines de ML: usar el modelo como anotador debil o generador de embeddings en tareas de deduplicacion y agrupamiento (clustering).
- Baseline reproducible para investigacion: partir de un fork fijo con revision identificada para garantizar reproducibilidad en experimentos comparativos de encoders.
- Extraccion de features para modelos downstream: usar las representaciones de capas intermedias como entrada de clasificadores ligeros.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye evaluaciones propias y, al ser un fork del original, el rendimiento esperado coincide con google-bert/bert-base-cased, pero no se aportan cifras en la informacion facilitada.

## Requisitos de hardware
- Inferencia en FP32: aproximadamente 0,4-0,5 GB de memoria para pesos y activaciones moderadas en secuencias de 512 tokens; el repo completo ocupa 1,8 GB porque incluye pesos en varios frameworks.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; para lotes pequenos basta con GTX 1050 Ti, RTX 2060 o superiores. Para alto throughput se recomienda A100, H100 o L4.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna, incluso en iGPU o CPU para inferencia en lotes pequenos.
- Opciones de despliegue: Transformers (PyTorch/TensorFlow/JAX), ONNX Runtime, TensorRT, TorchScript; tambien puede exportarse a llama.cpp/GGUF mediante herramientas de conversion aunque no es un caso documentado por el autor.
- Latencia y throughput estimados: no disponibles; en GPU moderna se esperan mediciones de decenas de miles de secuencias por segundo en clasificacion por lotes, pero no se aportan cifras en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mertie-berge/mossy-bert-base-cased | 108,9 M | 512 | no disponible (sin benchmarks propios) | Apache 2.0 | Hugging Face |
| google-bert/bert-base-cased | 108,9 M | 512 | benchmarks publicados GLUE/SQuAD en su model card | Apache 2.0 | Hugging Face |
| google-bert/bert-base-uncased | 108,9 M | 512 | benchmarks publicados GLUE/SQuAD | Apache 2.0 | Hugging Face |
| roberta-base | 125 M | 512 | benchmarks publicados en su model card | MIT | Hugging Face |
| distilbert-base-cased | 66 M | 512 | benchmarks publicados (GLUE) | Apache 2.0 | Hugging Face |

El fork no difiere en parametros ni contexto del BERT base original; la principal diferencia es la ausencia de documentacion y evaluaciones en este repositorio frente a los modelos de referencia.

## Limitaciones y advertencias
- Fork sin modificaciones documentadas: no hay evidencia de mejoras respecto al modelo original; el valor anadido es minimo mas alla de la fijacion de revision.
- Sesgos: hereda los sesgos del preentrenamiento de BERT base cased, con predominio de datos en ingles y sesgos de genero, raza y otros atributos presentes en Wikipedia y BookCorpus.
- Riesgo de alucinacion: no aplica como generador, pero como encoder puede amplificar sesgos en clasificacion y recuperacion; la moderacion de contenidos depende del ajuste posterior.
- Limitacion de contexto: 512 tokens fijos; no apto para documentos extensos sin troceado.
- Idioma: sin documentacion de capacidades multilingues; su uso en castellano no esta respaldado por la ficha.
- Licencia: Apache 2.0 permite uso comercial con atribucion y distribucion de avisos de licencia; mantener el texto de licencia al redistribuir pesos derivados.
- Caveat de produccion: al ser un fork de usuario con 0 descargas y 0 likes, conviene validar pesos contra el original y preferir google-bert/bert-base-cased para uso en produccion salvo necesidad de reproducibilidad especifica.
- No dispone de pipeline declarado en el Hub; habra que definir la tarea manualmente al cargarlo.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/mertie-berge/mossy-bert-base-cased
- Modelo base original: https://huggingface.co/google-bert/bert-base-cased
- Paper BERT: https://arxiv.org/abs/1810.04805
- Repositorio de BERT (Google Research): https://github.com/google-research/bert
- Revison fuente citada: cd5ef92a9fb2f889e972770a36d4ed042daf221e (en google-bert/bert-base-cased)
