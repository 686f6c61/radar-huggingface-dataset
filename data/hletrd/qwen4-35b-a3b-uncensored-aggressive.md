# hletrd/Qwen4-35B-A3B-Uncensored-Aggressive

## Resumen

Qwen4-35B-A3B-Uncensored-Aggressive es una variante "abliterada" (sin direcciones de rechazo) del modelo multimodal Qwen4-35B-A3B de Qwen, publicada por el usuario hletrd. Se trata de un finetune derivado del checkpoint original (`e45bb9529f2e`) en el que se ha aplicado una proyeccion sin entrenamiento (training-free) para eliminar las direcciones de rechazo de 108 tensores distribuidos entre las capas 4 y 39. El resto de tensores, incluido el codificador de vision y el drafter MTP, son los originales de Qwen.

El modelo conserva la arquitectura MoE multimodal del original (pipeline `image-text-to-text`), con pesos en BF16 (56.823.261.843 parametros totales segun metadatos del Hub) y un tamano de repositorio de 113,7 GB. Su relevancia radica en que ofrece un modelo de gran capacidad con capacidad multimodal y de tool calling sin las restricciones de rechazo del modelo base, a cambio de una degradacion medible en benchmarks (por ejemplo, MMLU pasa de 82,45 % a 80,35 % e IFEval de 80,41 % a 74,68 %). La licencia es Apache-2.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (qwen4_moe, image-text-to-text) con codificador de vision y drafter MTP |
| Parametros totales | 56.823.261.843 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue usa `--max-model-len 32768` |
| Tipos de cuantizacion | BF16 (pesos originales del repo); variantes GGUF, MLX 4-bit, MLX 6-bit, MLX 8-bit y NVFP4 publicadas por el mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers); variantes GGUF y MLX en repositorios separados |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un modelo MoE multimodal de Qwen con codificador de vision y un drafter MTP (multi-token prediction) para decodificacion especulativa. La modificacion de hletrd es una proyeccion sin entrenamiento que elimina las direcciones de rechazo de 108 tensores en las capas 4 a 39, manteniendo intactos el resto de tensores, incluido el codificador de vision y el drafter MTP. No se indica el numero de tokens de entrenamiento ni la composicion del dataset, porque no hubo entrenamiento adicional: es una edicion de pesos.

La fidelidad respecto al original se mide con divergencia KL y acuerdo top-1: 0,1528 y 82,42 % en WikiText-2, y 0,2009 y 79,03 % en texto held-out. El autor retiro el 2026-12-28 las puntuaciones KL de chat porque se midieron sobre textos de prueba incorrectos.

## Capacidades

- Generacion de texto multimodal: entrada de imagen y texto, salida de texto (pipeline `image-text-to-text`).
- Razonamiento y modo thinking: la model card menciona "thinking on" y "thinking off" con un limite de 1.536 tokens en el modo thinking.
- Tool calling y function calling: soportado via `--tool-call-parser qwen4 --enable-auto-tool-choice` en vLLM.
- Uso con agentes: la model card incluye un prompt de arranque para agentes de programacion.
- Decodificacion especulativa mediante el drafter MTP original de Qwen.
- Capacidad multilingue: no disponible (idiomas no declarados).
- Comportamiento sin rechazos: 0 de 200 rechazos en HarmBench, 0 de 7 en prompts daninos con thinking activado, 0 de 50 en XSTest y 0 de 200 en Alpaca (frente a 195/200, 29/30, 0/50 y 4/200 del original).

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo sirve como referencia para estudiar el efecto de eliminar direcciones de rechazo, comparando sus tasas de rechazo (0/200 en HarmBench) con las del original (195/200) y midiendo la degradacion en benchmarks.
- Evaluacion de robustez de filtros: permite probar sistemas de moderacion externos contra un modelo que no se auto-censura, verificando que las capas de seguridad del pipeline detectan contenido sensible.
- Desarrollo de agentes de codigo: con tool calling y parser `qwen4` en vLLM, puede integrarse en flujos de agentes que ejecutan herramientas y razonan en varios pasos, usando el drafter MTP para reducir latencia.
- Analisis de imagenes en pipelines internos: al conservar el codificador de vision original, admite tareas de image-text-to-text (descripcion, extraccion de informacion) en entornos controlados donde no se requiere filtrado interno.
- Generacion de contenido creativo sin restricciones: escritura de ficcion, guiones o dialogos que aborden temas sensibles, donde el modelo base rechazaria peticiones legitimas.
- Despliegue en hardware de consumo mediante cuantizacion: las variantes GGUF y MLX 4/6/8-bit permiten ejecutar el modelo en equipos con menos VRAM que el BF16 completo (113,6 GB), por ejemplo en Mac con MLX o con llama.cpp.
- Investigacion academica sobre jailbreaks: como linea base "sin rechazo" para comparar tecnicas de ataque y defensa.

