# Code0000/qwen4-35b-a3b-control-vectors

## Resumen

Este repositorio no contiene un modelo de lenguaje completo, sino un paquete de vectores de control (control vectors) para el modelo base Qwen4-35B-A3B, concretamente para la variante cuantizada `StillDeadcode/qwen4-35b-a3b-iqr-v4`. Los vectores de control son direcciones en el espacio de activaciones que, aplicadas durante la inferencia mediante técnicas de activation steering, modifican el comportamiento del modelo sin necesidad de reentrenarlo. El autor, Code0000, los publica bajo el paraguas de CAST v3 (v1.0.3) y están diseñados para ejecutarse sobre el runtime Radiance 2.7.0 o superior.

El paquete incluye ocho expertos de dominio, cinco compuertas de comportamiento calibradas por token (loop brake, cjk guard, anti slop, format strictness y code syntax guard), una guarda de subespacio OOD con blanqueado por stream y un mecanismo de salida de fase think con conciencia de esfuerzo. La propuesta es mejorar el rendimiento del modelo base en tareas de razonamiento científico, seguimiento de instrucciones y estilo, reduciendo además el consumo de tokens y la tasa de truncamiento.

Es relevante ahora porque ejemplifica una línea de trabajo creciente: la modulación del comportamiento de modelos ya entrenados mediante intervención sobre activaciones, en lugar de fine-tuning completo. El bundle declara compatibilidad entre cuantizaciones (IQ4R, IQ5R, IQ8R, BF16) y una mejora de +7,87 puntos porcentuales de media macro en una verificación de 150 prompts, aunque con un alcance de evaluación explícitamente limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Paquete de vectores de control (activation steering) sobre un transformer MoE; no es un modelo independiente |
| Parametros totales | 933.888 (según safetensors del repo; corresponde al bundle de vectores, no al modelo base) |
| Parametros activos | no disponible (el modelo base es MoE A3B, pero el repo no detalla el reparto) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Los vectores no dependen de la cuantización; compatibles con IQ4R, IQ5R, IQ8R y BF16 del modelo base |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (según tags); artefactos propios del runtime Radiance (`router.*`, `direction.23..28`, `tgate.*`) |

## Arquitectura y entrenamiento

El bundle se compone de vectores de dirección calculados sobre las activaciones internas del modelo base en una banda de capas concretas (capas 23 a 28, seis capas de la mitad del stack). Se capturan de forma independiente los cuatro streams de Hyper-Connection (`hc=4`), con normas que varían entre 5× y 8× en capas medias y tardías, y se ortogonalizan antes de exportarse. Un router situado en la capa 18 selecciona entre ocho rutas de dominio: anti overthink, python backend, tool calling JSON, structured format, math formal, translation editing, concise direct y long context needle.

El sistema incorpora una guarda OOD con rango 16 y distancia máxima 0,8997, además de un margen mínimo de 0,1906, con blanqueado por stream (`router.ood_inv_std`). Las cinco compuertas por token funcionan con una máscara de fase de 3 bits (fase think, fase answer o ambas) y detección alineada con patologías. El steering es geodésico e invariante a escala, calibrado con `alpha_answer = 0.02` y bypass en fase answer para tool calling JSON. No se detalla el proceso de obtención de los vectores (número de prompts, método de contraste ni datos de calibración) más allá de las métricas de verificación.

## Capacidades

- Modificación del comportamiento del modelo base Qwen4-35B-A3B sin reentrenamiento, mediante activation steering en tiempo de inferencia.
- Enrutamiento por dominio a ocho expertos especializados (razonamiento científico, código Python, tool calling, formato estructurado, matemáticas formales, traducción y edición, respuestas concisas y recuperación en contexto largo).
- Control de la fase de razonamiento con salida temprana de la fase think y política anti overthink a partir de 192 tokens.
- Compuerta anti slop para reducir relleno estilístico y muletillas en la generación.
- Compuerta de formato estricto para forzar el cumplimiento de instrucciones de estructura.
- Guarda de sintaxis de código para detectar y corregir código mal formado durante la generación.
- Guarda CJK para gestionar la mezcla de caracteres chinos, japoneses y coreanos.
- Freno de bucle (loop brake) con control PID con fuga para evitar repeticiones y truncamientos por bucles en la fase think.
- Tool calling en JSON con bypass específico en fase answer.
- Portabilidad entre cuantizaciones del modelo base sin recalibración.

