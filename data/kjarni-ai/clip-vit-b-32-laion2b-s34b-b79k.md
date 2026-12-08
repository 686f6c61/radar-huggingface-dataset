# kjarni-ai/CLIP-ViT-B-32-laion2B-s34B-b79K

## Resumen

CLIP-ViT-B-32-laion2B-s34B-b79K es un reempaquetado del modelo CLIP ViT-B/32 entrenado por LAION con OpenCLIP sobre el subconjunto en ingles de LAION-5B (LAION-2B, dos mil millones de pares imagen-texto). Lo publica el proyecto Kjarni, que lo aloja sin modificar los pesos para que pueda ejecutarse localmente desde una libreria nativa, sin Python, PyTorch, ONNX Runtime ni servidor. Resuelve el problema de busqueda semantica de imagenes: proyecta fotos y descripciones en ingles a un mismo espacio de embeddings, de modo que una carpeta de imagenes se puede consultar describiendo su contenido.

El modelo tiene aproximadamente 151 millones de parametros (151.277.439 segun los pesos en safetensors), ocupa unos 600 MB en el repositorio y se distribuye bajo licencia MIT. No es un modelo generativo: es un codificador dual (torre de vision ViT-B/32 y torre de texto) pensado para zero-shot image classification, image retrieval y clasificacion por similitud coseno. Su relevancia actual esta en el despliegue offline y ligero: al no requerir runtime de Python, encaja en aplicaciones de escritorio, herramientas CLI y servicios embebidos en Rust, C#, C++, Go o Python.

