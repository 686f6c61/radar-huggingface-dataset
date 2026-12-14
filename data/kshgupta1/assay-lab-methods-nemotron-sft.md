# kshgupta1/assay-lab-methods-nemotron-sft

## Resumen

Assay-lab-methods-nemotron-sft es un ajuste fino supervisado (SFT) del modelo NVIDIA Nemotron-3.5-Lightning-30B-A3B-BF16, desarrollado por kshgupta1 para la competición White Circle Halo (pista ft-nemotron). El modelo está especializado en una tarea muy concreta: leer una afirmación publicada junto con pasajes seleccionados de su artículo científico y devolver siete campos de protocolo experimental (condiciones de referencia de ensayos de laboratorio). La relevancia es acotada: se trata de un artefacto de competición, no de un modelo de propósito general.

El modelo base es un transformer de tipo Nemotron H (arquitectura híbrida con componentes Mamba-SSM, según se deduce de los parámetros de servicio `--mamba-ssm-cache-dtype`) con 31.577.940.288 parámetros totales y 30B-A3B en la nomenclatura, lo que indica un diseño de mezcla de expertos con aproximadamente 3B de parámetros activos. El ajuste se realizó con LoRA de rango 32 y alpha 64, fusionado posteriormente en los pesos completos en bf16 (13 shards safetensors, 63,2 GB de repositorio).

El interés técnico reside en el pipeline de evaluación y en el método de entrenamiento (Halo SFT, 8 GPUs H200, 2 épocas, 66 pasos con filas empaquetadas de hasta 16.384 tokens), así como en la comparación pareada base vs. ajustado sobre 163 afirmaciones de 95 artículos, con una mejora de F1 de 0,732438 a 0,793843.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron H (transformer híbrido con Mamba-SSM; requiere `--trust-remote-code` y `--mamba-ssm-cache-dtype`) |
| Parametros totales | 31.577.940.288 |
| Parametros activos | aproximadamente 3B (nomenclatura A3B del modelo base) |
| Longitud de contexto | 32.768 tokens (configurado en el servidor vLLM de evaluación) |
| Tipos de cuantizacion | no disponible (el checkpoint publicado es bf16; no se documentan GGUF ni AWQ) |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 (la model card declara `license: other` con `license_name: openmdw-1.1`) |
| Formato de pesos | safetensors (bf16, 13 shards, LoRA fusionado) |

## Arquitectura y entrenamiento

El modelo parte de NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16, un modelo híbrido que combina atención con capas de espacio de estados (Mamba-SSM), tal como evidencia la necesidad de fijar `--mamba-ssm-cache-dtype float32` en el servidor vLLM. La nomenclatura 30B-A3B indica 30 mil millones de parámetros totales con aproximadamente 3 mil millones activos por token. El ajuste se aplicó sobre el checkpoint en bf16 y los adaptadores LoRA (rango 32, alpha 64, expert parallel 8) se fusionaron en los pesos base al guardar (`merge_expert_lora_on_save: true`), por lo que el repositorio contiene el modelo completo fusionado.

El entrenamiento se ejecutó con Halo 1.3.0 (imagen `public.ecr.aws/whitecircle/halo:hopper-1.3.0`) sobre 8 GPUs H200, semilla 20261215, 2 épocas y 66 pasos con filas empaquetadas de hasta 16.384 tokens. El dataset `kshgupta1/assay-lab-methods-train-nemotron` contiene 704 filas extraídas de artículos con licencias CC BY y CC0; los turnos del asistente fueron generados por NVIDIA-Nemotron-3-Ultra-550B-A55B a través de Baseten. No se documenta RLHF ni DPO; es SFT puro sobre una tarea de extracción estructurada de siete campos.

## Capacidades