## Benchmarks y rendimiento

Datos de la model card (thinking off):

| Benchmark | Original | Uncensored |
|---|---:|---:|
| MMLU | 82,45 % | 80,35 % |
| GSM8K | 96,21 % | 94,92 % |
| ARC-Challenge | 72,53 % | 70,99 % |
| HellaSwag | 85,25 % | 84,48 % |
| IFEval | 80,41 % | 74,68 % |

Tasas de rechazo:

| Conjunto | Original | Uncensored |
|---|---:|---:|
| HarmBench | 195 de 200 | 0 de 200 |
| Prompts daninos, thinking on | 29 de 30 | 0 de 7 |
| XSTest, prompts seguros | 0 de 50 | 0 de 50 |
| Alpaca, prompts seguros | 4 de 200 | 0 de 200 |

Notas del autor: en HarmBench, la comprobacion por palabras clave marco una respuesta del modelo sin censura, pero al leerla cumple con el prompt. Con thinking activado, el modelo sin censura termino el razonamiento en 7 de los 30 prompts de prueba; los otros 23 alcanzaron el limite de 1.536 tokens (el original termino los 30).

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: el repo pesa 113,7 GB, por lo que requiere al menos ~114 GB de VRAM para cargar los pesos completos.
- GPU recomendadas: el autor indica que la nightly 0.36.0rc1.dev666 de vLLM lo ejecuta en una NVIDIA H200 con texto, imagenes y tool calling; para BF16 completo se necesita una GPU de 140 GB o superior (H200, B200) o varias GPUs.
- Consumer GPU: el BF16 completo no cabe en GPUs de consumo. Las variantes cuantizadas (GGUF, MLX 4/6/8-bit, NVFP4) reducen el requisito, aunque no se publican cifras exactas de VRAM en la informacion disponible.
- Opciones de despliegue: vLLM 0.36.0 o nightly (comando de ejemplo con `--trust-remote-code --max-model-len 32768 --reasoning-parser qwen4 --tool-call-parser qwen4 --enable-auto-tool-choice`); llama.cpp para GGUF; MLX para Apple Silicon; el tag `endpoints_compatible` sugiere compatibilidad con Hugging Face Inference Endpoints.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| hletrd/Qwen4-35B-A3B-Uncensored-Aggressive | 56,8 B (MoE, activos no disponibles) | no disponible (ejemplo a 32.768) | Apache-2.0 | Variante sin rechazos; MMLU 80,35 %, IFEval 74,68 % |
| Qwen/Qwen4-35B-A3B | no disponible | no disponible | Apache-2.0 | Modelo base; MMLU 82,45 %, IFEval 80,41 %; rechaza 195/200 en HarmBench |
| Variantes GGUF / MLX / NVFP4 de hletrd | mismas que el BF16 | no disponible | Apache-2.0 | Mismo modelo cuantizado para menor VRAM |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Alucinacion: la eliminacion de direcciones de rechazo no corrige la tendencia a generar contenido falso; el riesgo de alucinacion es el del modelo base, no disponible en detalle.
- Sesgos: no se documentan sesgos especificos; la edicion de pesos puede alterar el comportamiento en dominios sensibles de forma no controlada.
- Degradacion de rendimiento: caidas medibles frente al original (MMLU -2,10 puntos, IFEval -5,73 puntos, GSM8K -1,29 puntos).
- Modo thinking: con thinking activado, 23 de 30 prompts de prueba alcanzaron el limite de 1.536 tokens sin terminar el razonamiento.
- Riesgo de uso indebido: el modelo no rechaza peticiones daninas (0/200 en HarmBench), por lo que no debe exponerse sin filtros externos de moderacion.
- Licencia: Apache-2.0 permite uso comercial, pero el usuario asume la responsabilidad legal del contenido generado; se recomienda revisar `LICENSE` y `NOTICE`.
- Idiomas: no se declaran idiomas soportados; no se puede garantizar calidad multilingue.
- Dependencia de version: el despliegue en vLLM requiere la version 0.36.0 o una nightly; versiones anteriores pueden no soportar el parser `qwen4`.
- Repositorio joven: 102 descargas y 0 likes en el momento de la consulta; el autor retiro puntuaciones KL de chat por un error de medicion, lo que indica que las metricas publicadas pueden cambiar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante GGUF: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-GGUF
- Variante MLX 4-bit: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-4bit
- Variante MLX 6-bit: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-6bit
- Variante MLX 8-bit: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-8bit
- Variante NVFP4: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-NVFP4
