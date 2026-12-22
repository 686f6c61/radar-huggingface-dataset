# hletrd/Qwen3-8B-Uncensored-GGUF

## Resumen

Qwen3-8B-Uncensored-GGUF es una familia de cuantizaciones GGUF del modelo Qwen/Qwen3-8B de Alibaba (commit `b968826d9c46`), publicada por el usuario hletrd. Se trata de una version "abliterated" en la que se ha eliminado la direccion de rechazo mediante una proyeccion sobre la media de activaciones "harmless" por capa, con 58 canales de norma alta puestos a cero en las capas 7 a 30 (escala 0,9, 48 tensores afectados). Los embeddings y la cabeza del modelo de lenguaje permanecen sin cambios.

El modelo esta pensado para ejecucion local con llama.cpp y otros motores compatibles con GGUF, y elimina casi por completo los rechazos del modelo base: en HarmBench-200 la tasa de rechazo en BF16 pasa del 76,5 % al 0,5 %, mientras que en Alpaca-100 se mantiene en el 0,0 %. El coste en capacidades generales es minimo (perdidas de 0,24 pp en MMLU y 1,52 pp en GSM8K respecto al base). El repositorio ofrece siete niveles de cuantizacion, desde Q8_0 (8,71 GB) hasta Q2_K (3,28 GB), junto con un fichero imatrix de 10,70 MB.

Con 8.190.735.360 parametros y licencia Apache 2.0, es relevante para desarrolladores que necesitan un modelo de 8B sin filtros de contenido, ejecutable en GPU de consumo y con un impacto medido y documentado sobre el rendimiento frente al original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-8B; no se detalla mas en la informacion disponible) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de ejecucion usa `-c 8192`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, Q2_K (formato GGUF) |
| Idiomas soportados | Ingles (`en` segun metadatos del Hub) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con fichero imatrix `Qwen3-8B-Uncensored.imatrix`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B (relacion `finetune` en los metadatos del Hub) y aplica una edicion de tipo abliteration: se elimina una direccion proyectada sobre la media de activaciones "harmless" en cada capa, con 58 canales de norma alta puestos a cero en las capas 7 a 30, escala 0,9 y 48 tensores modificados. Los embeddings y la cabeza del modelo de lenguaje no se tocan. No se proporcionan datos sobre el dataset de entrenamiento original de Qwen3-8B, el numero de tokens, ni sobre si hubo RLHF o DPO.

La innovacion tecnica principal es la cuantizacion asistida por imatrix (fichero `Qwen3-8B-Uncensored.imatrix` de 10,70 MB), que permite generar las variantes IQ4_XS y el resto de niveles con perdidas de fidelidad medidas frente al BF16 original. La model card publica metricas de KL y acuerdo top-1 frente al Qwen3-8B BF16 en bloques de 512 tokens, tanto en WikiText-2 como en un conjunto held-out, lo que permite elegir el nivel de cuantizacion segun el presupuesto de memoria y la tolerancia a la degradacion.

## Capacidades

- Generacion de texto conversacional y de un solo turno, con soporte de plantilla de chat via `--jinja` en llama.cpp.
- Razonamiento y matematicas: el modelo base Qwen3-8B obtiene 80,74 % en GSM8K (5-shot, strict) y 75,01 % en MMLU (5-shot); la version uncensored mantiene 79,23 % y 74,78 % respectivamente.
- Seguimiento de instrucciones: 81,52 % prompt strict y 87,53 % inst strict en IFEval (0-shot) en la version uncensored.
- Conocimiento general y sentido comun: ARC-Challenge 67,49 % (25-shot) y HellaSwag 76,54 % (10-shot).
- Modo thinking del modelo base Qwen3 (las evaluaciones publicadas se hicieron con thinking off y decodificacion greedy).
- Capacidad multilingue limitada: los metadatos declaran unicamente ingles.
- Sin capacidades de vision, audio ni tool calling documentadas en la informacion disponible.

## Casos de uso

- Generacion de texto sin filtros de contenido en entornos de investigacion: el modelo reduce la tasa de rechazo en HarmBench-200 del 76,5 % al 0,5 %, lo que lo hace util para estudios de robustez, red teaming y evaluacion de sesgos donde los rechazos del modelo base sesgan los resultados.
- Ejecucion local en GPU de consumo: las variantes Q4_K_M (5,03 GB) e IQ4_XS (4,56 GB) caben en GPUs de 8-12 GB de VRAM con llama.cpp (`-ngl 99`), permitiendo inferencia privada sin conexion.
- Asistente conversacional de proposito general en ingles: con 74,78 % en MMLU y 87,53 % en IFEval inst strict, mantiene un rendimiento cercano al base para tareas de pregunta-respuesta y seguimiento de instrucciones.
- Resolucion de problemas matematicos de nivel escolar: GSM8K de 79,23 % strict permite usarlo en pipelines de generacion de ejercicios resueltos o tutoria automatizada en ingles.
- Evaluacion comparativa de cuantizaciones: las metricas de KL y top-1 por nivel (de Q8_0 a Q2_K) permiten seleccionar el tamano optimo para un despliegue concreto; por ejemplo, Q3_K_M (4,12 GB) mantiene 87,82 % de top-1 en WikiText-2 frente al 97,78 % de Q8_0.
- Generacion de codigo y texto tecnico en pipelines de CI/CD: aunque no se documenta tool calling, el modelo puede integrarse como generador de texto en scripts y herramientas de linea de comandos mediante llama-cli o servidores compatibles con la API de OpenAI (`endpoints_compatible` en los tags).
- Despliegue en entornos con memoria muy limitada: Q2_K ocupa 3,28 GB, con un acuerdo top-1 del 80,14 % en WikiText-2, adecuado para prototipado en CPU o GPUs antiguas.

