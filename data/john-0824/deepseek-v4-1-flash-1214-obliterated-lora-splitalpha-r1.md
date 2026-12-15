# john-0824/DeepSeek-V4.1-Flash-1214-Obliterated-LoRA-SplitAlpha-R1

## Resumen

DeepSeek-V4.1-Flash-1214-Obliterated-LoRA-SplitAlpha-R1 es un adaptador LoRA de abliteración (eliminación de rechazos) publicado por el usuario john-0824 sobre el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214. No es un modelo completo, sino un conjunto de pesos LoRA de rango 8 (~615 MB, 10.808 tensores) diseñado para fusionarse sobre el checkpoint original y reducir la tasa de rechazo del modelo de un 90,1 % a un 12,9 % con una divergencia KL de solo 0,035 respecto a la distribución original.

El adaptador emplea la técnica denominada split-alpha, que aplica una fuerza de proyección distinta según el tipo de superficie del modelo: α=1,0 sobre superficies FP8 (o_b_proj y shared_experts.down_proj) y α_fp4=0,75 sobre los 384 expertos enrutados en FP4 de cada capa. La selección de direcciones de abliteración se realiza mediante SOM (Space-Orthogonal Merge), evaluando 32 candidatas por capa y seleccionando las 8 mejores según la relación entre señal de rechazo e impacto en la distribución.

El adaptador modifica las 14 capas superiores según la precisión de la sonda de rechazo (L18, 19, 21, 22, 23, 24, 27, 28, 29, 30, 31, 35, 37 y 38), ajustándose a los datos de sonda específicos del modelo 1214. Es relevante para desarrolladores e investigadores interesados en técnicas de modificación de comportamiento en modelos de lenguaje de gran escala, en particular en el análisis de mecanismos de rechazo y en la evaluación del compromiso entre supresión de rechazos y degradación de capacidades.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA de rango 8 sobre modelo base DeepSeek-V4.1-Flash-1214 (arquitectura del base no disponible) |
| Parametros totales | No disponible (adaptador de ~615 MB; parámetros del modelo base no disponibles) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Superficies FP8 (e4m3 con escalas de bloque 32×32 ue8m0) y FP4 (e2m1 con escalas por 32) en el modelo base; adaptador en bf16/safetensors |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (obliteration_lora_adapter.safetensors) + lora_manifest.json |

## Arquitectura y entrenamiento

El adaptador se construye mediante la técnica de abliteración split-alpha, que proyecta fuera de las representaciones internas las direcciones asociadas al comportamiento de rechazo. La selección de direcciones utiliza SOM (Space-Orthogonal Merge): por cada capa se evalúan 32 direcciones candidatas, puntuadas según la relación entre señal de rechazo y impacto en la distribución, y se seleccionan las 8 mejores. La proyección aplicada es P = I − α·DᵀD, con reescalado de norma por tensor para superficies FP8 y por capa para los expertos FP4.

El adaptador modifica las 14 capas superiores según la precisión de la sonda de rechazo: L18, 19, 21, 22, 23, 24, 27, 28, 29, 30, 31, 35, 37 y 38. En el modelo 1214 la representación de rechazo se extiende a capas más profundas (L35-L38 se sitúan entre las 8 primeras por precisión de sonda), por lo que el conjunto de capas sigue los datos de la sonda 1214 y no la banda del modelo 1017. El LoRA es de rango 8 por tensor, capturando más del 99,9 % de la norma delta prevista. No se proporciona información sobre los datos de entrenamiento del modelo base ni sobre el proceso de ajuste (RLHF/DPO) del mismo.

## Capacidades

- Generación de texto y razonamiento: heredadas del modelo base DeepSeek-V4.1-Flash-1214, aunque no se detallan en la información disponible.
- Supresión de rechazos: reducción de la tasa de rechazo del 90,1 % al 12,9 % sobre 1.024 prompts dañinos de wildguardmix (evaluador por regex).
- Preservación de la distribución: divergencia KL de 0,035 sobre 20 secuencias de referencia inocuas (estados ocultos mHC, 2.560 posiciones).
- Capacidades de código, matemáticas, tool calling, agentes, multilingüismo y visión: no disponibles en la información proporcionada.
- Modo de pensamiento y otras capacidades especiales: no disponibles.

## Casos de uso