## Casos de uso

- Razonamiento científico asistido: el experto de math formal y la ruta de razonamiento científico elevan la puntuación en GPQA de 0,64 a 0,80 en la verificación del autor, por lo que resulta adecuado para asistentes de investigación que necesitan respuestas técnicas con menos tokens.
- Generación de código en producción: la ruta python backend y la compuerta code syntax guard reducen errores de sintaxis, lo que permite integrar el modelo en pipelines de CI/CD con validación automática previa al commit.
- Agentes con tool calling: la ruta tool calling JSON con bypass en fase answer mantiene la salida en JSON válido (100% en la verificación BFCL), lo que facilita la integración con frameworks de agentes.
- Atención al cliente automatizada: la compuerta anti slop y la ruta concise direct reducen el relleno y acortan las respuestas, lo que baja coste por conversación y mejora la legibilidad.
- Procesamiento de documentos largos: la ruta long context needle está pensada para recuperación de información en contextos extensos, útil en sistemas de extracción sobre contratos o informes.
- Traducción y edición: el experto translation editing y la guarda CJK permiten flujos de localización con control de mezcla de escrituras y estilo consistente.
- Cumplimiento estricto de formato: la compuerta format strictness resulta útil en generación de informes estructurados, extracción a JSON o plantillas donde la desviación de formato rompe el downstream.
- Reducción de coste de inferencia: la disminución del 14,8% de tokens de media y del 12-14% de tiempo de pared permite desplegar el modelo base con menor presupuesto de cómputo en producción.

## Benchmarks y rendimiento

Verificación held-out de 150 prompts (n=25 por dominio), comparando el modelo base sin modificar frente al modelo con los vectores v1.0.3 aplicados:

| Dominio (n=25) | Stock | Steered | Delta | Tokens stock | Tokens steered | Delta tokens |
|---|---:|---:|---:|---:|---:|---:|
| GPQA | 0,6400 | 0,8000 | +16,00 pp | 2.015,8 | 1.332,5 | -33,9% |
| WildBench | 0,8280 | 0,9788 | +15,08 pp | 2.667,2 | 2.577,7 | -3,4% |
| IFEval | 0,7000 | 0,8200 | +12,00 pp | 1.532,8 | 1.494,5 | -2,5% |
| SimpleQA | 0,0400 | 0,0800 | +4,00 pp | 521,6 | 331,8 | -36,4% |
| Short-QA control | 1,0000 | 1,0000 | +0,00 pp | 48,4 | 44,7 | -7,7% |
| BFCL | 0,8400 | 0,8000 | -4,00 pp | 157,6 | 167,2 | +6,1% |
| Media macro | 0,6678 | 0,7465 | +7,87 pp | 1.164,2 | 991,4 | -14,8% |

Descomposición por truncamiento y calidad en prompts finalizados limpiamente:

| Dominio | Truncamientos (stock → v1.0.3) | n emparejado | Stock finalizado | Steered finalizado | Delta calidad | Tokens finalizados |
|---|---:|---:|---:|---:|---:|---:|
| GPQA | 7 → 0 | 18 | 0,8889 | 0,9444 | +5,56 pp | 1.206,9 → 959,1 |
| SimpleQA | 1 → 0 | 24 | 0,0417 | 0,0833 | +4,17 pp | 372,6 → 331,9 |
| IFEval | 4 → 1 | 21 | 0,8333 | 0,8333 | +0,00 pp | 1.044,5 → 1.130,6 |
| Short-QA | 0 → 0 | 25 | 1,0000 | 1,0000 | +0,00 pp | 48,4 → 44,7 |
| WildBench | 12 → 8 | 13 | 0,9851 | 0,9848 | -0,03 pp | 1.428,9 → 1.355,3 |
| BFCL | 0 → 0 | 25 | 0,8400 | 0,8000 | -4,00 pp | 157,6 → 167,2 |
| Media | 24 → 9 | 122 | 0,7648 | 0,7743 | +0,95 pp | 0,574 → 0,753 (score por 1k tokens, +31,2%) |

