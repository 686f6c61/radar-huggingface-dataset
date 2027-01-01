# lark-anon-27/upworthy-suh-kl-qwen3-8b-lora

## Resumen

El modelo `lark-anon-27/upworthy-suh-kl-qwen3-8b-lora` es un adaptador LoRA entrenado sobre el modelo base Qwen/Qwen3-8B-Base para predecir qué titular de un test A/B de Upworthy recibió más clics. Lo desarrolla el usuario `lark-anon-27` como parte de un trabajo de investigación con fines académicos y de evaluación de metodologías de comparación de titulares. El adaptador implementa la línea base (denominada `d` en la model card) inspirada en Suh et al. (ACL 2025): todos los titulares de un experimento se presentan como opciones A-H en un prompt y las probabilidades del siguiente token de las letras de opción se ajustan mediante forward KL a las cuotas de clics observadas.

El modelo resuelve un problema muy concreto: ordenar dos titulares de un mismo experimento según su probabilidad de recibir más clics. Con un conjunto de prueba de 2.892 pares de titulares, el adaptador consigue una precisión de 86,55% con un intervalo bootstrap del 95% de [85,27, 87,79]. No es un modelo de generación de titulares ni un predictor de tasa de clic calibrada, sino un modelo de ranking dentro de un mismo test.