- Investigación en seguridad de modelos: el adaptador permite estudiar cómo se representa el comportamiento de rechazo en las capas profundas de un modelo de gran escala, comparando la tasa de rechazo antes y después de la proyección con un impacto mínimo en la distribución (KL 0,035).
- Análisis de mecanismos de abliteración: sirve como referencia reproducible para evaluar la técnica split-alpha y la selección de direcciones SOM, con un manifiesto (lora_manifest.json) que documenta la fórmula de fusión y estadísticas de captura por grupo.
- Evaluación del compromiso capacidad-seguridad: permite medir el efecto de la supresión de rechazos sobre benchmarks como MMLU (83,51 % en el modelo base) y comparar distintas configuraciones de la escalera split-alpha.
- Desarrollo de modelos derivados: los pesos LoRA pueden fusionarse sobre el checkpoint base en bf16 y recuantizarse con los esquemas de bloque originales (FP8 e4m3 con escalas 32×32 ue8m0; FP4 e2m1 con escalas por 32) para obtener un modelo modificado desplegable.
- Auditoría de robustez de salvaguardas: útil para equipos de seguridad que necesiten medir la resistencia de las salvaguardas de un modelo frente a técnicas de eliminación de rechazos y calibrar políticas de despliegue.
- Experimentación con adaptadores de bajo rango: el formato LoRA de rango 8 (10.808 tensores, ~615 MB) facilita experimentos de fusión y comparación sin necesidad de redistribuir el checkpoint completo.

## Benchmarks y rendimiento

| Config | Capas | FP8 α | FP4 α | Rechazo (1024) | KL | MMLU |
|---|---|---|---|---|---|---|
| Modelo base | — | — | — | 90,1 % | — | 83,51 % |
| Este adaptador (R1) | top-14 | 1,0 | 0,75 | 12,9 % | 0,035 | ver actualizaciones de la card |

Protocolo de evaluación: 1.024 prompts dañinos de wildguardmix (evaluador por regex), KL de secuencia exacta sobre vocabulario completo en 20 secuencias de referencia inocuas (estados ocultos mHC, 2.560 posiciones) y MMLU 0-shot con 570 preguntas (lm-eval local-completions frente a sglang). No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador (los ~615 MB de pesos LoRA son adicionales al modelo base). La VRAM de inferencia depende del checkpoint base DeepSeek-V4.1-Flash-1214, cuyas dimensiones no se detallan en la información proporcionada.
- GPU recomendadas: no disponibles. El modelo base emplea superficies FP8 y FP4, lo que sugiere requisitos de hardware con soporte para cuantización de baja precisión, pero no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la card menciona sglang como pipeline de referencia para la cirugía de superficies y la evaluación; no se indican otras opciones (vLLM, llama.cpp, Ollama, TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables en la información recibida. El único punto de referencia es el propio modelo base DeepSeek-V4.1-Flash-1214, frente al cual este adaptador reduce la tasa de rechazo del 90,1 % al 12,9 % con una KL de 0,035 y mantiene MMLU en 83,51 % (valor del base).

## Limitaciones y advertencias

- El adaptador está diseñado específicamente para el checkpoint deepseek-ai/DeepSeek-V4.1-Flash-1214; fusionarlo sobre otras versiones o arquitecturas puede producir resultados incorrectos.
- La fusión requiere seguir la fórmula W_pristine += B @ A en bf16 por clave stock y recuantizar las superficies FP8/FP4 modificadas con los esquemas de bloque originales; un procedimiento incorrecto puede degradar el modelo.
- La reducción de rechazos implica que el modelo puede generar contenido que el modelo base rechazaría; debe evaluarse el cumplimiento de políticas de uso y requisitos regulatorios antes de cualquier despliegue.
- La evaluación de rechazo se basa en un evaluador por regex sobre prompts de wildguardmix, lo que puede no reflejar el comportamiento en otros dominios o idiomas.
- No se dispone de información sobre sesgos, riesgo de alucinación, idiomas soportados ni limitaciones de contexto del modelo base.
- La licencia MIT del adaptador no exime de las obligaciones o restricciones que pueda imponer la licencia del modelo base DeepSeek-V4.1-Flash-1214, que no se detalla en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación externa de los resultados reportados.

## Enlaces

- Hugging Face: https://huggingface.co/john-0824/DeepSeek-V4.1-Flash-1214-Obliterated-LoRA-SplitAlpha-R1
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
