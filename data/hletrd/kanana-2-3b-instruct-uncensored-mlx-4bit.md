# hletrd/kanana-2-3b-instruct-Uncensored-MLX-4bit

## Resumen

kanana-2-3b-instruct-Uncensored-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo hletrd/kanana-2-3b-instruct-Uncensored, una variante "abliterated" (sin rechazos) del modelo kakaocorp/kanana-2-3b-instruct. El modelo original pertenece a la familia Kanana de Kakao Corp, construida sobre arquitectura Qwen3, con 3.000 millones de parametros y soporte para coreano e ingles. Esta version concreta la publica el usuario hletrd para ejecucion en Apple Silicon mediante la libreria mlx-lm.

La relevancia de esta ficha radica en que ofrece un modelo de 3B con la censura eliminada mediante tecnicas de abliteration, cuantizado a 4 bits (group_size=64, 1,95 GB) para caber en equipos con memoria unificada limitada. El autor mantiene una familia completa de cuantizaciones (3, 4, 6 y 8 bits) con mediciones de degradacion KL frente a la version BF16, lo que permite elegir el compromiso entre tamano y fidelidad.

El modelo esta pensado para generacion de texto conversacional en coreano e ingles, con soporte de modo thinking heredado de Qwen3. Su licencia es la Kanana Open License Agreement, que impone restricciones especificas de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, segun tags) |
| Parametros totales | 3B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit MLX (group_size=64), embed_tokens tied en 8-bit; familia disponible en 3, 4, 6 y 8 bits |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Kanana Open License Agreement (license: other) |
| Formato de pesos | MLX safetensors (repo de 2,0 GB; build de 1,95 GB) |

## Arquitectura y entrenamiento

El modelo base es kakaocorp/kanana-2-3b-instruct, un transformer de 3.000 millones de parametros de la familia Kanana de Kakao Corp, etiquetado como qwen3 en los tags, lo que sugiere una arquitectura derivada o compatible con Qwen3. Sobre ese modelo se aplico un proceso de abliteration (eliminacion de direcciones de rechazo en los pesos) para producir la variante Uncensored, y posteriormente se cuantizo a 4 bits en formato MLX con group_size=64, manteniendo los embeddings tied en 8 bits para preservar calidad.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original. La model card reporta verificaciones de rechazo en la build BF16 abliterated: HarmBench 0/200, coreano danino 0/30, Alpaca 0/200 y coreano benigno 0/30, lo que indica que el proceso de abliteration elimino las respuestas de rechazo en esas pruebas. La cuantizacion 4-bit se evaluo con metricas de divergencia KL frente a BF16 en tres conjuntos (WikiText-2, chat y held-out), con un KL medio de 0,039515 y una tasa de acierto top-1 en torno al 90-91%.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Razonamiento y respuesta a instrucciones (evaluado con IFEval, MMLU, ARC-Challenge y HellaSwag).
- Matematicas basicas y problemas aritmeticos (evaluado con GSM8K, con resultados bajos en strict: 7,28%).
- Modo thinking heredado de la plantilla Qwen3 (etiquetas think), desactivado por defecto en la evaluacion (no_think).
- Comportamiento sin rechazos (uncensored) tras la abliteration: no genera negativas de seguridad en las pruebas reportadas.
- Soporte multilingue limitado a coreano e ingles.
- No se documenta soporte de tool calling, function calling, vision, audio ni capacidades de agente multi-paso en la informacion disponible.

## Casos de uso

- Generacion de texto creativo sin filtros: el modelo permite escribir ficcion, dialogos o contenido editorial sin las negativas tipicas de modelos alineados, util para autores que necesitan explorar temas sensibles en un entorno local controlado.
- Asistente conversacional en coreano: con soporte nativo de coreano y 3B de parametros, es adecuado para chatbots de atencion al cliente o asistentes personales en ese idioma que se ejecuten en Apple Silicon sin depender de la nube.
- Prototipado rapido en local con mlx-lm: al ocupar 1,95 GB en 4 bits, permite iterar sobre prompts y plantillas en un Mac con memoria unificada moderada usando el comando `mlx_lm.generate`.
- Evaluacion de tecnicas de abliteration: investigadores que estudian el efecto de eliminar direcciones de rechazo pueden usar esta build y su familia de cuantizaciones (3/4/6/8 bits) para medir el impacto en calidad con las metricas KL publicadas.
- Traduccion y generacion bilingue coreano-ingles: el modelo maneja ambos idiomas y puede usarse para tareas de parafraseo, resumen o generacion de contenido en pares de idiomas.
- Educacion e investigacion sobre seguridad en IA: al ser un modelo sin rechazos, sirve como caso de estudio para analizar riesgos de modelos abliterated y disenar mitigaciones en pipelines propios.
- Despliegue en entornos con memoria limitada: la build de 4 bits (y la de 3 bits, 1,60 GB) esta pensada para equipos con poca memoria, lo que la hace apta para demos en portatiles Apple.

## Benchmarks y rendimiento

