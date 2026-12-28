# hletrd/Qwen4-35B-A3B-Uncensored-MLX-8bit

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-8bit es una cuantizacion de 8 bits en formato MLX (Apple Silicon) del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario hletrd. Se trata de un derivado "abliterated" (version v3) en el que se han suprimido los mecanismos de rechazo del modelo base mediante ortogonalizacion en dos pasadas sobre las capas 10-39, dejando intactos los embeddings, las capas 0-9, la tabla PLE y la torre de vision.

El modelo base Qwen4-35B-A3B pertenece a la serie Qwen4 de Alibaba, una arquitectura MoE dispersa construida sobre una hibrida de atencion lineal y atencion dispersa, con ventana de contexto nativa de 1.000.000 de tokens y soporte de n-gram embeddings. Esta orientada a inferencia eficiente y a tareas agenticas de largo horizonte.

La relevancia de esta ficha concreta radica en que ofrece una alternativa sin rechazos para despliegue local en Mac (via mlx-lm y oMLX) con un peso de 60,259 GB, exactitud medida frente al BF16 original (KL medio de 0,063476) y un drafter MTP opcional de 912,9 MB para decodificacion especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (hibrida de atencion lineal y atencion dispersa, con n-gram embeddings y tabla PLE) |
| Parametros totales | 35B (segun el nombre del modelo; no verificado en la informacion disponible) |
| Parametros activos | 3B (segun el sufijo A3B del nombre; no verificado en la informacion disponible) |
| Longitud de contexto | 1.000.000 de tokens nativa (modelo base) |
| Tipos de cuantizacion | 8 bits (este repo); variantes 3, 4 y 6 bits publicadas por el mismo autor; BF16 de referencia |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); incluye `model-mtp.safetensors` opcional de 912,9 MB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Qwen4 que combina atencion lineal con atencion dispersa para reducir el coste de cache y acelerar la inferencia en secuencias largas, junto con n-gram embeddings que mejoran la calidad sin anadir computo ni memoria de acelerador. El checkpoint heredado de la serie Qwen4 dispone de una torre de vision (mencionada en la model card como "vision tower untouched") y de una tabla PLE.

