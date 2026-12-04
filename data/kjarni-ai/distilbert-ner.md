# kjarni-ai/distilbert-NER

## Resumen

distilbert-NER es un modelo de reconocimiento de entidades nombradas (NER) en inglés, resultado del fine-tuning de DistilBERT sobre el corpus CoNLL-2003. El modelo original fue entrenado por dslim y esta ficha corresponde a una reproducción alojada por kjarni-ai, que mantiene los pesos, la configuracion y el tokenizer byte a byte identicos al original (revision `dfa2838a127384aabb82ed7719e16dab84c42a2a`). Su proposito es identificar personas (PER), organizaciones (ORG), localizaciones (LOC) y entidades miscelaneas (MISC) en texto periodistico en ingles.

Con 65,2 millones de parametros y una ventana de 512 tokens, es un modelo compacto orientado a inferencia local y de baja latencia. La relevancia de esta copia concreta reside en su empaquetado para la libreria Kjarni, que permite ejecutarlo de forma nativa (sin runtime de Python, PyTorch ni ONNX Runtime) desde CLI, Python, Rust, C#, C++, Go y a traves de una API en C. El repositorio ocupa aproximadamente 0,3 GB y se distribuye bajo licencia Apache 2.0.

La arquitectura es un transformer encoder destilado, sin capacidades generativas: es un clasificador de tokens (token-classification) que asigna etiquetas BIO a cada token y agrupa las entidades resultantes. No incorpora modo de razonamiento, tool calling ni capacidades multimodales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilacion de BERT) |
| Parametros totales | 65.197.833 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 0,3 GB; se excluyen las copias ONNX) |
| Tarea | token-classification (NER) |
| Etiquetas | PER, ORG, LOC, MISC (esquema CoNLL-2003) |
| Modelo base | dslim/distilbert-NER |
| Libreria | kjarni |

## Arquitectura y entrenamiento

DistilBERT es un transformer encoder de 6 capas obtenido por destilacion de conocimiento a partir de BERT-base, lo que reduce el numero de parametros hasta los 66 millones (65,2 millones en esta implementacion) manteniendo aproximadamente el 97 % del rendimiento de BERT en tareas de comprension del lenguaje segun la literatura original. Sobre esta base, dslim realizo un fine-tuning supervisado para etiquetado de secuencias sobre CoNLL-2003, un corpus de articulos de agencia Reuters en ingles anotados con cuatro categorias de entidad.

El modelo clasifica cada token con etiquetas en formato BIO y la agrupacion en entidades se realiza en post-proceso. Kjarni implementa la estrategia de agregacion equivalente a `aggregation_strategy="first"` de transformers, y segun la model card los offsets y las puntuaciones coinciden hasta tres decimales con el pipeline `ner` de transformers 5.16 sobre la frase de ejemplo. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa, ya que no es un modelo generativo. No se especifica el numero exacto de tokens de entrenamiento ni la composicion detallada del dataset mas alla de CoNLL-2003.

## Capacidades

- Reconocimiento de entidades nombradas en ingles: personas (PER), organizaciones (ORG), localizaciones (LOC) y miscelanea (MISC).
- Clasificacion a nivel de token con puntuaciones de confianza por entidad.
- Devolucion de offsets de inicio y fin para cada entidad detectada, lo que facilita el resaltado y la sustitucion en texto.
- Agrupacion configurable de tokens en entidades (estrategia `first` por defecto, con otras disponibles).
- Ejecucion nativa y offline mediante la libreria Kjarni, sin dependencia de Python, PyTorch ni ONNX Runtime.
- Enlaces de integracion en CLI, Python, Rust, C#, C++ (via API C) y Go.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Extraccion de entidades en articulos periodisticos: el modelo esta entrenado sobre CoNLL-2003 (Reuters), por lo que es adecuado para poblar indices de personas, organizaciones y lugares en archivos de noticias y facilitar la busqueda por entidad.
- Anonimizacion y seudonimizacion de textos: detectar nombres de personas (PER) y organizaciones (ORG) con sus offsets permite sustituirlos por marcadores antes de almacenar o compartir documentos, usando los offsets devueltos para la sustitucion exacta.
- Enriquecimiento de CRM y correo: procesar hilos de email o notas de clientes en ingles para extraer empresas, ubicaciones y nombres y rellenar campos estructurados de forma automatica.
- Preprocesado para pipelines de RAG: etiquetar entidades en documentos antes de la indexacion vectorial, de modo que las consultas puedan filtrarse por organizacion o localizacion ademas de por similitud semantica.
- Analisis de noticias financieras: extraer organizaciones y localizaciones de comunicados y articulos para construir grafos de menciones o monitorizar la cobertura de una empresa concreta.
- Despliegue en entornos sin Python ni GPU: gracias al empaquetado de Kjarni, el modelo puede integrarse en servicios escritos en Rust, Go o C# y ejecutarse en CPU en entornos air-gapped, con un peso de repositorio de 0,3 GB.
- Etiquetado asistido para anotacion humana: generar preanotaciones de entidades que un revisor corrige despues, reduciendo el coste de construir corpus NER propios en ingles.

