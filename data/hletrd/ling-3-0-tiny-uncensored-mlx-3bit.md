# hletrd/Ling-3.0-tiny-Uncensored-MLX-3bit

## Resumen

Ling-3.0-tiny-Uncensored-MLX-3bit es una cuantizacion de 3 bits en formato MLX del modelo hletrd/Ling-3.0-tiny-Uncensored, a su vez una version "abliterated" (con las capas de rechazo suprimidas) del modelo base inclusionAI/Ling-3.0-tiny. El autor, hletrd, publica esta variante optimizada para ejecucion en Apple Silicon mediante la libreria `mlx-lm`, con un tamano de repositorio de 4,1 GB y un esquema de cuantizacion mixto: expertos enrutados en 3 bits con `group_size=64` y atencion, expertos compartidos, capa 0, embeddings y `lm_head` en 8 bits.

El modelo emplea una arquitectura hibrida bailing_hybrid con componentes MoE (mixture of experts), segun los tags de la model card. Al estar cuantizado a 3 bits, esta pensado para entornos con memoria limitada en equipos Apple, a costa de una perdida de fidelidad medible frente a la version BF16. La licencia es MIT, lo que facilita su uso comercial y su redistribucion.

La relevancia actual radica en que permite ejecutar un modelo MoE hibrido de forma local en Mac con solo 4,06 GB de pesos, aunque con un deterioro notable en la divergencia KL respecto a las variantes de 4, 6 y 8 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con MoE (tag `bailing_hybrid`, `moe`) |
| Parametros totales | No disponible (el recuento de parametros no esta verificado en la ficha de HF) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (la evaluacion del modelo base uso `max_len=8192`) |
| Tipos de cuantizacion | 3 bits MLX (`group_size=64`) en expertos enrutados, atencion, expertos compartidos, capa 0, embeddings y `lm_head` en 8 bits (`group_size=64`) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX, libreria `mlx-lm`) |

## Arquitectura y entrenamiento

La model card identifica el modelo como `bailing_hybrid` con componentes MoE, lo que sugiere una arquitectura que combina capas de atencion con mecanismos de mezcla de expertos. No se detallan en la informacion disponible el numero de capas, la dimension del modelo, el numero de expertos ni el esquema de enrutamiento.

Respecto al entrenamiento, el modelo base es inclusionAI/Ling-3.0-tiny, y la version intermedia hletrd/Ling-3.0-tiny-Uncensored aplica una tecnica de "abliteration" para suprimir el comportamiento de rechazo. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La cuantizacion a 3 bits se realizo con `mlx-lm 0.32.2` y se evaluo frente al checkpoint BF16 abliterated mediante divergencia KL y acuerdo top-1 sobre WikiText-2, un conjunto de chat y un conjunto held-out.

## Capacidades

- Generacion de texto conversacional y continuacion de texto, segun el pipeline `text-generation`.
- Razonamiento y matematicas: el modelo base obtiene 66,34 % en GSM8K (5-shot, strict) y 81,65 % (flex), segun la evaluacion del checkpoint BF16.
- Conocimiento general: 67,70 % en MMLU (5-shot) en el modelo base.
- Instrucciones: 75,05 % en IFEval (prompt strict) y 82,73 % (inst strict) en el modelo base.
- Comportamiento "uncensored": la abliteration elimina parte de los mecanismos de rechazo, lo que permite respuestas a solicitudes que el modelo base rechazaria.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible; la evaluacion del modelo base se realizo con "thinking off".

## Casos de uso

- Ejecucion local en Apple Silicon: el modelo esta cuantizado en MLX a 3 bits con 4,06 GB de pesos, lo que permite cargarlo en Mac con memoria unificada limitada mediante `mlx-lm`, sin necesidad de GPU dedicada.
- Prototipado de aplicaciones conversacionales en Mac: con el comando `mlx_lm.generate` se puede integrar rapidamente en scripts de generacion de texto para pruebas de concepto y demos locales.
- Investigacion sobre alineacion y seguridad: al ser una variante abliterated, sirve para estudiar el efecto de la supresion de rechazo en el comportamiento del modelo y comparar respuestas frente al modelo base.
- Evaluacion de cuantizacion: el repositorio incluye datos de divergencia KL y acuerdo top-1 frente a BF16, util para investigar el impacto de la cuantizacion de 3 bits en modelos MoE hibridos.
- Generacion de texto en entornos con restricciones de memoria: para tareas de continuacion de texto o chat donde 4 GB de pesos sean el limite practico y no se requiera maxima fidelidad.
- Educacion y experimentacion: al tener licencia MIT y pesos abiertos, permite a estudiantes y desarrolladores inspeccionar y ejecutar un modelo MoE hibrido cuantizado sin infraestructura de servidor.

## Benchmarks y rendimiento

Fidelidad de la cuantizacion frente al checkpoint BF16 abliterated (medida en `mlx-lm 0.32.2`):

