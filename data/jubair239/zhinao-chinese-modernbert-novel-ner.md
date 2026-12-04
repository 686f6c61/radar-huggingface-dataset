# jubair239/zhinao-chinese-modernbert-novel-ner

## Resumen

Zhinao-chinese-modernbert-novel-ner es un modelo de reconocimiento de entidades nombradas (NER) especializado en novelas chinas, obtenido mediante ajuste fino completo (full fine-tuning) del modelo base qihoo360/Zhinao-ChineseModernBert. Lo desarrolla el autor jubair239 y resuelve la extraccion de terminos propios del genero de ficcion china: personajes, organizaciones, localizaciones, roles, razas, habilidades, conceptos, niveles de poder, objetos, eventos y entidades geopoliticas.

El modelo parte de una arquitectura ModernBERT adaptada al chino por Qihoo 360, con 227,6 millones de parametros y una ventana de contexto efectiva de 512 subtokens. Se entrena sobre el dataset jetaudio/novels_ner_2pass y se distribuye con licencia Apache-2.0, lo que permite uso comercial segun los terminos del modelo base.

Es relevante para pipelines de extraccion de informacion en corpus literarios chinos, construccion de grafos de conocimiento de novelas, sistemas de resumen con entidades y herramientas de analisis narrativo. No obstante, sus metricas publicadas son muy bajas (F1 de 0,0349 en test), por lo que debe evaluarse con cautela antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) adaptado a chino |
| Parametros totales | 227.643.693 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 subtokens de entrenamiento; inferencia con ventanas solapadas de 64 caracteres |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16 segun el checkpoint) |
| Idiomas soportados | chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Tarea | token-classification (NER con etiquetas BIOES) |
| Tipos de entidad | PER, ORG, LOC, ROLE, RACE, ABILITY, CONCEPT, POWER_LV, ITEM, EVENT, GPE (45 etiquetas BIOES) |
| Modelo base | qihoo360/Zhinao-ChineseModernBert |
| Dataset de entrenamiento | jetaudio/novels_ner_2pass |
| Revision fijada del modelo | 9d7de7b1a8f05eb80b17bc50007eb7a0cf8ad5ab |
| Revision fijada del dataset | 5ec61978033ea17d46832afcc9fd05208a615cd2 |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia ModernBERT, preentrenado originalmente por Qihoo 360 para chino y ajustado aqui con todos sus parametros sobre una tarea de etiquetado de secuencias. La innovacion principal del ajuste es que la entrada se construye a nivel de caracteres en lugar de usar la tokenizacion BPE original: esto evita que las fusiones BPE de Qwen crucen los limites de una entidad, a costa de perder algo de compresion y de desviarse de la distribucion de tokenizacion original. La supervision se aplica sobre el primer subtoken de cada caracter.

El entrenamiento se realizo en dos GPUs T4 con DDP, precision mixta `fp16_safe` (MLP con compuerta y cabeza de prediccion en FP32, atencion en FP16 AMP), atencion SDPA, padding dinamico a multiplos de 8, agrupacion por longitud y AdamW fusionado. La ventana maxima es de 512 subtokens y la inferencia usa ventanas solapadas con 64 caracteres de solape, fusion a nivel de documento y decodificacion BIOES restringida. Los datos se construyen solo a partir del campo `tokens` (se excluye `original_text` por contener anotaciones en linea), se eliminan duplicados exactos, se descartan etiquetas duplicadas ambiguas y se canoniza el BIOES malformado de forma determinista. El split train/validation es agrupado por texto exacto con semilla, pero no es disjunto por libro porque no hay identificadores de libro disponibles.

## Capacidades

- Extraccion de entidades nombradas en texto narrativo chino con 11 tipos: PER, ORG, LOC, ROLE, RACE, ABILITY, CONCEPT, POWER_LV, ITEM, EVENT y GPE.
- Etiquetado a nivel de caracter con offsets Unicode exactos (indice `end` exclusivo), lo que permite recuperar el span literal del texto original.
- Decodificacion BIOES restringida a nivel de documento, con fusion de ventanas solapadas para secuencias largas.
- Puntuacion por entidad basada en la probabilidad media de la etiqueta seleccionada (no calibrada como probabilidad de entidad).
- Procesamiento por lotes mediante el helper `NovelTermExtractor` incluido en el repositorio.
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue limitada al chino; no se declaran otros idiomas.

## Casos de uso