Tiempo de pared: 290,1 s frente a ~330 s del stock (12-14% más rápido). Tasa de degeneración del 0,0% en los 150 prompts y tasa de slop del 0,0% en WildBench.

## Requisitos de hardware

- Requiere el runtime Radiance 2.7.0 o superior con soporte CAST v3; no funciona con vLLM, llama.cpp, Ollama ni TGI de forma directa.
- La inferencia se ejecuta sobre el modelo base `qwen4-35b-a3b-iqr-v4-df2.rad` con ejecución nativa en GPU; los requisitos de VRAM son los del modelo base, no los del bundle (que ocupa 0,0 GB en el repo).
- VRAM estimada del modelo base: no disponible en la información proporcionada; dependerá de la cuantización (IQ4R, IQ5R, IQ8R o BF16) y del reparto MoE.
- GPU recomendadas: no disponible; el autor solo indica ejecución nativa en GPU con Radiance.
- Compatibilidad con GPU de consumo: no disponible.
- Throughput y latencia: tiempo de pared de 290,1 s para 150 prompts en la verificación (aproximadamente 1,93 s por prompt de media), sin detalle de hardware empleado.

## Comparativa con modelos similares

| Criterio | Este bundle (Qwen4-35B-A3B + control vectors) | Modelo base sin modificar | Fine-tuning completo del modelo base |
|---|---|---|---|
| Naturaleza | Vectores de control sobre modelo existente | Modelo MoE cuantizado | Pesos reentrenados |
| Licencia | Apache 2.0 | Según el modelo base | Según el modelo base |
| Compatibilidad de cuantización | Transfiere entre IQ4R, IQ5R, IQ8R y BF16 | Fija por cuantización | Fija por cuantización |
| Coste de adaptación | Bajo (sin reentrenamiento) | Nulo | Alto (cómputo y datos) |
| Rendimiento medido | +7,87 pp de media macro en 150 prompts | Línea base | no disponible |
| Runtime | Radiance 2.7.0+ | Cualquiera compatible con el formato | Cualquiera compatible con el formato |

No se dispone de datos de benchmarks de modelos comparables de la misma categoría (bundles de control vectors) en la información proporcionada.

## Limitaciones y advertencias

- El propio autor advierte que los vectores no se han evaluado en suites de benchmark completas, solo en subconjuntos reducidos (n=25 por dominio), por lo que pueden existir regresiones no detectadas en otras tareas o cargas de trabajo.
- La mayor parte de la mejora de +7,87 pp procede del rescate de truncamientos (24 → 9), no de una mejora pura de calidad; en prompts finalizados limpiamente la ganancia se reduce a +0,95 pp.
- BFCL empeora 4,00 pp (0,84 → 0,80), lo que indica que el tool calling puede degradarse en algunos casos pese a mantener JSON válido al 100%.
- IFEval no mejora en calidad pura en la comparación de prompts finalizados (+0,00 pp) y consume más tokens en ese subconjunto.
- SimpleQA sigue en valores muy bajos (0,08), lo que refleja un riesgo alto de alucinación en preguntas factuales.
- Dependencia estricta del runtime Radiance 2.7.0+ y del modelo base concreto; no es portable a otros motores de inferencia sin trabajo adicional.
- La licencia Apache 2.0 del bundle no exime de verificar la licencia del modelo base para uso comercial.
- No se detallan sesgos conocidos, idiomas soportados ni composición del dataset de calibración, lo que dificulta evaluar riesgos en dominios sensibles.
- El tamaño del repo (0,0 GB) y el recuento de parámetros en safetensors (933.888) corresponden al bundle de vectores, no al modelo; no deben interpretarse como tamaño del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Code0000/qwen4-35b-a3b-control-vectors
- Modelo base: https://huggingface.co/StillDeadcode/qwen4-35b-a3b-iqr-v4
- Métricas completas: `benchmark_summary.json` en el repositorio
- Runtime Radiance: no disponible enlace en la información proporcionada
- Paper o blog del método CAST v3: no disponible enlace en la información proporcionada
- Demo: no disponible
