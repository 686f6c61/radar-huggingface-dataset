# brijksharma/Qwen4-35B-A3B-Coding-REAP50-GGUF

## Resumen

Qwen4-35B-A3B-Coding-REAP50-GGUF es una especialización en código del modelo MoE Qwen4-35B-A3B de Qwen, publicada por el usuario brijksharma en Hugging Face. El autor aplica una poda estructurada del 50 % de los expertos enrutados por capa (de 256 a 128) mediante la métrica de saliencia REAP de Cerebras (`gate_weight × ||expert_output||_2`), calculada sobre 24.576 trayectorias deduplicadas de código y tareas agénticas de ingeniería de software. No hay ajuste fino posterior: la poda es puramente selectiva.

El resultado es un modelo de texto con un backbone en GPU de 18,92B parámetros (frente a los 35,0B del original), manteniendo 8 expertos enrutados y 1 compartido activos por token, lo que supone aproximadamente 3B parámetros activos por paso. Se eliminan además los 333 tensores de visión y los 31 tensores de MTP, de modo que el modelo queda restringido a modalidad texto.

La relevancia práctica está en el ahorro de memoria: al podar la mitad de los expertos, el modelo cabe en GPUs de 16 GB con cuantización Q5_K_M (13,09 GiB de VRAM con 16K de contexto) y permite alcanzar 1M de tokens de contexto en una GPU de 24 GB con KV en q4_0 (21,99 GiB). El repositorio incluye cuatro cuantizaciones GGUF (Q4_K_M, Q5_K_M, Q6_K y Q8_0) listas para llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con poda estructurada de expertos (REAP, 128 expertos enrutados por capa) |
| Parametros totales | 39.401.452.672 almacenados (18,92B de backbone en GPU + 20,48B de tabla PLE/Engram) |
| Parametros activos | No disponible como cifra exacta; la model card indica 8 expertos enrutados + 1 compartido, aproximadamente 3B por token |
| Longitud de contexto | Hasta 1.048.576 tokens (1M) verificado en GPU de 24 GB con Q5_K_M y KV q4_0 |
| Tipos de cuantizacion | GGUF: Q4_K_M, Q5_K_M, Q6_K y Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, una arquitectura MoE con 256 expertos enrutados por capa. La poda REAP reduce ese número a 128 expertos por capa (un 50 % menos) aplicando una métrica de saliencia calculada como el producto del peso de la compuerta por la norma L2 de la salida del experto. Según la model card, la saliencia se perfiló sobre 24.576 trayectorias deduplicadas de código y de flujos agénticos de ingeniería de software, con una convergencia del Top-50 % del 99,81 % y una correlación de Spearman de 0,99986, y sin contaminación de benchmarks.

No se realizó ajuste fino tras la poda: el proceso es una selección de expertos y recorte de tensores no textuales (333 tensores de visión y 31 de MTP), lo que deja el modelo en modalidad texto. La cuantización se hizo directamente desde los pesos BF16 originales, evitando pérdida por doble cuantización. La model card menciona también una tabla PLE/Engram de n-gramas de 20,48B de parámetros que se almacena en disco pero puede mantenerse fuera de la VRAM con `-ot per_layer_token_embd=CPU --load-mode mmap --lazy-mode on` en llama.cpp.

## Capacidades

- Generación de código en múltiples lenguajes, evaluada con HumanEval, HumanEval+ y MBPP/MBPP+ en modo greedy sin thinking.
- Razonamiento agéntico de varios pasos para tareas de ingeniería de software (SWE), según los datos de perfilado usados por el autor.
- Conversación multi-turno (etiqueta `conversational` en el repositorio).
- Contexto largo de hasta 1M de tokens en configuraciones concretas de memoria.
- Compatibilidad con endpoints de Hugging Face (etiqueta `endpoints_compatible`).
- Ejecución en llama.cpp mediante archivos GGUF.
- Capacidad multimodal: no disponible, los tensores de visión fueron eliminados.
- Tool calling / function calling: no disponible en la información proporcionada.
- Idiomas distintos del inglés: no disponible.

## Casos de uso

