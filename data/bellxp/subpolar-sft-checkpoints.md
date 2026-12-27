# BellXP/SubPolar-SFT-Checkpoints

## Resumen

SubPolar-SFT-Checkpoints es una coleccion de 21 checkpoints de ajuste fino supervisado (SFT) en precision BF16 publicados por BellXP, derivados de tres modelos base: Qwen/Qwen3-4B-Base, Qwen/Qwen3-8B-Base y meta-llama/Llama-3.1-8B. El repositorio acompana al trabajo "SubPolar: Subspace Polar Optimization for Memory-Efficient Full-Parameter LLM Pretraining and Post-Training", que propone un optimizador de subespacio pensado para reducir el estado del optimizador y la VRAM pico durante el entrenamiento.

El interes practico del repositorio es doble. Por un lado, sirve como material reproducible de investigacion: incluye comparativas directas entre SubPolar, LoRA fusionado, AdamW, APOLLO y Muon bajo un protocolo de 1.000 pasos, batch global 64 y longitud de secuencia 2048, con evaluacion uniforme mediante vLLM (T=0.6, top_p=0.95, max_tokens=3072). Por otro, los checkpoints son modelos CausalLM autonomos en BF16, cargables con transformers o vLLM, con resultados notables en razonamiento matematico sobre Qwen3.

Los datos de entrenamiento son open-thoughts/OpenThoughts-114k (razonamiento de cadena larga) y allenai/tulu-3-sft-mixture (instrucciones generales). El repositorio ocupa 268,28 GB y contiene 126 archivos. Los checkpoints Qwen3 se publican bajo Apache-2.0; los tres checkpoints Llama-3.1-8B son obras derivadas sujetas a la Meta Llama 3.1 Community License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (CausalLM), modelos base Qwen3-4B-Base, Qwen3-8B-Base y Llama-3.1-8B |
| Parametros totales | 4B (Qwen3-4B), 8B (Qwen3-8B) y 8B (Llama-3.1-8B) |
| Parametros activos | No aplica (modelos densos) |
| Longitud de contexto | No disponible en la informacion proporcionada (los entrenamientos usan L=2048) |
| Tipos de cuantizacion | No se distribuyen pesos cuantizados; los checkpoints son BF16. Compatible con cuantizacion posterior via herramientas estandar (no verificada en el repo) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 para los 18 checkpoints Qwen3; Meta Llama 3.1 Community License para los 3 checkpoints Llama-3.1-8B |
| Formato de pesos | safetensors (BF16), 6 archivos por subcarpeta, sin config.json raiz |

## Arquitectura y entrenamiento

Los checkpoints son ajustes finos de parametros completos (o LoRA fusionado en las subcarpetas lora/r64) sobre arquitecturas transformer decoder-only estandar. El metodo SubPolar proyecta la actualizacion en un subespacio de rango r (r=8, r=64) con vocabulario reducido (Voc16, Voc64) y ejecucion asincrona, lo que reduce drasticamente el estado del optimizador: en Qwen3-4B, SubPolar r=64 usa 272,42 MiB de estado frente a 30.689 MiB de AdamW FP32; en Qwen3-8B, 373,51 MiB frente a 62.490,35 MiB. La VRAM pico pasa de 55,95 GB (AdamW, Qwen3-4B) a 16,14 GB, y de 105,83 GB a 23,48 GB en Qwen3-8B.

El protocolo de SFT es homogeneo: 1.000 pasos, batch global 64, secuencia 2048. La Tabla A cubre 14 checkpoints entrenados con OpenThoughts-114k (razonamiento de cadena larga) y la Tabla B, 7 checkpoints con Tulu-3 (instrucciones generales). Se incluyen ablaciones (alpha=0.0, RMS-match) y lineas base con LoRA r=64 fusionado, AdamW, APOLLO r=64 y Muon BF16. No se documentan en la informacion disponible detalles sobre RLHF o DPO.

## Capacidades