La model card es explicita: no se ha modificado nada del modelo original. Los pesos, la configuracion, el preprocesador y el tokenizer son identicos byte a byte a los de `laion/CLIP-ViT-B-32-laion2B-s34B-b79K` en la revision `1a25a446712ba5ee05982a381eed697ef9b435cf`. Lo unico que cambia es el empaquetado y la documentacion de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP dual-encoder: vision transformer ViT-B/32 + transformer de texto |
| Parametros totales | 151.277.439 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de texto de CLIP, no documentada en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors sin cuantizar) |
| Idiomas soportados | ingles (las descripciones funcionan mejor en ingles; no se declaran otros idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors (se omiten las copias OpenCLIP y PyTorch) |

## Arquitectura y entrenamiento

Se trata de un CLIP clasico de dos torres: una torre de vision basada en ViT-B/32 (patch de 32x32) y una torre de texto transformer, entrenadas de forma contrastiva para alinear pares imagen-caption en un espacio de embeddings comun. El entrenamiento lo realizo LAION con OpenCLIP sobre LAION-2B, el subconjunto en ingles de LAION-5B, compuesto por dos mil millones de pares imagen-texto extraidos de la web. La seleccion de datos sigue la estrategia de filtrado por similitud de LAION (variantes s34B y b79K en el nombre del checkpoint).

No se documenta en la informacion disponible el numero exacto de tokens de texto, la composicion detallada del dataset ni si hubo fases de RLHF o DPO; al ser un modelo contrastivo, no emplea ajuste por preferencias. La innovacion relevante de este reempaquetado no esta en el modelo sino en el runtime: Kjarni reproduce el preprocesado original (redimensionado y recorte de JPEG y PNG) y garantiza embeddings de imagen con similitud coseno superior a 0.9999 respecto a los de `transformers`, sin ningun elemento con diferencia mayor de 0.001. El modelo alcanza un 66,6 % de precision top-1 en ImageNet-1k en regimen zero-shot.

## Capacidades

- Generacion de embeddings de imagen y de texto en un espacio comun para busqueda por similitud coseno.
- Busqueda semantica de imagenes mediante descripciones en lenguaje natural en ingles.
- Clasificacion zero-shot de imagenes contra etiquetas arbitrarias definidas en texto.
- Recuperacion imagen-texto (image retrieval) y texto-imagen.
- Indexacion incremental: al reindexar una carpeta solo se embeben archivos nuevos o modificados.
- Persistencia de indices entre ejecuciones mediante `save` y `load`.
- Lectura de JPEG y PNG con el mismo preprocesado que el procesador original.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto libre; no es un modelo de instrucciones.

## Casos de uso

- Busqueda en bibliotecas fotograficas personales: indexar una carpeta de fotos y consultarla con frases como "a snowy mountain" o "a red car"; el modelo devuelve las rutas ordenadas por similitud coseno, sin necesidad de etiquetado manual.
- Organizacion automatica de archivos multimedia: un script CLI puede recorrer directorios, generar embeddings y agrupar imagenes por similitud para clasificarlas en carpetas tematicas.
- Moderacion y filtrado de contenido visual: comparar imagenes entrantes contra un conjunto de descripciones de referencia para detectar categorias no deseadas en pipelines de subida de contenido.
- Aplicaciones de escritorio offline: integrar la busqueda de imagenes en una app nativa en Rust, C#, C++ o Go sin empaquetar Python ni PyTorch, gracias a la libreria nativa de Kjarni y a los pesos en safetensors.
- Prototipado rapido de sistemas de recomendacion visual: usar los embeddings como caracteristicas para calcular similitud entre productos o imagenes de catalogo en un motor de recomendacion ligero.
- Duplicados y near-duplicates: detectar imagenes casi identicas comparando embeddings con un umbral de similitud coseno, util en deduplicacion de datasets y gestion de activos digitales.
- Anotacion asistida de datasets: preetiquetar imagenes con zero-shot classification usando una lista de clases en texto, reduciendo el trabajo manual antes de una revision humana.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| ImageNet-1k zero-shot top-1 | 66,6 % | Dato aportado en la model card |
| Similitud coseno de embeddings vs. transformers | > 0,9999 | Diferencia maxima por elemento < 0,001 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de lenguaje, ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 151 millones de parametros los pesos ocupan aproximadamente 600 MB en precision completa, por lo que en la practica cabe en cualquier GPU consumer con 2 GB o mas de VRAM.
- GPU recomendadas: cualquier GPU moderna; el modelo es lo bastante pequeno para ejecutarse tambien en CPU. No se especifican modelos concretos (A100, H100, RTX 4090) en la informacion proporcionada.
- Cabe en GPU consumer: si, con amplio margen, incluso en GPUs de gama baja y en CPU.
- Opciones de despliegue: runtime nativo de Kjarni (CLI, Python via `pip install kjarni`, Rust, C#, C++ y Go); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ImageNet-1k zero-shot | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kjarni-ai/CLIP-ViT-B-32-laion2B-s34B-b79K | 151 M | no disponible | 66,6 % | MIT | Hugging Face, runtime Kjarni |
| laion/CLIP-ViT-B-32-laion2B-s34B-b79K | 151 M | no disponible | 66,6 % | MIT | Hugging Face, requiere transformers/OpenCLIP |
| CLIP ViT-B/32 de OpenAI | ~151 M | no disponible | no disponible | MIT | Hugging Face, requiere PyTorch |
| SigLIP base | no disponible | no disponible | no disponible | no disponible | Hugging Face |

Las filas de OpenAI CLIP y SigLIP se incluyen como referencia de categoria; los datos concretos no estan en la informacion proporcionada y no se han verificado aqui. La diferencia practica entre este checkpoint y el original de LAION es exclusivamente el empaquetado y el runtime: los pesos son identicos.

## Limitaciones y advertencias

- Sesgos: al entrenarse sobre datos web de LAION-2B, hereda sesgos sociales, culturales y de representacion presentes en el corpus; LAION lo publica como modelo de investigacion y recomienda precaucion en usos desplegados.
- Alucinacion: no genera texto, pero la similitud coseno puede producir falsos positivos en busquedas ambiguas; las puntuaciones son bajas incluso para buenas coincidencias y solo su orden es informativo.
- Idioma: las descripciones funcionan mejor en ingles; el rendimiento con consultas en castellano u otros idiomas no esta garantizado ni documentado.
- Contexto: no se documenta la longitud de contexto de la torre de texto; las descripciones largas pueden truncarse.
- Licencia: MIT permite uso comercial, pero el modelo base de LAION esta pensado para investigacion; conviene revisar la model card original para las advertencias de uso responsable.
- Caveat de produccion: el proyecto Kjarni no esta afiliado ni respaldado por LAION; la calidad del runtime y del preprocesado es responsabilidad del proyecto Kjarni, no del autor original.
- Sin soporte de instrucciones ni de agentes: no debe emplearse como sustituto de un LLM para tareas de razonamiento o generacion.

## Enlaces

- Hugging Face: https://huggingface.co/kjarni-ai/CLIP-ViT-B-32-laion2B-s34B-b79K
- Modelo base original: https://huggingface.co/laion/CLIP-ViT-B-32-laion2B-s34B-b79K
- Proyecto Kjarni: https://kjarni.ai
- Repositorio Kjarni en GitHub: https://github.com/kjarni-ai/kjarni
- Releases de Kjarni: https://github.com/kjarni-ai/kjarni/releases/latest
- Cliente Go de Kjarni: https://github.com/kjarni-ai/kjarni-go
