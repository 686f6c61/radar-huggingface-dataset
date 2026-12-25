# hletrd/Qwen4-35B-A3B-Uncensored-MLX-3bit

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-3bit es una cuantizacion en 3 bits para Apple Silicon (framework MLX) del modelo Qwen/Qwen4-35B-A3B, realizada por el usuario hletrd. Se trata de un modelo MoE (Mixture of Experts) de la familia Qwen4, con arquitectura hibrida de atencion lineal y atencion dispersa, disenada para inferencia eficiente en secuencias largas con una ventana de contexto nativa de 1.000.000 de tokens. La version aqui descrita aplica una "abliteracion" (v3) en las capas 10-39 que reduce drasticamente los rechazos del modelo, orientandola a casos de uso donde se requiere menor censura en las respuestas.

El modelo resuelve la necesidad de ejecutar un LLM de alta capacidad en hardware de consumo Apple Silicon con memoria limitada: el repositorio ocupa 28,7 GB, frente a los 60,3 GB de la variante MLX 8-bit o los pesos BF16 completos. Incluye un drafter MTP opcional en 8 bits (`model-mtp.safetensors`, 912,9 MB) para decodificacion especulativa con `oMLX >= 0.8.6rc1`.

Es relevante porque combina la arquitectura Qwen4 (atencion hibrida, contexto de 1M tokens, embeddings n-gram) con una cuantizacion agresiva de 3 bits pensada para equipos con RAM restringida, manteniendo un acuerdo top-1 del 85,04% en WikiText-2 respecto a la referencia BF16, a costa de una divergencia KL media de 0,1547.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE hibrida (atencion lineal + atencion dispersa), tipo `qwen4_moe` |
| Parametros totales | 35B (segou la nomenclatura 35B-A3B; recuento de parametros sin verificar) |
| Parametros activos | 3B (segun la nomenclatura 35B-A3B) |
| Longitud de contexto | 1.000.000 de tokens (nativa segun la model card de Qwen4) |
| Tipos de cuantizacion | 3-bit (MLX); existe amplia gama de cuantizaciones del mismo autor: 4-bit, 6-bit, 8-bit y BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); repo de 28,7 GB con `model-mtp.safetensors` opcional (912,9 MB, 8 bits) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura hibrida que combina atencion lineal y atencion dispersa, junto con embeddings n-gram, disenada para reducir la huella de cache y acelerar la inferencia en secuencias largas. Su naturaleza MoE (Mixture of Experts) permite activar solo una fraccion de los parametros por token (3B activos sobre 35B totales), lo que mejora la eficiencia computacional. La arquitectura soporta una ventana de contexto nativa de 1.000.000 de tokens. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso especifico de RLHF o DPO en el modelo base.

La abliteracion aplicada por hletrd (v3) utiliza una ortogonalizacion en dos pasadas que preserva normas sobre las capas 10-39 (90 tensores), dejando intactos los embeddings, las capas 0-9, la tabla PLE y el "vision tower". Los datos reportados indican que la tasa de rechazo en HarmBench-200 baja del 97,5% al 1,5% (3/200), y el rechazo en modo thinking del 96,7% al 0,0%, con una perturbacion media KL de 0,0641 respecto al modelo base. El drafter MTP incluido permite decodificacion especulativa en `oMLX >= 0.8.6rc1`.

## Capacidades

- Generacion de texto en modo conversacional y `text-generation`.
- Razonamiento extendido: la model card del base menciona modo thinking (con tasas de rechazo medidas en thinking del 96,7% al 0,0% tras la abliteracion).
- Capacidades de codigo y matematicas (se evaluan GSM8K con flex/strict y HumanEval no reportado en esta ficha).
- Soporte de tool calling / function calling (la arquitectura Qwen4 se asocia a capacidades agenticas de largo horizonte; la model card del base menciona "long-horizon agentic capabilities").
- Capacidades multilingues: no se dispone de lista de idiomas en la informacion proporcionada.
- Vision: la model card menciona un "vision tower" no afectado por la abliteracion, lo que implica soporte multimodal en el modelo base, aunque no se detalla en esta ficha.
- Contexto de 1M tokens nativo en el base; la cuantizacion aqui descrita mantiene la misma arquitectura.
- Modulo MTP opcional para decodificacion especulativa (`model-mtp.safetensors`).

## Casos de uso

- Atencion al cliente automatizada: conversaciones multi-turno con cientos de miles de tokens de contexto historico, aprovechando la ventana de 1M tokens del base.
- Despliegue local en Apple Silicon con RAM moderada: equipos con 32-48 GB unificados pueden ejecutar este 3-bit mientras que el 6-bit o 8-bit no caben; util para prototipos y uso personal.
- Procesamiento de documentos largos (contratos, expedientes, bases de conocimiento): cargar grandes corpus en una sola ventana sin chunking intensivo.
- Agentes autonomos de varios pasos en entornos de escritorio: la abliteracion reduce rechazos en tareas de red teaming, pruebas de seguridad o generacion de contenido que el modelo base bloquearia.
- Evaluacion de seguridad y red teaming interno: el modelo abliterated permite medir robustez y sesgos en escenarios controlados sin friccion innecesaria de politicas.
- Generacion de codigo asistida integrada en editores locales via `mlx-lm` o `oMLX` con MTP activado para menor latencia.
- Investigacion sobre cuantizacion y destilacion: la familia incluye curvas de KL y top-1 por cuantizacion, util para estudios comparativos de precision.

## Benchmarks y rendimiento

