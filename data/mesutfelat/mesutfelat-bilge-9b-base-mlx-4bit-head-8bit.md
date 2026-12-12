# mesutfelat/mesutfelat-Bilge-9B-base-MLX-4bit-head-8bit

## Resumen

mesutfelat-Bilge-9B-base-MLX-4bit-head-8bit es una conversión comunitaria a formato MLX del modelo base Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM. Se trata de una cuantización mixta que aplica 4 bits a las proyecciones del transformer y los embeddings, manteniendo la cabeza de salida en 8 bits, con el objetivo de reducir el peso en memoria sin degradar en exceso la calidad respecto al modelo original en bfloat16. El resultado pesa 5,38 GB y está pensado para ejecutarse en Apple Silicon mediante mlx-lm.

El modelo subyacente es un transformer de 9.031.693.312 parámetros, preentrenado para completar texto y sin plantilla de chat, orientado principalmente al turco y con soporte secundario de inglés. La conversión la firma un particular (mesutfelat) a título personal, no es un lanzamiento oficial de TÜBİTAK y no ha sido validada por la entidad original.

Su relevancia es doble: por un lado, permite ejecutar un modelo de 9B en equipos con memoria unificada moderada (por debajo de 6 GB de asignación pico en MLX); por otro, documenta con detalle el impacto de la cuantización mixta sobre la perplejidad y tareas en turco, con intervalos de confianza y comparaciones frente a bf16 y 4 bits uniformes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, segun tags) |
| Parametros totales | 9.031.693.312 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (rope_theta = 1.000.000) |
| Tipos de cuantizacion | MLX 4 bits (grupos afines de 64) en proyecciones y embeddings; cabeza de salida en 8 bits; pesos de normalizacion en bfloat16 |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | bilge-community-1.0 (licencia "other", ver LICENSE) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de su pertenencia a la familia Qwen3 y su naturaleza de transformer preentrenado. El modelo base Bilge-9B-base fue desarrollado por TÜBİTAK BİLGEM como modelo de completado de texto sin plantilla de chat, lo que implica que no ha pasado por un proceso de alineacion conversacional (tipo RLHF o DPO) segun los datos aportados. El numero de tokens de entrenamiento, la composicion del corpus y las tecnicas de alineacion no se especifican en la informacion proporcionada.

La innovacion tecnica de esta ficha reside en la conversion: cuantizacion afín de 4 bits con grupos de 64 pesos (escala y sesgo en bfloat16) para las proyecciones del transformer y los embeddings de tokens, y cuantizacion afín de 8 bits con grupos de 64 exclusivamente para la cabeza de salida. Las normas de normalizacion se mantienen en bfloat16. Se copio `rope_theta` (1.000.000) desde `rope_parameters` al nivel superior de `config.json` para compatibilidad con mlx-lm 0.31.1, y se preservo el `eos_token_id` como lista `[1]`. Los ficheros de tokenizador, configuracion de generacion y licencias se mantienen sin cambios byte a byte respecto al original.

## Capacidades

- Generacion de texto y completado de texto en turco e ingles, sin plantilla de chat.
- Razonamiento y conocimiento general derivados del preentrenamiento (no verificado en la informacion proporcionada).
- Generacion de codigo y matematicas: no confirmado explicitamente en la informacion disponible.
- Soporte de tool calling / function calling: no disponible; al ser un modelo base sin plantilla de chat, no se documenta.
- Soporte de agentes y razonamiento multi-paso: no disponible por la misma razon.
- Capacidades multilingues limitadas a turco e ingles segun la model card.
- Capacidad especial: ninguna documentada (sin modo thinking, vision ni audio).
- Ejecucion local en Apple Silicon mediante mlx-lm 0.31.1.

## Casos de uso

- Completado de texto en turco en aplicaciones de escritorio para macOS: el modelo, al no tener plantilla de chat, encaja como motor de autocompletado o continuacion de parrafos en editores y herramientas de escritura, ejecutandose localmente con mlx-lm y 5,38 GB de pesos.
- Prototipado e investigacion en PLN turca: sirve para experimentar con tecnicas de prompting de completado y evaluar el efecto de la cuantizacion mixta frente a bf16 en tareas como perplejidad, QA extractiva y clasificacion de noticias, tal como documenta el autor.
- Clasificacion de textos periodisticos: el autor reporta 91,00 de exactitud en categorizacion de noticias (frente a 89,00 en bf16), por lo que puede usarse como clasificador de categorias (spor, saglik, ekonomi, siyaset, magazin) mediante prompts de pocos ejemplos.
- Respuesta a preguntas extractiva sobre corpus turcos: con 3 demostraciones, el modelo alcanza 52,37 de exactitud y 73,32 de F1 en un conjunto de QA turco, adecuado para prototipos de busqueda de respuestas sobre documentos.
- Evaluacion de estrategias de cuantizacion: util como banco de pruebas para comparar 4 bits uniformes frente a 4 bits con cabeza en 8 bits, dado que el autor publica perplejidades pareadas (21,42 frente a 27,448) e intervalos de confianza.
- Inferencia en equipos con memoria unificada limitada: con un pico de 5,99 GB de asignacion MLX, permite desplegar un modelo de 9B en un Mac con 16-32 GB de RAM unificada, sin GPU dedicada.
- Generacion de texto en ingles como capacidad secundaria: aunque el foco es el turco, el tag de idioma incluye ingles, por lo que puede emplearse en tareas bilingues simples de completado.

