# dalianis/SweBERT-NER

## Resumen

SweBERT-NER es un modelo de reconocimiento de entidades nombradas (NER) para sueco, obtenido mediante fine-tuning de KB-BERT (`KB/bert-base-swedish-cased`), el modelo base entrenado por KBLab en la Biblioteca Nacional de Suecia. Lo publica el usuario dalianis en Hugging Face y está pensado para la extracción de entidades en texto periodístico sueco, ya que se ha ajustado sobre el corpus Web News 2012 de Språkbanken Text.

Arquitectura transformer encoder-only tipo BERT con 124.141.109 parámetros totales (aproximadamente 124 M, coherente con un BERT-base). El modelo resuelve la tarea de token-classification y devuelve etiquetas de entidad sobre cada token del texto de entrada. Su relevancia es acotada: cubre una necesidad concreta (NER en sueco con un conjunto de etiquetas amplio, 18 categorías) dentro de un ecosistema donde los modelos multilingües no siempre rinden igual en sueco que un modelo específico.

El conjunto de etiquetas es inusualmente granular para un NER estándar: además de nombres de persona, organización y localización, incluye edad, nacionalidad, webs, correos, teléfonos, fármacos, mascotas o unidades sanitarias. El repositorio ocupa 0,5 GB y los pesos se distribuyen en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (BERT-base), fine-tuning para token classification |
| Parametros totales | 124.141.109 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (arquitectura BERT-base, tipicamente 512 tokens) |
| Tipos de cuantizacion | No disponible; al ser safetensors, admite cuantizacion a int8/fp16 mediante herramientas externas |
| Idiomas soportados | Sueco (sv) |
| Licencia | Apache 2.0 (pesos ajustados); el modelo base KB-BERT no tiene licencia explicita |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un BERT-base (encoder bidireccional de 12 capas, dimension oculta 768, 12 cabezas de atencion, en la configuracion estandar de KB-BERT) al que se le ha anadido una cabeza de clasificacion token a token. El fine-tuning se realizo sobre Web News 2012 (Webbnyheter 2012) de Språkbanken Text, un corpus de noticias web en sueco licenciado bajo CC BY 4.0 y que no se redistribuye en el repositorio.

La anotacion del corpus combina trabajo manual y semiautomatico y suma 146.978 menciones de entidad repartidas en 18 etiquetas. La distribucion esta muy desbalanceada: Last_Name (37.612), Location (36.029), First_Name (34.405) y Organisation (20.344) concentran la mayor parte, mientras que categorias como Drug, Firandet u Org tienen una sola mencion cada una. No se documentan en la informacion disponible detalles sobre hiperparametros de entrenamiento, numero de epocas, esquema de etiquetado (BIO/BILUO) ni si hubo validacion cruzada.

## Capacidades

- Reconocimiento de entidades nombradas en sueco sobre texto libre, token a token.
- Deteccion de nombres de persona (nombre y apellido por separado), localizaciones y organizaciones.
- Extraccion de entidades numericas y temporales: edad, fechas completas, partes de fecha y siglos.
- Extraccion de datos de contacto: sitios web, correos electronicos y numeros de telefono.
- Deteccion de nacionalidades, unidades sanitarias, farmacos, mascotas y festividades.
- Integracion directa con el pipeline `token-classification` de transformers.
- No soporta tool calling, agentes, vision ni audio: es un modelo puramente discriminativo de etiquetado.
- Capacidad multilingue limitada al sueco; no se declaran otros idiomas.

## Casos de uso

