# IteraCompute/IteraCoder-9B-Adaptive-MXFP4

## Resumen

IteraCoder-9B-Adaptive-MXFP4 es la versión cuantizada a 4 bits en formato OCP MXFP4 del modelo IteraCoder-9B-Adaptive, desarrollado por IteraCompute. Se trata de un modelo multimodal de tipo image-text-to-text construido sobre Qwen/Qwen3.5-9B mediante un proceso de ajuste fino en dos etapas (LoRA SFT seguido de ORPO), orientado a tareas de generación de código, agentes SWE (software engineering) y uso de herramientas con razonamiento adaptativo.

La relevancia de esta variante concreta reside en su empaquetado: emplea el formato abierto `compressed-tensors` MXFP4 con `group_size=32` y escalas de bloque E8M0 seleccionadas mediante búsqueda MSE de tres candidatas, lo que reduce el peso de 17,98 GiB (BF16) a 8,53 GiB, un 52,6% menos. Esto permite desplegar un modelo de 9.653 millones de parámetros en GPUs de consumo con 12 GB o más de VRAM, manteniendo en BF16 nativo subsistemas sensibles como el codificador visual, las compuertas DeltaNet y las capas de decodificación especulativa (MTP).

El modelo conserva las capacidades del padre (tool calling, agente multi-paso, razonamiento con etiquetas think adaptativo) y añade compatibilidad de despliegue amplia: W4A4 nativo en NVIDIA Blackwell, kernels Marlin W4A16 en Ampere, Ada y Hopper, y soporte ROCm en AMD Instinct MI300/MI350. La licencia es Apache 2.0 y los idiomas declarados son inglés y chino.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido derivado de Qwen3.5 (con Gated-DeltaNet y capas MTP de decodificación especulativa) |
| Parámetros totales | 9.653.104.368 (~9,65 B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (configurado en el ejemplo de vLLM con `--max-model-len 32768`) |
| Tipos de cuantización | MXFP4 (OCP MXFP4, `group_size=32`, escalas E8M0 uint8); matrices de lenguaje a 4 bits, subsistemas críticos en BF16 nativo |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con `compressed-tensors` (`mxfp4-pack-quantized`), 2 shards, 975 tensores |

## Arquitectura y entrenamiento

El modelo base IteraCoder-9B-Adaptive parte de Qwen/Qwen3.5-9B y fue ajustado mediante un pipeline de dos etapas: LoRA SFT seguido de ORPO (Odds Ratio Preference Optimization), usando el dataset IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO. La arquitectura subyacente es de tipo transformer con innovaciones propias de la familia Qwen3.5, incluyendo compuertas Gated-DeltaNet (estado lineal) y capas MTP (multi-token prediction) para decodificación especulativa. El modelo es multimodal: incorpora un codificador visual (`model.visual.*`) que se mantiene íntegro en BF16.

La cuantización MXFP4 se aplica sobre 200 matrices de lenguaje (3,42 GiB), mientras que se protegen en BF16 nativo 5,11 GiB correspondientes al codificador visual, capas `mtp.*`, `embed_tokens`, normalizaciones, proyecciones DeltaNet `in_proj_a/b`, `conv1d`, `A_log` y `dt_bias`. El proceso de escalas de bloque usa búsqueda MSE de tres candidatas con formato E8M0, alcanzando un SQNR medio de reconstrucción lineal de 18,935 dB (mínimo 18,23 dB, ~11,30% de RMSE relativo). El ajuste fino del padre incluye un modo de razonamiento adaptativo que reduce la sobrecarga de tokens de las etiquetas think en un 7,0% global (8,7% en tareas rápidas de un solo paso), traduciéndose en una latencia de finalización de solicitud única de 1,00×.

## Capacidades

- Generación de texto y razonamiento con modo adaptativo de etiquetas think, que reduce tokens de razonamiento en tareas simples.
- Generación y comprensión de código, con orientación específica a tareas de agente SWE.
- Tool calling / function calling nativo, con parser `qwen3_xml` y `--enable-auto-tool-choice` en vLLM.
- Razonamiento agente multi-paso (multi-step reasoning) para flujos de ingeniería de software.
- Capacidades multimodales image-text-to-text gracias al codificador visual preservado en BF16.
- Decodificación especulativa mediante capas MTP para acelerar la generación.
- Soporte multilingüe limitado a inglés y chino.
- Compatibilidad con parser de razonamiento `qwen3` para separar el contenido de las etiquetas think.

## Casos de uso

- Agente de ingeniería de software automatizado: el modelo puede resolver tareas de tipo SWE (lectura de repositorio, edición de ficheros, ejecución de tests) apoyándose en tool calling y razonamiento multi-paso, con el modo adaptativo reduciendo latencia en pasos simples.
- Asistente de código en IDE con despliegue local: con 8,53 GiB de pesos cabe en GPUs de 12 GB, permitiendo autocompletado y refactorización sin enviar código a servicios externos.
- Automatización de pipelines CI/CD: integración vía vLLM con `--enable-auto-tool-choice` para invocar herramientas de build, lint o despliegue dentro de flujos automatizados.
- Análisis de capturas e interfaces: al ser image-text-to-text, puede procesar imágenes de pantallas o diagramas junto a texto para generar código o documentación a partir de ellos.
- Atención al cliente técnica en inglés y chino: conversaciones multi-turno con contexto de hasta 32.768 tokens para historiales largos de incidencias.
- Generación de documentación técnica bilingüe (en/zh) a partir de código o imágenes de diagramas de arquitectura.
- Prototipado de agentes de razonamiento en hardware de consumo: gracias a los kernels Marlin W4A16 en RTX 30/40-series y al soporte ROCm, permite experimentar con agentes SWE en estaciones de trabajo sin GPUs de datacenter.

## Benchmarks y rendimiento

| Benchmark | IteraCoder-9B-Adaptive-MXFP4 | Qwen/Qwen3.5-9B (base) |
|---|---|---|
| 36-Task Deterministic Benchmark Pass@1 (`max_new_tokens=512`) | 47,2% | 55,6% |
| Sobrecarga media de tokens think | −7,0% global (−8,7% en tareas rápidas) | no disponible |
| Latencia de finalización (solicitud única) | 1,00× | referencia |
| SQNR medio de reconstrucción lineal (cuantización) | 18,935 dB (mín. 18,23 dB) | no aplica (BF16) |

No se han publicado resultados individuales por benchmark (MMLU, HumanEval, GSM8K) en la información disponible; solo se reporta el agregado de 36 tareas deterministas.

## Requisitos de hardware

- VRAM estimada para inferencia: 12 GB o más según la model card; el checkpoint pesa 8,53 GiB, por lo que deja margen para KV cache y overhead en GPUs de 12-16 GB.
- GPU recomendadas: NVIDIA Blackwell (SM100+) para W4A4 nativo; Ampere, Ada y Hopper (RTX 30/40-series, L4, A100, H100) mediante kernels Marlin W4A16; AMD Instinct MI300/MI350 con ROCm.
- Cabe en GPU de consumo: sí, en RTX 30/40-series con 12 GB o más; también en L4.
- Opciones de despliegue: vLLM con `--quantization compressed-tensors`, `--enable-auto-tool-choice`, `--tool-call-parser qwen3_xml`, `--reasoning-parser qwen3` y `--max-model-len 32768`. No se mencionan llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: la model card reporta 1,00× de latencia de finalización en solicitud única respecto al padre; no se aportan cifras absolutas de tokens por segundo.
- Para máxima fidelidad de escalas de bloque FP4 en Blackwell (+1,5 dB de SQNR) existe la variante NVFP4 del mismo modelo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Notas |
|---|---|---|---|---|---|
| IteraCoder-9B-Adaptive-MXFP4 | 9,65 B | 32.768 | MXFP4 (4 bits) | Apache 2.0 | Pass@1 agregado 47,2% en 36 tareas; multimodal; tool calling |
| IteraCoder-9B-Adaptive (BF16) | 9,65 B | 32.768 | BF16 | Apache 2.0 | Padre sin cuantizar, 17,98 GiB |
| IteraCoder-9B-Adaptive-NVFP4 | 9,65 B | 32.768 | NVFP4 | Apache 2.0 | Variante para Blackwell con +1,5 dB SQNR |
| Qwen/Qwen3.5-9B | ~9 B | no disponible | BF16 | no disponible en la información | Base; Pass@1 agregado 55,6% |

No se dispone de datos de benchmarks desglosados ni de otras alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- El Pass@1 agregado cae 8,3 puntos porcentuales respecto al base Qwen3.5-9B (47,2% frente a 55,6%), lo que refleja el efecto conjunto del ajuste fino y la cuantización.
- La cuantización MXFP4 introduce un error de reconstrucción de ~11,30% de RMSE relativo (SQNR mínimo 18,23 dB), que puede afectar a tareas sensibles a precisión numérica.
- Idiomas soportados únicamente inglés y chino; no se declara soporte de castellano ni de otras lenguas.
- Riesgo de alucinación inherente a modelos generativos; no se documentan evaluaciones específicas de factualidad.
- Sesgos conocidos: no disponible en la información proporcionada.
- Contexto limitado a 32.768 tokens en la configuración de despliegue recomendada.
- El soporte de despliegue está orientado a vLLM con `compressed-tensors`; otros runtimes (llama.cpp, Ollama, TGI) no se mencionan.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones heredadas del modelo base Qwen3.5-9B antes de producción.
- Modelo con 0 descargas y 0 likes en el momento de la ficha: madurez y validación por la comunidad aún no demostradas.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/IteraCompute/IteraCoder-9B-Adaptive-MXFP4
- Modelo base BF16: https://huggingface.co/IteraCompute/IteraCoder-9B-Adaptive
- Variante NVFP4: https://huggingface.co/IteraCompute/IteraCoder-9B-Adaptive-NVFP4
- Modelo Qwen3.5-9B de referencia: https://huggingface.co/Qwen/Qwen3.5-9B
- Colección de la familia IteraCoder: https://huggingface.co/collections/IteraCompute/iteracoder-adaptive-release-family-08b-2b-4b-6b18fca94c0b2c3f98c28deb
- Organización en Hugging Face: https://huggingface.co/IteraCompute
- Repositorio de entrenamiento y evaluación: https://github.com/IteraCompute/iteracoder-4b-adaptive
- Sitio web de IteraCompute: https://iteracompute.com/
