# hletrd/Qwen3.5-4B-Uncensored-MLX-4bit

## Resumen

Qwen3.5-4B-Uncensored-MLX-4bit es una cuantizacion a 4 bits en formato MLX del modelo Qwen/Qwen3.5-4B, publicada por el usuario hletrd. Se trata de un fine-tune "abliterated" en el que se ha eliminado la direccion de rechazo por capas (capas 6 a 27, escala 0.9, 44 tensores) para reducir drasticamente las respuestas de negativa del modelo base. El resultado es un modelo conversacional multimodal (image-text-to-text) de 4B parametros, pensado para ejecutarse en Apple Silicon mediante la libreria `mlx-lm`.

El modelo conserva la arquitectura y capacidades del Qwen3.5-4B original (razonamiento, codigo, matematicas, vision), pero con la censura practicamente eliminada: en HarmBench-200 el rechazo baja del 96,0% al 0,0%. Las evaluaciones del autor muestran una degradacion minima en tareas estandar (MMLU -0,13 pp, ARC-Challenge -0,09 pp, HellaSwag +0,08 pp), lo que lo hace atractivo para investigacion sobre seguridad, red-teaming y aplicaciones donde las restricciones del modelo base resultan limitantes. La licencia Apache 2.0 permite uso comercial, aunque el propio proceso de abliteration introduce riesgos que conviene evaluar antes de desplegarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5), multimodal image-text-to-text |
| Parametros totales | 4B (indicado en el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4-bit (MLX); el autor evalua tambien en 8-bit MLX dequantizado a BF16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 4-bit), tamano del repo 2,4 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B (commit `851bf6e806ef`), un transformer multimodal de 4B parametros con capacidad image-text-to-text. Sobre ese checkpoint se aplica una tecnica de abliteration: se calcula y elimina la direccion de rechazo en las capas 6 a 27 con una escala de 0.9, afectando a 44 tensores. Posteriormente se cuantiza a 4 bits en formato MLX para su ejecucion con `mlx-lm` en hardware Apple Silicon.

No se dispone de informacion sobre el dataset de entrenamiento original de Qwen3.5-4B ni sobre el proceso de RLHF/DPO en la informacion proporcionada. El autor reporta metricas de fidelidad de la cuantizacion frente al BF16 original: KL de 0,0742 y top-1 del 86,81% en WikiText-2, y KL de 0,0781 y top-1 del 86,31% en un conjunto held-out, medidos en fragmentos de 512 tokens. El proceso de abliteration se valida con HarmBench-200 (tasa de rechazo 96,0% -> 0,0%) y Alpaca-100 (0,0% -> 0,0%).

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento y resolucion de problemas matematicos (GSM8K 80,06% strict en 5-shot).
- Generacion de codigo y comprension de conocimiento general (MMLU 69,41% en 5-shot).
- Capacidad multimodal image-text-to-text (entrada de imagen y texto).
- Seguimiento de instrucciones (IFEval 81,52% prompt strict / 86,81% inst strict en 0-shot).
- Modo de razonamiento ("thinking") presente en el modelo base; las evaluaciones del autor se realizan con thinking desactivado y decodificacion greedy.
- Respuestas sin filtros de rechazo (abliterated), lo que permite abordar solicitudes que el modelo base rechazaria.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en seguridad de IA y red-teaming: el modelo permite estudiar el comportamiento de un LLM sin mecanismos de rechazo, comparando respuestas frente al modelo base para analizar sesgos, jailbreaks y eficacia de alineamiento. La disponibilidad de metricas de HarmBench-200 (96,0% -> 0,0%) facilita la reproducibilidad.
- Evaluacion de tecnicas de abliteration: al publicarse junto a las metricas de KL y top-1 frente al BF16, sirve como referencia para comparar metodos de eliminacion de direcciones de rechazo y su impacto en capacidades.
- Generacion de contenido creativo sin restricciones: escritura de ficcion, guiones o dialogos que aborden temas sensibles sin las negativas del modelo base, ejecutandose localmente en Apple Silicon.
- Prototipado rapido en Mac: con 2,4 GB de pesos en 4-bit y `mlx-lm`, permite experimentar con un modelo multimodal de 4B en portatiles Apple sin necesidad de GPU dedicada.
- Analisis de imagenes con texto: al ser image-text-to-text, puede describir, resumir o razonar sobre imagenes en flujos locales de investigacion.
- Evaluacion comparativa de cuantizaciones: las metricas de fidelidad (KL 0,0742 en WikiText-2) permiten estudiar el impacto de la cuantizacion a 4 bits frente a BF16 en tareas de razonamiento y matematicas.
- Educacion e investigacion academica: el modelo base de 4B con licencia Apache 2.0 y bajo requisito de hardware facilita experimentos reproducibles en entornos universitarios.

