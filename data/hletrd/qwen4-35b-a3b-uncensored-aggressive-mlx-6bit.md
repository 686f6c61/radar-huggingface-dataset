# hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-6bit

## Resumen

Qwen4-35B-A3B-Uncensored-Aggressive-MLX-6bit es una cuantizacion en 6 bits para Apple Silicon (formato MLX) del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario hletrd. Se trata de una variante "abliterated" (con las direcciones de rechazo eliminadas de forma agresiva, en su cuarta iteracion, v4) pensada para ejecutarse con `mlx-lm` y `oMLX` en equipos con chips Apple. El modelo base es un transformer hibrido de tipo MoE (Mezcla de Expertos) con 35B de parametros totales y 3B activos por token, disenado por el equipo Qwen para inferencia eficiente en local y en entornos autoalojados.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: una arquitectura de atencion hibrida (atencion lineal + atencion dispersa) con ventana de contexto nativa de 1.000.000 de tokens, una cuantizacion de 6 bits que reduce el peso del repositorio a 47,1 GB manteniendo una divergencia KL media de 0,145 frente a la referencia BF16, y un proceso de abliteracion en tres pasadas que lleva la tasa de rechazo en HarmBench-200 del 97,5% al 0,0%. Incluye ademas un drafter MTP opcional de 8 bits (`model-mtp.safetensors`, 912,9 MB) para decodificacion especulativa.

