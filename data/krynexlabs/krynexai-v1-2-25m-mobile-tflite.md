# KrynexLabs/KrynexAI-v1.2-25M-Mobile-TFLite

## Resumen

KrynexAI-v1.2-25M-Mobile-TFLite es un modelo de lenguaje conversacional de muy pequeno tamano (24.486.710 parametros reales segun los pesos en safetensors) desarrollado por KrynexLabs. Se trata de un ajuste fino supervisado (SFT) del modelo base basically-ai/Pebble-25M, orientado a generacion de texto y chat en ingles. Su interes principal radica en la arquitectura hibrida que emplea: combina bloques Mamba2 (modelos de espacio de estados) con bloques de atencion clasica en un patron repetitivo de 3:1, lo que busca reducir el coste computacional frente a un transformer puro manteniendo capacidad de modelado.

El modelo cuenta con una dimension oculta de 608, 8 capas en total (6 Mamba2 y 2 de atencion), un vocabulario reducido de 2.048 tokens mediante un BPE a nivel de byte personalizado y una longitud de contexto de 2.048 tokens. Fue preentrenado con aproximadamente 25.000 millones de tokens y posteriormente ajustado con unos 250 millones de tokens de SFT. El nombre del repositorio sugiere un enfasis en despliegue movil (TFLite), aunque la model card solo documenta la implementacion en PyTorch con kernels CUDA/Triton.

Es relevante ahora como ejemplo de la tendencia hacia modelos ultraligeros con arquitecturas hibridas SSM/attention, pensados para entornos con recursos muy limitados. Su licencia Apache 2.0 facilita la experimentacion y el uso comercial, si bien su tamano y contexto lo acotan a tareas acotadas y a prototipado mas que a produccion exigente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba2 / Transformer (patron 3 bloques Mamba2 : 1 bloque de atencion) |
| Parametros totales | 24.486.710 (~25M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizaciones) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,1 GB), con codigo de arquitectura personalizado |

Otros datos tecnicos: dimension oculta 608, 8 capas (6 Mamba2, 2 de atencion), vocabulario de 2.048 tokens (BPE a nivel de byte personalizado), precision fp32 en pesos maestros con autocast bf16, optimizador Muon (pesos 2D ocultos) + AdamW (embeddings, normalizaciones y escalares).

## Arquitectura y entrenamiento

La arquitectura es un modelo autorregresivo hibrido que intercala bloques Mamba2 y bloques de atencion en una proporcion 3:1. Con 8 capas en total, esto se traduce en 6 bloques Mamba2 y 2 de atencion. Los bloques Mamba2 aportan procesamiento secuencial de coste lineal respecto a la longitud de secuencia, mientras que los bloques de atencion preservan capacidad de recuperacion de informacion a distancia dentro de la ventana de 2.048 tokens. La dimension oculta es de 608 y el vocabulario de solo 2.048 tokens, lo que reduce el tamano de la matriz de embeddings y la cabeza de salida.

El preentrenamiento uso aproximadamente 25.000 millones de tokens compuestos por FineWeb-Edu (30%, 7.500 millones), DCLM (20%, 5.000 millones), Cosmopedia-v2 (15%, 3.750 millones), FineMath-4+ (15%, 3.750 millones), FinePhrase (12%, 3.000 millones) y NPset (8%, 2.000 millones). Posteriormente se aplico un ajuste fino supervisado con unos 250 millones de tokens. El entrenamiento empleo un esquema de optimizacion dividido: Muon para los pesos bidimensionales de las capas ocultas y AdamW para embeddings, normalizaciones y parametros escalares, con pesos maestros en fp32 y autocast en bf16. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generacion de texto autorregresiva en ingles, orientada a conversacion multi-turno (chat) tras el SFT.
- Razonamiento basico y respuesta a preguntas de cultura general y sentido comun, segun el conjunto de evaluacion empleado (PIQA, ARC, HellaSwag).
- Aritmetica y matematicas elementales, dado el peso de FineMath-4+ en el preentrenamiento (15%).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles; no se declara soporte de otros idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Carga mediante `trust_remote_code=True` por el codigo de arquitectura personalizado.

## Casos de uso

