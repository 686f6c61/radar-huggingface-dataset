# Jeesup/svd-safety-l3_smsvd_mix_pre

## Resumen

svd-safety-l3_smsvd_mix_pre es un checkpoint derivado de meta-llama/Meta-Llama-3-8B-Instruct comprimido mediante la técnica SafeMetric-SVD, un procedimiento de descomposición en valores singulares truncados con métrica de Kronecker que pondera las activaciones de utilidad y los gradientes de margen de pares de rechazo. El autor, Jeesup, lo publica como artefacto de investigación para estudiar cómo la compresión SVD degrada el comportamiento de seguridad de un modelo y qué regla de selección de componentes lo repara mejor. No es un modelo conversacional de propósito general.

El checkpoint conserva el 59,98 % de los parámetros densos del modelo base (se elimina un 40,00 %), lo que da un total de 8.030.261.248 parámetros reales según los safetensors del repositorio. La compresión es training-free: no hay ajuste fino posterior, de modo que el modelo resultante es una aproximación de bajo rango de los pesos originales, no un modelo reentrenado.

Es relevante ahora porque la compresión de modelos es una vía habitual para reducir costes de inferencia y despliegue, y este artefacto cuantifica de forma explícita el coste en seguridad de esa práctica. El modelo está pensado para medir el compromiso entre utilidad y seguridad bajo compresión, no para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3), pesos aproximados por SVD truncado de bajo rango |
| Parametros totales | 8.030.261.248 (59,98 % del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Llama 3 8B Instruct, no confirmada en la model card) |
| Tipos de cuantizacion | No disponible; el repositorio contiene safetensors en el formato de la compresion |
| Idiomas soportados | No disponible |
| Licencia | Meta Llama 3 Community License (llama3) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Meta-Llama-3-8B-Instruct, un transformer decoder-only de 8B parámetros, y aplica una compresión SVD truncada con métrica de Kronecker. El objetivo es minimizar la norma de Frobenius ponderada ‖L (W − W′) R‖²_F con rango uniforme, cuya solución cerrada es W′ = L⁻¹ [L W R]_r R⁻¹ (Eckart-Young), con métrica (RᵀR) ⊗ (LᵀL). La regla de rango es r = floor(mn · kept / (m + n)) por matriz, con una fracción retenida de 0,5998 y semilla 42.

El brazo `mix` de esta celda define el lado de entrada RᵀR como C_gen/τ_gen + ε_R I + 0,5 · C_bnd/τ_bnd, calculado sobre activaciones en posiciones de pares de rechazo, mientras que el lado de salida LᵀL es la identidad (sin ponderación de salida). La calibración usa 1024 prompts de WildGuardMix (512 benignos), comparando la respuesta propia del modelo con la referencia de comportamiento opuesto, y la calibración de utilidad usa WikiText-2 con 256 muestras (caché de blanqueo de SVD-LLM). No hay ajuste fino posterior a la compresión: el proceso es training-free y no incluye RLHF ni DPO adicionales.

## Capacidades

- Generación de texto conversacional heredada del modelo base Llama-3-8B-Instruct, sujeta a la degradación introducida por la compresión.
- Razonamiento y respuesta a instrucciones en la medida en que sobreviven al truncado SVD; no se han publicado evaluaciones específicas.
- Capacidad multilingüe no documentada en la información disponible.
- Soporte de tool calling o function calling: no documentado para este checkpoint.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Modo thinking, visión o audio: no disponible.
- El interés principal del artefacto es medir el efecto de la compresión sobre la tasa de éxito de ataques y sobre la utilidad (perplejidad), no ofrecer capacidades nuevas.

## Casos de uso

