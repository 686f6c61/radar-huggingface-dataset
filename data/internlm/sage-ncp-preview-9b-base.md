# internlm/Sage-NCP-Preview-9B-Base

## Resumen

Sage-NCP-Preview-9B-Base es un modelo de lenguaje denso de 8,9 mil millones de parámetros desarrollado por InternLM (equipo de Shanghai AI Laboratory). Se trata del checkpoint base de una familia de cuatro variantes (Base, Instruct, Agent y Blender) que introduce una arquitectura propia denominada Next Concept Prediction (NCP), en la que el modelo no solo predice el siguiente token sino también una representación conceptual del bloque siguiente de cuatro tokens.

El modelo fue preentrenado con 20 billones de tokens y sometido a un entrenamiento intermedio con mayor proporción de código, matemáticas y preguntas de respuesta científica. La variante Base se obtuvo promediando los pesos de los pasos 68.000, 76.000 y 92.000 (checkpoint averaging). Su ventana de contexto es de 8.192 tokens, frente a los 262.144 tokens de las variantes Instruct, Agent y Blender.

Su relevancia radica en la eficiencia computacional: al agrupar estados cada cuatro tokens en 16 de las 32 capas del predictor conceptual, reduce en un 75 % las posiciones procesadas por capa respecto a un modelo de nivel de token, lo que se traduce en tasas de decodificación y consumo de memoria notablemente mejores que modelos comparables de tamaño similar en escenarios de contexto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso hibrido con Next Concept Prediction (NCP): encoder de 8 capas, predictor de 16 capas y decoder de 8 capas; bloques de 3 capas Gated DeltaNet + 1 capa MLA |
| Parametros totales | 8.896.598.298 (8,90 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens (variante Base); 262.144 tokens en Instruct, Agent y Blender |
| Tipos de cuantizacion | Weights originales en BF16; no se documentan cuantizaciones oficiales adicionales en la informacion disponible |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (requiere `trust_remote_code` por `custom_code`) |
| Dimension oculta / feed-forward | 4.096 / 12.288 |
| Cabezas Gated DeltaNet | 16 query/key, 32 value, 128 dimensiones por cabeza |
| Cabezas MLA | 24 cabezas, query rank 1.536, key/value rank 512 |
| Filas de embedding de token | 248.320 |
| Codificacion posicional | RoPE, base 10.000.000 |
| Clase del modelo | `SageNCPForCausalLM` |
| Clase de configuracion | `SageNCPConfig` |
| Tipo de modelo | `sage_ncp` |
| Tamano del repositorio | 17,8 GB |

## Arquitectura y entrenamiento

Sage-NCP implementa un objetivo de entrenamiento dual: prediccion del siguiente token y Next Concept Prediction (NCP). El encoder promedia los estados ocultos de los tokens 1–4 para formar un concepto; el predictor (16 capas) estima el concepto correspondiente a los tokens 5–8; y el decoder genera esos cuatro tokens uno a uno guiado por la prediccion conceptual. El predictor utiliza 32 codebooks de 128 vectores de dimension 128 cada uno; una cabeza independiente puntua los vectores de cada codebook, y los 32 sumatorios ponderados se concatenan para formar un vector conceptual de 4.096 dimensiones.

La estructura por capas combina tres capas Gated DeltaNet (atención lineal recurrente) seguidas de una capa de Multi-head Latent Attention (MLA) en cada grupo de cuatro. Conexiones residuales aprendidas mezclan estados entre capas y propagan informacion del encoder y del predictor al decoder. Para un prompt de 4.096 tokens, cada una de las 16 capas del predictor procesa 1.024 posiciones (un 75 % menos que una capa a nivel de token), mientras que encoder y decoder procesan todos los tokens.

El preentrenamiento cubre 20 billones de tokens, con una fase intermedia que incrementa el peso de codigo, matematicas y QA cientifico. La variante Base resulta de la media aritmetica de los pesos en los pasos 68.000, 76.000 y 92.000. No se documenta en la informacion disponible el uso de RLHF o DPO en esta variante base.

## Capacidades

- Generacion de texto en ingles y chino a partir de prompts en texto plano, sin plantilla de chat.
- Punto de partida para ajuste fino y entrenamiento adicional (post-training), al ser un checkpoint base.
- Razonamiento y resolucion de problemas matematicos y cientificos, reforzados por la fase de mid-training.
- Generacion de codigo, con mayor peso de codigo durante el entrenamiento intermedio.
- Capacidad de inferencia con ventana ampliada: existe una variante Base-Long entrenada para 262.144 tokens, no incluida en este checkpoint.
- Modo de pensamiento (thinking) opcional y tool calling: disponibles en las variantes Instruct, Agent y Blender de la familia, no en este checkpoint base.
- Capacidades de agente multi-paso: disponibles en la variante Agent, no en este checkpoint base.

## Casos de uso

- Punto de partida para ajuste fino supervisado (SFT): el checkpoint Base permite entrenar modelos especializados en dominio (legal, medico, financiero) sin partir de cero, aprovechando los 20 billones de tokens de preentrenamiento.
- Generacion de codigo tras ajuste: el mayor peso de codigo en el mid-training lo hace adecuado como base para modelos de asistencia a la programacion.
- Continuacion de preentrenamiento en idiomas adicionales: al ser un checkpoint Base sin plantilla de chat, admite continued pretraining con corpus propios en nuevas lenguas o dominios.
- Investigacion sobre arquitecturas hibridas: el esquema Gated DeltaNet + MLA + NCP es un objeto de estudio para equipos que comparan atencion lineal frente a atencion completa.
- Evaluacion de eficiencia en contexto largo: con 8.192 tokens de contexto en Base y 262.144 en Base-Long, sirve para medir consumo de memoria y velocidad de decodificacion en escenarios de alto batch.
- Destilacion de conocimiento: al ser un modelo base de 8,9 B con licencia Apache 2.0, puede actuar como profesor para destilar modelos mas pequenos en tareas de generacion de texto.
- Benchmarking de infraestructura de inferencia: el equipo publica mediciones en H200 con LMDeploy, lo que facilita su uso como carga de referencia para probar servidores de inferencia.

## Benchmarks y rendimiento

La model card no reporta resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) para esta variante Base. Si se publican mediciones de eficiencia comparativas con Qwen3.5-9B-Base en una NVIDIA H200:

