# efe-T/betterlora-qwen35-lab

## Resumen

`efe-T/betterlora-qwen35-lab` es un repositorio de investigación alojado en Hugging Face que documenta experimentos de entrenamiento de adaptadores LoRA sobre los modelos Qwen3.5-4B y Qwen3.5-9B, centrándose en la última capa `down_proj` del bloque MLP de la ruta de texto. El autor (efe-T) lo publica como archivo de experimentos, no como un modelo desplegable: el propio README indica explícitamente que el repositorio no contiene pesos del modelo, textos de datos ni credenciales de usuario, y que los resultados no han pasado revisión por pares.

El interés técnico reside en sus hallazgos sobre compresión de adaptadores: demuestra que, para preservar el ranking completo de etiquetas con K etiquetas fijas y de un solo token, basta un rango de como máximo K-1 en la actualización lineal antes de la última RMSNorm, mediante la transformación U(CD) con CU igual a la matriz identidad. Además, explora la reorientación de direcciones durante el entrenamiento (P5-P9), con una mejora media de 0,01072 nat de pérdida en direcciones nuevas calculadas en el paso 16.

Se trata de un artefacto de tipo `peft` con etiquetas `research` y `qwen3_5`, creado y actualizado en diciembre de 2026, con 0 descargas y 0 likes en el momento de la consulta. No es un modelo para producción, sino material de estudio sobre eficiencia de adaptadores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (PEFT) sobre Qwen3.5-4B y Qwen3.5-9B; ruta de texto, última capa `down_proj` del MLP |
| Parametros totales | No disponible (el repositorio no contiene pesos; el tamaño del repo es de 0,0 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los experimentos mencionan controles en FP32 y BF16) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No disponible (repositorio de tipo PEFT; no se publican pesos) |

## Arquitectura y entrenamiento

El trabajo se centra en adaptadores LoRA aplicados a la última capa lineal `down_proj` del MLP en la ruta de texto de Qwen3.5-4B y Qwen3.5-9B. La contribución teórica principal (P1) establece que, bajo las hipótesis de capa compartida, posición compartida y normalización positiva compartida, un rango de como máximo K-1 es suficiente para conservar todas las ordenaciones entre K etiquetas fijas y de un solo token en la actualización lineal previa a la última RMSNorm. La construcción sustituye D por U(CD) con CU igual a la identidad, lo que preserva las decisiones para toda entrada en aritmética exacta.

Los experimentos empíricos comparan rank-8 LoRA, LoRA+ y entrenamiento directo en las tareas AG News y Emotion, con 2 modelos (4B y 9B), 2 presupuestos de datos y 3 extracciones, sumando 24 comparaciones emparejadas. La compresión reduce el número de escalares registrados en los dos factores de LoRA en un 62,5 % para 4 clases y un 37,5 % para 6 clases. En 8.928 comparaciones repetidas en FP32, las tres transformaciones no cambiaron ninguna decisión; en el control más estrecho en BF16 aparecieron 7 diferencias sobre 1.488 comparaciones. La fase P4 valida el adaptador de la última capa MLP con CPT en vivo y SFT con máscara de respuesta del asistente en ambos modelos Qwen3.5, con 12 entrenamientos cortos que superaron controles de pérdida, gradiente, registro y generación; en esos experimentos de una sola semilla, el menor test loss correspondió a LoRA estándar en las cuatro combinaciones.

La fase P5-P9 evalúa la reorientación de direcciones: calcular direcciones nuevas a partir de gradientes actuales en el paso 16 arrojó una pérdida media 0,01072 nat inferior frente a reutilizar direcciones antiguas en muestras de test separadas. El criterio principal exigía mejora en las cuatro condiciones y no se cumplió porque en SFT 4B no se observó mejora; sí se apreció un efecto que merece reexamen en CPT. El control de conflicto en cada paso modificó solo 1 de 384 actualizaciones, y el tamaño total de almacenamiento de las dos ramas equivale a rango 16. Los experimentos principales se ejecutaron en GPU NVIDIA L4 mediante Google Colab CLI.

## Capacidades

- El repositorio no publica un modelo funcional con pesos; por tanto, no ofrece capacidades de inferencia directas.
- Documenta técnicas de compresión de adaptadores LoRA aplicables a modelos de la familia Qwen3.5.
- Incluye código ejecutable para geometría, extracción de características, entrenamiento, controles SVD y permutación, seguimiento, precisión BF16, verificación numérica independiente y auditoría de datos.
- Aporta evidencia empírica sobre preservación de decisiones bajo compresión de rango en tareas de clasificación (AG News y Emotion).
- Proporciona un protocolo preregistrado antes del entrenamiento y registros de condiciones con curvas de entrenamiento, predicciones numéricas, pérdidas por ejemplo, KL de vocabulario y duraciones.
- No se declaran capacidades de tool calling, razonamiento multi-paso, visión, audio ni multilingüismo propias del repositorio.

## Casos de uso

