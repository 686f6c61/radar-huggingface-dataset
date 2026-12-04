# chimpanzeetaxidriver/Qwen4-35B-A3B-oQ6h-fp16-mtp

## Resumen

Qwen4-35B-A3B-oQ6h-fp16-mtp es una cuantización mixta del modelo Qwen4-35B-A3B, un transformer de tipo Mixture-of-Experts (MoE) de la familia Qwen. El checkpoint ha sido producido por el usuario chimpanzeetaxidriver mediante la herramienta oQ (oMLX v0.8.5), que aplica cuantización de precisión mixta sobre los pesos originales en formato MLX. El resultado es un artefacto de 49,5 GB con 31.389 millones de parámetros totales, pensado para inferencia en Apple Silicon.

La particularidad de esta versión es su distribución de bits no uniforme: el autor reporta una media efectiva de 23,191 bits por peso excluyendo la tabla de embeddings N-gram, y de 12,627 bits por peso para el checkpoint completo. La mayor parte del peso lógico (20,48B parámetros, el 65,2%) corresponde a un embedding N-gram cuantizado a 6 bits con grupo 32, mientras que el modelo de lenguaje en sí ocupa 9,604B parámetros. El checkpoint incluye además una cabeza MTP (multi-token prediction) de 0,859B parámetros y un módulo de visión de 0,447B.

La relevancia de esta ficha es doble: por un lado, documenta un ejemplo real de cuantización mixta agresiva sobre un MoE grande con embeddings N-gram; por otro, advierte de que se trata de un artefacto de terceros sin model card completa, sin licencia declarada y sin benchmarks publicados, por lo que su uso en producción exige validación previa. La nomenclatura del ID sugiere un modelo de 35B totales con 3B activos, aunque el dato real de safetensors es de 31,389B parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con cabeza MTP y modulo de vision; tags qwen4_moe |
| Parametros totales | 31.389.186.707 (31,389B) |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 6-bit grupo 64, affine 8-bit grupo 128, affine 8-bit grupo 64, FP16, FP32, U32, N-gram affine 6-bit grupo 32; media efectiva 12,627 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria mlx) |
| Tamano del repo | 49,5 GB (46,141 GiB) |
| Desglose de almacenamiento | LM 9,604B (29,125 GB), N-gram embedding 20,480B (17,920 GB), vision 0,447B (1,786 GB), MTP head 0,859B (0,711 GB) |

## Arquitectura y entrenamiento

La informacion disponible no describe el proceso de entrenamiento del modelo base, solo el de cuantizacion. El checkpoint es una conversion del Qwen4-35B-A3B original a formato MLX mediante oQ (oMLX v0.8.5), una herramienta de cuantizacion de precision mixta. La arquitectura subyacente es un transformer MoE con tres componentes diferenciados: el cuerpo del modelo de lenguaje (9,604B parametros logicos), una tabla de embeddings N-gram de gran tamano (20,480B parametros, el 65,2% del total) y una cabeza MTP (multi-token prediction) de 0,859B parametros que habilita decodificacion especulativa o prediccion multi-token.

La estrategia de cuantizacion es notablemente heterogenea. La tabla N-gram se almacena a 6 bits con grupo 32 (7,00 bits/peso efectivos), los pesos del LM se reparten entre affine 6-bit grupo 64, affine 8-bit grupo 128 y affine 8-bit grupo 64, y una fraccion pequena se mantiene en FP16 (0,527B) y FP32 (0,447B). El bloque U32 de 6,275B parametros logicos ocupa 23,375 GiB y corresponde presumiblemente a los indices de la tabla N-gram, que requieren precision entera de 32 bits. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento: el cuerpo del LM de 9,604B parametros soporta las capacidades del Qwen4-35B-A3B original, si bien la cuantizacion mixta puede degradar tareas de razonamiento fino.
- Procesamiento de vision: el checkpoint incluye un modulo de vision de 0,447B parametros, lo que indica capacidad multimodal imagen-texto.
- Prediccion multi-token (MTP): la cabeza MTP de 0,859B parametros permite decodificacion especulativa y potencialmente mayor throughput.
- Embeddings N-gram: la tabla de 20,480B parametros sugiere un mecanismo de recuperacion o memorizacion basado en N-gramas, orientado a mejorar la fidelidad en dominios especificos.
- Tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponible.
- Modo thinking explicito: no disponible.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX y el tamano de 49,5 GB permiten ejecutar el modelo en Macs con memoria unificada de 64 GB o superior, usando la libreria mlx y el stack oMLX. Es el caso de uso principal de este checkpoint.
- Prototipado de aplicaciones multimodales: el modulo de vision integrado permite construir demos de descripcion de imagenes o VQA en local, sin depender de APIs externas, aunque la calidad debe validarse frente al modelo original.
- Investigacion sobre cuantizacion mixta: el checkpoint sirve como caso de estudio de como oQ distribuye bits entre componentes (LM, N-gram, vision, MTP) y del impacto de mantener bloques en FP32 y U32.
- Evaluacion de embeddings N-gram a gran escala: con 20,48B parametros dedicados a la tabla N-gram, el modelo es util para experimentar con recuperacion basada en N-gramas en tareas de dominio cerrado.
- Decodificacion especulativa con MTP: la cabeza MTP permite medir el speedup de tecnicas de prediccion multi-token en un MoE cuantizado, un escenario relevante para investigadores de inferencia eficiente.
- Baseline para comparativas de cuantizacion: util para comparar la perplexity y las metricas de tarea frente al Qwen4-35B-A3B en FP16 y frente a otras cuantizaciones (4-bit, 8-bit) del mismo modelo base.
- Despliegue de bajo coste en hardware de consumo: si el modelo cabe en una Mac Studio o MacBook Pro con suficiente memoria unificada, puede emplearse para asistentes personales o generacion de texto offline, siempre con validacion de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye la tabla de distribucion de bits y el desglose de almacenamiento; no hay datos de MMLU, HumanEval, GSM8K ni de perplexity.