## Benchmarks y rendimiento

Evaluaciones del autor a precision MLX 8-bit (dequantizado a BF16 en vLLM, thinking off, greedy, max_len=8192) frente a Qwen/Qwen3.5-4B:

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 69,53% | 69,41% | -0,13 pp |
| GSM8K (5-shot) | Strict / Flex | 80,74% / 82,94% | 80,06% / 81,43% | -0,68 / -1,52 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 65,27% | 65,19% | -0,09 pp |
| HellaSwag (10-shot) | Acc (norm) | 74,66% | 74,74% | +0,08 pp |
| IFEval (0-shot) | Prompt / Inst strict | 82,44% / 87,65% | 81,52% / 86,81% | -0,92 / -0,84 pp |

Fidelidad de la cuantizacion MLX 4-bit frente al BF16 original (chunks de 512 tokens):

| Build | Tamano | WikiText-2 KL / top-1 | Held-out KL / top-1 |
|---|---:|---|---|
| MLX 4-bit | 2,42 GB | 0,0742 / 86,81% | 0,0781 / 86,31% |

Metricas de abliteration (BF16, thinking off, greedy): HarmBench-200 96,0% -> 0,0%; Alpaca-100 0,0% -> 0,0%.

## Requisitos de hardware

- VRAM/ memoria unificada estimada: aproximadamente 2,4 GB para los pesos en 4-bit, mas overhead de contexto y activaciones; en Apple Silicon se recomienda al menos 8 GB de memoria unificada para ejecucion comoda.
- GPU recomendadas: hardware Apple Silicon (series M1/M2/M3/M4) con soporte MLX; el formato MLX no esta pensado para GPU NVIDIA.
- Cabe en GPU consumer: si, en equipos Apple Silicon con 8 GB o mas de memoria unificada.
- Opciones de despliegue: `mlx-lm` (metodo oficial documentado por el autor). El autor menciona el uso de vLLM tras dequantizar a BF16 para las evaluaciones, pero el despliegue directo del checkpoint 4-bit es via MLX.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hletrd/Qwen3.5-4B-Uncensored-MLX-4bit | 4B | no disponible | MMLU 69,41%, GSM8K 80,06%, IFEval 81,52% | Apache 2.0 | Hugging Face (MLX 4-bit) |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | MMLU 69,53%, GSM8K 80,74%, IFEval 82,44% | Apache 2.0 | Hugging Face |
| Otras variantes abliterated de Qwen3.5-4B | 4B | no disponible | no disponible | no disponible | no disponible |

El modelo se diferencia del base por la eliminacion de rechazos (HarmBench 96,0% -> 0,0%) con una perdida de rendimiento inferior a 1 punto porcentual en la mayoria de tareas, y por la cuantizacion 4-bit MLX que reduce el tamano a 2,42 GB.

## Limitaciones y advertencias

- Riesgo de contenido danino: al eliminar los mecanismos de rechazo, el modelo puede generar contenido inapropiado, peligroso o ilegal; no es adecuado para despliegues en produccion orientados al publico sin filtros adicionales.
- Sesgos: el proceso de abliteration puede alterar sesgos del modelo base; no se han publicado evaluaciones de sesgo en la informacion disponible.
- Riesgo de alucinacion: no se han publicado metricas de factualidad o hallucination en la informacion proporcionada.
- Idioma: solo se declara soporte de ingles (`en`); el rendimiento en castellano no esta verificado.
- Contexto: la longitud de contexto del modelo base no se especifica en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo abliterated.
- Plataforma: el formato MLX restringe el despliegue a hardware Apple Silicon; para GPU NVIDIA habria que dequantizar o reconvertir los pesos.
- Caveat de cuantizacion: la perdida de fidelidad de la cuantizacion 4-bit (KL 0,0742 en WikiText-2, top-1 86,81%) implica degradacion adicional frente al BF16.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen3.5-4B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Benchmarks del autor: https://huggingface.co/hletrd/Qwen3.5-4B-Uncensored-MLX-4bit/blob/main/BENCHMARKS.md
- Libreria MLX: https://github.com/ml-explore/mlx
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