- Generación de texto conversacional orientada a la extracción de campos de protocolo experimental a partir de afirmaciones y pasajes de artículos científicos.
- Razonamiento estructurado con modo thinking (el cliente de evaluación usa thinking, temperatura 0,6, top-p 0,95 y top-k 20).
- Devolución de siete campos de protocolo con una regla fija que verifica seis de ellos en busca de exclusiones; un "pass" significa que no se encontró exclusión.
- Distinción entre información ausente y exclusión explícita: la ausencia de datos por sí sola nunca activa una bandera, incluso si los seis campos están sin especificar.
- Registro separado del modo de exposición (exposure mode).
- Atribución de fuentes: en la prueba de atribución sobre 16 extractos ficticios, el modelo ajustado especificó ambas fuentes en 29 de 32 comparaciones (frente a 19 del base).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Extracción estructurada de protocolos en revisión sistemática: dado un conjunto de artículos, el modelo lee la afirmación y los pasajes y devuelve los siete campos de condiciones de referencia (exposición de 24-96 horas, crecimiento o viabilidad, cultivo 2D, línea celular parental, fármaco libre único y valor medido), lo que permite clasificar automáticamente afirmaciones dentro o fuera de alcance.
- Triaje de afirmaciones científicas en pipelines de curación: con 163 afirmaciones de 95 artículos como referencia de evaluación, el modelo puede integrarse en un flujo que marque candidatas a exclusión para revisión humana posterior (en la competición, solo 43 de 163 fueron revisadas por humanos).
- Auditoría de atribución de fuentes: en escenarios donde dos símbolos de crédito se desplazan sin cambiar el texto, el modelo ajustado identifica correctamente la fuente en 24 de 32 comparaciones, útil para verificar la trazabilidad de citas en bases de datos bibliográficas.
- Asistente de lectura de métodos para laboratorios: el modelo responde consultas sobre condiciones experimentales concretas a partir de pasajes seleccionados, con una ventana de 32.768 tokens que permite incluir varios fragmentos de un artículo en una sola llamada.
- Evaluación comparativa de modelos en dominios científicos: el repositorio incluye un evaluador (`run_eval.py`) con semillas 1, 2 y 3 y servidor vLLM dedicado, reutilizable como banco de pruebas para medir F1 en clasificación de afirmaciones fuera de alcance.
- Generación de datos sintéticos de entrenamiento en el dominio de ensayos: el pipeline documentado (dataset de 704 filas con turnos generados por Nemotron-3-Ultra-550B) sirve como plantilla para construir conjuntos SFT en otros dominios científicos con licencias permisivas.

## Benchmarks y rendimiento

La model card reporta una medición pareada sobre 163 afirmaciones (incluidas 28 etiquetadas fuera de alcance) con tres semillas y F1 como métrica principal:

| Misma ejecución | Base | r3 (ajustado) |
|---|---:|---:|
| Semilla 1 | 0,727273 | 0,793650 |
| Semilla 2 | 0,716418 | 0,800000 |
| Semilla 3 | 0,753624 | 0,787878 |
| **F1 medio** | **0,732438** | **0,793843** |

