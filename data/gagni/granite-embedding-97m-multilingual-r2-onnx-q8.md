# gagni/granite-embedding-97m-multilingual-r2-onnx-q8

## Resumen

Granite Embedding 97M multilingual r2 es un modelo de embeddings de frases desarrollado originalmente por IBM dentro de la familia Granite. Esta ficha concreta corresponde a una version cuantizada publicada por el usuario gagni en Hugging Face: una conversion a ONNX con cuantizacion dinamica int8 mixta del modelo base `ibm-granite/granite-embedding-97m-multilingual-r2`. El modelo resuelve tareas de representacion vectorial de texto (feature-extraction) para busqueda semantica, recuperacion de informacion y similitud entre frases, con soporte multilingue y un tamano muy reducido (97 millones de parametros) que lo hace apto para despliegues con recursos limitados.

La relevancia de esta variante radica en su empaquetado para inferencia en produccion: formato ONNX, cuantizacion int8 selectiva y un tamano de repositorio de aproximadamente 0,1 GB, lo que permite ejecutar embeddings en CPU con latencias del orden de decenas de milisegundos por texto. La arquitectura subyacente es ModernBERT (asi lo indica la etiqueta del repositorio), un transformer encoder optimizado para eficiencia, y el pooling es CLS seguido de normalizacion L2, sin prefijo de consulta.