| Carga en una H200 | Sage Base | Qwen3.5-9B-Base |
|---|---:|---:|
| Velocidad de decodificacion, 1 peticion a 256K | 231 tokens/s | 144 tokens/s |
| Memoria pico, 16 peticiones a 192K cada una | 42,8 GiB | 135,6 GiB |
| 64 peticiones concurrentes a 256K, 256 tokens de salida | Mas de 1.600 tokens/s agregados, pico 125,55 GiB | No disponible |
| Mejora de velocidad de decodificacion (61 cargas) | 1,23x – 2,60x | Linea base |
| Capacidad de tokens de entrada por peticion | 5,60x – 5,74x respecto a Qwen | Linea base |

Nota: estas pruebas miden velocidad y uso de memoria en LMDeploy con limites de longitud ampliados y sin prefix caching; no son mediciones de calidad del modelo.

## Requisitos de hardware

- Pesos en BF16: 8,90 B de parametros, aproximadamente 17,8 GB de pesos en disco; se estima una huella de VRAM de 18–20 GB en inferencia con baja concurrencia y cache pequena.
- GPU de datacenter: el equipo reporta pruebas en una NVIDIA H200 con resultado de 64 peticiones concurrentes de 256K tokens y un pico de 125,55 GiB de VRAM. NVIDIA A100 80 GB y H100 80 GB son opciones compatibles por memoria para BF16.
- GPU de consumo: no se documenta soporte en GPUs de consumo en la informacion disponible. Con cuantizacion a 8 bits los pesos rondarian los 9 GB y a 4 bits unos 4,5–5 GB, lo que teoricamente cabria en RTX 4090 (24 GB) o GPUs de 8–12 GB, pero no hay cuantizaciones oficiales publicadas.
- Opciones de despliegue: el autor documenta LMDeploy y vLLM en la model card, ademas del flujo estandar de la libreria Transformers con `trust_remote_code=True`. No se documenta soporte en llama.cpp, Ollama ni TGI.
- Latencia y throughput: hasta 231 tokens/s con una peticion de 256K, y mas de 1.600 tokens/s agregados con 64 peticiones concurrentes en una H200 (BF16, LMDeploy).
- Codigo personalizado: al tratarse de `custom_code`, es necesario habilitar `trust_remote_code` en Transformers y comprobar compatibilidad de versiones antes del despliegue.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Sage-NCP-Preview-9B-Base | 8,90 B | 8.192 | Hasta 2,60x mas rapido en decodificacion que Qwen3.5-9B-Base en H200 (cargas largas); sin benchmarks de calidad publicados | Apache 2.0 | Hugging Face, Transformers, LMDeploy, vLLM |
| Qwen3.5-9B-Base | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Linea base de las comparativas de velocidad y memoria del autor | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada |
| Sage-NCP-Preview-9B-Instruct | 8,90 B | 262.144 | Variante con chat, matematicas, codigo y tool use; sin benchmarks en la informacion disponible | Apache 2.0 | Hugging Face |
| Sage-NCP-Preview-9B-Agent | 8,90 B | 262.144 | Variante con thinking activado por defecto y tareas multi-paso con herramientas; sin benchmarks en la informacion disponible | Apache 2.0 | Hugging Face |
| Sage-NCP-Preview-9B-Blender | 8,90 B | 262.144 | Especializada en scripts de Python para Blender 5.0; sin benchmarks en la informacion disponible | Apache 2.0 | Hugging Face |