## Benchmarks y rendimiento

La model card original reporta un F1 de 0,92 sobre CoNLL-2003. No se han publicado en la informacion disponible resultados desglosados por clase ni comparaciones numericas con otros modelos.

| Benchmark | Resultado |
|---|---|
| CoNLL-2003 (F1) | 0,92 (reportado por dslim) |
| MMLU | no disponible |
| HumanEval | no disponible |
| GSM8K | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (65,2 millones de parametros, aproximadamente 260 MB de pesos en fp32); el modelo es apto para CPU.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (por ejemplo, RTX 3060 o superior) ejecutaria la inferencia con latencia muy baja, aunque no se documentan cifras.
- Cabe holgadamente en cualquier GPU consumer y en sistemas sin GPU dedicada.
- Opciones de despliegue: libreria Kjarni (CLI, Python, Rust, C#, C++, Go, API C). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles. La model card indica que el modelo se descarga en el primer uso (aproximadamente 260 MB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kjarni-ai/distilbert-NER | 65,2 M | 512 tokens | NER en ingles (CoNLL-2003) | Apache 2.0 | Hugging Face, via Kjarni |
| dslim/distilbert-NER | 65,2 M | 512 tokens | NER en ingles (CoNLL-2003) | Apache 2.0 | Hugging Face (transformers) |
| BERT-base NER (referencia) | ~110 M | 512 tokens | NER en ingles | Apache 2.0 (segun variante) | Hugging Face |
| spaCy `en_core_web_trf` | no disponible | no disponible | NER y pipeline linguistico | MIT (libreria) | spaCy |

La diferencia principal frente a dslim/distilbert-NER es el empaquetado: los pesos son identicos, pero esta copia se distribuye para ejecucion nativa con Kjarni en lugar del ecosistema transformers. Frente a un BERT-base fine-tuneado para NER, DistilBERT ofrece menor huella computacional a costa de cierta precision. No se dispone de datos de rendimiento comparativos adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre texto periodistico en ingles (CoNLL-2003); el rendimiento puede degradarse en dominios como texto clinico, legal, redes sociales o lenguaje coloquial.
- Solo soporta ingles; no se ha validado su comportamiento en castellano ni en otros idiomas.
- Riesgo de alucinacion entendido como falsos positivos y negativos en la deteccion de entidades, especialmente en la clase MISC, que agrupa categorias heterogeneas.
- Los sesgos del corpus original (Reuters, prensa angloparlante) pueden reflejarse en la deteccion de nombres y organizaciones, con menor cobertura de entidades de determinadas regiones o culturas.
- Ventana de contexto de 512 tokens: los documentos largos deben segmentarse, con el riesgo de perder entidades que crucen los limites de los fragmentos.
- La puntuacion de confianza no es una probabilidad calibrada para decisiones criticas; conviene aplicar umbrales y revision humana en flujos sensibles.
- Licencia Apache 2.0, que permite uso comercial y modificacion con atribucion; kjarni-ai no esta afiliado ni respaldado por dslim.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; se trata de una copia reciente sin validacion independiente de la comunidad.
- No es un modelo generativo: no debe emplearse para resumir, responder preguntas ni generar texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kjarni-ai/distilbert-NER
- Modelo original: https://huggingface.co/dslim/distilbert-NER
- Documentacion de Kjarni: https://kjarni.ai
- Script de instalacion de Kjarni: https://kjarni.ai/install.sh
- Repositorio de Kjarni para Go: https://github.com/kjarni-ai/kjarni-go