- Asistente de código en estación de trabajo con GPU de 16 GB: cargando Q5_K_M con la tabla PLE en CPU (13,09 GiB de VRAM con 16K de contexto), el modelo ofrece una tasa de acierto del 87,8 % en HumanEval y 84,8 % en HumanEval+ a 67 tokens por segundo, adecuado para autocompletado y generación de funciones en un IDE local.
- Revisión y refactorización de repositorios grandes: con 1M de tokens de contexto en una GPU de 24 GB (Q5_K_M con KV q4_0, 21,99 GiB), el modelo puede procesar un repositorio completo o un diff extenso en una sola pasada.
- Pipelines de generación de tests y parches en integración continua: el modelo se sirve en llama.cpp sobre una GPU L4 de 24 GB, con cuantización Q8_0 y 16K de contexto (19,06 GiB), para ejecutar tareas repetitivas de codificación en lotes sin depender de APIs externas.
- Despliegue en servidores con GPUs de 12 a 16 GB: con Q4_K_M (unos 11,3 GiB de VRAM con PLE fuera de GPU) funciona en tarjetas como la RTX 4080 o T4 de 16 GB, cubriendo tareas de completado y explicación de código.
- Entorno de investigación de poda de MoE: el repositorio incluye el dataset de saliencias (40×256) y el código en GitHub, útiles para reproducir o comparar metodologías de poda sobre Qwen4 sin ajuste fino.
- Generación de documentación técnica a partir de código: la ventana de 128K con Q5_K_M (14,71 GiB en GPU de 24 GB) permite procesar módulos completos y producir resúmenes o guías sin segmentar el código.
- Asistencia conversacional de código con contexto persistente: la etiqueta `conversational` y el soporte de contexto largo permiten mantener sesiones multi-turno prolongadas en herramientas como Open WebUI o similar a través de llama.cpp.

## Benchmarks y rendimiento

| Modelo | Cuantizacion | Expertos | VRAM (16K) | tok/s | HumanEval | HumanEval+ | MBPP | MBPP+ |
|---|---|---|---|---|---|---|---|---|
| Qwen4-PQEP50 (Q5_K_M, poda en 2 pasos) | Q5_K_M | 128 (-50%) | 13,09 GiB | 53,6 | 90,2 % | 85,4 % | 84,9 % | 72,0 % |
| Qwen4-REAP50 (este modelo) | Q5_K_M | 128 (-50%) | 13,09 GiB | 67,0 | 87,8 % | 84,8 % | 83,9 % | 70,6 % |
| Qwen4 sin podar | UD-IQ2_XS (2-bit) | 256 (0%) | 12,13 GiB | 52,9 | 92,7 % | 88,4 % | 85,2 % | 67,7 % |
| Qwen4-REAP25 | Q5_K_M | 192 (-25%) | No disponible en el fragmento | No disponible | 92,1 % | No disponible | No disponible | 73,5 % |

Datos medidos en NVIDIA L4 de 24 GB, contexto de 16K, decodificación greedy con temperatura 0,0 y modo no thinking, según la model card. En memoria por contexto, el modelo escala a 14,71 GiB con 128K (KV q8_0), 16,58 GiB con 256K, 20,46 GiB con 512K y 21,99 GiB con 1M (KV q4_0), todo con Q5_K_M y PLE fuera de GPU. El modelo sin podar en UD-Q3_K_XL no cabe a partir de 512K y el UD-Q4_K_M no cabe ya con 128K.

## Requisitos de hardware

