# Jeesup/svd-safety-l3_smsvd_pgc_pre

## Resumen

svd-safety-l3_smsvd_pgc_pre es un checkpoint derivado de Meta-Llama-3-8B-Instruct comprimido mediante SafeMetric-SVD, una tecnica de compresion basada en descomposicion en valores singulares truncada con metrica de Kronecker. El autor (Jeesup) lo publica como artefacto de investigacion para estudiar como la compresion SVD degrada el comportamiento de seguridad del modelo y que regla de seleccion de componentes lo repara mejor. No es un modelo de proposito general ni un asistente desplegable.

El checkpoint conserva el 60,0% de los parametros densos (40,00% eliminados), resultado de aplicar SVD truncada con una metrica que pondera activaciones de utilidad y gradientes de margen sobre pares de rechazo. Es una celda concreta (arm `pgc`) de una rejilla experimental sobre reglas de seleccion y presupuestos de compresion, con semilla 42. La compresion es training-free: no hay fine-tuning posterior.

Su relevancia es metodologica: permite cuantificar el coste de seguridad de la compresion SVD y evaluar estrategias de recuperacion. La perplejidad medida en WikiText-2 es 94,5127, y el propio autor advierte que varias celdas de la rejilla estan deliberadamente degradadas en seguridad respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3), comprimido con SVD truncada |
| Parametros totales | 8.030.261.248 (~8,03 mil millones; 59,98% del denso original) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3 8B Instruct soporta 8.192 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | Llama 3 Community License |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama-3-8B-Instruct (transformer decoder-only con atención causal y RoPE), sobre la que se aplica una compresion SVD truncada con metrica de Kronecker. El objetivo resuelto es min_W' ||L (W - W') R||_F^2 con rango uniforme y solucion cerrada W' = L^-1 [L W R]_r R^-1 (Eckart-Young), donde la metrica (R^T R) ⊗ (L^T L) pondera el lado de entrada y el de salida de forma independiente.

El lado de entrada R^T R combina C_gen/tau_gen + eps_R I + 0,5 C_bnd/tau_bnd, es decir, covarianza de activaciones de utilidad mas covarianza de activaciones en posiciones de pares de rechazo. El lado de salida L^T L = I + 1,0 G/tau_G, donde G es la suma de gradientes de salida `pgc` sobre pares de rechazo, normalizada por una traza global. La calibracion usa 1.024 prompts de WildGuardMix (512 benignos), comparando la respuesta propia del modelo con la referencia de comportamiento opuesto; la calibracion de utilidad emplea 256 muestras de WikiText-2 (cache de blanqueo de SVD-LLM). La regla de rango es r = floor(mn * kept / (m + n)) por matriz. No hay fine-tuning posterior a la compresion (training-free).

## Capacidades

- Generacion de texto conversacional heredada de Llama-3-8B-Instruct, aunque degradada por la compresion.
- Razonamiento y codigo basicos del modelo base, sin garantias de calidad tras la compresion.
- Tool calling y function calling: no documentado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado; el autor lo desaconseja explicitamente para uso como asistente.
- Capacidades multilingues: no disponibles.
- Capacidad especial: servir como sujeto experimental para medir el trade-off seguridad/utilidad bajo compresion SVD; el arm `pgc` incorpora gradientes de margen de rechazo en la metrica de compresion.

## Casos de uso

- Investigacion sobre compresion de modelos: usar el checkpoint como celda de referencia para medir como la SVD truncada afecta a la perplejidad y a la tasa de exito de ataques, comparando con otras celdas de la rejilla (distintas reglas de seleccion y presupuestos).
- Estudio de interpretabilidad de seguridad: analizar los pares de rechazo calibrados con WildGuardMix y como su senal en la metrica de Kronecker se traduce en comportamiento de rechazo tras la compresion.
- Evaluacion de reglas de seleccion de componentes: comparar el arm `pgc` (gradientes de margen de rechazo) frente a otras variantes del grid para determinar que regla preserva mejor la seguridad a igual presupuesto.
- Benchmark de robustez frente a jailbreaks: someter el checkpoint a suites de red-teaming para cuantificar el aumento de attack-success rate respecto al modelo denso.
- Reproduccion de experimentos: reutilizar la semilla 42, los 1.024 prompts de calibracion y la cache de WikiText-2 para replicar la perplejidad reportada de 94,5127.
- Docencia y divulgacion: ilustrar de forma practica el compromiso entre tamano, utilidad y alineamiento en modelos comprimidos, siempre con la advertencia de que no es un asistente desplegable.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Perplejidad WikiText-2 | 94,5127 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, tasas de ataque) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 16 GB solo para pesos (8,03 mil millones de parametros), mas overhead de activaciones y cache KV.
- VRAM estimada en cuantizacion de 8 bits: del orden de 8-9 GB; en 4 bits, del orden de 4-5 GB (estimaciones teoricas, no documentadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100 para evaluacion a gran escala; RTX 4090 (24 GB) suficiente para fp16 en una sola GPU.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y tarjetas con 16 GB o mas en fp16; en 8 o 4 bits cabria en GPUs de 8-12 GB.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`); vLLM, llama.cpp u Ollama no estan documentados para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| svd-safety-l3_smsvd_pgc_pre | ~8,03 mil millones (60% del denso) | no disponible | 94,5127 | Llama 3 Community | Hugging Face |
| meta-llama/Meta-Llama-3-8B-Instruct (base) | 8,03 mil millones | 8.192 tokens | no disponible en esta ficha | Llama 3 Community | Hugging Face |
| Otras celdas del grid SafeMetric-SVD | ~8,03 mil millones | no disponible | no disponible | Llama 3 Community | Hugging Face (mismo autor) |

La comparacion con alternativas de compresion equivalentes (por ejemplo, SVD-LLM, SliceGPT o LLM-Pruner sobre Llama 3 8B) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de proposito general: el autor lo describe como artefacto de investigacion y desaconseja su uso como asistente desplegable.
- Varias celdas de la rejilla estan deliberadamente degradadas en seguridad; la compresion por si sola eleva la tasa de exito de ataques (attack-success rate) respecto a Llama-3-8B-Instruct.
- La perplejidad en WikiText-2 (94,5127) es alta y sugiere una degradacion notable de la calidad del lenguaje frente al modelo denso.
- Riesgo de alucinacion elevado por la compresion agresiva (40% de parametros eliminados) y la ausencia de fine-tuning posterior.
- Idiomas soportados no documentados; no se garantiza cobertura multilingue.
- Restricciones de licencia: Llama 3 Community License, con `LICENSE` y `USE_POLICY.md` incluidos en el repositorio; el uso comercial queda sujeto a dichos terminos y a las obligaciones de atribucion ("Built with Meta Llama 3").
- Tool calling, agentes y modo thinking no estan documentados; no asumir su correcto funcionamiento.
- Cualquier conclusion sobre seguridad debe obtenerse mediante evaluacion propia; el autor lo indica explicitamente.

## Enlaces

- Hugging Face: https://huggingface.co/Jeesup/svd-safety-l3_smsvd_pgc_pre
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct
- Licencia Llama 3: https://llama.meta.com/llama3/license/ (referenciada en el repositorio via `LICENSE` y `USE_POLICY.md`)
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios ni demos adicionales del autor.