- Prototipado de asistentes conversacionales en ingles sobre hardware muy limitado: con 25M de parametros el modelo ocupa una fraccion minima de memoria, lo que permite iterar rapidamente en portatiles o dispositivos embebidos antes de escalar a un modelo mayor.
- Clasificacion y etiquetado de texto ligero: su vocabulario pequeno y su bajo coste permiten usarlo como generador de etiquetas o resumenes muy cortos en pipelines de preprocesamiento donde no se requiere alta calidad.
- Filtrado y enrutamiento previo en sistemas multi-modelo: puede actuar como primera etapa que descarta consultas triviales antes de enviarlas a un modelo grande, reduciendo coste en produccion.
- Educacion y demostraciones de arquitecturas hibridas Mamba2/attention: sirve como caso de estudio reproducible para investigadores que quieran analizar el comportamiento de modelos SSM a pequena escala.
- Generacion de texto en aplicaciones de borde con restricciones severas de memoria: su tamano de repo (0,1 GB) y su contexto de 2.048 tokens encajan en escenarios de despliegue con presupuesto de RAM muy ajustado, siempre que se disponga de GPU CUDA para los kernels de Mamba2.
- Experimentacion con ajuste fino barato: al ser un modelo de 25M con licencia Apache 2.0, es viable reentrenarlo o adaptarlo a dominios concretos con recursos de una sola GPU consumer.
- Respuestas cortas de caracter ludico o de relleno en interfaces: para tareas de generacion de texto breve donde la coherencia a largo plazo no es critica.

## Benchmarks y rendimiento

La model card menciona evaluaciones sobre PIQA, ARC-Easy, ARC-Challenge, HellaSwag, ArithMark-2.0 y ArithMark-3.0 en modo zero-shot de opcion multiple, pero no publica los valores numericos obtenidos. Por tanto:

No se han publicado resultados de benchmarks numericos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (25M de parametros equivalen a unos 100 MB de pesos), y aun menos en bf16; el cuello de botella real son los buffers de activacion y los kernels de Mamba2.
- GPU recomendadas: la model card indica que la implementacion de Mamba2 depende de kernels CUDA/Triton y recomienda GPUs de clase Ampere o superior (por ejemplo, A100, H100, RTX 30xx/40xx).
- Cabe en GPU consumer: si, en tarjetas Ampere o posteriores (RTX 3060, RTX 4090, etc.); no se garantiza en GPUs sin soporte de los kernels requeridos.
- Opciones de despliegue: la via documentada es `transformers` con `trust_remote_code=True`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y la ausencia de pesos GGUF hace improbable su uso en llama.cpp sin conversion previa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KrynexAI-v1.2-25M | ~24,5M | 2.048 | Hibrida Mamba2/attention | Apache 2.0 | Hugging Face |
| basically-ai/Pebble-25M (modelo base) | ~25M | no disponible | no disponible | no disponible | Hugging Face |
| Modelos tipo SmolLM-135M / TinyLlama-1.1B | 135M / 1,1B | 2.048 / 2.048 | Transformer denso | Apache 2.0 | Hugging Face |

La comparacion cuantitativa de rendimiento con alternativas no esta disponible, ya que no se publican metricas numericas del modelo ni de sus competidores directos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados, pero al entrenarse sobre subconjuntos de FineWeb-Edu, DCLM y Cosmopedia-v2 es probable que herede sesgos de esos corpus web y sinteticos.
- Riesgo de alucinacion: alto, dado el reducido numero de parametros y la ventana de contexto de solo 2.048 tokens; no es fiable para consultas factuales.
- Limitaciones de contexto e idioma: solo ingles y contexto corto; no soporta conversaciones largas ni documentos extensos.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificacion, pero se debe mantener la atribucion al trabajo original de Pebble; conviene revisar los terminos de los datasets de preentrenamiento si se redistribuye.
- Caveats para produccion: requiere `trust_remote_code=True` y kernels CUDA/Triton, lo que limita el despliegue en CPU o en entornos sin GPU; el nombre del repo sugiere TFLite pero no se documenta esa via; no hay cuantizaciones publicadas; con 84 descargas y 1 like, la validacion comunitaria es practicamente nula.
- Evaluaciones no concluyentes: los benchmarks se mencionan sin cifras y algunos (ArithMark) se evaluaron sobre el split de entrenamiento, lo que invalida su valor como medida de generalizacion.

## Enlaces

- Hugging Face: https://huggingface.co/KrynexLabs/KrynexAI-v1.2-25M-Mobile-TFLite
- Modelo base: https://huggingface.co/basically-ai/Pebble-25M
- Paper de Mamba2: no disponible en la informacion proporcionada
- Blog o repositorio de KrynexLabs: no disponible en la informacion proporcionada
- Demos: no disponible en la informacion proporcionada
