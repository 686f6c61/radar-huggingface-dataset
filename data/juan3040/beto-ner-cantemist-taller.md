# Juan3040/beto-ner-cantemist-taller

## Resumen

`Juan3040/beto-ner-cantemist-taller` es un modelo de clasificación de tokens (token-classification) basado en BETO, la variante en español de BERT publicada por el Barcelona Supercomputing Center. El checkpoint tiene 109.262.595 parámetros y se distribuye en formato safetensors con un tamaño de repositorio de 0,4 GB, lo que corresponde a un encoder tipo BERT-base en precisión de 32 bits. El nombre del repositorio sugiere un ajuste fino orientado a reconocimiento de entidades nombradas (NER) sobre el corpus CANTEMIST, un conjunto de informes clínicos oncológicos en español, aunque la model card no lo confirma de forma explícita.

El modelo se publica bajo la librería `transformers` con pipeline `token-classification` y es compatible con los endpoints de Hugging Face. Es relevante como ejemplo de ajuste fino de un encoder español para extracción de información biomédica, un caso de uso habitual en procesamiento de lenguaje clínico. No obstante, la model card está sin completar (plantilla por defecto), no declara licencia ni idiomas, y el repositorio registra cero descargas y cero likes en el momento de la consulta, por lo que debe tratarse como un checkpoint experimental o de taller sin validación pública.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer, familia BETO) |
| Parametros totales | 109.262.595 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (BETO base admite hasta 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible en la model card (BETO está preentrenado en español) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Pipeline | token-classification |
| Tamano del repositorio | 0,4 GB |
| Libreria | transformers |
| Compatibilidad endpoints | si (`endpoints_compatible`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder de tipo BERT, coherente con la etiqueta `bert` y con el recuento de parámetros de 109,26 millones, que coincide con la configuración de BETO-base (12 capas, 768 dimensiones ocultas, 12 cabezas de atención). El modelo se ha ajustado para clasificación de tokens, es decir, asigna una etiqueta BIO/BIOES a cada token de entrada para tareas de extracción de entidades.

No hay información disponible sobre el procedimiento de entrenamiento: la model card no detalla el número de tokens, la composición del dataset, hiperparámetros, régimen de precisión ni si hubo técnicas de regularización o validación cruzada. El nombre del repositorio apunta a un ajuste sobre CANTEMIST (corpus de informes clínicos oncológicos en español anotados con entidades clínicas), pero este dato no está confirmado en la documentación del modelo. Tampoco se documenta ninguna innovación técnica adicional.

## Capacidades

- Clasificación de tokens a nivel de secuencia (NER): asignación de etiquetas a cada token de entrada.
- Extracción de entidades nombradas en textos en español, presumiblemente de dominio clínico según el nombre del checkpoint.
- Procesamiento de secuencias de hasta 512 tokens (límite estándar de BETO, no confirmado en la model card).
- No dispone de generación de texto, razonamiento multi-paso, tool calling ni capacidades de agente.
- No dispone de visión, audio ni modo de razonamiento explícito.
- Capacidades multilingües: no disponibles según la model card; BETO está orientado a español.

## Casos de uso

- Extracción de entidades clínicas en informes oncológicos: el modelo puede etiquetar menciones de tumores, localizaciones anatómicas, tratamientos y biomarcadores en informes CANTEMIST, siempre que se valide su calidad antes de usarlo en producción.
- Anonimización de historiales clínicos: la detección de nombres, fechas y localizaciones permite enmascarar datos personales antes de compartir documentos entre sistemas.
- Indexación semántica de documentación hospitalaria: las entidades extraídas alimentan índices de búsqueda estructurada sobre corpus clínicos en español.
- Preprocesado para pipelines de NLP biomédico: el modelo actúa como primer eslabón para tareas posteriores de relación entre entidades o clasificación de documentos.
- Investigación académica en PLN clínico: útil como línea base para comparar estrategias de ajuste fino de BETO sobre corpus especializados.
- Etiquetado asistido en anotación manual: el modelo propone etiquetas que revisores humanos corrigen, acelerando la creación de nuevos conjuntos anotados.
- Clasificación de menciones en textos administrativos sanitarios: extracción de códigos de procedimiento, fármacos o diagnósticos en documentación estructurada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de evaluación (F1, precisión, recall) ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,45 GB de pesos más activaciones; en fp16, alrededor de 0,25 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; tarjetas como RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo está sobredimensionado para GPUs de gama alta.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en CPU para cargas moderadas.
- Opciones de despliegue: `transformers` (pipeline `token-classification`), servidores de inferencia compatibles con modelos BERT (TGI, vLLM, ONNX Runtime, TorchScript) y exportación a ONNX para optimización.
- Latencia y throughput estimados: no disponibles; al tratarse de un encoder de 109 M de parámetros, la latencia típica en GPU es de milisegundos por secuencia de 512 tokens, pero no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Juan3040/beto-ner-cantemist-taller | 109,26 M | no disponible (BETO base: 512) | NER clínico (presunto) | no disponible | Hugging Face, 0 descargas |
| BETO base (dccuchile/bert-base-spanish-wwm-cased) | 109,9 M | 512 | Encoder general en español | no disponible en la ficha | Hugging Face, ampliamente usado |
| PlanTL-GOB-ES/bsc-bio-ehr-es | ~110 M | 512 | NER biomédico en español | Apache 2.0 (según su ficha) | Hugging Face, con benchmarks publicados |
| mBERT (bert-base-multilingual-cased) | 178 M | 512 | Encoder multilingüe | Apache 2.0 | Hugging Face |

La comparativa se basa en conocimiento general de la familia BETO/BERT; los datos de los modelos alternativos no provienen de la información proporcionada en esta consulta y deben verificarse en sus respectivas fichas.

## Limitaciones y advertencias

- La model card está sin completar: no hay información sobre datos de entrenamiento, licencia, idiomas ni evaluación, lo que impide verificar su idoneidad para uso comercial o clínico.
- Licencia no declarada: no se puede asumir permiso de uso comercial; es imprescindible contactar con el autor antes de integrarlo en productos.
- Cero descargas y cero likes: no hay evidencia pública de uso ni validación por la comunidad.
- Riesgo de alucinación en el sentido de falsos positivos y negativos en la extracción de entidades: sin métricas publicadas no se puede estimar su precisión real.
- Sesgos potenciales derivados del corpus de ajuste (presuntamente CANTEMIST): el modelo puede degradarse fuera del dominio clínico oncológico o con variantes dialectales del español.
- Longitud de contexto no confirmada: si se usa con secuencias superiores a 512 tokens habrá truncamiento silencioso.
- No apto para generación de texto ni tareas fuera de la clasificación de tokens.
- En producción clínica, cualquier uso debe ir acompañado de validación local y supervisión humana, dado el carácter sensible de los datos.

## Enlaces

- Hugging Face: https://huggingface.co/Juan3040/beto-ner-cantemist-taller
- Paper de BETO (referencia en los tags): https://arxiv.org/abs/1910.09700
- Paper de BERT: https://arxiv.org/abs/1810.04805
- BETO base en Hugging Face: https://huggingface.co/dccuchile/bert-base-spanish-wwm-cased
- Corpus CANTEMIST (referencia del nombre del checkpoint): https://temu.bsc.es/cantemist/