- Generacion de texto en ingles con modo de razonamiento de cadena larga (entrenado sobre OpenThoughts-114k).
- Razonamiento matematico: los checkpoints Qwen3-8B con SubPolar r=8 alcanzan 42,33 % en Math-5, 78,95 en MATH-500, 15,62 en AIME24 y 17,50 en AIME25.
- Ajuste a instrucciones generales en los checkpoints de la Tabla B (Tulu-3), con metrica General-3 que agrega MMLU 5-shot, IFEval estricto y otras.
- Uso como modelos CausalLM estandar: soporte de generacion autoregresiva via transformers y vLLM.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas explicitamente; el razonamiento de cadena larga es el unico indicio.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Investigacion en optimizadores eficientes en memoria: los checkpoints permiten reproducir las comparativas SubPolar frente a AdamW, LoRA, APOLLO y Muon con el mismo protocolo (1.000 pasos, batch 64, L=2048) y evaluacion vLLM uniforme, util para validar tecnicas de reduccion de estado del optimizador.
- Razonamiento matematico en entornos de investigacion: los checkpoints qwen3-8b/openthoughts-114k/subpolar/r8 y r64 ofrecen MATH-500 cercano al 78-79 % y AIME25 de hasta 17,50 %, adecuados para experimentos de chain-of-thought con max_tokens=3072.
- Generacion de datos sinteticos de razonamiento: el modelo puede producir trazas de cadena larga en ingles para aumentar datasets de entrenamiento, dado su ajuste especifico sobre OpenThoughts-114k.
- Evaluacion de tecnicas de ajuste fino: las subcarpetas lora/r64, adamw, apollo/r64 y muon/bf16 sirven como lineas base controladas para comparar metodos de SFT en Qwen3-4B y Qwen3-8B.
- Despliegue de bajo coste en GPU de consumo: los checkpoints Qwen3-4B en BF16 (unos 8 GB de pesos) caben en GPUs de 16-24 GB, lo que permite servir un modelo de razonamiento en ingles con vLLM en una RTX 4090.
- Ajuste a instrucciones generales en ingles: los 7 checkpoints de la Tabla B (Tulu-3) son candidatos para tareas de seguimiento de instrucciones evaluadas con IFEval estricto y MMLU 5-shot.
- Reproduccion academica: el repositorio incluye logs de campana (BellXP/SubPolar-Logs) y checkpoints de pretrain y RLVR en repositorios hermanos, lo que facilita replicar el pipeline completo.

## Benchmarks y rendimiento

Resultados de la Tabla A (OpenThoughts-114k, 1.000 pasos, evaluacion vLLM T=0.6, top_p=0.95, max_tokens=3072):

| Checkpoint | Base | Math-5 (%) | MATH-500 | AIME24 | AIME25 | AMC23 | Olympiad | Peak VRAM (GB) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| qwen3-4b/.../subpolar/r64/seed-1337 | Qwen3-4B-Base | 33,67 | 68,50 | 10,42 | 10,62 | 44,84 | 33,98 | 16,14 |
| qwen3-4b/.../subpolar/r64/seed-1339 | Qwen3-4B-Base | 33,79 | 67,55 | 11,25 | 12,08 | 46,72 | 31,34 | 16,14 |
| qwen3-4b/.../lora/r64 | Qwen3-4B-Base | 31,59 | 64,25 | 9,58 | 13,75 | 40,78 | 29,60 | 18,43 |
| qwen3-4b/.../adamw | Qwen3-4B-Base | 27,70 | 55,65 | 8,75 | 5,00 | 41,88 | 27,23 | 55,95 |
| llama3.1-8b/.../subpolar/r64 | Llama-3.1-8B | 6,60 | 18,25 | 1,46 | 0,00 | 9,06 | 4,23 | 22,29 |
| qwen3-8b/.../apollo/r64 | Qwen3-8B-Base | 42,37 | 78,05 | 16,46 | 14,17 | 59,22 | 43,95 | 51,45 |
| qwen3-8b/.../subpolar/r8 | Qwen3-8B-Base | 42,33 | 78,95 | 15,62 | 17,50 | 57,03 | 42,54 | 23,15 |
| qwen3-8b/.../subpolar/r64 | Qwen3-8B-Base | 41,59 | 77,15 | 15,21 | 14,58 | 59,53 | 41,47 | 23,48 |
| qwen3-8b/.../adamw | Qwen3-8B-Base | 36,60 | 66,40 | 17,29 | 15,00 | 48,28 | 36,02 | 105,83 |
| qwen3-8b/.../lora/r64 | Qwen3-8B-Base | 26,41 | 49,50 | 10,42 | 10,62 | 33,75 | 27,78 | 25,05 |
| qwen3-8b/.../muon/bf16 | Qwen3-8B-Base | 23,17 | 44,00 | 8,33 | 8,75 | 30,94 | 23,81 | 64,15 |

No se han publicado en la informacion disponible resultados completos de la Tabla B (Tulu-3) ni benchmarks de MMLU, HumanEval o GSM8K para estos checkpoints.

## Requisitos de hardware