- Investigación sobre eficiencia de adaptadores: el material sirve para reproducir y auditar experimentos de compresión de rango en LoRA sobre Qwen3.5, con código y protocolo disponibles.
- Estudio de preservación de ranking en clasificación: los resultados de AG News y Emotion permiten analizar cuánto rango se necesita para mantener las decisiones de un clasificador con K etiquetas.
- Diseño de adaptadores de bajo rango para producción: las cotas de rango K-1 y las mediciones de escalares registrados orientan la selección de rango en despliegues con presupuesto de memoria.
- Análisis de reorientación de direcciones durante el entrenamiento: los datos de P5-P9 permiten evaluar estrategias de actualización de direcciones en CPT y SFT.
- Validación de controles numéricos: el código de verificación y los controles BF16/FP32 son útiles para diseñar pruebas de equivalencia en adaptadores.
- Revisión metodológica: el protocolo preregistrado y los registros de condiciones sirven como plantilla para experimentos reproducibles en ajuste fino eficiente.

## Benchmarks y rendimiento

Los resultados publicados corresponden a precisión de test sobre etiquetas seleccionadas (32 ejemplos de entrenamiento por clase, media de 3 extracciones) y a divergencia KL frente al modelo base en WikiText:

| Modelo y tarea | r8 % | LoRA+ % | Directo % | KL Euclid | KL Fisher medio | KL Fisher condicional |
|---|---:|---:|---:|---:|---:|---:|
| 4B AG News | 81,42 | 80,56 | 81,25 | 1,274 | 0,346 | 0,343 |
| 4B Emotion | 45,00 | 47,69 | 49,17 | 0,112 | 0,0469 | 0,0485 |
| 9B AG News | 83,07 | 83,42 | 82,99 | 0,406 | 0,298 | 0,317 |
| 9B Emotion | 46,39 | 49,35 | 51,02 | 0,0127 | 0,0104 | 0,0103 |

La diferencia media entre Fisher condicional y Euclid es de -0,2715 nat, con intervalo del 95 % emparejado de [-0,3380, -0,2095]; entre condicional y Fisher medio es de +0,0046 nat [-0,0080, +0,0161]. El autor advierte que la KL no es una medida directa del olvido general ni de la pérdida de conocimiento. No se publican resultados de benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- El repositorio no contiene pesos, por lo que no aplica una estimación de VRAM para inferencia del artefacto.
- Los experimentos principales se ejecutaron en GPU NVIDIA L4 mediante Google Colab CLI.
- No se dispone de datos de VRAM, GPU recomendadas, latencia ni throughput para el repositorio.
- No se indican opciones de despliegue (vLLM, llama.cpp, Ollama, TGI) porque no hay modelo desplegable.

## Comparativa con modelos similares

No disponible. El repositorio es un archivo de experimentos sobre adaptadores LoRA y no un modelo comparable con alternativas de la misma categoría.

## Limitaciones y advertencias

- El repositorio no contiene pesos del modelo, textos de datos ni credenciales; no es directamente desplegable.
- Los resultados no han pasado revisión por pares, según el propio README.
- Las hipótesis de capa compartida, posición compartida y normalización positiva compartida son esenciales para la cota de rango K-1; fuera de ellas no se garantiza la preservación de decisiones.
- En el control BF16 aparecieron 7 diferencias sobre 1.488 comparaciones, por lo que la equivalencia exacta no se sostiene en precisión reducida.
- El criterio principal de P5-P9 no se cumplió (no hubo mejora en SFT 4B), por lo que la reorientación de direcciones no está validada de forma concluyente.
- Los experimentos de P4 se hicieron con una sola semilla y el menor test loss correspondió a LoRA estándar en las cuatro combinaciones.
- La licencia no está disponible, lo que impide confirmar condiciones de uso comercial.
- No se declaran idiomas soportados ni longitud de contexto del modelo base en la información proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/efe-T/betterlora-qwen35-lab
- Informe científico P1-P3 (PDF): https://huggingface.co/efe-T/adapter-training-experiments/resolve/main/output/pdf/adapter-training-p1-p3.pdf
- Nuevo artículo P5-P9 (PDF): https://huggingface.co/efe-T/adapter-training-experiments/resolve/main/output/pdf/adapter-training-p5-p9.pdf
- Registros de condiciones: https://huggingface.co/efe-T/adapter-training-experiments/tree/main/results
- Documentos referenciados en la model card: `theory.md`, `literature.md`, `reproduce.md`, `log.md`, `P5-P9-results.md`, `p5-theory.md`, `p9-replay.md`, `directions-manifest.json`, `P4-results.md`, `causal_theory.md`, `p4-reproduce.md`, `results/p4-summary.json`, `protocol.md`, `p2.md`, `p3.md`, `results/summary.json`, `results/secondary.json`, `results/resources.json`, `results/algebra.json`
- Código referenciado: `geometry.py`, `extract.py`, `fit.py`, `controls.py`, `follow.py`, `precision.py`, `verify.py`, `audit.py`