- Enriquecimiento de archivos periodisticos: procesar hemerotecas digitales en sueco para etiquetar personas, lugares y organizaciones y habilitar busqueda facetada sobre el contenido.
- Extraccion de entidades en pipelines de monitorizacion de medios: dado un flujo de noticias suecas, identificar automaticamente empresas y localizaciones mencionadas para analisis de reputacion o de cobertura geografica.
- Anonimizacion y seudonimizacion de textos: detectar nombres propios, correos y telefonos antes de publicar o compartir documentos, usando las etiquetas First_Name, Last_Name, Email y Phone_Number.
- Construccion de grafos de conocimiento: extraer relaciones persona-organizacion-lugar a partir de articulos y alimentar una base de datos de entidades enlazadas.
- Analisis de datos estructurados en textos legales o administrativos suecos: identificar unidades sanitarias, fechas y nacionalidades en expedientes o informes.
- Preprocesado para tareas downstream: usar las entidades detectadas como features para clasificacion de documentos, resumen o sistemas de recomendacion de noticias.
- Deteccion de datos personales para cumplimiento de RGPD en corpus suecos, siempre que se valide la cobertura real de las etiquetas minoritarias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de precision, recall ni F1 sobre conjuntos de evaluacion, ni comparaciones con otros modelos NER en sueco.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 0,5 GB para los pesos mas el overhead de activaciones; en fp16, aproximadamente 0,25 GB.
- Cabe sobradamente en cualquier GPU consumer: GTX 1060 6 GB, RTX 3060, RTX 4090, etc. Tambien puede ejecutarse en CPU con latencias aceptables para lotes pequenos.
- GPU recomendadas para alto throughput: A100, H100 o L4 si se procesan grandes volumenes en lote; para uso interactivo, cualquier GPU con 4 GB o mas es suficiente.
- Opciones de despliegue: pipeline de transformers, TorchServe, TGI (con soporte de token-classification limitado), ONNX Runtime y llama.cpp no aplica (no es un modelo generativo). Ollama no es la via natural para este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; al ser un encoder de 124 M, en GPU moderna el procesado por lote de secuencias de 512 tokens deberia ser del orden de miles de secuencias por minuto, pero no hay medicion publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dalianis/SweBERT-NER | 124 M | No disponible (BERT-base, tipico 512) | Sueco | Apache 2.0 (base sin licencia explicita) | Hugging Face |
| KB/bert-base-swedish-cased | 124 M | 512 (tipico BERT) | Sueco | Sin licencia explicita | Hugging Face |
| Modelos NER multilingues tipo XLM-R base | ~278 M | 512 | Multilingue | MIT / CC-BY-NC segun variante | Hugging Face |

La comparacion cuantitativa de rendimiento no esta disponible: no hay benchmarks publicados para este modelo ni resultados de referencia en la informacion proporcionada. La ventaja diferencial frente a un multilingue generico es el conjunto de 18 etiquetas especificas del dominio periodistico sueco; la desventaja es la ausencia de metricas que respalden su calidad.

## Limitaciones y advertencias

- No hay metricas publicadas de F1, precision ni recall; no es posible evaluar su calidad real sin un conjunto de test propio.
- El corpus de entrenamiento es Web News 2012, por lo que el modelo puede tener sesgos de dominio (registro periodistico) y de actualidad (entidades y vocabulario de 2012).
- Fuerte desbalance de clases: etiquetas con una sola mencion (Drug, Firandet, Org) probablemente no se detecten de forma fiable.
- Riesgo de alucinacion de entidades: como todo modelo discriminativo, puede etiquetar tokens como entidad cuando no lo son, especialmente en textos fuera del dominio periodistico.
- El modelo base KB-BERT no tiene licencia explicita; el autor advierte que quien pretenda uso comercial debe verificar los terminos del modelo base por su cuenta. La licencia Apache 2.0 solo cubre los pesos ajustados.
- Soporte unicamente de sueco; no se declaran otros idiomas ni se ha validado su comportamiento en texto coloquial, dialectal o tecnico.
- No es un modelo generativo: no sirve para resumen, traduccion ni generacion; su uso esta acotado al etiquetado de tokens.
- Fecha de creacion del repositorio posterior a la de esta ficha (2026-12-07), lo que sugiere que el modelo es muy reciente y carece de validacion independiente por parte de la comunidad (0 likes, 71 descargas).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dalianis/SweBERT-NER
- Modelo base KB-BERT: https://huggingface.co/KB/bert-base-swedish-cased
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia CC BY 4.0 del corpus: https://creativecommons.org/licenses/by/4.0/
- Corpus Web News 2012 (Språkbanken Text): https://doi.org/10.23695/qkns-c385
