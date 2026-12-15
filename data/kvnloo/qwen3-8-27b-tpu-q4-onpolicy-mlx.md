# kvnloo/Qwen3.8-27B-TPU-Q4-OnPolicy-MLX

## Resumen

`kvnloo/Qwen3.8-27B-TPU-Q4-OnPolicy-MLX` es una cuantización de 4 bits del modelo base `Qwen/Qwen3.8-27B`, publicada por el usuario kvnloo. Se distribuye en formato MLX (`mlx_packed_affine`) y está optimizada para ejecución en Apple Silicon, con un recetario de cuantización GPTQ-affine Q4 con grupo de 64 calibrado sobre rollouts on-policy del propio modelo padre y sobre el corpus `v2_med_corpus`.

El interés de esta release no reside en un modelo nuevo, sino en el método de cuantización: se calibra con datos generados por el propio modelo (incluyendo trazas de razonamiento con etiquetas think) para reducir la degradación frente al BF16 original. Según las métricas declaradas por el autor, la pérdida estricta media frente a BF16 es de 0,46 puntos porcentuales y se obtiene una mejora de 0,59 puntos frente a una cuantización GPTQ genérica.

El repositorio ocupa 18,8 GB y la licencia es Apache 2.0, heredada del modelo base. La información pública disponible es escasa: no se detallan idiomas soportados, pipeline ni arquitectura del modelo padre más allá de su identificación como familia Qwen3.5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, según tag `qwen3_5`; detalles no disponibles) |
| Parametros totales | 27B (según nombre del modelo base; recuento sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits, GPTQ-affine, grupo de 64, empaquetado MLX (`mlx_packed_affine`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería MLX) |

## Arquitectura y entrenamiento

El modelo es una cuantización del checkpoint `Qwen/Qwen3.8-27B` (referencia `37561816e66b`). La receta declarada es "Transfer C 27B Champion (Arm B)": GPTQ-affine Q4 con grupo 64 aplicado a las 400/400 capas lineales del bloque `language_model`, con sharding en 4 chips TPU y compatible con MLX 0.32.5.

La calibración combina al 50 % rollouts BF16 on-policy del propio Qwen3.8-27B con cierre de etiquetas think (320 muestras procedurales de matemáticas, código, IFEval, ciencia y clínica) y al 50 % el corpus `v2_med_corpus`. El autor declara 1.288.979 shingles comprobados sin solapamiento y certificación de aislamiento ("air-gap") respecto a datos de competición, usando solo benchmarks públicos y corpus con licencia. No se detallan datos de entrenamiento del modelo padre (tokens, composición, RLHF/DPO).

## Capacidades

- Generación de texto y razonamiento con trazas de razonamiento (etiquetas think), según la calibración on-policy descrita.
- Resolución de problemas matemáticos y de código: los benchmarks declarados cubren MATH-500 y HumanEval.
- Seguimiento de instrucciones con restricciones verificables (IFEval).
- Razonamiento científico de nivel avanzado (GPQA).
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente.
- Visión, audio u otras modalidades: no disponible.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el formato MLX y el empaquetado `mlx_packed_affine` permiten cargar los pesos directamente con la librería MLX en equipos con memoria unificada, sin necesidad de GPUs dedicadas.
- Asistente de programación en el portátil: con HumanEval declarado en 97,56 % estricto, el modelo es adecuado para autocompletado y generación de funciones en un flujo de desarrollo local con privacidad de código.
- Resolución de problemas matemáticos paso a paso: MATH-500 en 86,0 % estricto y calibración específica sobre rollouts matemáticos lo hacen apto para tutores o verificadores de ejercicios con trazas de razonamiento.
- Evaluación de instrucciones complejas en pipelines internos: IFEval en 87,43 % estricto permite usarlo como generador sujeto a restricciones de formato en tareas de extracción estructurada.
- Razonamiento científico y preguntas de dominio: GPQA en 74,24 % estricto lo sitúa como candidato para asistencia en dominios técnicos donde se requiere razonamiento encadenado.
- Despliegue en entornos con requisitos de trazabilidad: el repositorio incluye `release_manifest.json` con checksums SHA-256 por fichero e inventario de cuantización, lo que facilita auditorías de procedencia en entornos regulados.
- Prototipado de agentes con razonamiento extendido: las trazas think calibradas permiten experimentar con modos de pensamiento largo antes de escalar a infraestructura mayor.

## Benchmarks y rendimiento

Datos declarados por el autor en la "Measured Evaluation Receipt" (suite pública de 4 benchmarks, 1.403 ítems; `score_arm1.py` congelado):

| Benchmark | Estricto (%) | Notas |
|---|---|---|
| GPQA | 74,24 | 198 ítems |
| HumanEval | 97,56 | 164 ítems |
| IFEval | 87,43 | 541 ítems, 23 cortes |
| MATH-500 | 86,00 | 500 ítems |
| Media macro estricta | 86,31 | — |
| Media macro laxa | 87,24 | — |

Métricas adicionales de la release:

| Métrica | Valor |
|---|---|
| Diferencia vs BF16 (estricto) | -0,46 pp |
| Diferencia vs BF16 (laxo) | -0,14 pp |
| Diferencia vs GPTQ genérico (estricto) | +0,59 pp |
| KL search A / search B | 0,02542 / 0,02502 |
| Top-1 search B | 0,9463 |
| Tokens generados totales | 2,41 M |
| Tamaño empaquetado MLX | 17,53 GiB |
| Cortes por longitud | 97 |
| Trazas think sin cerrar | 87 (20 en IFEval) |

No se han publicado resultados de benchmarks del modelo padre en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el autor declara 17,53 GiB empaquetados en MLX; el repositorio pesa 18,8 GB. Conviene reservar margen adicional para KV cache y buffers de inferencia.
- GPU recomendadas: no se especifican; el formato MLX está orientado a Apple Silicon (memoria unificada). La receta se generó con sharding en 4 chips TPU, pero no se documenta despliegue en TPU para inferencia.
- Cabe en GPU de consumo: en Mac con 24 GB o más de memoria unificada (M2 Pro/Max, M3 Pro/Max, M4 Pro/Max) es plausible; en GPUs NVIDIA de consumo no es directamente compatible sin reconvertir el formato.
- Opciones de despliegue: MLX (librería nativa, versión 0.32.5 citada en la receta). No se documentan vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| kvnloo/Qwen3.8-27B-TPU-Q4-OnPolicy-MLX | 27B (sin verificar) | no disponible | MLX safetensors Q4 | Apache 2.0 | Cuantización calibrada on-policy |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | BF16 safetensors | Apache 2.0 | Modelo padre; referencia de calidad |
| Cuantización GPTQ genérica de 4 bits | 27B | no disponible | GPTQ | según base | -0,59 pp estricto frente a esta release según el autor |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es una cuantización de 4 bits: existe pérdida medible frente a BF16 (-0,46 pp estricto, -0,14 pp laxo), mayor en tareas sensibles a precisión numérica.
- El autor reporta 87 trazas think sin cerrar en la evaluación y 20 en IFEval, lo que indica que el modelo puede dejar de cerrar la etiqueta de razonamiento en algunos casos.
- 97 cortes por longitud en la suite de evaluación; con contextos largos puede truncar respuestas.
- No hay información sobre sesgos, idiomas soportados ni comportamiento fuera del inglés.
- Riesgo de alucinación no cuantificado en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.8-27B, ya que la release hereda su licencia.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir del nombre del modelo.
- Solo 7 descargas y 0 likes: release reciente y sin validación independiente de la comunidad.
- El formato MLX limita el despliegue a entornos Apple Silicon o a una reconversión previa.
- Las métricas provienen exclusivamente del autor; no hay evaluación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/kvnloo/Qwen3.8-27B-TPU-Q4-OnPolicy-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Librería MLX: https://github.com/ml-explore/mlx
