# boubmaster/DeepSeek-V4.1-Flash

## Resumen

DeepSeek-V4.1-Flash es un modelo multimodal de tipo Mixture-of-Experts (MoE) publicado en el repositorio de Hugging Face `boubmaster/DeepSeek-V4.1-Flash`, que replica la model card de la familia DeepSeek-V4.1. Segun la documentacion del autor, el modelo cuenta con 552B parametros en el backbone y soporta contextos de hasta un millon de tokens, procesando de forma nativa imagenes y texto para generar texto de manera autorregresiva.

Su principal innovacion es la arquitectura Causal Encoder-Decoder (CED), que proyecta la KV cache global del decodificador desde los estados ocultos finales del codificador, lo que permite activar solo 8B parametros por token durante el prefill y 16B durante el decode. Junto con Compressed Sparse Attention 2 (CSA2) y el cacheo de KV principal en FP4, el modelo reduce la huella global de KV cache a unos 890 bytes por token, aproximadamente una cuarta parte de la de DeepSeek-V4-Flash.

El modelo esta orientado a cargas de trabajo agenticas con mucho input, donde la eficiencia de la KV cache y el coste de prefill son criticos. Se distribuye con licencia MIT y pesos en formato safetensors, con cuantizacion de 8 bits y FP8 segun las etiquetas del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Encoder-Decoder (CED): Transformer de 40 capas (20 de codificador causal + 20 de decodificador), MoE con 1 experto compartido y 384 expertos enrutados por capa, 6 expertos enrutados activados por token |
| Parametros totales | 552B en el backbone (mas 196B en memoria condicional Engram, segun la model card) |
| Parametros activos | 8B por token en prefill; 16B por token en decode |
| Longitud de contexto | Hasta 1.000.000 de tokens |
| Tipos de cuantizacion | 8 bits y FP8 (etiquetas del repo); KV cache principal en FP4 (formato E2M1 con una escala E4M3 por cada 16 canales) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura Causal Encoder-Decoder organiza el modelo en 20 capas de codificador causal seguidas de 20 capas de decodificador. A diferencia de un transformer estandar, la KV cache global del decodificador se proyecta desde los estados ocultos finales del codificador en lugar de derivarse de los estados ocultos de cada capa del decodificador. Esto reduce el coste de prefill a 8B parametros activos por token. La tecnica SWA Bounded Replay reconstruye los estados KV de sliding window attention reproduciendo solo los ultimos n_win tokens, evitando persistir esa KV en SSD y reduciendo la huella persistente a aproximadamente 1/8 de la de DeepSeek-V4-Flash.

Compressed Sparse Attention 2 (CSA2) asigna a cada capa de atencion uno de tres modos estaticos (Full, Reindex o Reuse) para compartir la KV principal y las K del indexador entre capas y reutilizar indices Top-K de atencion dispersa. En el decodificador, un indexador disperso jerarquico restringe las capas de indexado posteriores a un pool de candidatos construido por la primera capa en modo Full, acotando el coste del indexado independientemente de la longitud del contexto. Otros componentes son Single-Pass mHC (mezcla de flujo residual con kernel Mega-mHC), memoria condicional Engram (196B parametros accedidos de forma dispersa mediante lookup por token) y decodificacion especulativa DSpark (generacion de borradores semiautoregresiva con verificacion programada por confianza).

En multimodalidad, un codificador de vision DeepSeek-ViT entrenado desde cero con 2D-RoPE y downsampling pixel-unshuffle 3x3, junto con un proyector MLP de dos capas, convierte las imagenes en embeddings visuales que se procesan conjuntamente con los embeddings de texto desde el inicio del preentrenamiento. El preentrenamiento se realizo desde cero sobre un corpus multimodal de 45T tokens, con atencion dispersa entrenada a 64K de longitud de secuencia y contexto extendido a 1M tokens a partir de los 34T tokens. El postentrenamiento sigue el paradigma SFT -> RL -> destilacion on-policy (OPD), con sintesis automatizada a gran escala de tareas y entornos agenticos. El modelo soporta un ajuste de esfuerzo de razonamiento continuo (entero de 1 a 100) que intercambia coste de inferencia por precision.

## Capacidades

- Generacion de texto autorregresiva y razonamiento con esfuerzo de razonamiento configurable (1-100).
- Procesamiento multimodal nativo de imagenes y texto (pipeline image-text-to-text).
- Contexto de hasta 1M tokens, adecuado para tareas de input extenso.
- Capacidades agenticas y de razonamiento multi-paso, entrenado con tareas y entornos agenticos sintetizados.
- Decodificacion especulativa DSpark para acelerar la generacion.
- Cuantizacion FP8 y de 8 bits, con KV cache en FP4.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking con etiquetas think: no disponible en la informacion proporcionada (la model card solo menciona esfuerzo de razonamiento ajustable).