- VRAM de inferencia en BF16: aproximadamente 8 GB de pesos para los modelos de 4B y 16 GB para los de 8B, mas overhead de KV cache segun contexto y batch.
- VRAM de entrenamiento segun la tabla del autor: 16,14 GB pico para Qwen3-4B con SubPolar r=64; 23,15-23,48 GB para Qwen3-8B con SubPolar r=8/r64; 22,29 GB para Llama-3.1-8B con SubPolar r=64. AdamW requiere 55,95 GB (4B) y 105,83 GB (8B).
- GPUs recomendadas: A100 40/80 GB o H100 para entrenamiento con AdamW y para los checkpoints de 8B en BF16 con contexto largo; A100 40 GB o L40S para SubPolar en 8B; RTX 4090 (24 GB) suficiente para inferencia de 4B y 8B en BF16 y para entrenamiento SubPolar de 4B.
- Cabe en GPU de consumo: si, los Qwen3-4B en BF16 caben en RTX 4090, RTX 4080 (16 GB) y similares; los Qwen3-8B en BF16 caben en RTX 4090 con margen limitado para KV cache.
- Despliegue: transformers (AutoModelForCausalLM con subfolder) y vLLM mediante snapshot_download con allow_patterns del subfolder, ya que no hay config.json raiz. No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento Math-5 (OpenThoughts) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B + SubPolar r8 | 8B | no disponible | 42,33 % | Apache-2.0 | HF, repo BellXP |
| Qwen3-8B + APOLLO r64 | 8B | no disponible | 42,37 % | Apache-2.0 | HF, repo BellXP |
| Qwen3-8B + AdamW | 8B | no disponible | 36,60 % | Apache-2.0 | HF, repo BellXP |
| Qwen3-8B + LoRA r64 | 8B | no disponible | 26,41 % | Apache-2.0 | HF, repo BellXP |
| Qwen3-4B + SubPolar r64 | 4B | no disponible | 33,67-33,79 % | Apache-2.0 | HF, repo BellXP |
| Llama-3.1-8B + SubPolar r64 | 8B | no disponible | 6,60 % | Meta Llama 3.1 Community | HF, repo BellXP |

La comparativa interna muestra que SubPolar iguala o supera a APOLLO en Math-5 con una fraccion del estado del optimizador (373,51 MiB frente a 10.632,35 MiB en Qwen3-8B) y supera ampliamente a LoRA y AdamW en el mismo presupuesto de pasos. Llama-3.1-8B rinde mucho peor en este protocolo, probablemente por diferencias de tokenizador y datos de preentrenamiento, aunque la informacion disponible no lo analiza.

## Limitaciones y advertencias

- Solo ingles: la model card declara language: en; no hay evaluacion multilingue.
- Riesgo de alucinacion: son modelos SFT de 4B-8B entrenados con 1.000 pasos; no se documentan evaluaciones de factualidad ni de calibracion.
- Sesgos: no se documentan analisis de sesgos en la informacion disponible.
- Restricciones de licencia: los tres checkpoints llama3.1-8b/* son obras derivadas de Llama-3.1-8B y estan sujetos a la Meta Llama 3.1 Community License, no a Apache-2.0; el uso comercial debe revisarse contra esa licencia.
- Contexto: el entrenamiento usa L=2048; no se especifica la longitud de contexto maxima soportada en inferencia.
- Repositorio sin config.json raiz: la carga requiere indicar subfolder o descargar solo el subfolder con allow_patterns; algunas herramientas pueden fallar si apuntan a la raiz.
- Tamano del repo: 268 GB; descargar el repositorio completo no es practico para uso en produccion.
- Los checkpoints de la Tabla B no tienen resultados de benchmark publicados en la informacion disponible.
- Los datos de descargas y likes son cero en el momento de la consulta; el proyecto es reciente y de un autor individual, sin validacion externa conocida.

## Enlaces

- Hugging Face: https://huggingface.co/BellXP/SubPolar-SFT-Checkpoints
- Coleccion HF: https://huggingface.co/collections/BellXP/subpolar-6b2bb6cbe50f7c173a4e6f15
- GitHub: https://github.com/BellXP/subpolar
- Paper preprint (PDF): https://github.com/BellXP/subpolar/releases/download/v1.0/SubPolar_preprint.pdf
- Logs de campana: https://huggingface.co/datasets/BellXP/SubPolar-Logs
- Checkpoints de pretrain: https://huggingface.co/BellXP/SubPolar-Pretrain-Checkpoints
- Checkpoints de RLVR: https://huggingface.co/BellXP/SubPolar-RLVR-Checkpoints
