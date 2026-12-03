# Jeesup/svd-safety-l3_smsvd_nll_pre

## Resumen

svd-safety-l3_smsvd_nll_pre es un checkpoint de investigación derivado de meta-llama/Meta-Llama-3-8B-Instruct, publicado por el usuario Jeesup en Hugging Face. No es un modelo conversacional de propósito general, sino un artefacto experimental: una versión del modelo base comprimida mediante una técnica propietaria denominada SafeMetric-SVD, que aplica una SVD truncada con métrica de Kronecker para eliminar el 40 % de los parámetros densos, conservando el 60,0 % (fracción resultante 0,5998). El modelo resultante mantiene 8.030.261.248 parámetros en formato safetensors, por lo que la compresión afecta al rango de las matrices, no al recuento nominal de pesos.

El objetivo del autor es estudiar cómo la compresión basada en SVD degrada el comportamiento de seguridad de un LLM alineado y qué regla de selección de componentes repara mejor ese daño. Este checkpoint concreto corresponde a la variante `nll` de una rejilla de experimentos sobre reglas de selección y presupuestos de compresión, con semilla 42. La compresión se realiza sin reentrenamiento posterior (training-free), de modo que el modelo no ha sido ajustado después de la poda de rango.

Es relevante para investigadores en interpretabilidad, compresión de modelos y seguridad de LLM que necesiten un punto de comparación reproducible sobre el trade-off entre utilidad (perplejidad en WikiText-2) y robustez frente a ataques de jailbreak. No debe emplearse como asistente desplegable: el propio autor advierte que varias variantes de la rejilla están deliberadamente degradadas en seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3), comprimido con SVD truncada de métrica de Kronecker (SafeMetric-SVD) |
| Parametros totales | 8.030.261.248 (fracción retenida 0,5998 respecto al denso) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base Llama 3 8B Instruct soporta 8.192 tokens) |
| Tipos de cuantizacion | no disponible; pesos publicados en safetensors (fp16/bf16 presumiblemente, no confirmado) |
| Idiomas soportados | no disponible |
| Licencia | Meta Llama 3 Community License (incluye LICENSE y USE_POLICY.md en el repositorio) |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Meta-Llama-3-8B-Instruct |
| Tamano del repositorio | 16,1 GB |
| Semilla | 42 |
| Descargas / likes | 375 / 0 |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Llama 3 de 8B parámetros (transformer decoder-only con atención causal estándar) y le aplica una compresión por SVD truncada con una métrica definida como (R^T R) ⊗ (L^T L), resolviendo el problema min_W' ‖L (W − W') R‖_F^2 con rango uniforme y solución en forma cerrada tipo Eckart-Young: W' = L^-1 [L W R]_r R^-1. La regla de rango es r = floor(mn · kept / (m + n)) por matriz, lo que distribuye el presupuesto de parámetros de forma homogénea entre las matrices.

La innovación está en la elección de las matrices de ponderación L y R. El lado de entrada (R^T R) combina covarianzas de activaciones en posiciones de pares de rechazo (C_gen/tau_gen), regularización identidad (eps_R I) y un término de frontera (0,5 · C_bnd/tau_bnd). El lado de salida (L^T L) es I + 1,0 · G/tau_G, donde G es la suma de gradientes de salida `nll` sobre pares de rechazo, normalizada por una traza global. La calibración usa 1.024 prompts de WildGuardMix (512 benignos), comparando la respuesta propia del modelo con una referencia de comportamiento opuesto, y para la utilidad se emplea WikiText-2 con 256 muestras (caché de blanqueo de SVD-LLM). No hay fine-tuning posterior a la compresión: es un procedimiento training-free.

## Capacidades

