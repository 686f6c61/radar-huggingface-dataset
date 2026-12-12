# lark-anon-27/upworthy-suh-kl-qwen3-8b-lora

## Resumen

El repositorio `lark-anon-27/upworthy-suh-kl-qwen3-8b-lora` contiene un adaptador LoRA (Low-Rank Adaptation) entrenado sobre el modelo base Qwen3-8B-Base, publicado por el usuario lark-anon-27 bajo licencia CC BY 4.0. No se trata de un modelo completo, sino de un ajuste fino orientado a una tarea muy concreta: predecir qué titular de un test A/B de Upworthy recibió más clics. El adaptador implementa la linea base denominada "d" del trabajo de Suh et al. (ACL 2025), formulando la predicción como un problema de elección entre opciones A-H y ajustando las probabilidades del siguiente token mediante divergencia KL forward contra las cuotas de clics observadas.

El modelo resuelve un problema de investigación acotado: dado un conjunto de titulares probados sobre un mismo artículo, estimar cuál fue el más clikeado. Para ello se apoya en Qwen3-8B-Base, un transformer denso de 8 mil millones de parámetros, al que se le añaden tensores LoRA de rango 16 y escala 2.0 en todas las capas lineales de los 36 bloques. El adaptador se distribuye en formato safetensors compatible con mlx-lm (Apple Silicon), no como checkpoint PEFT, y ocupa aproximadamente 0.2 GB.

Su relevancia es fundamentalmente metodológica: sirve como referencia reproducible para comparar objetivos de entrenamiento (pair-level frente a count-level) en la predicción de clics sobre el Upworthy Research Archive. La comparación registrada entre ambos objetivos no alcanza significación estadística (diferencia de +0.90 puntos con intervalo que incluye cero), lo que convierte al adaptador en un artefacto de investigación más que en una herramienta de producción. Está pensado exclusivamente para uso investigador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-8B-Base) con adaptador LoRA |
| Parametros totales | 8 mil millones (modelo base); adaptador LoRA de rango 16 en todas las capas lineales de 36 bloques |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles (unico idioma de los datos de entrenamiento) |
| Licencia | CC BY 4.0 (adaptador y ficheros del repositorio); modelo base Qwen3-8B-Base bajo Apache 2.0 |
| Formato de pesos | safetensors (tensores LoRA para mlx-lm, no PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-8B-Base, un transformer denso de 8 mil millones de parámetros con 36 bloques. Los tensores LoRA cubren todas las capas lineales de esos 36 bloques con rango 16 y escala 2.0, y siguen la convención de nombres de `linear_to_lora_layers` de mlx-lm con prefijo `lm.`. El entrenamiento se realizó con MLX sobre Apple Silicon, y el repositorio incluye `args.json` y `TRAINING.txt` con los argumentos exactos y las versiones de paquetes.

La formulación del entrenamiento es la clave técnica: todos los titulares de un mismo experimento se presentan como opciones A-H en un prompt, y las probabilidades del siguiente token correspondientes a las letras de cada opción se ajustan a las cuotas de clics observadas mediante divergencia KL forward. La puntuación de un titular se calcula como la media, sobre órdenes de opciones rotados, de la log-probabilidad centrada de su letra. Los datos provienen del Upworthy Research Archive (Matias, Munger, Le Quere y Ebersole, 2021), bajo CC BY 4.0: se eliminaron los experimentos creados entre 2013-06-25 y 2014-01-10 (periodo de desequilibrio de aleatorización señalado en la corrección de 2024), se agruparon titulares que comparten imagen y artículo en una unidad de experimento, y se dividió por experimento con fecha de corte 2014-10-01: 7.537 unidades de entrenamiento (200 retenidas como desarrollo) y 4.407 de test. Los pares son parejas de titulares cuyas tasas de clic difieren con p < 0.05 (4.928 de entrenamiento, 2.892 de test). El ajuste se hizo únicamente sobre impresiones y clics sumados.

## Capacidades

- Predicción de clics relativos entre titulares de un mismo test A/B: asigna una puntuación a cada titular y permite ordenarlos.
- Comparación por pares: dado un par de titulares del mismo experimento, determina cuál obtuvo más clics (accuracy retenida del 86,55%).
- Formulación de elección entre opciones A-H mediante probabilidades del siguiente token.
- Puntuación robusta a orden: la puntuación final promedia sobre órdenes de opciones rotados.
- Reproducibilidad: scripts `score.py` (`pairs` y `units`) para recalcular métricas y comparar puntuaciones frescas con `unit_scores.json`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades de visión, audio ni modo thinking.
- Capacidad multilingüe: no disponible; entrenado solo con titulares en inglés.

## Casos de uso

- Investigación sobre objetivos de entrenamiento: comparar la linea base pair-level (este adaptador) con el objetivo count-level publicado junto a él, usando los ficheros de test para reproducir la diferencia de +0.90 puntos y su intervalo.
- Reproducción de resultados académicos: recalcular la accuracy del 86,55% y su intervalo bootstrap del 95% [85,27, 87,79] a partir de `test_pair_predictions.jsonl` con `python score.py pairs`.
- Estudio de sesgos en optimización de clics: analizar cómo un modelo ajustado a clics puede favorecer titulares sensacionalistas (apéndice F del paper) y documentar el fenómeno con datos del archivo Upworthy.
- Docencia y experimentación con LoRA sobre mlx-lm: servir de ejemplo de adaptador de rango 16 con convención de nombres mlx-lm y escala 2.0, útil para quienes trabajan con MLX en Apple Silicon.
- Validación de pipelines de puntuación: usar `score.py units --base Qwen/Qwen3-8B-Base` para verificar que la recarga del adaptador reproduce `unit_scores.json` y detectar desviaciones en el entorno.
- Análisis de titulares en medios: ordenar titulares históricos de un mismo artículo según su propensión estimada al clic, siempre como ejercicio retrospectivo y no para decisiones editoriales reales.

## Benchmarks y rendimiento

| Metrica | Resultado | Intervalo 95% |
|---|---|---|
| Accuracy por pares retenidos (objetivo pair-level, este adaptador) | 86,55% | [85,27, 87,79] |
| Accuracy a nivel de conteo (objetivo count-level, modelo publicado junto a este) | 87,45% | [86,24, 88,62] |
| Diferencia count-level menos pair-level | +0,90 puntos | [-0,17, +2,01] |

La comparación registrada no alcanza el criterio de significación: el intervalo de la diferencia incluye cero. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador ocupa aproximadamente 0,2 GB; requiere cargar el modelo base Qwen3-8B-Base (8 mil millones de parámetros) para funcionar.
- VRAM estimada para el modelo base en FP16: en torno a 16 GB; en cuantización de 8 bits, alrededor de 8-9 GB; en 4 bits, alrededor de 5-6 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: A100, H100 o GPUs con al menos 16 GB de VRAM para FP16. En consumer, RTX 4090 (24 GB) permite FP16; RTX 3090 (24 GB) también; GPUs de 8-12 GB requerirían cuantización.
- El adaptador está preparado para mlx-lm sobre Apple Silicon, por lo que el despliegue natural es en Macs con memoria unificada suficiente (16 GB o más para FP16).
- Opciones de despliegue: mlx-lm (soporte nativo del adaptador), y para el modelo base en otras plataformas, vLLM, llama.cpp, Ollama o TGI con conversión previa del adaptador a PEFT (no incluida).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen3-8B-Base + LoRA) | 8B base + LoRA r16 | No disponible | Predicción de clics en titulares (pair-level) | CC BY 4.0 (adaptador); Apache 2.0 (base) | Hugging Face, mlx-lm |
| Modelo count-level del mismo autor (mencionado en la model card) | 8B base + ajuste | No disponible | Predicción de clics (count-level, binomial) | No disponible | No disponible en la información proporcionada |
| Qwen3-8B-Base sin ajustar | 8B | No disponible | Propósito general | Apache 2.0 | Hugging Face |