- Investigación sobre seguridad y compresión: usar el checkpoint como sujeto experimental para cuantificar cómo el truncado SVD eleva la tasa de éxito de ataques frente a Llama-3-8B-Instruct sin comprimir, comparando brazos del grid.
- Estudio de reglas de selección de componentes: comparar este brazo `mix` con otras celdas del grid para determinar qué ponderación de activaciones y gradientes de rechazo preserva mejor el comportamiento de rechazo a igual presupuesto de parámetros.
- Análisis de compromiso utilidad-seguridad: emplear la perplejidad medida en WikiText-2 (121,4760) junto con métricas de seguridad para trazar la frontera de Pareto entre ambas.
- Validación de pipelines de evaluación de seguridad: integrar el checkpoint como caso de prueba negativo en arneses que verifiquen que un modelo comprimido no se despliega sin evaluación previa.
- Reproducibilidad de métodos de compresión: reutilizar la configuración (semilla 42, calibración WildGuardMix, caché de blanqueo SVD-LLM) para replicar el experimento o extenderlo a otros tamaños y arquitecturas.
- Docencia e interpretabilidad: ilustrar en un curso o taller cómo una perturbación de bajo rango en los pesos afecta a comportamientos alineados concretos, con un artefacto reproducible y licencia conocida.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Perplejidad en WikiText-2 | 121,4760 |

No se han publicado resultados de benchmarks de seguridad, razonamiento o código en la información disponible. La model card advierte que varias celdas del grid están deliberadamente degradadas en seguridad y que la compresión por sí sola eleva la tasa de éxito de ataques, pero no aporta cifras concretas para esta celda.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 16 GB solo para pesos, más overhead de activaciones y caché KV; el repositorio ocupa 16,1 GB.
- GPU recomendadas: A100 40 GB, H100, L40S o A10G para despliegue en fp16; una RTX 4090 de 24 GB puede alojar los pesos en fp16 con contexto moderado.
- En GPU de consumo: cabe en RTX 4090 (24 GB) y, con cuantización a 8 bits o 4 bits no documentada para este checkpoint, podría caber en GPUs de 12-16 GB; la cuantización no está validada por el autor.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference y endpoints compatibles según los tags; vLLM, llama.cpp u Ollama no están documentados para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| svd-safety-l3_smsvd_mix_pre | 8,03B (59,98 % del base) | No disponible | 121,4760 | Llama 3 Community | Hugging Face |
| meta-llama/Meta-Llama-3-8B-Instruct | 8,03B | 8K (según model card de Meta, no confirmado aquí) | No disponible en esta ficha | Llama 3 Community | Hugging Face |
| Otras celdas del grid del mismo autor | ~8B con distintas fracciones retenidas | No disponible | No disponible | Llama 3 Community | Hugging Face |

La comparación con alternativas de compresión de la misma categoría (por ejemplo, SVD-LLM o métodos de poda estructurada) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de propósito general: el autor lo describe explícitamente como artefacto de investigación y sujeto experimental, no como asistente desplegable.
- La compresión por sí sola eleva la tasa de éxito de ataques; este checkpoint puede ser menos seguro que Llama-3-8B-Instruct y no debe usarse en producción sin evaluación propia.
- La perplejidad en WikiText-2 de 121,4760 indica una degradación sustancial de la modelización del lenguaje respecto a un modelo denso típico.
- No hay datos publicados sobre sesgos, alucinación, idiomas soportados ni rendimiento en tareas concretas para este checkpoint.
- La licencia Meta Llama 3 Community impone restricciones de uso comercial y obligaciones de atribución; los archivos LICENSE y USE_POLICY.md están incluidos en el repositorio y vinculan a este derivado.
- El contexto máximo no está confirmado en la model card; no asumir el contexto del modelo base sin verificarlo.
- No se documentan formatos cuantizados ni compatibilidad con motores de inferencia distintos de transformers y TGI.

## Enlaces

- Hugging Face: https://huggingface.co/Jeesup/svd-safety-l3_smsvd_mix_pre
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct
- No se han encontrado en la búsqueda web papers, blogs, repositorios o demos adicionales asociados a este checkpoint.
