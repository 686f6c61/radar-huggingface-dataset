# Jeesup/svd-safety-l3_smsvd_pc_pre

## Resumen

svd-safety-l3_smsvd_pc_pre es un checkpoint de investigación derivado de meta-llama/Meta-Llama-3-8B-Instruct, publicado por el usuario Jeesup en Hugging Face. No es un modelo de propósito general, sino un artefacto experimental: una versión del Llama-3-8B-Instruct comprimida mediante SafeMetric-SVD (una variante de SVD truncado con métrica de Kronecker) hasta conservar el 60,0 % de los parámetros densos, es decir, eliminando un 40,00 % de los mismos. El resultado son 8.030.261.248 parámetros reales según los safetensors del repositorio.

El interés del checkpoint reside en su metodología: la selección de componentes a comprimir se guía por activaciones de utilidad y por gradientes del margen de pares de rechazo (refusal pairs), con el objetivo de estudiar cómo la compresión SVD degrada el comportamiento de seguridad y qué regla de selección de componentes lo repara mejor. Se trata de una celda concreta (el brazo `pc`) dentro de una rejilla de reglas de selección y presupuestos de compresión.

Es relevante ahora porque la compresión de modelos es una vía habitual para reducir costes de inferencia, y este trabajo cuantifica explícitamente el coste en seguridad que ello implica. La compresión se aplica sin fine-tuning posterior (training-free), lo que lo convierte en un sujeto de estudio controlado más que en un asistente desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3), con matrices comprimidas por SVD truncado |
| Parametros totales | 8.030.261.248 (fracción retenida 0,5998 respecto al denso) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada del modelo base Llama-3-8B-Instruct, sin confirmar) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Llama 3 Community License |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Meta-Llama-3-8B-Instruct |
| Regla de compresion | SafeMetric-SVD, 40,00 % de parámetros eliminados |
| Semilla | 42 |
| Brazo de la rejilla | `pc` |
| Pares de calibración | 1024 prompts de WildGuardMix (512 benignos) |
| Calibración de utilidad | WikiText-2, 256 muestras |
| Regla de rango | r = floor(mn * kept / (m + n)) por matriz |

## Arquitectura y entrenamiento