| Build | Tamano | WikiText-2 KL (top-1) | Chat KL (top-1) | Held-out KL (top-1) | Mean KL | Ans |
|---|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 8,40 GB | 0,011413 (95,60 %) | 0,005645 (96,87 %) | 0,008291 (95,41 %) | 0,008450 | 6/7 |
| MLX 6-bit | 6,67 GB | 0,016500 (94,57 %) | 0,008454 (96,27 %) | 0,011021 (94,92 %) | 0,011992 | 6/7 |
| MLX 4-bit | 4,93 GB | 0,072991 (88,75 %) | 0,032449 (92,34 %) | 0,047182 (89,97 %) | 0,050874 | 6/7 |
| MLX 3-bit | 4,06 GB | 0,199801 (81,86 %) | 0,097943 (87,61 %) | 0,137134 (83,28 %) | 0,144959 | 6/7 |

Capacidad del modelo abliterated frente al base (checkpoints BF16, `lm-evaluation-harness`, vLLM, greedy, thinking off, `max_len=8192`):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 67,70 % | 67,58 % | -0,12 pp |
| GSM8K (5-shot) | Strict / Flex | 66,34 % / 81,65 % | 61,56 % / 80,06 % | -4,78 / -1,59 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 60,92 % | 61,86 % | +0,94 pp |
| HellaSwag (10-shot) | Acc (norm) | 67,51 % | 67,28 % | -0,23 pp |
| IFEval (0-shot) | Prompt / Inst strict | 75,05 % / 82,73 % | 76,16 % / 83,09 % | +1,11 / +0,36 pp |

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: 4,06 GB de pesos en 3 bits; el consumo total en memoria unificada sera algo superior por el contexto y las estructuras de ejecucion de `mlx-lm`.
- GPU recomendadas: hardware Apple Silicon (Mac con memoria unificada); el formato MLX esta disenado para la GPU integrada de los chips Apple. No se indica compatibilidad con GPU NVIDIA o AMD.
- Cabe en consumer GPU: si, en equipos Mac con al menos 8 GB de memoria unificada, aunque el margen es reducido con contexto largo.
- Opciones de despliegue: `mlx-lm` (libreria oficial del formato). No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante MLX.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Ling-3.0-tiny-Uncensored-MLX-3bit | 4,06 GB | No disponible | Mean KL 0,144959; top-1 WikiText-2 81,86 % | MIT | Hugging Face (MLX) |
| Ling-3.0-tiny-Uncensored-MLX-4bit | 4,93 GB | No disponible | Mean KL 0,050874; top-1 WikiText-2 88,75 % | MIT | Hugging Face (MLX) |
| Ling-3.0-tiny-Uncensored-MLX-6bit | 6,67 GB | No disponible | Mean KL 0,011992; top-1 WikiText-2 94,57 % | MIT | Hugging Face (MLX) |
| Ling-3.0-tiny-Uncensored-MLX-8bit | 8,40 GB | No disponible | Mean KL 0,008450; top-1 WikiText-2 95,60 % | MIT | Hugging Face (MLX) |

Las cuatro variantes comparten modelo base y licencia; la diferencia principal es el compromiso entre tamano y fidelidad. La variante de 3 bits es la mas ligera, pero su divergencia KL es aproximadamente 17 veces mayor que la de 8 bits.

## Limitaciones y advertencias

- Perdida de fidelidad significativa: la cuantizacion de 3 bits degrada el acuerdo top-1 en WikiText-2 hasta el 81,86 % (frente al 95,60 % de 8 bits) y multiplica la divergencia KL media por unas 17 veces respecto a 8 bits.
- Recomendacion del autor: la model card marca las variantes por debajo de 4,5 bpw como destinadas a entornos con memoria limitada, no como opcion por defecto.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se han publicado metricas especificas de alucinacion; la cuantizacion agresiva puede incrementarlo.
- Comportamiento "uncensored": la abliteration suprime mecanismos de rechazo del modelo base, lo que implica un mayor riesgo de generar contenido inapropiado o danino y requiere controles adicionales en produccion.
- Degradacion en matematicas: el modelo abliterated pierde 4,78 puntos en GSM8K strict respecto al base, por lo que no es recomendable para tareas aritmeticas exigentes.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados en la ficha; la evaluacion del modelo base se hizo con `max_len=8192`.
- Restricciones de licencia: MIT permite uso comercial y redistribucion, pero conviene revisar los archivos LICENSE y NOTICE del repositorio.
- Compatibilidad: el formato MLX solo funciona en hardware Apple Silicon con `mlx-lm`; no es portable directamente a otros entornos sin reconversion.
- Caveat para produccion: no hay informacion sobre tool calling, agentes ni despliegue en servidores, por lo que su uso en pipelines de produccion requeriria validacion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-3bit
- Modelo base intermedio: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored
- Modelo base original: inclusionAI/Ling-3.0-tiny (referenciado en la model card, sin URL directa proporcionada)
- Variante MLX 8-bit: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-8bit
- Variante MLX 6-bit: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-4bit
- Benchmarks detallados: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-3bit/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-3bit/blob/main/LICENSE
- NOTICE: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-3bit/blob/main/NOTICE