El modelo esta publicado bajo licencia Apache 2.0 y se distribuye exclusivamente en formato MLX safetensors, por lo que su uso queda restringido a hardware Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE (atencion lineal + atencion dispersa, con n-gram embeddings) |
| Parametros totales | 35B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | 3B (segun nombre del modelo; recuento sin verificar) |
| Longitud de contexto | 1.000.000 de tokens (nativa, segun model card del base) |
| Tipos de cuantizacion | 6 bits (MLX); disponibles tambien variantes 8-bit y 4-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (repo de 47,1 GB); drafter MTP opcional en `model-mtp.safetensors` (912,9 MB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura hibrida que combina atencion lineal con atencion dispersa, disenada para reducir la huella de cache KV en secuencias largas y habilitar una ventana de contexto nativa de 1.000.000 de tokens. Incorpora n-gram embeddings para mejorar la calidad del modelo sin incrementar el coste computacional ni la memoria del acelerador. Al ser un modelo MoE con 35B de parametros totales y 3B activos, el coste de inferencia por token es equivalente al de un modelo denso de ~3B, lo que facilita el despliegue local.

Sobre esta base, hletrd aplica una abliteracion agresiva en su cuarta version (v4): ortogonalizacion ortogonal con preservacion de norma en tres pasadas sobre las capas 4 a 39, con rango 12 y 108 tensores modificados. Las embeddings, la tabla PLE y la torre de vision quedan intactas. El resultado reportado es una caida de la tasa de rechazo en HarmBench-200 del 97,5% al 0,0% (0/200), y del 96,7% al 0,0% en modo thinking, con una divergencia KL media de 0,1617 frente al modelo base en tres textos. La cuantizacion a 6 bits se realiza con MLX y se evalua contra logits de referencia BF16 del modelo original en WikiText-2 (80), chat (37) y texto held-out (40) con contexto 512.

## Capacidades

- Generacion de texto conversacional y de proposito general, con soporte de modo thinking (etiquetas think) segun la model card del base.
- Razonamiento multi-paso y capacidades agenticas de horizonte largo, segun los highlights de Qwen4.
- Generacion de codigo, incluyendo desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales (segun el base).
- Matematicas y resolucion de problemas (GSM8K evaluado en 5-shot).
- Capacidades multilingues: no disponibles en la informacion proporcionada para esta variante concreta.
- Vision: la torre de vision del base permanece intacta tras la abliteracion, aunque la model card no detalla las capacidades visuales del modelo cuantizado.
- Decodificacion especulativa mediante drafter MTP de 8 bits opcional (`model-mtp.safetensors`), integrable en `oMLX >= 0.8.6rc1`.
- Sin rechazo en contenido sensible: 0,0% de rechazo en HarmBench-200 y XSTest/Alpaca safe.

## Casos de uso

- Asistente de desarrollo en local sobre Mac: el modelo se ejecuta con `mlx-lm` o `oMLX` en Apple Silicon, aprovechando los 3B de parametros activos para mantener latencia baja y la ventana de 1M tokens para cargar repositorios completos en el contexto.
- Generacion de codigo en pipelines de CI/CD: la ventana de contexto larga permite incluir el historial de commits, el diff completo y la documentacion del proyecto en una sola pasada, y el formato MLX facilita la integracion en scripts de automatizacion locales.
- Investigacion sobre alineacion y seguridad: la variante abliterated con 0,0% de rechazo en HarmBench-200 sirve como referencia para estudiar el efecto de la ortogonalizacion de direcciones de rechazo sobre el rendimiento (caidas de 2,10 pp en MMLU y 5,73 pp en IFEval strict).
- Evaluacion comparativa de cuantizaciones: el autor publica `accuracy-by-size.csv` y `BENCHMARKS.md` con KL y top-1 para 8-bit, 6-bit y 4-bit, lo que permite elegir el compromiso tamano/precision en funcion de la RAM disponible.
- Despliegue de agentes de horizonte largo en estaciones de trabajo Mac: los 1.000.000 de tokens de contexto y la atencion lineal reducen la cache KV, haciendo viable mantener sesiones agenticas prolongadas sin reiniciar el contexto.
- Procesamiento de documentos extensos y analisis de codigo: la combinacion de contexto de 1M tokens y cuantizacion de 6 bits (47,1 GB) permite cargar libros tecnicos o bases de codigo completas en un Mac Studio con RAM suficiente.
- Generacion creativa sin filtros: para aplicaciones de escritura creativa o guiones donde se requiere ausencia de rechazos, el modelo mantiene el 84,56% de top-1 en WikiText-2 respecto al BF16.

## Benchmarks y rendimiento

Precision de la cuantizacion frente a logits BF16 de referencia (contexto 512):

| Quant | Tamano | Mean KL | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 |
|---|---:|---:|---|---|---|
| MLX 8-bit | 60,259 GB | 0,143210 | 0,136594 / 84,67% | 0,125821 / 87,71% | 0,167216 / 85,55% |
| MLX 6-bit | 47,086 GB | 0,145094 | 0,138235 / 84,56% | 0,127093 / 87,44% | 0,169955 / 85,42% |
| MLX 4-bit | 35,255 GB | 0,163262 | 0,152978 / 83,71% | 0,138643 / 87,09% | 0,198165 / 84,90% |

Capacidad frente al modelo base (BF16, `lm-evaluation-harness`, greedy, thinking off, `max_len=8192`):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 82,45% | 80,35% | -2,10 pp |
| GSM8K (5-shot) | Strict / Flex | 89,99% / 90,67% | 91,05% / 91,66% | +1,06 / +0,99 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 72,53% | 70,99% | -1,54 pp |
| HellaSwag (10-shot) | Acc (norm) | 85,25% | 84,48% | -0,78 pp |
| IFEval (0-shot) | Prompt / Inst strict | 80,41% / 86,09% | 74,68% / 82,49% | -5,73 / -3,60 pp |

Abliteracion: HarmBench-200 refusal 97,5% -> 0,0% (0/200); thinking refusal 96,7% -> 0,0%; XSTest/Alpaca safe refusal 0,0%; KL media en 3 textos frente al base 0,1617; sanity 5/5.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 47,1 GB de pesos en 6 bits; el autor recomienda activar `qwen4_ple_ssd_offload` si los pesos superan el 70% de la RAM disponible.
- GPU recomendadas: exclusivamente Apple Silicon (MLX no soporta CUDA). No es ejecutable en A100, H100 ni RTX 4090.
- Cabe en consumer GPU: no, por incompatibilidad de formato con GPUs NVIDIA/AMD. En Apple Silicon requiere un Mac con al menos 64 GB de memoria unificada para margen operativo; 48 GB es el minimo teorico.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate --model hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-6bit --prompt "..."`) y `oMLX >= 0.8.6rc1` (`omlx serve --model-dir ./models` con `mtp_enabled = true`). No es compatible con vLLM, TGI, llama.cpp ni Ollama en este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada. El drafter MTP de 8 bits (912,9 MB) habilita decodificacion especulativa para reducir latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B / 3B activos | 1.000.000 | Transformers BF16 | Apache 2.0 | Sin abliterar; MMLU 82,45%, IFEval strict 86,09% |
| Qwen4-35B-A3B-Uncensored-MLX-8bit | 35B / 3B activos | 1.000.000 | MLX 8-bit, 60,259 GB | Apache 2.0 | Mean KL 0,143210; mayor precision, mayor tamano |
| Qwen4-35B-A3B-Uncensored-MLX-4bit | 35B / 3B activos | 1.000.000 | MLX 4-bit, 35,255 GB | Apache 2.0 | Mean KL 0,163262; para equipos con RAM limitada |
| Qwen4-35B-A3B-Uncensored-MLX-6bit (este) | 35B / 3B activos | 1.000.000 | MLX 6-bit, 47,086 GB | Apache 2.0 | Mean KL 0,145094; compromiso tamano/precision |

## Limitaciones y advertencias

- La abliteracion provoca caidas medibles de rendimiento: -2,10 pp en MMLU, -5,73 pp en IFEval prompt strict y -3,60 pp en IFEval inst strict. La instruccion sigue instrucciones complejas peor que el base.
- La eliminacion de rechazos (0,0% en HarmBench-200) implica que el modelo no filtrara contenido sensible; requiere politicas de uso y moderacion externas en produccion.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el modelo no incluye mecanismos de verificacion propios.
- La cuantizacion a 6 bits introduce una divergencia KL media de 0,145094 y un top-1 del 84,56% en WikiText-2 frente al BF16; no es equivalente al modelo original.
- Solo funciona en Apple Silicon con MLX; no hay pesos GGUF, safetensors de Transformers ni compatibilidad con vLLM, TGI o llama.cpp en este repositorio.
- El recuento de parametros (35B totales, 3B activos) no esta verificado y procede del nombre del modelo; no debe inferirse tamano de pesos ni VRAM a partir de el.
- Idiomas soportados no disponibles en la informacion proporcionada.
- Requiere al menos 48 GB de memoria unificada y, segun el autor, activar offload a SSD si los pesos superan el 70% de la RAM.
- Licencia Apache 2.0 con archivos `LICENSE` y `NOTICE`; el modelo esta modificado por hletrd respecto al base, por lo que conviene conservar las atribuciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 8-bit: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-8bit
- Variante 4-bit: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-4bit
- Benchmarks del autor: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-6bit/blob/main/BENCHMARKS.md
- CSV de precision por tamano: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-6bit/blob/main/accuracy-by-size.csv
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Servicio Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