La arquitectura de partida es un transformer decoder-only de la familia Llama 3 con 8B parámetros. Sobre ella se aplica una compresión por SVD truncado con métrica de Kronecker: el objetivo es minimizar ‖L (W − W') R‖²_F con rango uniforme, cuya solución en forma cerrada es W' = L⁻¹ [L W R]_r R⁻¹ (Eckart-Young), con métrica (RᵀR) ⊗ (LᵀL). El lado de entrada RᵀR combina C_gen/τ_gen + ε_R I + 0,5 C_bnd/τ_bnd, calculado sobre activaciones en posiciones de pares de rechazo. El lado de salida LᵀL es I + 1,0 G/τ_G, donde G es la suma de gradientes de salida `pc` de los pares de rechazo, normalizada por una traza global.

No hay fine-tuning posterior a la compresión: el checkpoint es training-free. La calibración usa 1024 prompts de WildGuardMix (512 benignos), comparando la respuesta propia del modelo con una referencia de comportamiento opuesto, y una caché de blanqueado SVD-LLM sobre 256 muestras de WikiText-2 para la utilidad. El rango por matriz se fija con la regla r = floor(mn * kept / (m + n)). No se especifican en la información disponible el número de tokens de entrenamiento original del modelo base ni detalles de RLHF/DPO más allá de lo que corresponde a Llama-3-8B-Instruct.

## Capacidades

- Generación de texto conversacional heredada del modelo base Llama-3-8B-Instruct, sujeta a la degradación introducida por la compresión.
- Razonamiento y código: capacidades del modelo base presumiblemente presentes, pero no verificadas ni documentadas para este checkpoint.
- Tool calling / function calling: no documentado para este checkpoint.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas (idiomas no disponibles).
- Capacidad especial: ninguna; el checkpoint está diseñado como sujeto experimental para medir el equilibrio seguridad/utilidad bajo compresión, no como asistente.

## Casos de uso

- Estudio académico del impacto de la compresión SVD en la seguridad: usar este checkpoint como una celda de la rejilla para medir la tasa de éxito de ataques (attack-success rate) frente al modelo denso y a otras reglas de selección de componentes. Es adecuado porque el autor lo publica explícitamente como artefacto de investigación.
- Reproducción de experimentos de compresión training-free: permite replicar el pipeline SafeMetric-SVD con semilla 42 y comparar la perplejidad en WikiText-2 (86,3366) con la del modelo base.
- Evaluación de reglas de selección de componentes: al ser el brazo `pc`, sirve para contrastar frente a otros brazos de la rejilla y determinar qué regla repara mejor el comportamiento de rechazo tras comprimir.
- Análisis de interpretabilidad de refusal pairs: los pares de calibración y los gradientes de margen permiten estudiar qué direcciones de las matrices de pesos están asociadas al comportamiento de rechazo.
- Benchmark de robustez frente a jailbreaks: útil como modelo degradado de control en pruebas de red teaming que comparen modelos comprimidos y densos.
- Docencia y formación en compresión de modelos: ejemplo concreto de SVD truncado con métrica de Kronecker y solución en forma cerrada, útil para ilustrar el método Eckart-Young en un caso real.
- No se recomienda su uso en producción, atención al cliente ni generación de código en pipelines reales, dado que el propio autor advierte que varias celdas de la rejilla están deliberadamente degradadas en seguridad.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Perplejidad en WikiText-2 | 86,3366 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, tasas de ataque) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 8.030.261.248 parámetros, en precisión completa (fp16) requeriría aproximadamente 16 GB de pesos, más overhead de activaciones y caché KV; en cuantizaciones de 8 bits o 4 bits bajaría sustancialmente, pero no se documentan cuantizaciones para este checkpoint.
- GPU recomendadas: no especificadas por el autor. Por tamaño, encajaría en GPUs con 24 GB o más (RTX 4090, A10G, L40S, A100) en fp16, sujeto a verificación empírica.
- ¿Cabe en GPU de consumo? Probablemente en RTX 4090 (24 GB) en fp16 con contexto moderado; en GPUs de 16 GB requeriría cuantización, no documentada.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag endpoints_compatible). No se documentan GGUF, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Jeesup/svd-safety-l3_smsvd_pc_pre | 8.030.261.248 (60 % del denso) | no disponible | Llama 3 | Hugging Face (371 descargas) | Artefacto de investigación, training-free |
| meta-llama/Meta-Llama-3-8B-Instruct | 8B | 8K (modelo base) | Llama 3 | Hugging Face | Modelo denso de referencia, asistente desplegable |
| Otros brazos de la rejilla del mismo autor | ~8B comprimidos | no disponible | Llama 3 | Hugging Face | Distintas reglas de selección de componentes |

No se dispone de datos de rendimiento comparativo más allá de la perplejidad en WikiText-2.

## Limitaciones y advertencias

- El propio autor advierte que varias celdas de la rejilla están deliberadamente degradadas en seguridad: la compresión por sí sola eleva la tasa de éxito de ataques.
- No es un modelo de propósito general ni un asistente desplegable; debe tratarse como sujeto experimental.
- Riesgo de alucinación: no cuantificado, pero la compresión agresiva (40 % de parámetros eliminados) y la ausencia de fine-tuning posterior probablemente lo incrementan.
- Perplejidad en WikiText-2 de 86,3366, notablemente superior a la del modelo denso de referencia, lo que indica degradación de la calidad del lenguaje.
- Idiomas soportados no documentados; no se garantiza cobertura multilingüe.
- Restricciones de licencia: Llama 3 Community License; el uso comercial está sujeto a los términos de `LICENSE` y `USE_POLICY.md` incluidos en el repositorio.
- No hay información sobre cuantizaciones, tool calling ni comportamiento en agentes; cualquier uso en producción exige evaluación propia previa.
- Fecha de creación del repositorio indicada como 2026-12-03, lo que conviene verificar antes de citarlo.

## Enlaces

- Hugging Face: https://huggingface.co/Jeesup/svd-safety-l3_smsvd_pc_pre
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct
- Licencia Llama 3 (incluida en el repositorio): `LICENSE` y `USE_POLICY.md`
- No se han encontrado en la información disponible enlaces a papers, blogs, repositorios o demos adicionales.