## Casos de uso

- Agentes autonomos con contexto largo: el modelo puede mantener conversaciones y estados de tarea de hasta 1M tokens, con un coste de prefill bajo (8B parametros activos) que lo hace adecuado para agentes que procesan grandes volumenes de documentos y herramientas.
- Analisis de documentos extensos y multimodal: permite introducir imagenes y texto conjunto, util para extraer informacion de informes, facturas o articulos con figuras y tablas.
- Generacion de codigo en pipelines agenticos: su entrenamiento en tareas agenticas y su capacidad de razonamiento multi-paso lo orientan a bucles de edicion de codigo y ejecucion de herramientas, aunque el soporte de tool calling no esta confirmado en la informacion disponible.
- Atencion al cliente automatizada: la ventana de 1M tokens permite gestionar historiales de conversacion muy largos y bases de conocimiento extensas sin truncar contexto.
- Investigacion y sintesis de informacion: el bajo coste de KV cache (890 bytes por token) reduce los requisitos de memoria en despliegues con muchos usuarios concurrentes y contextos largos.
- Razonamiento con presupuesto de computo ajustable: el ajuste de esfuerzo de razonamiento (1-100) permite equilibrar latencia y precision segun la aplicacion, desde respuestas rapidas hasta tareas complejas.
- Procesamiento de imagenes en produccion: el codificador de vision DeepSeek-ViT permite tareas de comprension visual combinadas con texto en un mismo modelo.

## Benchmarks y rendimiento

La model card menciona una seccion de resultados de evaluacion del modelo base, pero los datos numericos no estan incluidos en la informacion proporcionada (la seccion aparece truncada). No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repo es de 510,3 GB, pero el recuento de parametros no esta verificado y no se debe inferir tamano de pesos ni VRAM a partir de el.
- GPU recomendadas: no disponible en la informacion proporcionada. Con 552B parametros totales y 8B/16B activos, el despliegue requeriria hardware de centro de datos (A100/H100 o superiores) en funcion de la cuantizacion, pero no hay datos confirmados.
- Cabe en GPU de consumo: no disponible; por el tamano del repo (510,3 GB) no es viable en GPU de consumo sin cuantizacion agresiva, dato no confirmado.
- Opciones de despliegue: compatible con transformers (libreria indicada); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KV cache por token | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash | 552B backbone (8B/16B activos) | 1M tokens | 890 bytes (FP4) | MIT | Hugging Face (repo `boubmaster/DeepSeek-V4.1-Flash`) |
| DeepSeek-V4-Flash | No disponible | No disponible | ~4x mayor que V4.1-Flash | No disponible | No disponible en la informacion |
| DeepSeek-V1 | No disponible | No disponible | ~437x mayor que V4.1-Flash | No disponible | No disponible en la informacion |

La model card compara la KV cache global por token frente a generaciones anteriores de DeepSeek (reduccion de ~4x respecto a DeepSeek-V4-Flash y ~437x respecto a DeepSeek-V1), pero no ofrece parametros ni contexto de esos modelos en la informacion proporcionada. No hay comparativas con modelos de otros fabricantes en la informacion disponible.

## Limitaciones y advertencias

- El repositorio pertenece al usuario `boubmaster`, no a la organizacion oficial `deepseek-ai`; la model card replica la de DeepSeek y no hay verificacion de que los pesos correspondan al modelo oficial.
- El recuento de parametros no esta verificado; no se debe inferir tamano de pesos ni VRAM a partir de el.
- El repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validacion por la comunidad.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede confirmar el rendimiento multilingue.
- Restricciones de licencia: MIT permite uso comercial, pero al ser una replica no oficial conviene verificar la procedencia de los pesos antes de usarlos en produccion.
- El soporte de tool calling y de etiquetas think no esta confirmado en la informacion disponible.
- Los datos de benchmarks no estan incluidos, por lo que no hay evidencia publicada de rendimiento en la informacion proporcionada.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/boubmaster/DeepSeek-V4.1-Flash
- Technical Report (enlace en la model card): https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf
- Homepage de DeepSeek: https://www.deepseek.com/
- Chat de DeepSeek: https://chat.deepseek.com/
- Organizacion DeepSeek AI en Hugging Face: https://huggingface.co/deepseek-ai
- Twitter de DeepSeek: https://twitter.com/deepseek_ai