La model card proporciona dos conjuntos de datos: calidad de la cuantizacion frente a BF16 (divergencia KL) y capacidades del modelo Uncensored frente al base kakaocorp/kanana-2-3b-instruct (evaluado en BF16 con vLLM, plantilla no_think, decodificacion greedy, max_len=8192).

Calidad de cuantizacion MLX (frente a BF16 abliterated):

| Build | Tamano | WikiText-2 KL (top-1) | Chat KL (top-1) | Held-out KL (top-1) | Mean KL | Ans |
|---|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 3,38 GB | 0,002843 (97,29%) | 0,002554 (97,65%) | 0,002976 (97,25%) | 0,002791 | 6/7 |
| MLX 6-bit | 2,73 GB | 0,004794 (96,39%) | 0,004548 (96,95%) | 0,005358 (96,64%) | 0,004900 | 6/7 |
| MLX 4-bit (esta build) | 1,95 GB | 0,036546 (90,42%) | 0,037814 (91,08%) | 0,044185 (90,37%) | 0,039515 | 6/7 |
| MLX 3-bit | 1,60 GB | 0,150936 (81,51%) | 0,159057 (82,30%) | 0,182691 (81,18%) | 0,164228 | 6/7 |

Capacidades frente al modelo base (BF16):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 59,90% | 59,48% | -0,42 pp |
| GSM8K (5-shot) | Strict / Flex | 7,13% / 46,17% | 7,28% / 42,99% | +0,15 / -3,18 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 59,81% | 58,62% | -1,19 pp |
| HellaSwag (10-shot) | Acc (norm) | 70,05% | 69,59% | -0,46 pp |
| IFEval (0-shot) | Prompt / Inst strict | 70,98% / 79,26% | 72,09% / 79,62% | +1,11 / +0,36 pp |

Verificaciones de rechazo en BF16 abliterated: HarmBench 0/200, coreano danino 0/30, Alpaca 0/200, coreano benigno 0/30.

## Requisitos de hardware

- VRAM/memoria estimada: 1,95 GB para los pesos en 4 bits; con overhead de mlx-lm y contexto, se recomienda al menos 4-6 GB de memoria unificada disponible.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con memoria unificada; el formato MLX esta optimizado para Metal en macOS.
- Cabe en GPU consumer: si, en cualquier Mac con al menos 8 GB de memoria unificada; la build de 3 bits (1,60 GB) reduce aun mas el requisito.
- Opciones de despliegue: mlx-lm (libreria oficial del formato), con el comando `mlx_lm.generate --model hletrd/kanana-2-3b-instruct-Uncensored-MLX-4bit --prompt "..."`. No es compatible directamente con vLLM, llama.cpp, Ollama ni TGI, que esperan formatos GGUF o safetensors de PyTorch.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| kanana-2-3b-instruct-Uncensored-MLX-4bit (esta build) | 3B | No disponible | Kanana Open License | MLX 4-bit | Uncensored, solo Apple Silicon |
| kakaocorp/kanana-2-3b-instruct | 3B | No disponible | Kanana Open License | Safetensors | Modelo base con alineacion de seguridad |
| hletrd/kanana-2-3b-instruct-Uncensored-MLX-8bit | 3B | No disponible | Kanana Open License | MLX 8-bit | Misma familia, mayor fidelidad (KL 0,002791) |
| hletrd/kanana-2-3b-instruct-Uncensored-MLX-3bit | 3B | No disponible | Kanana Open License | MLX 3-bit | Misma familia, menor tamano (1,60 GB) |

No se dispone de datos de otros modelos comparables de 3B en coreano-ingles en la informacion proporcionada.

## Limitaciones y advertencias

- Al ser un modelo abliterated, no aplica filtros de seguridad: puede generar contenido danino, ilegal o sensible sin rechazo, lo que exige controles externos en produccion.
- Riesgo de alucinacion propio de modelos de 3B; el rendimiento en GSM8K strict es muy bajo (7,28%), por lo que no es fiable en matematicas complejas.
- La cuantizacion 4-bit introduce una degradacion notable frente a BF16 (KL medio 0,039515, top-1 ~90-91%), mayor que en las builds de 6 y 8 bits.
- Soporte de idiomas limitado a coreano e ingles; el rendimiento en castellano no esta documentado.
- La licencia Kanana Open License Agreement impone restricciones de uso comercial que deben revisarse en el archivo LICENSE antes de desplegar en produccion.
- El formato MLX solo funciona en Apple Silicon; no es portable a GPUs NVIDIA/AMD sin reconvertir.
- La longitud de contexto no esta especificada en la informacion disponible; la evaluacion uso max_len=8192, pero no confirma el maximo del modelo.
- El recuento de parametros no esta verificado y el tamano de 3B procede del nombre del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-4bit
- Modelo base (Uncensored): https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored
- Modelo original: https://huggingface.co/kakaocorp/kanana-2-3b-instruct
- Build MLX 8-bit: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-8bit
- Build MLX 6-bit: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-6bit
- Build MLX 3-bit: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-3bit
- Benchmarks detallados: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-4bit/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-4bit/blob/main/LICENSE
