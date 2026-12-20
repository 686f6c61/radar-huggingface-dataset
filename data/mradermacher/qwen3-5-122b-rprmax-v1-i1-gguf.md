# mradermacher/Qwen3.5-122B-RpRMax-v1-i1-GGUF

## Resumen

Qwen3.5-122B-RpRMax-v1-i1-GGUF es una coleccion de cuantizaciones GGUF generadas con metodo imatrix (i1) por el usuario mradermacher a partir del modelo ArliAI/Qwen3.5-122B-RpRMax-v1, un fine-tuning conversacional del modelo base Qwen3.5-122B-A10B de Qwen. El modelo original tiene 122.111.526.912 parametros (122B) y esta orientado a generacion de texto conversacional en ingles, con soporte declarado de vision (el autor indica que los ficheros mmproj, si existen, estan en el repositorio estatico).

El interes de esta publicacion es practico: permite ejecutar un modelo de 122B en hardware de consumo o en servidores modestos mediante cuantizacion GGUF con imatrix, con tamanos que van desde 25,4 GB (IQ1_S) hasta 100,4 GB (Q6_K en tres partes). El repositorio ocupa 1428,4 GB en total y acumula 3298 descargas. La licencia declarada es Apache 2.0, heredada del modelo base Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base se denomina Qwen3.5-122B-A10B, lo que sugiere arquitectura MoE con 10B activos, pero no se detalla en la informacion proporcionada) |
| Parametros totales | 122.111.526.912 (122B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (i1/imatrix) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (imatrix/i1), con fichero imatrix adicional de 0,5 GB |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna ni sobre el proceso de entrenamiento en la informacion proporcionada. El identificador del modelo base (Qwen3.5-122B-A10B) indica que se trata de un modelo Qwen 3.5 de 122B parametros totales con 10B activos, lo que corresponde a una arquitectura de mezcla de expertos (MoE), pero la model card de esta cuantizacion no incluye detalles sobre numero de expertos, capas, atencion, datos de entrenamiento, numero de tokens ni uso de RLHF/DPO.

El proceso de cuantizacion si esta documentado: mradermacher aplica cuantizacion con fichero imatrix (etiquetado como i1) sobre el modelo ArliAI/Qwen3.5-122B-RpRMax-v1, un fine-tuning conversacional del base. Los quants i1 suelen ofrecer mejor relacion calidad/tamano que los estaticos equivalentes, segun las notas del propio autor. Se menciona tambien que el modelo es de vision y que los ficheros mmproj, si existen, se encuentran en el repositorio de quants estaticos.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a dialogos multi-turno (tag "conversational").
- Capacidad de vision declarada por el autor (ficheros mmproj en el repositorio estatico).
- Compatible con endpoints (tag "endpoints_compatible").
- Uso mediante transformers y llama.cpp/GGUF.
- No se documenta soporte explicito de tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Chat conversacional autoalojado en ingles: el modelo puede desplegarse con llama.cpp u Ollama usando quants Q4_K_M (74,3 GB) o Q5_K_M (87,0 GB) para servir conversaciones multi-turno en entornos con GPU de 80 GB o configuraciones multi-GPU.
- Evaluacion de fine-tunings conversacionales: investigadores pueden comparar el comportamiento del fine-tuning RpRMax frente al base Qwen3.5-122B-A10B usando los distintos niveles de cuantizacion como variable controlada.
- Prototipado en estaciones de trabajo con VRAM limitada: con quants IQ2_M (40,4 GB) o IQ3_M (53,9 GB) es posible cargar el modelo en una unica GPU de 48-80 GB para pruebas de calidad conversacional.
- Generacion de texto en pipelines offline: el formato GGUF permite integrar el modelo en herramientas locales (llama.cpp, Ollama) sin dependencia de APIs externas, util para procesamiento por lotes de texto en ingles.
- Experimentacion con cuantizacion imatrix: el fichero imatrix incluido (0,5 GB) permite a desarrolladores generar sus propias cuantizaciones personalizadas con llama.cpp.
- Analisis de imagenes en local (si se usan los mmproj del repositorio estatico): el modelo puede procesar entradas visuales junto con texto en ingles para tareas de descripcion o Q&A sobre imagenes.
- Despliegue en servidores con multiples GPUs: los quants Q6_K (100,4 GB, en tres partes) permiten ejecutar el modelo en configuraciones de 2x80 GB con calidad cercana a la estatica Q6_K.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (tamano del fichero GGUF, sin contar overhead de contexto):
  - IQ1_S: 25,4 GB
  - IQ2_M: 40,4 GB
  - IQ3_M: 53,9 GB
  - IQ4_XS: 65,6 GB
  - Q4_K_M: 74,3 GB
  - Q5_K_M: 87,0 GB
  - Q6_K: 100,4 GB (tres partes)
- GPU recomendadas: A100 80 GB o H100 80 GB para quants Q4_K_M y superiores; configuraciones multi-GPU (2x80 GB) para Q6_K; GPUs de 48 GB (A6000, L40S) para quants IQ3_M o inferiores.
- No cabe en GPUs de consumo de 24 GB (RTX 4090) ni en 16 GB, salvo con quants IQ1_S/IQ1_M (25,4-28,2 GB) y descarga parcial a RAM/CPU, con calidad muy degradada segun las notas del autor ("for the desperate", "mostly desperate").
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el tag "endpoints_compatible" sugiere compatibilidad con endpoints tipo TGI/vLLM en el modelo base, aunque no se detalla para el GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-122B-RpRMax-v1-i1-GGUF (este) | 122B | no disponible | apache-2.0 | GGUF imatrix | Cuantizaciones i1 de 25,4 a 100,4 GB |
| ArliAI/Qwen3.5-122B-RpRMax-v1 | 122B | no disponible | apache-2.0 | safetensors (presumible) | Modelo base del que derivan estas cuantizaciones |
| mradermacher/Qwen3.5-122B-RpRMax-v1-GGUF | 122B | no disponible | apache-2.0 | GGUF estatico | Quants estaticos; incluye mmproj de vision |
| Qwen/Qwen3.5-122B-A10B | 122B (10B activos segun nombre) | no disponible | Apache 2.0 (segun license_link) | no disponible | Modelo original de Qwen |

## Limitaciones y advertencias

- Solo soporta ingles de forma declarada; el rendimiento en castellano no esta documentado.
- Los quants de muy baja precision (IQ1_S, IQ1_M, Q2_K_S) degradan notablemente la calidad; el propio autor los etiqueta como "for the desperate", "mostly desperate" o "very low quality".
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados para este fine-tuning ni para sus cuantizaciones.
- El modelo es un fine-tuning conversacional (RpRMax) del base Qwen3.5-122B-A10B; su comportamiento en tareas de codigo, matematicas o agentes no esta documentado.
- La licencia Apache 2.0 se hereda del modelo base; conviene verificar los terminos del modelo original Qwen3.5-122B-A10B antes de uso comercial.
- El repositorio ocupa 1428,4 GB; descargar todos los quants es impractical, conviene seleccionar solo el quant deseado.
- Los ficheros mmproj para vision no estan en este repositorio, sino en el de quants estaticos; sin ellos no hay soporte de vision.
- No se documenta longitud de contexto, por lo que no se puede garantizar el rendimiento en conversaciones largas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen3.5-122B-RpRMax-v1-i1-GGUF
- Modelo base: https://huggingface.co/ArliAI/Qwen3.5-122B-RpRMax-v1
- Quants estaticos (incluye mmproj): https://huggingface.co/mradermacher/Qwen3.5-122B-RpRMax-v1-GGUF
- Pagina de resumen del autor: https://hf.tst.eu/model#Qwen3.5-122B-RpRMax-v1-i1-GGUF
- Licencia del modelo Qwen base: https://huggingface.co/Qwen/Qwen3.5-122B-A10B/blob/main/LICENSE
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de quants (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