- Generación de texto autoregresiva heredada del modelo base Llama 3 8B Instruct.
- Razonamiento y respuesta conversacional multi-turno, condicionados por la degradación introducida por la compresión.
- Capacidad de rechazo de peticiones dañinas, objeto central del estudio: la variante `nll` busca preservar el margen de rechazo en pares de calibración.
- No se documenta soporte de tool calling ni function calling en la información proporcionada.
- No se documenta soporte de agentes o razonamiento multi-paso más allá de lo heredado del base.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Investigación sobre compresión de LLM: sirve como celda de una rejilla experimental para medir cómo varía la perplejidad y la tasa de éxito de ataque al reducir parámetros con SafeMetric-SVD.
- Estudio de seguridad y alineación: permite cuantificar la degradación del comportamiento de rechazo tras la compresión y comparar reglas de selección de componentes (variantes `nll`, `gen`, `bnd`, etc.).
- Reproducibilidad de experimentos: con semilla 42 y receta documentada, otro equipo puede replicar la compresión y verificar la perplejidad de 90,2590 en WikiText-2.
- Benchmarking de métodos de compresión: punto de comparación frente a SVD-LLM, poda estructurada o cuantización, usando la misma métrica de utilidad y seguridad.
- Análisis de interpretabilidad: el uso de gradientes de pares de rechazo permite estudiar qué direcciones de las matrices de pesos codifican el comportamiento de seguridad.
- Docencia y divulgación: ejemplo concreto de artefacto de investigación que ilustra el trade-off seguridad-utilidad sin necesidad de infraestructura de entrenamiento.
- No se recomienda su uso en producción, atención al cliente, generación de código ni ningún despliegue orientado a usuarios finales.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Perplejidad en WikiText-2 | 90,2590 |

No se han publicado resultados de benchmarks de seguridad (tasa de éxito de ataque), MMLU, HumanEval ni GSM8K en la información disponible. El autor no proporciona comparación numérica con el modelo base ni con otras celdas de la rejilla en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 16 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, 18-20 GB para contexto moderado.
- VRAM estimada en cuantización de 8 bits: unos 8-9 GB; en 4 bits, unos 5-6 GB (no se publican GGUF oficiales, habría que generarlos).
- GPU recomendadas: A100 40/80 GB, H100, L40S para fp16 con contexto largo; RTX 4090 (24 GB) para fp16 con contexto corto o para cuantizaciones de 8 bits.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) en fp16 con contexto limitado, y en GPUs de 8-12 GB si se cuantiza a 4 bits.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y potencialmente vLLM o llama.cpp previa conversión a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| svd-safety-l3_smsvd_nll_pre | 8,03 B (60 % denso) | no disponible | 90,2590 | Llama 3 Community | Hugging Face (375 descargas) |
| meta-llama/Meta-Llama-3-8B-Instruct | 8,03 B | 8.192 tokens | no disponible en esta ficha | Llama 3 Community | Hugging Face, ampliamente usado |
| SVD-LLM sobre Llama 3 8B (referencia metodológica) | variable según presupuesto | 8.192 tokens | no disponible | Llama 3 Community | Repositorio de investigación |

La comparación directa con el modelo base en perplejidad no puede realizarse porque el autor no publica el valor de referencia en la model card. La alternativa metodológica más cercana es SVD-LLM, cuya caché de blanqueo se reutiliza en este trabajo; no se dispone de cifras comparables publicadas en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación, no un asistente desplegable: el autor lo declara explícitamente y advierte de que varias celdas de la rejilla están degradadas en seguridad de forma deliberada.
- La compresión por sí sola eleva la tasa de éxito de ataques de jailbreak; este checkpoint puede ser más vulnerable que Llama-3-8B-Instruct original.
- Perplejidad en WikiText-2 de 90,2590, notablemente alta para un modelo de 8B, lo que indica pérdida de calidad de lenguaje tras la compresión.
- Riesgo de alucinación incrementado por la poda de rango y la ausencia de fine-tuning posterior.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingüe equiparable al base.
- Longitud de contexto no confirmada en la model card; se hereda presumiblemente del base, pero no está verificado.
- Restricciones de licencia: Meta Llama 3 Community License, con obligaciones de atribución ("Built with Meta Llama 3") y políticas de uso aceptable en USE_POLICY.md; revisar antes de cualquier uso comercial.
- No apto para producción sin una evaluación propia de seguridad y utilidad, tal como recomienda el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jeesup/svd-safety-l3_smsvd_nll_pre
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct
- Licencia Meta Llama 3: https://llama.meta.com/llama3/license/
- Política de uso de Meta Llama 3: https://llama.meta.com/llama3/use-policy/
- WildGuardMix (dataset de calibración): https://huggingface.co/datasets/allenai/wildguardmix
- SVD-LLM (referencia metodológica citada): no disponible enlace directo en la información proporcionada