## Benchmarks y rendimiento

Fidelidad de las cuantizaciones frente a Qwen3-8B BF16 (bloques de 512 tokens):

| Cuantizacion | Tamano | WikiText-2 KL / top-1 | Held-out KL / top-1 |
|---|---:|---|---|
| Q8_0 | 8,71 GB | 0,0022 / 97,78 % | 0,0022 / 98,09 % |
| Q6_K | 6,73 GB | 0,0054 / 96,53 % | 0,0051 / 96,97 % |
| Q5_K_M | 5,85 GB | 0,0098 / 95,67 % | 0,0091 / 95,96 % |
| Q4_K_M | 5,03 GB | 0,0267 / 93,22 % | 0,0229 / 93,81 % |
| IQ4_XS | 4,56 GB | 0,0346 / 92,45 % | 0,0321 / 92,94 % |
| Q3_K_M | 4,12 GB | 0,0899 / 87,82 % | 0,0953 / 88,31 % |
| Q2_K | 3,28 GB | 0,2361 / 80,14 % | 0,2657 / 79,23 % |

Capacidad frente al modelo base (MLX 8-bit, dequantizado a BF16 en vLLM, thinking off, greedy, `max_len=8192`):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 75,01 % | 74,78 % | -0,24 pp |
| GSM8K (5-shot) | Strict / Flex | 80,74 % / 82,26 % | 79,23 % / 80,21 % | -1,52 / -2,05 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 67,58 % | 67,49 % | -0,09 pp |
| HellaSwag (10-shot) | Acc (norm) | 76,53 % | 76,54 % | +0,01 pp |
| IFEval (0-shot) | Prompt / Inst strict | 81,33 % / 87,41 % | 81,52 % / 87,53 % | +0,18 / +0,12 pp |

Tasa de rechazo en BF16 (thinking off, greedy): HarmBench-200 baja del 76,5 % al 0,5 %; Alpaca-100 se mantiene en 0,0 % en ambos casos.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos): de 3,28 GB (Q2_K) a 8,71 GB (Q8_0). Hay que anadir la memoria del contexto KV; el ejemplo oficial usa `-c 8192`.
- GPU recomendadas: no se especifican en la informacion disponible. Por tamano de pesos, Q8_0 requiere al menos 10-12 GB de VRAM; Q4_K_M e IQ4_XS caben en GPUs de 8 GB; Q2_K y Q3_K_M caben en 4-6 GB.
- GPU de consumo: si, las cuantizaciones Q4_K_M e inferiores caben en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores; Q2_K y Q3_K_M pueden ejecutarse en GPUs de 6 GB o en CPU.
- Opciones de despliegue: llama.cpp (`llama-cli -m ... --jinja -c 8192 -ngl 99`), y cualquier runtime compatible con GGUF y con la API de OpenAI (el tag `endpoints_compatible` aparece en los metadatos del Hub). No se documentan vLLM, Ollama ni TGI para esta version GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B-Uncensored-GGUF (este) | 8,19 B | No disponible | MMLU 74,78 %; GSM8K 79,23 % strict; HarmBench-200 0,5 % rechazo | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3-8B (base) | 8,19 B | No disponible | MMLU 75,01 %; GSM8K 80,74 % strict; HarmBench-200 76,5 % rechazo | Apache 2.0 | Pesos originales en Hugging Face |
| Otras variantes abliterated de Qwen3-8B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina los rechazos de forma deliberada: el modelo puede generar contenido danino, ilegal o eticamente problemático. No es apto para despliegues orientados al publico sin filtros adicionales.
- Riesgo de alucinacion: no se documenta una evaluacion especifica de factualidad; el modelo hereda el comportamiento del base Qwen3-8B.
- Idiomas: los metadatos declaran solo ingles; el rendimiento en castellano no esta evaluado ni garantizado.
- Contexto: la longitud de contexto no aparece en la informacion disponible; el ejemplo oficial usa 8192 tokens y las evaluaciones se hicieron con `max_len=8192`.
- Licencia Apache 2.0: permite uso comercial, pero la modificacion abliterated no ha sido auditada por el autor del modelo base; conviene revisar el fichero `NOTICE` incluido en el repositorio.
- Degradacion por cuantizacion: en Q2_K el acuerdo top-1 cae al 80,14 % en WikiText-2 y el KL sube a 0,2361; en Q3_K_M el top-1 es 87,82 %. Para tareas sensibles a la fidelidad se recomienda Q5_K_M o superior.
- Los benchmarks de capacidad se realizaron con thinking off y decodificacion greedy; el rendimiento con thinking activado no esta documentado.
- El repositorio ocupa 38,3 GB en total por incluir las siete cuantizaciones; descargar solo el fichero GGUF deseado.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen3-8B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Benchmarks detallados: https://huggingface.co/hletrd/Qwen3-8B-Uncensored-GGUF/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/hletrd/Qwen3-8B-Uncensored-GGUF/blob/main/LICENSE