- VRAM estimada (con PLE en CPU, Q5_K_M): 13,09 GiB con 16K de contexto, 14,71 GiB con 128K, 16,58 GiB con 256K, 20,46 GiB con 512K y 21,99 GiB con 1M.
- VRAM estimada con Q4_K_M: unos 11,3 GiB en configuración base.
- VRAM estimada con Q6_K: unos 14,8 GiB.
- VRAM estimada con Q8_0: 19,06 GiB con 16K y 20,68 GiB con 128K.
- GPU recomendadas: NVIDIA L4 (23,03 GiB), RTX 4090 de 24 GB para cuantizaciones Q5_K_M y Q8_0; tarjetas de 16 GB (RTX 4080, T4) para Q4_K_M y Q5_K_M con contexto ≤ 128K; GPUs de 32 GB o más para Q8_0 con contextos amplios.
- ¿Cabe en consumer GPU? Sí: Q4_K_M y Q5_K_M caben en 16 GB; Q8_0 y contextos de 1M caben en 24 GB.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), con la opción de mantener la tabla PLE en CPU; compatible con endpoints de Hugging Face. También es aplicable cualquier runtime que cargue GGUF, como Ollama o servidores basados en llama.cpp; no hay archivos safetensors publicados.
- Rendimiento observado: 67 tokens/s con Q5_K_M y 16K de contexto en NVIDIA L4; 53,6 tokens/s con PQEP50 en el mismo hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Poda | Resultados HumanEval / MBPP+ |
|---|---|---|---|---|---|
| Este modelo (REAP50, Q5_K_M) | 18,92B en GPU + 20,48B PLE | Hasta 1M | Apache 2.0 | 50 % (1 paso) | 87,8 % / 70,6 % |
| Qwen4-35B-A3B-Coding-PQEP50-GGUF | 18,92B en GPU + 20,48B PLE | Hasta 1M | Apache 2.0 | 50 % en 2 pasos | 90,2 % / 72,0 % |
| Qwen4-35B-A3B-Coding-REAP40-GGUF | 22,20B en GPU + 20,48B PLE | No disponible | Apache 2.0 | 40 % | No disponible / 73,0 % |
| Qwen4-35B-A3B-Coding-REAP25-GGUF | 26,98B en GPU + 20,48B PLE | No disponible | Apache 2.0 | 25 % | 92,1 % / 73,5 % |
| Qwen4-35B-A3B sin podar (UD-IQ2_XS) | 35,0B en GPU | Hasta 1M | Apache 2.0 | 0 % | 92,7 % / 67,7 % |

## Limitaciones y advertencias

- Alucinación: no hay evaluación específica de alucinación publicada; el modelo es una especialización en código sin ajuste fino, por lo que su fiabilidad fuera de ese dominio no está verificada.
- Idiomas: no disponibles; el perfilado y las evaluaciones del autor se centran en inglés y código.
- Modalidad: únicamente texto; los tensores de visión y MTP han sido eliminados, por lo que no hay soporte multimodal.
- Descenso de calidad frente al modelo sin podar: HumanEval baja de 92,7 % a 87,8 % y HumanEval+ de 88,4 % a 84,8 % según las mediciones del autor, aunque MBPP+ mejora (67,7 % a 70,6 %). Hay que evaluar el impacto real en tareas concretas.
- La tabla PLE/Engram de 20,48B parámetros suma entre 14 y 23 GB de disco según la cuantización; el tamaño del repositorio es de 387,6 GB, por lo que el almacenamiento y el ancho de banda de disco son requisitos relevantes.
- El repositorio no incluye archivos safetensors y no se indica pipeline; los despliegues con vLLM o TGI no están directamente soportados por los artefactos publicados.
- No hay resultados de benchmarks en modo thinking, ni de tool calling, ni de tareas agénticas más allá de las trayectorias usadas para la poda.
- Licencia Apache 2.0: uso comercial permitido, sujeto a las condiciones del licenciamiento de Qwen4 y de las dependencias de runtime.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/brijksharma/Qwen4-35B-A3B-Coding-REAP50-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante PQEP50: https://huggingface.co/brijksharma/Qwen4-35B-A3B-Coding-PQEP50-GGUF
- Variante REAP40: https://huggingface.co/brijksharma/Qwen4-35B-A3B-Coding-REAP40-GGUF
- Variante REAP25: https://huggingface.co/brijksharma/Qwen4-35B-A3B-Coding-REAP25-GGUF
- Dataset de saliencias REAP: https://huggingface.co/datasets/brijksharma/Qwen4-35B-A3B-Coding-REAP-Saliency
- Código y cuadernos del autor: https://github.com/kishorsharma/qwen-coding-model
