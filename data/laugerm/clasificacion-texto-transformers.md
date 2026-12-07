# LaugerM/clasificacion-texto-transformers

## Resumen

El modelo `LaugerM/clasificacion-texto-transformers` es un clasificador binario de texto en espanol desarrollado por LaugerM como ejemplo pedagogico para el Seminario de Actualizacion del IFTS N.o 18 (docente: Cynthia M. Villagra). Su funcion es etiquetar comentarios cortos sobre departamentos como `positivo` o `negativo`. Se trata de un BERT diminuto entrenado desde cero, con solo 20.546 parametros, 2 capas, 2 cabezas de atencion y una dimension oculta de 32.

El modelo no busca competir con clasificadores de produccion: su proposito es ilustrar todas las piezas que se publican al compartir un modelo en Hugging Face (arquitectura en `config.json`, pesos en `model.safetensors`, tokenizer en `tokenizer.json` y `tokenizer_config.json`), asi como el codigo de entrenamiento e inferencia. Resulta relevante como material docente para entender el flujo completo de publicacion de un modelo de Transformers, no como solucion desplegable.

El tokenizer es a nivel palabra (`WordLevel`) con un vocabulario de solo 37 tokens, pasa el texto a minusculas y elimina tildes. El entrenamiento se realizo sobre un dataset sintetico de 368 comentarios generados a partir de 5 plantillas y 16 adjetivos (8 positivos y 8 negativos). La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (`BertForSequenceClassification`), 2 capas, 2 cabezas de atencion, dimension oculta 32 |
| Parametros totales | 20.546 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (tokenizer a nivel palabra, sin limite documentado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | espanol |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tokenizer | WordLevel, 37 tokens, minusculas y sin tildes |
| Etiquetas | `negativo` (0), `positivo` (1) |
| Pipeline | `text-classification` |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder de tipo BERT configurado con `BertForSequenceClassification`: 2 capas, 2 cabezas de atencion, dimension de 32 y un vocabulario propio de 37 tokens definido por un tokenizer `WordLevel`. El modelo se entreno desde cero, sin partir de un checkpoint preentrenado, lo que lo aleja del flujo habitual de fine-tuning pero mantiene identicos los artefactos publicados.

El entrenamiento fue supervisado sobre un dataset sintetico de 368 comentarios generados a partir de 5 plantillas de frases y 16 adjetivos (8 positivos y 8 negativos), con 294 registros de entrenamiento y 74 de evaluacion. Se uso entropia cruzada como funcion de perdida, optimizador AdamW con tasa de aprendizaje 0,001, 15 epocas y lotes de 16, todo con PyTorch y Hugging Face Transformers. No se documenta RLHF, DPO ni ninguna innovacion de decodificacion o atencion.

## Capacidades

- Clasificacion binaria de texto corto en espanol: devuelve `positivo` o `negativo` con una puntuacion de confianza.
- Inferencia via `pipeline("text-classification")` de Transformers, compatible con Transformers 4 y 5.
- Normalizacion de entrada: minusculas y eliminacion de tildes.
- Sin soporte de tool calling ni function calling.
- Sin capacidades de agente ni razonamiento multi-paso.
- Sin generacion de texto, codigo, matematicas, vision ni audio.
- Multilingue: no, solo espanol.
- Sin modo thinking ni capacidades especiales.

## Casos de uso

- Docencia de publicacion de modelos: sirve para mostrar en clase que `config.json`, `model.safetensors` y los archivos del tokenizer deben publicarse juntos, ya que los indices del modelo solo tienen sentido con el vocabulario de su tokenizer.
- Demostracion de sobreajuste y confianza mal calibrada: permite ilustrar como un modelo puede responder con seguridad alta (1.00) ante entradas fuera de distribucion, como "tiene una vista increible", que se convierte en `[UNK] [UNK] [UNK] [UNK]`.
- Ejercicio de analisis de sesgos de vocabulario: con solo 37 palabras conocidas, el alumnado puede experimentar que ocurre con sinonimos, negaciones o ironia y documentar los fallos.
- Prototipado rapido de un pipeline de clasificacion: sirve como esqueleto minimo para sustituir el dataset sintetico por comentarios reales y el modelo por un checkpoint preentrenado en espanol con fine-tuning.
- Pruebas de integracion con `text-embeddings-inference` y endpoints compatibles: el tag `endpoints_compatible` permite validar el despliegue de un clasificador pequeno en infraestructura de inferencia.
- Material de comparacion de tokenizers: util para contrastar un tokenizer `WordLevel` de 37 tokens frente a tokenizers BPE o WordPiece de modelos preentrenados y medir el impacto en cobertura de vocabulario.

## Benchmarks y rendimiento

| Metrica | Resultado | Conjunto |
|---|---|---|
| Accuracy | 1,000 | 74 comentarios de test sinteticos |

El propio autor advierte que este 1,000 es optimista: los comentarios de test usan las mismas plantillas y adjetivos que los de entrenamiento, por lo que equivale a un examen con las mismas preguntas que la practica. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con 20.546 parametros en safetensors el modelo ocupa decimas de megabyte en pesos.
- GPU recomendadas: cualquier GPU consumer o incluso CPU; no requiere A100, H100 ni RTX 4090.
- Cabe en cualquier GPU consumer (GTX 1050, RTX 3060, etc.) y en CPU sin problema.
- Opciones de despliegue: `pipeline` de Transformers, `text-embeddings-inference` (tag `endpoints_compatible`), y cualquier runtime compatible con safetensors y el tokenizer incluido.
- Latencia y throughput: no disponibles; por el tamano del modelo, la latencia sera del orden de milisegundos en CPU y menor en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Proposito |
|---|---|---|---|---|---|
| LaugerM/clasificacion-texto-transformers | 20.546 | no disponible | es | MIT | Ejemplo pedagogico |
| BETO (bert-base-spanish-wwm-cased) | ~110 M | 512 tokens | es | Apache 2.0 | Clasificacion con fine-tuning |
| RoBERTa-base BNE | ~125 M | 512 tokens | es | MIT | Clasificacion con fine-tuning |
| MarIA (roberta-base-bne) | ~125 M | 512 tokens | es | Apache 2.0 | Clasificacion con fine-tuning |

La comparacion es orientativa: los tres alternativos son modelos preentrenados en espanol pensados para fine-tuning en tareas reales, con vocabularios de decenas de miles de tokens y capacidad de generalizacion. El modelo de LaugerM no es comparable en rendimiento fuera de su dataset sintetico; su valor es exclusivamente didactico. No se dispone de datos de benchmarks comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Fines exclusivamente educativos; no apto para produccion.
- Solo conoce 37 palabras; cualquier otra se convierte en `[UNK]`, y el modelo responde igualmente con confianza alta, lo que produce errores seguros y mal calibrados.
- No entiende negaciones ("no es luminoso") ni ironia, porque las frases de entrenamiento no las incluyen.
- El dataset es sintetico y generado por plantillas, por lo que el accuracy de test (1,000) es optimista y no refleja rendimiento real.
- Vocabulario minimo: sinonimos, errores ortograficos o variaciones morfologicas quedan fuera de distribucion.
- Solo espanol, con normalizacion que elimina tildes y pasa a minusculas.
- Licencia MIT: permite uso comercial, pero el modelo no es adecuado para ello por sus limitaciones tecnicas.
- Modelo y tokenizer son inseparables: publicar los pesos sin el tokenizer original inutiliza el modelo.
- Para uso real, el propio autor recomienda partir de un modelo preentrenado en espanol y hacer fine-tuning con comentarios reales.

## Enlaces

- Hugging Face: https://huggingface.co/LaugerM/clasificacion-texto-transformers
- Repositorio del autor (incluye `train.py`, `predict.py` y `requirements.txt` en la raiz del repo de Hugging Face): https://huggingface.co/LaugerM/clasificacion-texto-transformers/tree/main
- Documentacion de Transformers para `text-classification`: https://huggingface.co/docs/transformers/tasks/sequence_classification
- Documentacion de `text-embeddings-inference`: https://huggingface.co/docs/text-embeddings-inference