Su relevancia ahora es metodológica: sirve como referencia reproducible para comparar objetivos de entrenamiento (pair-level frente a count-level) en la predicción de clics sobre datos públicos de Upworthy, y muestra que la diferencia registrada entre ambos objetivos (+0,90 puntos, intervalo que incluye cero) no permite afirmar superioridad del objetivo count-level. La arquitectura subyacente es la de Qwen3-8B-Base (transformer de 8.000 millones de parámetros, 36 bloques) con adaptadores LoRA de rango 16 y escala 2,0 en todas las capas lineales.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-8B-Base) con adaptadores LoRA de rango 16 y escala 2,0 |
| Parametros totales | 8B en el modelo base; adaptador LoRA con tensores en todas las capas lineales de los 36 bloques (tamaño de repo 0,2 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible; el adaptador está en safetensors en precisión completa del formato MLX |
| Idiomas soportados | Inglés (entrenado solo con titulares de Upworthy en inglés) |
| Licencia | CC BY 4.0 (adaptador); el modelo base Qwen3-8B-Base es Apache 2.0 |
| Formato de pesos | `adapters.safetensors` (formato MLX, no PEFT); no apto para carga directa con librerías PEFT |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3-8B-Base siguiendo la nomenclatura de `linear_to_lora_layers` de mlx-lm con prefijo `lm.`. Los tensores LoRA cubren todas las capas lineales de los 36 bloques, con rango 16 y escala 2,0. El entrenamiento se realizó con MLX en Apple silicon, según reflejan `args.json` y `TRAINING.txt`.

El conjunto de entrenamiento procede del Upworthy Research Archive (Matias, Munger, Le Quere y Ebersole, 2021), con 32.487 experimentos. Se eliminaron los experimentos entre 2013-06-25 y 2014-01-10 por el periodo de desequilibrio de aleatorización señalado en la corrección de 2024. Los titulares que comparten una misma imagen y artículo se agrupan en una unidad de experimento, y las unidades se dividen por experimento con fecha de corte 2014-10-01: 7.537 unidades de entrenamiento (200 de ellas usadas también para seguir el progreso durante el entrenamiento) y 4.407 unidades de prueba. Los pares se forman a partir de titulares con tasas de clic significativamente distintas (p < 0,05): 4.928 pares de entrenamiento y 2.892 de prueba. El adaptador se ajustó solo con el texto de cada titular y las impresiones y clics de su fila, sin datos a nivel de lector.

El objetivo de entrenamiento es forward KL entre la distribución de cuota de clics observada y las probabilidades del siguiente token de las letras de opción en un prompt con los titulares como opciones A-H. La puntuación de un titular es la media, sobre los órdenes de opciones rotados, de la probabilidad logarítmica centrada de su letra. No se usa información de audiencia.

## Capacidades

- Predicción de qué titular de un mismo test A/B recibió más clics (ranking a nivel de par).
- Puntuación de titulares individuales mediante la media de la probabilidad logarítmica centrada de su letra sobre órdenes de opciones rotados.
- Clasificación/ranking de titulares dentro de un mismo experimento, no entre experimentos distintos.
- Comparación de objetivos de entrenamiento (pair-level frente a count-level) como herramienta de investigación.
- Reproducción de métricas con `score.py pairs` y verificación de puntuaciones con `score.py units --base Qwen3-8B-Base`.
- No soporta tool calling, agentes, visión, audio ni capacidades multilingües más allá del inglés de entrenamiento.

## Casos de uso

- Investigación sobre predicción de clics: comparar objetivos de entrenamiento (pair-level con forward KL frente a count-level con verosimilitud binomial) sobre el mismo conjunto de datos Upworthy y reproducir el intervalo bootstrap publicado.
- Evaluación de titulares en experimentos A/B internos: puntuar pares de titulares candidatos antes de lanzar el test, usando la diferencia de scores como indicador de orden, siempre que se trate de titulares con imágenes y artículos como en Upworthy.
- Auditoría metodológica de modelos de ranking de titulares: servir como línea base pública y reproducible frente a modelos propietarios de predicción de clics.
- Estudio de sesgos en optimización de titulares: analizar, a partir de los scores, si el modelo favorece titulares sensacionalistas y documentar el riesgo de click-bait.
- Docencia y formación: ejemplo práctico de ajuste LoRA sobre Qwen3-8B-Base con MLX y de evaluación con intervalos bootstrap.
- Validación de infraestructura MLX en Apple silicon: reproducir el flujo completo (`adapters.safetensors`, `args.json`, `score.py`) para comprobar la portabilidad de adaptadores no PEFT.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Exactitud en pares retenidos (objetivo pair-level, forward KL) | 86,55% [85,27, 87,79] sobre 2.892 pares de prueba |
| Objetivo count-level (referencia publicada en la misma model card) | 87,45% [86,24, 88,62] |
| Diferencia pair-level frente a count-level | +0,90 puntos [-0,17, +2,01]; el intervalo incluye cero |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base Qwen3-8B-Base (8B) y del formato MLX.
- GPU recomendadas para inferencia: Apple silicon (MLX) según el entrenamiento documentado; no hay datos para GPU NVIDIA.
- Cabe en GPU de consumo: no disponible para GPU de consumo; el adaptador (0,2 GB) se ejecuta en Apple silicon.
- Opciones de despliegue: mlx-lm (carga `adapters.safetensors` con `score.py units --base Qwen3-8B-Base`); no compatible con llama.cpp, Ollama, vLLM o TGI sin conversión previa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lark-anon-27/upworthy-suh-kl-qwen3-8b-lora | 8B base + LoRA | No disponible | 86,55% [85,27, 87,79] en 2.892 pares | CC BY 4.0 (adaptador) | Hugging Face |
| Objetivo count-level (binomial) descrito en la misma model card | 8B base + LoRA | No disponible | 87,45% [86,24, 88,62] | CC BY 4.0 (según la model card) | No disponible (modelo publicado "a continuación") |
| Modelo de referencia Suh et al. (ACL 2025) | No disponible | No disponible | No disponible | No disponible | Paper |

No se han encontrado otros modelos comparables de ranking de titulares de Upworthy en la información proporcionada.

## Limitaciones y advertencias

- Entrenado con los tests de titulares de un único editor (Upworthy) entre 2013 y 2015; probablemente no generaliza a otros dominios, épocas ni editores.
- Solo inglés.
- Las puntuaciones ordenan titulares dentro de un mismo test y no son tasas de clic calibradas.
- Los clics no equivalen a beneficio para el lector; optimizar los clics puede favorecer el click-bait.
- No debe usarse para decidir contenido para audiencias reales sin nuevas pruebas.
- Es un adaptador LoRA, no un modelo completo; requiere Qwen3-8B-Base (Apache 2.0) para funcionar.
- El formato es MLX y no PEFT, por lo que no se puede cargar con herramientas estándar de adaptadores LoRA.
- La diferencia de +0,90 puntos frente al objetivo count-level no es significativa (el intervalo incluye cero), así que no se cumple el criterio registrado de superioridad.
- Uso de investigación; la model card lo indica explícitamente como "research use only".
- La licencia CC BY 4.0 exige atribución al Upworthy Research Archive (Matias, Munger, Le Quere y Ebersole, 2021) y a la model card original.

## Enlaces

- Hugging Face: https://huggingface.co/lark-anon-27/upworthy-suh-kl-qwen3-8b-lora
- Upworthy Research Archive: https://osf.io/jd64p/
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Modelo base: Qwen/Qwen3-8B-Base (Apache 2.0)