## Requisitos de hardware

- VRAM/memoria estimada: el checkpoint ocupa 46,141 GiB en disco (49,5 GB); en inferencia se necesita al menos esa cantidad de memoria unificada, mas overhead de activaciones y cache KV.
- GPU recomendadas: el formato MLX esta disenado para Apple Silicon (M1/M2/M3/M4 en configuraciones Pro, Max y Ultra). No es directamente compatible con CUDA sin conversion.
- Cabe en GPU de consumo: en el ecosistema Apple, si cabe en equipos con 64 GB o mas de memoria unificada (Mac Studio, MacBook Pro M3/M4 Max con 64-128 GB). En GPUs NVIDIA de consumo (RTX 4090, 24 GB) no cabe sin una cuantizacion adicional mas agresiva.
- Opciones de despliegue: mlx y mlx-lm en Apple Silicon; oMLX como stack de cuantizacion. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. La presencia de la cabeza MTP sugiere que el autor busca mejorar el throughput mediante decodificacion especulativa, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ6h-fp16-mtp | 31,389B (MoE) | no disponible | Mixta 6/8/16/32-bit | no disponible | safetensors MLX |
| Qwen4-35B-A3B (original) | ~35B (MoE) | no disponible | FP16/BF16 | no disponible | safetensors |
| Otras cuantizaciones oQ del mismo base | ~31B | no disponible | 4-bit u 8-bit uniforme | no disponible | safetensors MLX |

La comparativa con alternativas externas (por ejemplo, otros MoE de ~30B como Mixtral 8x7B o Qwen3-MoE) no esta disponible en la informacion proporcionada, ya que no se aportan datos de rendimiento ni de contexto del modelo base.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica la licencia del checkpoint ni la del modelo base, lo que impide evaluar su uso comercial. Es un bloqueante para produccion.
- Model card incompleta: no hay informacion sobre idiomas, contexto, datos de entrenamiento ni capacidades confirmadas; todo lo relativo a tool calling, agentes o multilingue queda sin verificar.
- Cuantizacion mixta agresiva: la media de 12,627 bits/peso incluye bloques en FP32 y U32, pero la tabla N-gram a 6 bits y los pesos del LM a 6-8 bits pueden degradar tareas de razonamiento y codigo. No hay benchmarks que cuantifiquen la perdida.
- Riesgo de alucinacion: no evaluado; la tabla N-gram podria mitigar o exacerbar el problema segun el dominio, sin datos disponibles.
- Sesgos: desconocidos, al no documentarse el dataset de entrenamiento del modelo base.
- Compatibilidad limitada: el formato MLX restringe el despliegue a Apple Silicon; no hay soporte confirmado para CUDA, vLLM, llama.cpp ni Ollama.
- Cero adopcion: 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad.
- Artefacto de terceros: no es una publicacion oficial de Qwen; el autor es un usuario independiente, lo que anade riesgo sobre la fidelidad de la conversion.

## Enlaces

- Hugging Face: https://huggingface.co/chimpanzeetaxidriver/Qwen4-35B-A3B-oQ6h-fp16-mtp
- Repositorio de oQ (oMLX): https://github.com/jundot/omlx
- Modelo base Qwen4-35B-A3B: no disponible en la informacion proporcionada
- Paper, blog o demo oficial: no disponible en la informacion proporcionada