## Benchmarks y rendimiento

El autor publica evaluaciones en turco comparando esta cuantizacion con el mismo modelo en bf16, ejecutadas en un Apple M3 Max con 128 GB de memoria unificada, MLX 0.31.1 y mlx-lm 0.31.1.

| Metrica | Este modelo | bf16 | Cambio [IC 95%] |
|:---|---:|---:|---:|
| Perplejidad (menor es mejor) | 21,42 | 20,79 | +3,04% [2,72; 3,38] |
| QA exact match (0-100) | 52,37 | 53,24 | -0,87 [-2,89; 1,22] |
| QA word F1 (0-100) | 73,32 | 75,36 | -2,04 [-3,52; -0,53] |
| Exactitud en noticias (0-100) | 91,00 | 89,00 | +2,00 [0,50; 3,51] |

Datos adicionales aportados por el autor:

| Metrica | Valor |
|---|---|
| KL medio (bf16 frente a este modelo) | 0,09695 nats por posicion |
| Coincidencia del token mas probable | 83,49% de las posiciones |
| Perplejidad con 4 bits uniformes | 27,448 (5,08 GB) |
| Cambio de perplejidad frente a 4 bits uniformes | -21,95% [-22,49; -21,40] |
| Perplejidad en 220 documentos adicionales (60.866 posiciones) | 20,637 (frente a 26,268 con 4 bits uniformes; -21,44% [-21,99; -20,89]) |
| KL medio (fp32 frente a este modelo) | 0,06610 nats por posicion |
| Coincidencia de token frente a fp32 | 78,43% de las posiciones |

El autor advierte que estos prompts y muestras difieren de la evaluacion del publicador, que el modelo original en PyTorch no fue puntuado en estas tareas y que se desconoce el solapamiento con el entrenamiento. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: 5,38 GB de pesos; pico de asignacion MLX de 5,99 GB medido por el autor.
- GPU recomendadas: Apple Silicon con memoria unificada; el autor midio en un M3 Max de 128 GB. No se documenta soporte CUDA en esta conversion (formato MLX).
- Cabe en GPU de consumo: si, en equipos Apple Silicon con al menos 16 GB de memoria unificada; no aplica a GPU NVIDIA/AMD por el formato MLX.
- Opciones de despliegue: mlx-lm 0.31.1 (libreria MLX). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI para estos pesos.
- Latencia y throughput estimados: con prompt de 402 tokens y 256 tokens generados en modo greedy, mediana de 9,3 tokens/s (rango 9,0-52,4) y procesamiento de prompt de 588,5 tokens/s en M3 Max. El autor advierte que el equipo estaba compartido con otras cargas (uso agregado de GPU del 99% y 98% antes y despues de las mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Bilge-9B-base MLX 4bit/head 8bit) | 9,03B | no disponible | Perplejidad 21,42; QA EM 52,37; noticias 91,00 | bilge-community-1.0 | Hugging Face (comunidad) |
| Bilge-9B-base (bf16, original) | 9,03B | no disponible | Perplejidad 20,79; QA EM 53,24; noticias 89,00 | bilge-community-1.0 | Hugging Face (BILGEM-AI) |
| Bilge-9B-base MLX 4 bits uniformes | 9,03B | no disponible | Perplejidad 27,448 | bilge-community-1.0 | Conversion comunitaria (referencia del autor) |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base sin plantilla de chat: no esta alineado para conversacion ni sigue instrucciones de forma fiable sin ingenieria de prompts.
- La conversion no es oficial: no ha sido aprobada, probada, certificada ni respaldada por TÜBİTAK ni TÜBİTAK BİLGEM, segun declara el autor.
- La licencia bilge-community-1.0 es de tipo "other"; es imprescindible revisar el fichero LICENSE antes de cualquier uso comercial.
- La cuantizacion introduce degradacion medible: +3,04% de perplejidad frente a bf16 y perdida de 2,04 puntos de F1 en QA; la exactitud en noticias mejora, pero con intervalos de confianza amplios.
- Riesgo de alucinacion inherente a un modelo de completado de 9B sin alineacion; no se han publicado evaluaciones de veracidad.
- Cobertura linguistica limitada a turco e ingles; el rendimiento en castellano no esta documentado.
- Longitud de contexto no disponible en la informacion proporcionada; las evaluaciones truncaron las entradas a 512 tokens.
- Solo formato MLX: no es directamente utilizable en ecosistemas CUDA sin conversion adicional.
- Los resultados de evaluacion son exploratorios, con muestras pequenas (350 entradas de perplejidad, 802 preguntas, 400 items de noticias) y posibles solapamientos con el entrenamiento desconocidos.
- Las mediciones de velocidad se tomaron en un equipo compartido con otras cargas, por lo que el throughput puede variar.

## Enlaces

- Hugging Face: https://huggingface.co/mesutfelat/mesutfelat-Bilge-9B-base-MLX-4bit-head-8bit
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
