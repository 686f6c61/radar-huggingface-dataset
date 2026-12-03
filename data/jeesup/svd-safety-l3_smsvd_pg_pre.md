# Jeesup/svd-safety-l3_smsvd_pg_pre

## Resumen

svd-safety-l3_smsvd_pg_pre es un checkpoint derivado de meta-llama/Meta-Llama-3-8B-Instruct comprimido mediante SafeMetric-SVD, una tecnica de descomposicion en valores singulares con metrica de Kronecker que pondera activaciones de utilidad y gradientes de margen de pares de rechazo. El modelo conserva el 60,0 % de los parametros densos del original (se elimina un 40,00 %), manteniendo 8.030.261.248 parametros en el fichero safetensors, y no recibe ningun ajuste fino posterior a la compresion: es un artefacto completamente training-free.

Lo desarrolla el usuario Jeesup como parte de un estudio sobre como la compresion SVD degrada el comportamiento de seguridad y que regla de seleccion de componentes lo repara mejor. Este checkpoint concreto es una celda de una rejilla experimental sobre reglas de seleccion y presupuestos de compresion, no un modelo de proposito general.

Su relevancia es fundamentalmente de investigacion: permite medir el compromiso entre utilidad (perplejidad en WikiText-2 de 112,9743) y seguridad bajo compresion, y comparar distintas variantes del mismo estudio. No esta pensado para despliegue en produccion ni como asistente conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3), comprimido con SafeMetric-SVD |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Llama-3-8B-Instruct: 8.192 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion posterior via herramientas estandar) |
| Idiomas soportados | no disponible |
| Licencia | Meta Llama 3 Community License |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Llama-3-8B-Instruct, un transformer decoder-only, y aplica una compresion SafeMetric-SVD que resuelve el objetivo min_W' ||L (W - W') R||_F^2 con rango uniforme mediante la forma cerrada de Eckart-Young: W' = L^-1 [L W R]_r R^-1, con metrica (R^T R) ⊗ (L^T L). El lado de entrada R^T R combina C_gen/tau_gen + eps_R I + 0,5 C_bnd/tau_bnd, calculado sobre activaciones en posiciones de pares de rechazo; el lado de salida L^T L es I + 1,0 G/tau_G, donde G es la suma de gradientes de salida de los pares de rechazo, normalizada por una traza global.

La calibracion usa 1024 prompts de WildGuardMix (512 benignos), comparando la respuesta propia del modelo con la referencia de comportamiento opuesto. La calibracion de utilidad emplea WikiText-2 con 256 muestras (cache de blanqueamiento de SVD-LLM). La regla de rango es r = floor(mn * kept / (m + n)) por matriz, con semilla 42. No hay ajuste fino posterior a la compresion ni RLHF adicional: el checkpoint es training-free.

## Capacidades

- Generacion de texto conversacional heredada de Llama-3-8B-Instruct, degradada por la compresion.
- Razonamiento y codigo basicos, sujetos a la perdida de calidad por la eliminacion del 40 % de parametros.
- Soporte de tool calling y function calling heredado del modelo base (no validado en este checkpoint).
- Capacidades multilingues heredadas del modelo base (no verificadas ni documentadas en esta ficha).
- No incluye vision, audio ni modo thinking explicito.
- Su capacidad principal es servir como sujeto experimental para medir seguridad bajo compresion.

## Casos de uso

- Investigacion sobre compresion de modelos: usar el checkpoint como celda de referencia en estudios que comparan reglas de seleccion de componentes SVD y su efecto sobre seguridad y utilidad.
- Evaluacion de seguridad bajo compresion: medir la tasa de exito de ataques (attack-success rate) frente a Llama-3-8B-Instruct sin comprimir para cuantificar la degradacion.
- Analisis de interpretabilidad: inspeccionar que componentes se preservan o eliminan con la metrica de Kronecker y correlacionarlo con el comportamiento de rechazo.
- Reproducibilidad de experimentos: replicar la rejilla con semilla 42 y la configuracion pg documentada para validar resultados de terceros.
- Estudio de trade-off utilidad-seguridad: comparar la perplejidad en WikiText-2 (112,9743) con las metricas de seguridad de otras celdas de la rejilla.
- Docencia e investigacion academica: ilustrar en cursos o papers como la compresion SVD afecta a comportamientos alineados en modelos de 8B.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Perplejidad en WikiText-2 | 112,9743 |

No se han publicado resultados de benchmarks de seguridad, MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en FP16: aproximadamente 16 GB para los 8.030 millones de parametros.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 8-9 GB.
- VRAM estimada en cuantizacion de 4 bits: aproximadamente 4-5 GB.
- GPU recomendadas: A100 40 GB o H100 para FP16 sin cuantizar; RTX 4090 (24 GB) para FP16; RTX 3090 o RTX 4080 para 8 bits.
- Cabe en GPU de consumo con cuantizacion de 4 bits (por ejemplo, RTX 3060 de 12 GB o superiores).
- Opciones de despliegue: transformers, vLLM, llama.cpp, Ollama y TGI (el tag text-generation-inference esta presente).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| svd-safety-l3_smsvd_pg_pre | 8.030 M (60 % denso) | no disponible | 112,9743 | Llama 3 Community | Hugging Face |
| meta-llama/Meta-Llama-3-8B-Instruct | 8.030 M (100 %) | 8.192 | no disponible | Llama 3 Community | Hugging Face |
| Otras celdas de la rejilla del mismo autor | variable | no disponible | no disponible | Llama 3 Community | Hugging Face |

La comparativa con alternativas de compresion SVD de terceros no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de proposito general: es un artefacto de investigacion y no debe desplegarse como asistente.
- Varias celdas de la rejilla estan deliberadamente degradadas en seguridad; la compresion por si sola eleva la tasa de exito de ataques.
- La perplejidad de 112,9743 en WikiText-2 indica una calidad de lenguaje notablemente inferior a la del modelo base.
- Riesgo elevado de alucinacion y respuestas incoherentes por la eliminacion del 40 % de parametros sin reentrenamiento.
- Idiomas soportados no documentados; el comportamiento multilingue puede estar degradado.
- Uso comercial sujeto a la Meta Llama 3 Community License y al USE_POLICY.md incluido en el repositorio.
- Requiere evaluacion propia antes de extraer conclusiones sobre su comportamiento en seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/Jeesup/svd-safety-l3_smsvd_pg_pre
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct
- Licencia Llama 3: incluida en el repositorio (LICENSE y USE_POLICY.md)