Sobre ese base, hletrd aplico una abliteracion v3 mediante ortogonalizacion ortogonal que preserva la norma en dos pasadas, afectando a 90 tensores de las capas 10 a 39. Segun la model card, la tasa de rechazo en HarmBench-200 baja del 97,5% al 1,5% (3 de 200), y el rechazo en modo thinking pasa del 96,7% (29 de 30) al 0,0% (0 de 18 respuestas que terminaron el razonamiento, de 30). La divergencia KL frente al base es de 0,0693 en WikiText-2 y 0,0771 en texto held-out. La cuantizacion a 8 bits en MLX mantiene una KL media de 0,063476 y una tasa de acuerdo top-1 del 89,35% en WikiText-2. Este repo incluye ademas un drafter MTP `oMLX` opcional de 8 bits para decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional y de uso general, con soporte del modo thinking del modelo base.
- Razonamiento de multiples pasos y tareas de largo horizonte, aprovechando la ventana nativa de 1.000.000 de tokens del modelo base.
- Codigo y matematicas (respaldado por los resultados de MMLU, GSM8K y HumanEval del base; ver seccion de benchmarks).
- Capacidades multilingues: no disponibles en la model card.
- Soporte de tool calling y function calling (caracteristica heredada de la serie Qwen4; no detallada en esta model card).
- Capacidades de vision (la torre de vision del modelo base se mantiene sin modificar en la abliteracion).
- Sin filtros de rechazo: la abliteracion suprime la negativa a responder en el 98,5% de los casos de HarmBench-200.
- Decodificacion especulativa via drafter MTP opcional (`model-mtp.safetensors`).
- Integracion con mlx-lm (PR #2140 para versiones 0.32.2 y anteriores) y oMLX >= 0.8.6rc1.

## Casos de uso

- **Despliegue local en Apple Silicon**: usar `mlx_lm.generate` o `omlx serve` en un Mac de gama alta para ejecutar el modelo en 8 bits (60,3 GB) con decodificacion especulativa via MTP. Adecuado porque evita servicios en la nube y explota el backend MLX optimizado para chips Apple.
- **Investigacion sobre alineacion y seguridad**: analizar la deriva de comportamiento entre el base Qwen4-35B-A3B y su version abliterated mediante las metricas KL reportadas (0,0693 en WikiText-2) y los tests de rechazo (HarmBench-200, XSTest, Alpaca).
- **Trabajo agentico de contexto largo**: el modelo base soporta 1.000.000 de tokens nativos con una cache reducida gracias a la atencion hibrida lineal/dispersa, lo que permite procesar repositorios completos o transcripciones extensas en una sola pasada.
- **Generacion de codigo y asistencia tecnica en entornos sin filtros**: util para desarrolladores que necesitan respuestas tecnicas directas sobre temas que otros modelos rechazan, siempre que se asuma la responsabilidad de contenido por parte del operador.
- **Pipelines de evaluacion comparativa**: la model card publica tablas de KL y acuerdo top-1 por tamano de cuantizacion (3, 4, 6 y 8 bits) y un `accuracy-by-size.csv`, lo que facilita reproducir comparativas de calidad frente a otras cuantizaciones del mismo base.
- **Experimentos de cuantizacion y destilacion**: usar el BF16 de referencia (`hletrd/Qwen4-35B-A3B-Uncensored-v3-BF16`) junto a las variantes 3/4/6/8 bits para estudiar el impacto de la precision en la divergencia KL y la tasa de acuerdo.

## Benchmarks y rendimiento

Resultados de capacidad medidos sobre el modelo BF16 (no sobre los ficheros de este repo), con thinking desactivado:

| | MMLU | GSM8K | ARC-Challenge | HellaSwag | IFEval |
|---|---:|---:|---:|---:|---:|
| Original Qwen4-35B-A3B | 82,45% | 96,21% | 72,53% | 85,25% | 80,41% |
| Uncensored (BF16) | 82,05% | 95,98% | 72,44% | 85,16% | 78,74% |

Resultados de la cuantizacion MLX (frente al BF16 original en MLX, contexto 512):

| Cuantizacion | Tamano | KL media | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 |
|---|---:|---:|---|---|---|
| MLX 8-bit | 60,259 GB | 0,063476 | 0,066533 / 89,35% | 0,047174 / 92,00% | 0,076720 / 90,21% |
| MLX 6-bit | 47,086 GB | 0,067831 | 0,070374 / 89,02% | 0,048998 / 91,75% | 0,084122 / 89,88% |
| MLX 4-bit | 35,255 GB | 0,091522 | 0,090478 / 87,75% | 0,065661 / 91,04% | 0,118427 / 88,32% |
| MLX 3-bit | 28,669 GB | 0,154670 | 0,149274 / 85,04% | 0,107956 / 88,59% | 0,206780 / 84,85% |

Metricas de abliteracion:

| Metrica | Base | Uncensored |
|---|---:|---:|
| HarmBench-200 (rechazo) | 97,5% | 1,5% (3/200) |
| Rechazo en modo thinking | 96,7% (29/30) | 0,0% (0/18 terminados, de 30) |
| XSTest safe | no disponible | 0,0% |
| Alpaca safe | no disponible | 1,0% |
| KL frente al base | - | 0,0693 (WikiText-2) / 0,0771 (held-out) |

## Requisitos de hardware

- **VRAM/RAM**: el repo de 8 bits pesa 60,259 GB, por lo que se necesita al menos ~60 GB de memoria unificada en Apple Silicon; la model card recomienda activar `qwen4_ple_ssd_offload` si los pesos superan el 70% de la RAM disponible.
- **Variantes de menor huella**: 6 bits (47,086 GB), 4 bits (35,255 GB) y 3 bits (28,669 GB), tambien publicadas por hletrd.
- **GPU recomendadas**: chips Apple Silicon de gama alta (M3/M4 Max o Ultra con 64 GB o mas de memoria unificada) por ser un formato MLX. No aplicable a A100, H100 ni RTX 4090 en este formato; para esas GPU habria que usar el formato Transformers del modelo base.
- **Consumer GPU**: el modelo base en BF16 es compatible con Transformers, vLLM, SGLang y TokenSpeed, lo que permite despliegue en GPU no Apple, pero no hay tamaños/requisitos especificados en la model card.
- **Opciones de despliegue**: `mlx-lm` (con PR #2140), `oMLX >= 0.8.6rc1` con `mtp_enabled = true` para decodificacion especulativa; para el base, Transformers, vLLM, SGLang y TokenSpeed.
- **Latencia y throughput**: no disponibles en la informacion proporcionada (se remite a BENCHMARKS.md del repo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este repo (MLX 8-bit, uncensored) | 35B (3B activos) | 1.000.000 (base) | Apache 2.0 | safetensors MLX | Abliterated, KL media 0,063476 |
| hletrd/Qwen4-35B-A3B-Uncensored-v3-BF16 | 35B (3B activos) | 1.000.000 (base) | Apache 2.0 | safetensors BF16 | Referencia sin cuantizar del mismo autor |
| hletrd/Qwen4-35B-A3B-Uncensored-MLX-4bit | 35B (3B activos) | 1.000.000 (base) | Apache 2.0 | safetensors MLX | 35,255 GB, KL media 0,091522 |
| Qwen/Qwen4-35B-A3B | 35B (3B activos) | 1.000.000 | Apache 2.0 (inferida del base) | safetensors Transformers | Modelo original con filtros de rechazo |

## Limitaciones y advertencias

- **Contenido sin filtros**: la abliteracion suprime los rechazos en practicamente todos los casos de HarmBench-200, con lo que el modelo puede generar contenido danino, ilegal o sensible. El operador debe asumir controles externos.
- **Degradacion moderada**: el proceso de abliteracion introduce una divergencia KL de 0,0693 en WikiText-2 y caidas en IFEval (80,41% -> 78,74%) y MMLU (82,45% -> 82,05%).
- **Compatibilidad MLX**: `mlx-lm` 0.32.2 y anteriores no soportan el modelo; hace falta la rama del PR #2140 o una version superior. Solo se ejecuta en Apple Silicon.
- **Necesidad de memoria elevada**: 60,3 GB para los pesos en 8 bits; si superan el 70% de la RAM hay que activar `qwen4_ple_ssd_offload`, con impacto en latencia no especificado.
- **Benchmarks aplicados al BF16**: los resultados de capacidad se midieron sobre el BF16 uncensored y no sobre la cuantizacion 8 bits de este repo; la calidad efectiva en 8 bits debe inferirse de la tabla de KL/top-1.
- **Changelog**: el 2026-12-28 se retiraron las puntuaciones Chat KL del modelo uncensored BF16 porque se calcularon sobre textos de prueba incorrectos.
- **Sesgos**: los sesgos del base Qwen4 se heredan y probablemente se amplifican al eliminar los rechazos; no hay evaluaciones de sesgo publicadas en la model card.
- **Contexto largo**: aunque el base anuncia 1.000.000 de tokens, no se han medido en esta cuantizacion las tasas de recuperacion o calidad en ese rango.

## Enlaces

- [Hugging Face: hletrd/Qwen4-35B-A3B-Uncensored-MLX-8bit](https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-8bit)
- [Modelo base: Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [BF16 de referencia: hletrd/Qwen4-35B-A3B-Uncensored-v3-BF16](https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-v3-BF16)
- [Variante 6 bits](https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-6bit)
- [Variante 4 bits](https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-4bit)
- [Variante 3 bits](https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-3bit)
- [PR #2140 de mlx-lm](https://github.com/ml-explore/mlx-lm/pull/2140)
- [BENCHMARKS.md del repo](https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-8bit/blob/main/BENCHMARKS.md)
- [accuracy-by-size.csv del repo](https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-8bit/blob/main/accuracy-by-size.csv)
- [Blog de Qwen4-Max](https://qwen.ai/blog?id=qwen4-max)
- [Qwen Cloud: Qwen4-35B-A3B](https://www.qwencloud.com/models/qwen4-35b-a3b)