**Capacidad respecto al base (evaluado en BF16, `lm-evaluation-harness`, greedy, thinking off, max_len=8192):**

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 82,45% | 82,05% | -0,40 pp |
| GSM8K (5-shot) | Strict / Flex | 89,99% / 90,67% | 89,54% / 90,52% | -0,45 / -0,15 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 72,53% | 72,44% | -0,09 pp |
| HellaSwag (10-shot) | Acc (norm) | 85,25% | 85,16% | -0,09 pp |
| IFEval (0-shot) | Prompt / Inst strict | 80,41% / 86,09% | 78,74% / 85,49% | -1,66 / -0,60 pp |

**Fidelidad de la cuantizacion MLX 3-bit respecto a BF16 (contexto 512):**

| Cuantizacion | Tamano | Mean KL | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 |
|---|---:|---:|---|---|---|
| MLX 8-bit | 60,259 GB | 0,063476 | 0,066533 / 89,35% | 0,047174 / 92,00% | 0,076720 / 90,21% |
| MLX 6-bit | 47,086 GB | 0,067831 | 0,070374 / 89,02% | 0,048998 / 91,75% | 0,084122 / 89,88% |
| MLX 4-bit | 35,255 GB | 0,091522 | 0,090478 / 87,75% | 0,065661 / 91,04% | 0,118427 / 88,32% |
| **MLX 3-bit** | **28,669 GB** | **0,154670** | **0,149274 / 85,04%** | **0,107956 / 88,59%** | **0,206780 / 84,85%** |

## Requisitos de hardware

- Tamanos de repo por cuantizacion: 3-bit = 28,7 GB; 4-bit = 35,3 GB; 6-bit = 47,1 GB; 8-bit = 60,3 GB; BF16 actual completo segun enlace indicado.
- VRAM/RAM unificada estimada: para 3-bit, alrededor de 30-35 GB de memoria unificada (pesos mas cache de KV y overhead); el propio autor indica activar `qwen4_ple_ssd_offload` si los pesos superan el 70% de la RAM.
- Recomendacion de hardware: Mac con Apple Silicon y 36 GB o mas de memoria unificada para el 3-bit (48 GB para usar con holgura; 64 GB permite el 6-bit).
- GPU CUDA: esta cuantizacion MLX es exclusiva para Apple Silicon; para NVIDIA se requiere el modelo base en Transformers/vLLM/SGLang.
- Opciones de despliegue: `mlx-lm` con la PR #2140 (`refs/pull/2140/head`) para generar; `oMLX >= 0.8.6rc1` para servir con MTP (`omlx serve --model-dir ./models`, `mtp_enabled = true`).
- Latencia y throughput: no disponible numericamente en la informacion proporcionada; la decodificacion especulativa via MTP se ofrece como mejora de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-MLX-3bit (este) | 35B / 3B activos | 1M tokens (base) | 3-bit MLX | Apache 2.0 | MLX (Apple Silicon) |
| Qwen4-35B-A3B-Uncensored-MLX-4bit | 35B / 3B activos | 1M tokens (base) | 4-bit MLX | Apache 2.0 | MLX, 35,3 GB |
| Qwen4-35B-A3B-Uncensored-MLX-8bit | 35B / 3B activos | 1M tokens (base) | 8-bit MLX | Apache 2.0 | MLX, 60,3 GB, mejor fidelidad KL 0,0635 |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B activos | 1M tokens | BF16 | Apache 2.0 | Transformers, vLLM, SGLang, TokenSpeed |

No se dispone en la informacion proporcionada de comparativas con modelos de otras familias (Llama, DeepSeek, Mistral, etc.).

## Limitaciones y advertencias

- La cuantizacion 3-bit implicita una perdida notable de fidelidad: KL media 0,1547 frente a 0,0635 en 8-bit, con top-1 en WikiText-2 de 85,04%. No es recomendable para tareas sensibles a precision cuando se dispone de memoria para 4-bit o superior.
- Es una cuantizacion exclusiva de MLX; no es ejecutable en GPU NVIDIA ni en servidores Linux con CUDA.
- Etiquetas "uncensored" y "abliterated": el modelo puede generar contenido sensible, inseguro o sesgado; el propio autor reporta XSTest safe 0,0% y Alpaca safe 1,0%, lo que implica baja tasa de respuestas seguras en esas evaluaciones.
- Riesgo de alucinacion: al ser un MoE cuantizado agresivamente, la alucinacion tipica del LLM base puede incrementarse en dominios alejados del entrenamiento.
- Idiomas soportados no detallados en la informacion; no asumir multilingue sin validar.
- Dependencia de versiones no publicadas: `mlx-lm` 0.32.2 no incluye el modelo; requiere instalar la PR #2140, lo que introduce riesgo de incompatibilidad futura.
- Requisito de memoria: si los pesos superan el 70% de la RAM, activar `qwen4_ple_ssd_offload` en `oMLX`, lo que degrada el rendimiento.
- Restricciones de licencia Apache 2.0: permitida la reutilizacion comercial con atribucion y avisos; el archivo NOTICE debe conservarse segun la model card.
- Estado del parametraje: "recuento de parametros sin verificar" segun la informacion de la ficha de HF; tratar 35B/3B como nominales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- BF16 completo del autor: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-v3-BF16
- Variante MLX 4-bit: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-4bit
- Variante MLX 6-bit: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-6bit
- Variante MLX 8-bit: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-8bit
- PR de `mlx-lm` que anade soporte: https://github.com/ml-explore/mlx-lm/pull/2140
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (API gestionada): https://www.qwencloud.com
- Overview del servicio Qwen4-35B-A3B: https://www.qwencloud.com/models/qwen4-35b-a3b
- BENCHMARKS.md del repo: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-3bit/blob/main/BENCHMARKS.md
- accuracy-by-size.csv del repo: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-3bit/blob/main/accuracy-by-size.csv
