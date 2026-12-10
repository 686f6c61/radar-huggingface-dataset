# mmalicki/olmicro-275m-bilinear

## Resumen

olmicro-275m-bilinear es un derivado experimental del modelo base allenai/olmicro-275m-base, publicado por el usuario mmalicki en Hugging Face. No se trata de un modelo de propósito general, sino de un artefacto de investigación que explora la sustitución de las FFN con activación SwiGLU por variantes bilineales, así como técnicas de annealing de la activación y de recuperación de checkpoints mediante inicialización específica. El modelo parte del step 37000 del stage2 de Olmicro y se entrena sobre los mismos datos Dolmino muestreados en tres ramas: control SwiGLU, identidad directa (cold turkey) y annealing de Swish normalizado.

La relevancia del modelo es fundamentalmente metodológica: documenta de forma reproducible experimentos de ablación sobre la capa FFN, destilación de logits completos, cuantización post-entrenamiento ternaria y de bajo bit con Hadamard, y recuperación de checkpoints finales con inicialización peri-norm-aware. El repositorio incluye informes y scripts en la carpeta experiment/, lo que lo convierte en un recurso útil para investigadores interesados en arquitecturas eficientes y cuantización extrema más que en inferencia de producción.

El tamaño del repositorio (16,1 GB) refleja la acumulación de múltiples revisiones y checkpoints en FP32, no un único modelo de gran tamaño. El modelo base tiene 275M parámetros y una longitud de contexto no especificada en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de allenai/olmicro-275m-base con FFN bilineales (variantes con activación identidad y annealing de Swish normalizado) |
| Parametros totales | 275M (modelo base); FFN entrenables en la ablación ffn-only: 98.304.000 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Simulación PTQ ternaria e INT4 sobre FFN (informes en experiment/ternary_ptq y experiment/hadamard_ternary); no se publican kernels CPU ni QAT |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (FP32), con custom_code y carga mediante trust_remote_code=True |

## Arquitectura y entrenamiento

El modelo se construye sobre allenai/olmicro-275m-base, un transformer de 275M parámetros. La innovación principal es la sustitución de las FFN SwiGLU por FFN bilineales sin sesgo (ten bias-free bilinear FFNs), con inicialización peri-norm-aware y activación identidad en los endpoints finales. Se exploran tres brazos sobre los mismos datos Dolmino muestreados: control SwiGLU, identidad directa (cold turkey) y annealing de Swish normalizado (beta) durante los primeros 50M de tokens seguido de identidad. El control SwiGLU se detuvo a los 50M tokens porque la NLL monitorizada seguía aumentando.

El entrenamiento incluye varias fases y artefactos: un piloto bilinear y de annealing de 100M tokens (con revisiones a 50M y 100M), una ablación solo-FFN de 25M tokens con exactamente 98.304.000 parámetros FFN entrenables y el resto verificados sin cambios, una destilación de logits completos de 100M tokens adicionales con profesor original congelado (90% KL con T=2 y 10% CE), y una recuperación desde el checkpoint final del base (revisión 04437a6ce781aa9fbd3063f74d372cf7e1999c06) con inicialización peri-norm-aware y destilación de vocabulario completo. Los tres endpoints finales (25M, 50M y 75M tokens de recuperación) son modelos FP32 autónomos con activación identidad. No se publican datos de texto en bruto ni estado del optimizador.

## Capacidades

- Generación de texto autoregresiva heredada del modelo base Olmicro 275M.
- Modelo de investigación para estudiar el efecto de FFN bilineales frente a SwiGLU en la curva de pérdida.
- Soporte de destilación de logits completos como técnica de recuperación de capacidad.
- Base para experimentos de cuantización post-entrenamiento ternaria e INT4 sobre FFN.
- Carga local mediante Transformers con trust_remote_code=True y comprobaciones de activación identidad verificadas.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo thinking.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación en arquitecturas eficientes: comparar la curva de NLL de FFN bilineales frente a SwiGLU sobre los mismos datos Dolmino para evaluar si la activación bilineal compensa la pérdida de expresividad del control.
- Estudio de annealing de activación: reproducir el annealing de Swish normalizado durante 50M tokens y medir su efecto en la estabilidad del entrenamiento frente a la identidad directa.
- Ablación controlada de la FFN: usar la revisión bilinear-ffn-only-25m, con exactamente 98.304.000 parámetros FFN entrenables y el resto congelado, para aislar el impacto de la FFN en el rendimiento.
- Destilación de logits: emplear cold-turkey-distill-100m como referencia para experimentos de destilación con profesor congelado y mezcla KL/CE.
- Cuantización extrema: utilizar los informes de PTQ ternaria y Hadamard + SimpleGate como base para diseñar esquemas de cuantización de bajo bit en FFN de modelos pequeños.
- Recuperación de checkpoints: aplicar la receta de inicialización peri-norm-aware y los manifiestos publicados para reproducir la recuperación desde el checkpoint final del base con KL y PPL medidos.
- Validación de reproducibilidad: verificar los SHA256 del Hub y las notas de reproducibilidad para auditar los tres endpoints finales.