- Construccion de grafos de conocimiento de novelas: extraer personajes, organizaciones y lugares de un corpus de ficcion china para poblar una base de datos de relaciones y entidades, usando los offsets exactos para enlazar cada mencion con su contexto.
- Analisis narrativo y resumenes con entidades: identificar los personajes y eventos principales de cada capitulo para generar resumenes estructurados o lineas temporales de la trama.
- Sistemas de busqueda semantica sobre literatura: indexar menciones de entidades para permitir consultas del tipo "capitulos donde aparece determinado personaje" o "eventos asociados a una organizacion".
- Anotacion asistida para humanidades digitales: preetiquetar corpus literarios y acelerar la revision manual por parte de investigadores, dado que el modelo produce spans exactos y tipos predefinidos.
- Extraccion de terminologia de genero (niveles de poder, habilidades, razas): util para glosarios, wikis de franquicias o bases de datos de sistemas de cultivo en novelas xianxia y wuxia.
- Preprocesamiento para motores de recomendacion literaria: enriquecer los metadatos de cada obra con entidades detectadas para mejorar la similitud entre novelas.
- Deteccion de menciones para moderacion o analisis de contenido en plataformas de ficcion serializada, filtrando por tipos de entidad como PER o EVENT.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos como micro scores exactos de span y tipo tras fusion de ventanas solapadas y decodificacion BIOES restringida:

| Split | Precision | Recall | F1 | Documentos |
|---|---:|---:|---:|---:|
| Validacion | 0,0287 | 0,0198 | 0,0234 | 536 |
| Test | 0,0432 | 0,0293 | 0,0349 | 50 |

No se han publicado comparaciones con otros modelos en la informacion disponible. El autor indica que la referencia ELECTRA `jetaudio/novel_ner_v2` y el dataset `jetaudio/novels_pro_ner` solo informaron la taxonomia de etiquetas y no se usaron como baseline comparable.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en fp16 para los 227,6 millones de parametros, mas overhead de activaciones y ventanas solapadas; el repositorio ocupa 0,9 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el entrenamiento se realizo en dos T4, por lo que T4, RTX 3060, RTX 4090, A100 y H100 son suficientes para inferencia.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con 4 GB o mas.
- Opciones de despliegue: transformers con el helper `NovelTermExtractor` del repositorio (requiere PyTorch >= 2.6 y las versiones de `requirements-kaggle.txt`); el pipeline generico de Hugging Face no es equivalente porque no aplica la pretokenizacion por caracteres, la fusion de solapes ni la decodificacion restringida.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jubair239/zhinao-chinese-modernbert-novel-ner | 227,6 M | 512 subtokens | NER de novelas chinas | Apache-2.0 | Hugging Face |
| qihoo360/Zhinao-ChineseModernBert | no disponible | no disponible | encoder chino general | no disponible | Hugging Face (modelo base) |
| jetaudio/novel_ner_v2 | no disponible | no disponible | NER de novelas (ELECTRA) | no disponible | Hugging Face (referencia de taxonomia) |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento muy bajo: F1 de 0,0349 en test y 0,0234 en validacion, con precision y recall por debajo del 5 %. No es apto para produccion sin una evaluacion y un reentrenamiento adicionales.
- El conjunto de test oficial es muy pequeno (50 documentos) y el split no es disjunto por libro, por lo que los resultados no demuestran generalizacion a novelas no vistas.
- La licencia del dataset de origen no esta declarada; la Apache-2.0 del modelo sigue al modelo base y no cubre el dataset fuente.
- El pipeline generico de Hugging Face no reproduce el comportamiento del modelo; es obligatorio usar el helper incluido con pretokenizacion por caracteres, fusion de solapes y decodificacion restringida.
- La puntuacion devuelta no es una probabilidad calibrada de entidad, sino la media de probabilidad de la etiqueta seleccionada.
- Solo soporta chino; no hay capacidades multilingues declaradas.
- Riesgo de alucinacion y de spans incorrectos en textos con estilos o dominios alejados del corpus de entrenamiento.
- No se han publicado analisis de sesgos en la informacion disponible.
- Requiere PyTorch >= 2.6 y versiones especificas de dependencias; la precision mixta se selecciona dinamicamente y puede caer a FP32 si falla.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jubair239/zhinao-chinese-modernbert-novel-ner
- Modelo base: https://huggingface.co/qihoo360/Zhinao-ChineseModernBert
- Dataset de entrenamiento: https://huggingface.co/datasets/jetaudio/novels_ner_2pass
- Dataset de referencia de taxonomia: https://huggingface.co/datasets/jetaudio/novels_pro_ner
- Modelo de referencia ELECTRA: https://huggingface.co/jetaudio/novel_ner_v2