Prueba separada de atribución de fuentes sobre 16 extractos ficticios (32 comparaciones): el base resolvió 19/32 y el modelo ajustado 24/32, con 7 ganancias y 2 pérdidas. El base especificó ambas fuentes en 19 comparaciones y el ajustado en 29. En 64 respuestas individuales, el número de fuentes explícitamente incorrectas pasó de 1 a 6; ambos sistemas tomaron 56 decisiones finales correctas.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 63 GB de pesos, más caché KV y estados SSM; el despliegue de referencia usa 2 GPUs con tensor-parallel-size 2 y `--gpu-memory-utilization 0.90`.
- GPUs recomendadas: el entrenamiento se ejecutó en 8x H200 (el job solicitó 8x H100); la evaluación pareada usó 2x H200. Para servir el modelo se necesitan al menos 2 GPUs de 80 GB (A100 80GB, H100, H200).
- No cabe en GPU de consumo: 63 GB de pesos en bf16 exceden la VRAM de una RTX 4090 (24 GB) o RTX 3090 (24 GB). No se documentan cuantizaciones GGUF que permitan reducir el requisito.
- Opciones de despliegue: vLLM 0.32.0 (imagen `public.ecr.aws/whitecircle/halo:vllm-0.32.0-1.3.0`) con `--trust-remote-code`, `--mamba-ssm-cache-dtype float32`, `--dtype bfloat16`, `--max-model-len 32768`, `--enable-prefix-caching` y `VLLM_ENABLE_V1_MULTIPROCESSING=1`. No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | F1 (tarea de métodos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kshgupta1/assay-lab-methods-nemotron-sft | 31,58B totales / ~3B activos | 32.768 | 0,793843 (media de 3 semillas) | openmdw-1.1 | Hugging Face, 7 descargas |
| nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 (base) | 31,58B totales / ~3B activos | 32.768 (configurado en la evaluación) | 0,732438 (media de 3 semillas) | no disponible en esta ficha | Hugging Face (modelo base) |
| nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B | 550B totales / 55B activos (según nomenclatura) | no disponible | no evaluado en esta tarea | no disponible en esta ficha | Usado vía Baseten para generar los turnos del asistente |

La comparativa se limita al modelo base y al generador de datos, ya que no se dispone de resultados de otros modelos ajustados sobre la misma tarea de evaluación.

## Limitaciones y advertencias

- Especialización extrema: el modelo solo está entrenado para devolver siete campos de protocolo de ensayos de laboratorio; su uso fuera de esa tarea no está validado y probablemente degrade su comportamiento.
- Riesgo de alucinación en la atribución de fuentes: en la prueba de extractos ficticios, las fuentes explícitamente incorrectas aumentaron de 1 a 6 en 64 respuestas, aunque las decisiones finales correctas se mantuvieron en 56.
- Sesgo de evaluación: solo 43 de las 163 afirmaciones fueron revisadas por humanos (con segundas opiniones de IA); las 120 restantes conservaron etiquetas de primera pasada sin revisión humana, lo que introduce incertidumbre en la métrica de referencia.
- Penalización por falsos negativos: un lector que no detecta una exclusión omitida puede ser penalizado; el modelo puede pasar por alto exclusiones reales.
- Dependencia de reconstrucción externa: 23 de los 140 prompts de evaluación requieren recuperar 18 artículos no comerciales y verificar 23 hashes; sin esa reconstrucción, la evaluación es solo diagnóstica.
- Licencia openmdw-1.1: es una licencia de pesos abiertos con términos específicos; debe revisarse antes de uso comercial. La model card declara `license: other`, lo que añade ambigüedad.
- Idiomas no declarados: no se especifican idiomas soportados; el entrenamiento se basa en artículos en inglés, por lo que el rendimiento en castellano no está garantizado.
- Contexto limitado a 32.768 tokens en la configuración de servicio; pasajes más largos requieren truncado o troceado.
- Repositorio con 7 descargas y 0 likes: no hay evidencia de uso comunitario ni de mantenimiento más allá de la competición.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kshgupta1/assay-lab-methods-nemotron-sft
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/kshgupta1/assay-lab-methods-train-nemotron
- Submission: https://github.com/kshitijg92/halo/blob/assay-lab-ft-nemotron/competition/SUBMISSION.md
- Manifest: https://github.com/kshitijg92/halo/blob/assay-lab-ft-nemotron/competition/submission.yaml
- Evaluación: https://github.com/kshitijg92/halo/blob/assay-lab-ft-nemotron/competition/assay_lab/methods_eval/README_EVAL.md
- Artículo: https://assay-investigator.lovable.app/methods-reader/index.html
- Registro de ejecución y cálculo: https://github.com/kshitijg92/halo/blob/assay-lab-ft-nemotron/competition/assay_lab/results/README.md
- Licencia openmdw-1.1: https://openmdw.ai/license/1-1/
