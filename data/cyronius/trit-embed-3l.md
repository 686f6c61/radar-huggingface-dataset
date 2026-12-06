# Cyronius/trit-embed-3l

## Resumen

trit-embed-3l es un modelo de embeddings de frases en inglés desarrollado por Cyronius, diseñado específicamente para ejecutarse de forma nativa en la NPU AMD Ryzen AI (arquitectura XDNA2). Se trata de un transformer pequeño de 3 capas con pesos ternarios (−1, 0, +1) en todas las capas del encoder, lo que reduce el modelo completo a un fichero de 13,9 MB. Genera vectores de 384 dimensiones y está pensado para tareas de similitud semántica y recuperación de información.

El modelo resuelve el problema de desplegar embeddings de calidad en hardware de borde con NPU integrada, sin necesidad de toolchains de compilación: el repositorio incluye los kernels ya compilados (xclbin e instrucciones) que se cargan mediante XRT estándar. Según el autor, alcanza unos 51.500 embeddings por segundo en la NPU, 1,4 veces más rápido que bge-micro-v2 en fp16 sobre GPU, con la mitad de latencia por frase individual.

Con 13,3 millones de parámetros según safetensors (17,2 millones según la model card), contexto máximo de 128 tokens y licencia MIT, es una opción ligera para pipelines de búsqueda semántica y clustering en entornos con Ryzen AI 300, Ryzen AI Max o Krackan Point.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder de 3 capas, pesos ternarios (2-bit) en capas del encoder |
| Parametros totales | 13.301.690 (safetensors); 17,2 M segun model card |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | Ternaria (2-bit, valores −1/0/+1) en pesos del encoder; embeddings int8; activaciones int8 |
| Idiomas soportados | Ingles |
| Licencia | MIT |
| Formato de pesos | safetensors; kernels NPU en xclbin e insts.bin |

## Arquitectura y entrenamiento

El modelo es un transformer encoder de 3 capas que produce embeddings de 384 dimensiones. La innovacion principal es la ternarizacion de pesos en todas las capas del encoder: cada peso toma uno de tres valores (−1, 0, +1), lo que reduce el almacenamiento a aproximadamente 2 bits por peso y permite un fichero de 13,9 MB. Los embeddings de entrada y la proyeccion de salida se mantienen en int8, y las activaciones tambien se cuantizan a int8.

El pipeline de inferencia incluye embedding lookup, mean pooling, proyeccion de salida y normalizacion, todo implementado en la libreria host `libtd_npu2.so` para la ruta NPU. Los vectores resultantes son de longitud unitaria, de modo que el producto escalar equivale directamente a la similitud coseno. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Los kernels NPU se generaron con la herramienta phlegm y son salida estandar de mlir-aie, cargables mediante XRT sin dependencias adicionales.

## Capacidades

- Generacion de embeddings de frases para similitud semantica y recuperacion de informacion.
- Codificacion de hasta 128 tokens por entrada, con pooling medio y normalizacion L2 integrados.
- Inferencia en CPU y GPU con PyTorch estandar (clase `TritEmbed`).
- Inferencia nativa en NPU AMD XDNA2 sin toolchain (clase `TritNpu`), con kernels precompilados.
- API C exportada por `libtd_npu2.so` (`tdn_open`, `tdn_host_init`, `tdn_encode`, `tdn_close`) para integracion fuera de Python.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de embeddings, no generativo.
- Capacidad multilingue limitada al ingles.
- Sin modo de razonamiento, vision ni audio.

## Casos de uso

- Busqueda semantica en aplicaciones de escritorio: el modelo permite indexar y consultar documentos localmente en equipos con Ryzen AI, con latencia minima y sin depender de la nube.
- Clasificacion y clustering de textos cortos: los vectores de 384 dimensiones normalizados permiten agrupar frases o titulares por similitud coseno en pipelines de analisis de datos.
- Deduplicacion de registros: comparar embeddings de entradas de bases de datos para detectar duplicados semanticos en ingesta de datos.
- RAG ligero en el borde: como retriever de pasajes cortos (hasta 128 tokens) en asistentes locales que corren sobre NPU, reduciendo el consumo energetico frente a GPU.
- Filtrado de contenido y moderacion: calcular similitud contra un conjunto de frases de referencia para clasificar mensajes en tiempo real.
- Sistemas de recomendacion basados en contenido: generar embeddings de descripciones o titulos para calcular afinidades entre items y usuarios en entornos con recursos limitados.
- Prototipado rapido en CPU/GPU: usar la ruta `TritEmbed` con PyTorch para validar pipelines antes de desplegar en NPU.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Throughput en NPU AMD Ryzen AI | ~51.500 frases/segundo |
| Comparacion con bge-micro-v2 en fp16 sobre GPU | 1,4x mas rapido |
| Latencia por frase individual | La mitad que bge-micro-v2 en fp16 sobre GPU |
| Calidad frente a bge-micro-v2 | Equiparable segun el autor (mismo numero de parametros) |
| Tamano del modelo | 13,9 MB (menos de la mitad que bge-micro-v2) |