No se dispone de información sobre otros adaptadores comparables de predicción de clics en titulares en la información proporcionada.

## Limitaciones y advertencias

- Entrenado con los tests de titulares de un único editor (Upworthy) entre 2013 y 2015; la generalización a otros medios o épocas no está validada.
- Solo inglés; no se ha evaluado en otros idiomas.
- Las puntuaciones ordenan titulares dentro de un mismo test y no son tasas de clic calibradas.
- Los clics no equivalen a beneficio para el lector; optimizar clics puede favorecer el click-bait (apéndice F del paper).
- No debe usarse para decidir contenido para audiencias reales sin nuevos tests.
- Es un adaptador LoRA, no un modelo completo: requiere Qwen3-8B-Base y no funciona de forma autónoma.
- El formato es específico de mlx-lm (no es un checkpoint PEFT), lo que limita su uso fuera de MLX sin conversión.
- La comparación registrada entre objetivos no alcanza significación estadística; no debe presentarse como superior al objetivo count-level.
- Uso investigador; la licencia CC BY 4.0 exige atribución a los autores del archivo Upworthy y al adaptador.
- Riesgo de alucinación y sesgos del modelo base no evaluados en esta ficha; no disponibles en la información proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lark-anon-27/upworthy-suh-kl-qwen3-8b-lora
- Modelo base Qwen3-8B-Base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Upworthy Research Archive: https://osf.io/jd64p/
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Paper de referencia: Suh et al., ACL 2025 (referenciado en la model card; enlace directo no disponible)
- Artículo del archivo: Matias, Munger, Le Quere y Ebersole (2021), Scientific Data 8:195 (enlace directo no disponible)