Es importante subrayar que esta publicacion no es el modelo oficial de IBM, sino una conversion cuantizada de terceros bajo licencia Apache 2.0. El autor reporta una comparativa interna de calidad y latencia entre variantes int8, q4 y la mixta, aunque advierte que el conjunto de evaluacion es muy pequeno (10 consultas) y que las diferencias por debajo de 0,03 deben considerarse ruido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder) |
| Parametros totales | 97 millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 dinamica mixta (MatMul y Gather en int8; 12 MatMul `mlp/Wo` en fp32) |
| Idiomas soportados | multilingue (lista concreta no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |
| Tamano del artefacto | 119 MB (variante mixta publicada) |
| Pooling | CLS (primer token) + normalizacion L2 |
| Prefijo de consulta | ninguno |
| Libreria | ONNX |
| Pipeline | feature-extraction |
| Compatibilidad | text-embeddings-inference, endpoints_compatible |

## Arquitectura y entrenamiento

El modelo base es un encoder de la familia ModernBERT con 97 millones de parametros, disenado para generar representaciones densas de texto. Esta variante no reentrena el modelo: aplica cuantizacion dinamica int8 por canal sobre las operaciones MatMul y Gather, manteniendo en fp32 las 12 matrices `mlp/Wo`, que segun el autor concentran la mayor parte de la perdida de calidad asociada a la cuantizacion int8. El resultado es un grafo ONNX de 119 MB que preserva buena parte de la calidad del modelo original reduciendo el coste computacional y de memoria.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base utilizo RLHF, DPO u otras tecnicas de alineacion; estos datos corresponden a la model card oficial de IBM, que no forma parte de la informacion proporcionada. La innovacion tecnica destacable de esta publicacion es la estrategia de cuantizacion mixta selectiva por capas, que busca un equilibrio entre tamano, latencia y fidelidad de ranking.

## Capacidades

- Generacion de embeddings de texto para similitud semantica y recuperacion de informacion.
- Soporte multilingue (segun las etiquetas del repositorio; lista de idiomas no detallada).
- Extraccion de caracteristicas (feature-extraction) compatible con pipelines de sentence-embeddings.
- Integracion con text-embeddings-inference y endpoints compatibles.
- Ejecucion en CPU con latencias bajas gracias a la cuantizacion int8.
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso: es un modelo exclusivamente de representacion.
- No dispone de capacidades de vision ni audio.

## Casos de uso

- Busqueda semantica en aplicaciones web: indexar documentos y consultas como vectores normalizados y recuperar por similitud coseno; el tamano de 119 MB permite desplegarlo junto al servicio de busqueda sin GPU.
- Recuperacion aumentada (RAG) en produccion: generar embeddings de fragmentos de documentacion y de preguntas de usuario en pipelines de LLM, con latencia de decenas de milisegundos por texto en CPU.
- Deduplicacion y clustering de textos: agrupar articulos, tickets o registros similares calculando embeddings y aplicando umbrales de distancia, aprovechando el soporte multilingue.
- Moderacion y clasificacion por similitud: comparar mensajes entrantes contra un conjunto de ejemplos etiquetados para enrutar o filtrar contenido.
- Busqueda multilingue en catalogos: permitir consultas en un idioma y recuperar documentos en otro, siempre que se valide el comportamiento en los idiomas de interes.
- Sistemas de recomendacion basados en contenido: representar items y perfiles de usuario como vectores para calcular afinidad.
- Despliegue en entornos con recursos limitados: servicios en contenedores sin GPU, edge computing o funciones serverless donde el presupuesto de memoria es reducido.

## Benchmarks y rendimiento

El autor reporta una comparativa interna de variantes sobre un conjunto pequeno de ranking (10 consultas, frances/ingles), con la advertencia de que diferencias inferiores a 0,03 son ruido.

| Variante | Tamano | Latencia (1 texto, CPU) | nDCG@5 (conjunto fr/en pequeno) |
|---|---|---|---|
| int8, todas las capas | 98 MB | ~22 ms | 0,889 |
| q4 | 294 MB | ~37 ms | 0,940 |
| Esta publicacion (int8 mixta) | 119 MB | ~26 ms | 0,952 |

No se han publicado resultados de benchmarks estandar (MMLU, MTEB, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; en CPU el artefacto ocupa 119 MB en disco y una huella de memoria del orden de cientos de MB segun el runtime ONNX.
- GPU recomendadas: no necesarias; cualquier GPU con soporte ONNX Runtime puede acelerar la inferencia, pero el modelo esta optimizado para CPU.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU.
- Opciones de despliegue: ONNX Runtime, text-embeddings-inference (compatible), endpoints compatibles con la API de Hugging Face; no se mencionan integraciones con vLLM, llama.cpp ni Ollama.
- Latencia estimada: aproximadamente 26 ms por texto en CPU para la variante publicada, segun el autor.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Esta publicacion (granite-embedding-97m-multilingual-r2 ONNX int8 mixta) | 97 M | no disponible | ONNX int8 | Apache 2.0 | Conversion de terceros, 119 MB, ~26 ms/texto CPU |
| ibm-granite/granite-embedding-97m-multilingual-r2 | 97 M | no disponible | safetensors (presumiblemente) | Apache 2.0 | Modelo base oficial de IBM, sin cuantizar |
| Variante int8 completa (misma familia) | 97 M | no disponible | ONNX int8 | Apache 2.0 | 98 MB, ~22 ms, nDCG@5 0,889 en el conjunto del autor |
| Variante q4 (misma familia) | 97 M | no disponible | ONNX q4 | Apache 2.0 | 294 MB, ~37 ms, nDCG@5 0,940 en el conjunto del autor |

No se dispone de datos de modelos comparables de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- El conjunto de evaluacion del autor tiene solo 10 consultas; las diferencias de calidad inferiores a 0,03 deben tratarse como ruido y no como mejoras reales.
- La cuantizacion int8 puede degradar ligeramente la calidad de ranking frente al modelo base en dominios no evaluados.
- No se detalla la lista de idiomas soportados ni el rendimiento por idioma; el soporte multilingue debe validarse en el caso de uso concreto.
- Es un modelo de embeddings: no genera texto, no razona y no soporta tool calling ni agentes.
- Riesgo de alucinacion no aplicable en el sentido generativo, pero los embeddings pueden producir similitudes enganosas en textos ambiguos o muy cortos.
- La publicacion es una conversion de terceros (usuario gagni) con 0 descargas y 0 likes en el momento de la consulta; no cuenta con el respaldo directo de IBM.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar los terminos del modelo base oficial.
- La longitud de contexto no esta documentada en la informacion disponible; textos largos pueden truncarse segun la configuracion del tokenizador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gagni/granite-embedding-97m-multilingual-r2-onnx-q8
- Modelo base oficial: https://huggingface.co/ibm-granite/granite-embedding-97m-multilingual-r2
