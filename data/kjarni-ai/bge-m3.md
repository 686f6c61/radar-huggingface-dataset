# kjarni-ai/bge-m3

## Resumen

bge-m3 (kjarni-ai/bge-m3) es un empaquetado del modelo de embeddings multilingues BGE-M3 desarrollado originalmente por el Beijing Academy of Artificial Intelligence (BAAI), redistribuido por kjarni-ai para su uso con la libreria nativa Kjarni. No se trata de un modelo nuevo: los pesos son identicos bit a bit al original, y solo cambia el formato de distribucion. Resuelve el problema de generar representaciones vectoriales densas de texto para busqueda semantica, similitud y recuperacion de informacion en mas de 100 idiomas.

El modelo se basa en una arquitectura XLM-RoBERTa con 567.754.752 parametros y produce embeddings de 1024 dimensiones. Admite entradas de hasta 8192 tokens, lo que permite indexar documentos largos sin fragmentacion agresiva. Su relevancia actual radica en que ofrece recuperacion multilingue de alta calidad sin necesidad de infraestructura Python, servidor ni servicios en la nube, al ejecutarse mediante una biblioteca nativa con bindings en Rust, Python, C#, C++, Go y linea de comandos.

Este empaquetado conserva unicamente la cabeza densa de embeddings; las cabezas sparse (sparse_linear.pt) y multi-vector (colbert_linear.pt) del modelo original, asi como la exportacion ONNX y las imagenes, se han eliminado. El repositorio ocupa 2.3 GB y los pesos se descargan en el primer uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (encoder transformer) |
| Parametros totales | 567.754.752 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | mas de 100 idiomas |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dimension del embedding | 1024 |
| Modelo base | BAAI/bge-m3 |
| Libreria | kjarni (version probada: 0.8.9) |
| Tamano del repositorio | 2.3 GB |

## Arquitectura y entrenamiento

El modelo subyacente es BGE-M3 de BAAI, un encoder XLM-RoBERTa entrenado mediante destilacion de conocimiento propio (self-knowledge distillation) para unificar tres funcionalidades de recuperacion: embeddings densos, recuperacion lexica dispersa y recuperacion multi-vector (estilo ColBERT). El articulo de referencia es arXiv:2402.03216, "BGE M3-Embedding: Multi-Lingual, Multi-Functionality, Multi-Granularity Text Embeddings Through Self-Knowledge Distillation", de Chen et al. (2024).

Este empaquetado concreto no reentrena ni modifica los pesos: cada tensor es identico al pytorch_model.bin original, solo convertido a safetensors. Kjarni extrae la salida del primer token y la normaliza, replicando el comportamiento del modelo original para embeddings densos. En las pruebas comparativas del autor, las similitudes calculadas por Kjarni coinciden con las de transformers ejecutando el modelo original hasta el cuarto decimal. Al haberse eliminado las cabezas sparse y multi-vector, este paquete solo soporta el modo denso.

## Capacidades

- Generacion de embeddings densos de 1024 dimensiones para similitud semantica y busqueda vectorial.
- Recuperacion multilingue: textos en mas de 100 idiomas se proyectan al mismo espacio vectorial, permitiendo consultas en un idioma contra documentos en otro.
- Manejo de entradas largas de hasta 8192 tokens, adecuado para documentos completos o pasajes extensos.
- Calculo de similitud coseno entre textos mediante API nativa en Rust, Python, C#, C++, Go y CLI.
- Ejecucion local sin runtime de Python, sin servidor y sin dependencia de servicios en la nube.
- No soporta tool calling, function calling, generacion de texto, razonamiento, agentes ni vision: es exclusivamente un modelo de embeddings.
- No incluye modo sparse ni multi-vector en este empaquetado.

## Casos de uso