## Benchmarks y rendimiento

Los únicos datos publicados son métricas de recuperación de los tres endpoints finales (KL con T=1 en held-out y perplejidad):

| Revision | Tokens de recuperación | KL held-out (T=1) | PPL |
|---|---:|---:|---:|
| final-bilinear-ffn-only-25m | 25.034.752 | 0,238098 | 22,8760 |
| final-bilinear-ffn-only-50m | 50.003.968 | 0,216878 | 22,3633 |
| final-bilinear-all-75m | 75.038.720 | 0,204463 | 22,4807 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1,1 GB solo para pesos (275M × 4 bytes), más overhead de activaciones y caché KV; el repo completo ocupa 16,1 GB por acumulación de revisiones.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP32 en lotes pequeños; A100, H100 o RTX 4090 sobran para este tamaño.
- Cabe en GPU de consumo: sí, en GTX 1660, RTX 3060, RTX 4060 y superiores.
- Opciones de despliegue: Transformers con trust_remote_code=True (verificado por el autor); no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI, y el uso de custom_code puede complicar la integración en esos motores.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---|---|---|---|
| olmicro-275m-bilinear | 275M | no disponible | apache-2.0 | Hugging Face, múltiples revisiones | Derivado experimental con FFN bilineales y PTQ simulada |
| allenai/olmicro-275m-base | 275M | no disponible | no disponible en la información | Hugging Face | Modelo base del que deriva; sin modificaciones de FFN |
| Modelos de 275M tipo SmolLM2-360M | ~360M | 8K típico | Apache 2.0 | Hugging Face | Alternativa de propósito general; no directamente comparable en objetivos |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas; la comparativa es estructural.

## Limitaciones y advertencias

- Modelo experimental de investigación: no está pensado para uso en producción ni para tareas de propósito general.
- Sesgos conocidos: no documentados; hereda los del corpus Dolmino y del modelo base, sin evaluación de sesgos publicada.
- Riesgo de alucinación: alto en uso generativo, dado el tamaño reducido y la ausencia de evaluación de calidad.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están disponibles en la información proporcionada.
- Licencia apache-2.0 permite uso comercial, pero el modelo depende de custom_code y de trust_remote_code=True, lo que implica revisar el código remoto antes de desplegarlo.
- Los resultados de cuantización son simulaciones PTQ; no hay kernels CPU ni QAT publicados, por lo que no debe asumirse un speedup real.
- El control SwiGLU se detuvo a los 50M tokens por aumento de NLL, lo que limita la comparación a esa longitud.
- No se publican datos en bruto ni estado del optimizador, lo que restringe la reproducibilidad completa del entrenamiento.
- El repositorio de 16,1 GB contiene múltiples revisiones; debe seleccionarse explícitamente la revisión deseada al descargar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mmalicki/olmicro-275m-bilinear
- Revisión annealing-100m: https://huggingface.co/mmalicki/olmicro-275m-bilinear/tree/annealing-100m
- Revisión annealing-50m: https://huggingface.co/mmalicki/olmicro-275m-bilinear/tree/annealing-50m
- Revisión bilinear-100m: https://huggingface.co/mmalicki/olmicro-275m-bilinear/tree/bilinear-100m
- Revisión bilinear-50m: https://huggingface.co/mmalicki/olmicro-275m-bilinear/tree/bilinear-50m
- Revisión swiglu-50m: https://huggingface.co/mmalicki/olmicro-275m-bilinear/tree/swiglu-50m
- Revisión bilinear-ffn-only-25m: https://huggingface.co/mmalicki/olmicro-275m-bilinear/tree/bilinear-ffn-only-25m
- Revisión cold-turkey-distill-100m: https://huggingface.co/mmalicki/olmicro-275m-bilinear/tree/cold-turkey-distill-100m
- Informe PTQ ternaria: https://huggingface.co/mmalicki/olmicro-275m-bilinear/blob/main/experiment/ternary_ptq/REPORT.md
- Informe Hadamard PTQ: https://huggingface.co/mmalicki/olmicro-275m-bilinear/blob/main/experiment/hadamard_ternary/REPORT.md
- Receta QAT congelada: https://huggingface.co/mmalicki/olmicro-275m-bilinear/blob/main/experiment/hadamard_ternary/qat_start_manifest.json
- Modelo base: https://huggingface.co/allenai/olmicro-275m-base