No se han publicado resultados de benchmarks estandar (MMLU, MTEB, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: minima; el modelo completo ocupa 13,9 MB, por lo que cabe en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU compatible con PyTorch; no requiere VRAM significativa.
- CPU: funciona con PyTorch estandar en cualquier CPU x86-64.
- NPU: AMD XDNA2 (PCI ID 1022:17f0), es decir, Ryzen AI 300 (Strix Point), Ryzen AI Max (Strix Halo) o Krackan Point. Las NPU XDNA1 (Phoenix, Hawk Point, 1022:1502) no son compatibles.
- Requisitos de NPU: Linux x86-64, driver `amdxdna` (mainline desde Linux 6.14), XRT con plugin amdxdna (probado con XRT 2.27.0), glibc 2.32 y libstdc++ de GCC 12 o superior, limite de memoria bloqueada de al menos 64 MiB, acceso a `/dev/accel/accel0`. Windows no esta soportado.
- La NPU requiere el array completo de 32 cores, por lo que hay que detener otros servidores (FastFlowLM, OpenFlowLM) antes de usarla.
- Opciones de despliegue: PyTorch (CPU/GPU) mediante `TritEmbed`; NPU mediante `TritNpu` o la API C de `libtd_npu2.so`. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Throughput estimado: ~51.500 frases/segundo en NPU; latencia por frase aproximadamente la mitad que bge-micro-v2 en fp16 sobre GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension | Licencia | Hardware | Notas |
|---|---|---|---|---|---|---|
| trit-embed-3l | 13,3 M (safetensors) / 17,2 M (card) | 128 tokens | 384 | MIT | CPU, GPU, NPU XDNA2 | Pesos ternarios, 13,9 MB |
| bge-micro-v2 | ~17 M | no disponible | 384 | MIT | CPU, GPU | Modelo float de referencia citado por el autor |
| Otros embedders pequenos (p. ej. all-MiniLM-L6-v2) | ~22 M | 256 tokens | 384 | Apache 2.0 | CPU, GPU | No comparado en la model card |

La comparacion directa disponible es con bge-micro-v2, del que el autor afirma calidad equiparable con menos de la mitad de tamano y mayor velocidad en NPU. No se dispone de datos de benchmarks comparativos con otros modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no es adecuado para textos en castellano u otros idiomas.
- Ventana de contexto muy corta (128 tokens), insuficiente para documentos largos o pasajes extensos.
- Es un modelo de embeddings, no generativo: no produce texto, no razona y no soporta tool calling ni agentes.
- Riesgo de alucinacion no aplica directamente, pero la similitud semantica puede producir falsos positivos en recuperacion con textos ambiguos o dominio muy especializado.
- La calidad equiparable a bge-micro-v2 es una afirmacion del autor; no se han publicado evaluaciones independientes (MTEB u otras) en la informacion disponible.
- La ruta NPU requiere hardware AMD XDNA2 especifico, Linux y configuracion del sistema (driver, XRT, limites de memoria); no funciona en Windows ni en NPU XDNA1.
- La NPU no puede compartirse: si otro proceso (p. ej. FastFlowLM) ocupa columnas del array, la inferencia falla.
- Licencia MIT: permite uso comercial sin restricciones significativas, pero conviene revisar las dependencias (PyTorch, transformers, XRT) por sus propias licencias.
- El repositorio figura con 0,0 GB de tamano y muy pocas descargas (66) y likes (1), lo que sugiere un proyecto reciente y con poca validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Cyronius/trit-embed-3l
- Herramienta phlegm (mencionada como origen de los kernels NPU): https://github.com/Cyroni (enlace truncado en la model card; no se dispone de la URL completa)