- Busqueda semantica multilingue: indexar un corpus de documentacion en varios idiomas y permitir consultas en castellano que recuperen pasajes en aleman o ingles, gracias al espacio vectorial compartido de 1024 dimensiones.
- Sistemas de preguntas y respuestas sobre documentacion interna: embeber manuales y articulos de hasta 8192 tokens por fragmento, reduciendo la perdida de contexto frente a modelos con ventanas mas cortas.
- Deduplicacion y agrupacion de contenido: calcular similitudes entre articulos, tickets o registros para detectar duplicados y agrupar semanticamente, usando la API nativa en Rust o Go dentro de un pipeline de datos.
- Motor de recomendacion de contenido: embeber articulos, productos o publicaciones y recuperar los mas similares a partir de un texto de referencia, con despliegue local sin coste por consulta.
- Clasificacion y enrutamiento por similitud: comparar la consulta de un usuario contra un conjunto de intenciones predefinidas y enrutar al departamento correspondiente, sin necesidad de un LLM generativo.
- Filtrado previo en pipelines RAG: usar el modelo como recuperador denso local para seleccionar los fragmentos candidatos antes de pasarlos a un modelo generativo, reduciendo latencia y dependencia de APIs externas.
- Analisis de similitud en aplicaciones de escritorio o moviles: al ejecutarse como biblioteca nativa sin Python, puede integrarse en aplicaciones C#, C++ o Rust que necesiten comparar textos en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de este empaquetado remite a la model card original de BAAI/bge-m3 para benchmarks, modos sparse y multi-vector, y limitaciones. Los unicos datos numericos aportados son las similitudes de ejemplo: 0.945 entre "How do I reset my password?" y su traduccion al aleman, 0.939 con la traduccion al castellano, y 0.493 con una frase no relacionada, coincidentes con transformers hasta cuatro decimales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 567,7 millones de parametros, en fp32 los pesos ocupan aproximadamente 2,3 GB, y en fp16 alrededor de 1,1 GB.
- GPU recomendadas: no especificadas por el autor; por tamano, el modelo es apto para GPU consumer (RTX 3060, RTX 4090) y para aceleradores de datacenter (A100, H100) en escenarios de alto throughput.
- Cabe en GPU consumer: si, por el tamano de los pesos, aunque el autor no publica requisitos oficiales.
- Opciones de despliegue: libreria nativa Kjarni (Rust, Python, C#, C++, Go) y CLI. No se mencionan vLLM, llama.cpp, Ollama ni TGI; al ser un encoder de embeddings, el despliegue tipico es mediante la propia libreria.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Modos de recuperacion |
|---|---|---|---|---|---|
| kjarni-ai/bge-m3 (este) | 567,7 M | 8192 tokens | mas de 100 | MIT | denso |
| BAAI/bge-m3 (original) | 567,7 M | 8192 tokens | mas de 100 | MIT | denso, sparse, multi-vector |
| Otros modelos de embeddings comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La diferencia practica frente al original es la ausencia de las cabezas sparse y multi-vector y la conversion a safetensors para uso con Kjarni. En calidad de embeddings densos, al compartir pesos identicos, el comportamiento es equivalente al de BAAI/bge-m3.

## Limitaciones y advertencias

- Es un modelo de embeddings, no generativo: no produce texto, no razona, no ejecuta tool calling ni soporta agentes.
- Solo incluye la cabeza densa; no dispone de recuperacion sparse ni multi-vector, a diferencia del modelo original.
- No se han publicado datos de sesgos, alucinacion o evaluacion propios de este empaquetado; se remite a la model card de BAAI/bge-m3.
- La calidad en idiomas concretos no esta documentada en esta ficha; el autor solo indica soporte para mas de 100 idiomas sin listarlos ni cuantificar rendimiento por idioma.
- Aunque la licencia es MIT, conviene verificar los terminos del modelo original y de los datos de entrenamiento antes de un uso comercial a gran escala.
- El empaquetado no esta afiliado ni respaldado por BAAI; cualquier incidencia debe contrastarse con el modelo original.
- Requiere la libreria Kjarni (version probada 0.8.9) o una conversion manual de los pesos safetensors para otros frameworks; no se distribuye en formato GGUF ni ONNX.
- El repositorio tiene solo 50 descargas y 0 likes, por lo que la validacion comunitaria es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kjarni-ai/bge-m3
- Modelo original BAAI/bge-m3: https://huggingface.co/BAAI/bge-m3
- Web de Kjarni: https://kjarni.ai
- Repositorio Kjarni: https://github.com/kjarni-ai/kjarni
- Releases de Kjarni: https://github.com/kjarni-ai/kjarni/releases/latest
- Binding Go: https://github.com/kjarni-ai/kjarni-go
- Articulo (arXiv): https://arxiv.org/abs/2402.03216
- Licencia MIT: https://opensource.org/licenses/MIT
