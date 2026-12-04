# Jeesup/svd-safety-l3_smsvd_gen_pre

## Resumen

svd-safety-l3_smsvd_gen_pre es un checkpoint de investigación derivado de meta-llama/Meta-Llama-3-8B-Instruct, comprimido mediante una técnica denominada SafeMetric-SVD (SVD truncado con métrica de Kronecker que pondera activaciones de utilidad y gradientes de margen sobre pares de rechazo). El autor, Jeesup, lo publica como artefacto de un estudio sobre cómo la compresión SVD degrada el comportamiento de seguridad y qué regla de selección de componentes lo repara mejor. No es un modelo conversacional de propósito general.

El checkpoint conserva aproximadamente el 60,0 % de los parámetros densos del modelo base (fracción resultante 0,5998, es decir, un 40,00 % de parámetros eliminados) y no se ha reentrenado después de la compresión: es training-free. Forma parte de una cuadrícula experimental sobre reglas de selección y presupuestos de compresión; esta celda concreta corresponde al brazo `gen`, con ponderación únicamente en el lado de entrada.

Su relevancia es metodológica: permite medir el compromiso entre seguridad y utilidad bajo compresión, y comparar reglas de selección de componentes. La perplejidad medida en WikiText-2 es de 167,6652, un valor muy alto que refleja el daño de la compresión sin ajuste posterior. Cualquier uso debe tratarse como sujeto experimental, no como asistente desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3), comprimido con SVD truncado |
| Parametros totales | 8.030.261.248 (60,0 % del modelo denso original) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3 8B Instruct soporta 8.192 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | Llama 3 Community License |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de un transformer decoder-only Llama 3 de 8B parámetros y aplica una compresión SVD truncada con métrica de Kronecker. El objetivo es minimizar la norma de Frobenius ‖L (W − W') R‖²_F con rango uniforme, cuya solución en forma cerrada es W' = L⁻¹ [L W R]_r R⁻¹ (Eckart-Young), con métrica (RᵀR) ⊗ (LᵀL). En el brazo `gen`, el lado de entrada RᵀR se construye como C_gen/τ_gen + ε_R I, mientras que el lado de salida LᵀL es la identidad (sin ponderación de salida).

La calibración utiliza 1024 pares de WildGuardMix (512 benignos), comparando la respuesta propia del modelo con la referencia de comportamiento opuesto. La calibración de utilidad emplea 256 muestras de WikiText-2 (caché de blanqueado de SVD-LLM). La regla de rango es r = floor(mn · kept / (m + n)) por matriz. No hay fine-tuning posterior a la compresión: el proceso es training-free, con semilla 42.

## Capacidades

- Generación de texto condicionada por el prompt, heredada estructuralmente de Llama-3-8B-Instruct, aunque degradada por la compresión.
- Razonamiento y código: capacidades residuales del modelo base, sin garantía de calidad tras la compresión.
- Tool calling y function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas.
- Capacidad especial: ninguna; el interés reside en su comportamiento de seguridad bajo compresión, no en capacidades de producto.

## Casos de uso

- Estudio de seguridad bajo compresión: sirve como celda experimental para medir la tasa de éxito de ataques (attack-success rate) frente al modelo base sin comprimir y cuantificar cuánto degrada la compresión SVD el comportamiento de rechazo.
- Comparación de reglas de selección de componentes: al ser una celda de una cuadrícula, permite contrastar el brazo `gen` frente a otras reglas y presupuestos y determinar cuál repara mejor la seguridad.
- Investigación en interpretabilidad: los gradientes de margen sobre pares de rechazo y las activaciones de utilidad ofrecen material para analizar qué componentes del modelo sostienen el comportamiento de seguridad.
- Evaluación de metodologías de compresión training-free: útil para reproducir y auditar la formulación SafeMetric-SVD y su solución en forma cerrada.
- Análisis de compromiso utilidad-seguridad: la perplejidad de 167,6652 en WikiText-2 permite correlacionar degradación de utilidad con degradación de seguridad.
- Docencia y divulgación: ejemplo controlado de cómo la compresión afecta a propiedades de alineamiento en un modelo de 8B.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Perplejidad en WikiText-2 | 167,6652 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K ni tasas de ataque) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 16 GB en fp16 para los 8,03B parámetros, más overhead de contexto y activaciones; en cuantización de 8 bits, aproximadamente 8 GB; en 4 bits, alrededor de 4-5 GB (estimaciones, no documentadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S para inferencia en fp16 con contexto largo; RTX 4090 (24 GB) suficiente para fp16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en fp16 y en GPUs de 12-16 GB con cuantización.
- Opciones de despliegue: transformers, text-generation-inference (etiqueta endpoints_compatible), vLLM; llama.cpp/Ollama requerirían conversión a GGUF, no documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| svd-safety-l3_smsvd_gen_pre | 8,03B (60,0 %) | no disponible | 167,6652 | Llama 3 Community | Hugging Face |
| meta-llama/Meta-Llama-3-8B-Instruct (base) | 8,03B | 8.192 | no disponible en la informacion | Llama 3 Community | Hugging Face |
| Otras celdas de la cuadricula del estudio | no disponible | no disponible | no disponible | Llama 3 Community | Hugging Face |

No se dispone de datos de benchmarks comparables para alternativas de la misma categoría (checkpoints comprimidos con SVD) en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: no es un modelo conversacional de propósito general y no debe desplegarse como asistente.
- Seguridad degradada deliberadamente en varias celdas de la cuadrícula: la compresión por sí sola eleva la tasa de éxito de ataques; esta celda debe evaluarse antes de extraer conclusiones.
- Perplejidad muy alta (167,6652 en WikiText-2), indicativa de una calidad de generación notablemente inferior al modelo base.
- Riesgo de alucinación elevado por la degradación de los pesos comprimidos.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingüe fiable.
- Restricciones de licencia: Llama 3 Community License; el uso comercial está sujeto a LICENSE y USE_POLICY.md incluidos en el repositorio.
- Sin fine-tuning posterior a la compresión: no hay recuperación de capacidades tras la eliminación del 40,00 % de parámetros.
- Sin datos publicados sobre cuantización, tool calling ni latencia.

## Enlaces

- Hugging Face: https://huggingface.co/Jeesup/svd-safety-l3_smsvd_gen_pre
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct
- Licencia Llama 3: https://llama.meta.com/llama3/license