Para modelos de terceros comparables a Sage-NCP-Preview-9B-Base la informacion disponible no permite construir una comparativa completa de calidad; solo se dispone de las cifras de eficiencia frente a Qwen3.5-9B-Base.

## Limitaciones y advertencias

- No es un modelo de chat: la variante Base no lleva plantilla conversacional ni modo thinking; para conversacion hay que usar Instruct, Agent o Blender.
- Contexto limitado a 8.192 tokens en este checkpoint; para ventanas de 262.144 tokens se debe usar Sage-NCP-Preview-9B-Base-Long.
- Solo ingles y chino documentados; el rendimiento en castellano no esta evaluado.
- No se han publicado benchmarks de calidad (MMLU, HumanEval, GSM8K); no se puede cuantificar la perdida del checkpoint averaging frente a un checkpoint individual.
- Riesgo de alucinacion esperable en un modelo base sin post-training de alineacion.
- Codigo personalizado (`trust_remote_code`) y tipo de modelo `sage_ncp`: puede no estar soportado por versiones antiguas de Transformers, LMDeploy o vLLM.
- Las cifras de throughput y memoria del autor corresponden a pruebas de estres con LMDeploy y prefix caching desactivado; no representan cargas de produccion tipicas.
- Licencia Apache 2.0: permite uso comercial con atribucion, sin restricciones adicionales documentadas. No obstante, falta documentacion sobre datos de entrenamiento y posibles sesgos derivados de su composicion.

## Enlaces

- Modelo Base en Hugging Face: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Base
- Modelo Instruct: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Instruct
- Modelo Agent: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Agent
- Modelo Blender: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Blender
- Coleccion con todos los checkpoints: https://huggingface.co/collections/internlm/sage-ncp-preview-9b-6b2b82c737ef6b5d09c34811
- Paper de referencia (arXiv): https://arxiv.org/abs/2609.10715
