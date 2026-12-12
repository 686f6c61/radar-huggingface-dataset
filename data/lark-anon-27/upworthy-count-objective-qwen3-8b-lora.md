# lark-anon-27/upworthy-count-objective-qwen3-8b-lora

## Resumen

El modelo `lark-anon-27/upworthy-count-objective-qwen3-8b-lora` es un adaptador LoRA de investigación desarrollado por el usuario lark-anon-27 sobre el modelo base Qwen/Qwen3-8B-Base. Su propósito no es la generación de texto general, sino predecir qué titular de un test A/B de Upworthy obtuvo una tasa de clics mayor. El adaptador implementa el objetivo de verosimilitud binomial a nivel de recuento descrito en un artículo académico, combinando cuatro vectores de prompt aprendidos y una LoRA que hacen que el modelo base responda "click" o "skip" para un titular concreto.

La relevancia de este adaptador es metodológica: sirve como artefacto reproducible para comparar dos formulaciones del mismo problema (objetivo a nivel de recuento frente a objetivo a nivel de par) sobre el Upworthy Research Archive, un corpus público de 32.487 experimentos de medios en EE. UU. El adaptador reporta una precisión de pares retenidos del 87,45 % [86,24, 88,62] sobre 2.892 pares, aunque la comparación registrada contra el objetivo a nivel de par no alcanza el criterio preinscrito de significación.

Se distribuye exclusivamente como adaptador LoRA (0,2 GB) en formato safetensors compatible con MLX, no como modelo completo, y está licenciado bajo CC BY 4.0. El modelo base Qwen3-8B-Base (Apache 2.0) no se incluye en el repositorio y debe descargarse por separado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder (Qwen3-8B-Base) |
| Parámetros totales | No disponible (adaptador LoRA; el base tiene ~8.000 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del base Qwen3-8B-Base) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (entrenado solo con titulares en inglés de Upworthy) |
| Licencia | CC BY 4.0 (adaptador); base Apache 2.0 |
| Formato de pesos | safetensors (MLX, no PEFT); incluye `head.prefix` y `head.wlogit` |

## Arquitectura y entrenamiento

El adaptador se compone de tensores LoRA para cada capa lineal de los 36 bloques del transformer Qwen3-8B-Base, con rango 16 y escala 2.0, más un componente `head.prefix` de cuatro vectores de prompt aprendidos (1 × 4 × 4096) y un escalar `head.wlogit` que, al tener un único componente, no afecta a las puntuaciones. Los nombres siguen la convención `linear_to_lora_layers` de mlx-lm con prefijo `lm.`, por lo que no es un checkpoint PEFT estándar y requiere mlx-lm para su carga.

El entrenamiento utiliza el Upworthy Research Archive (Matias et al., 2021, Scientific Data 8:195) bajo CC BY 4.0. Se eliminaron los experimentos creados entre el 25 de junio de 2013 y el 10 de enero de 2014 (periodo de desequilibrio de aleatorización señalado en la corrección de 2024). Las unidades se definen agrupando titulares que comparten imagen y artículo, y se dividen por experimento con fecha de corte 2014-10-01: 7.537 unidades de entrenamiento (200 reservadas como desarrollo), 4.407 de test. Los pares se forman con titulares cuyas tasas de clic difieren con p < 0,05 (4.928 de entrenamiento, 2.892 de test). El ajuste se realizó sobre impresiones y clics sumados, con un objetivo de verosimilitud binomial a nivel de experimento que incluye un término de atractivo por artículo perfilado fuera. El entrenamiento se ejecutó con MLX en Apple silicon.

## Capacidades

- Puntuación de titulares: asigna una puntuación (logit de clic) a un titular individual mediante el prompt `Headline: {h}\nWould this reader click this headline? Answer click or skip.\nAnswer:`.
- Comparación de pares: dentro de un mismo experimento, la diferencia de puntuaciones entre dos titulares predice cuál obtuvo más clics.
- Predicción de clics a nivel de experimento: el logit de clic alimenta una verosimilitud binomial con impresiones y clics reales.
- No soporta generación de texto libre, tool calling, agentes, visión ni audio: es un adaptador especializado de clasificación binaria.
- Multilingüismo: solo inglés, restringido al dominio de titulares de medios.
- Capacidad especial: integración del objetivo de verosimilitud binomial a nivel de recuento, con vectores de prompt aprendidos en lugar de prompting manual.

## Casos de uso

- Investigación metodológica en NLP: reproducir la comparación registrada entre objetivo a nivel de recuento y a nivel de par sobre el Upworthy Research Archive, usando `score.py pairs` y los ficheros de predicciones incluidos.
- Auditoría de sesgos en titulares: analizar qué patrones lingüísticos asocia el adaptador con mayor tasa de clic, con fines de estudio y no de optimización real.
- Docencia en experimentación A/B: emplear el adaptador como ejemplo reproducible de modelado de resultados binomiales con un LLM como función de puntuación.
- Validación de pipelines MLX: verificar la carga de adaptadores no PEFT con mlx-lm mediante `score.py units --base <Qwen3-8B-Base>` y comparar con `unit_scores.json`.
- Estudio de calibración: examinar la relación entre los logits de clic y las tasas observadas en los 4.407 experimentos de test para evaluar descalibración.
- Punto de partida para replicaciones: reentrenar el adaptador sobre otros corpus de experimentos A/B (por ejemplo, otros archivos públicos) manteniendo la formulación binomial.
- Análisis de click-bait: usar las puntuaciones para estudiar la correlación entre clics predichos y calidad periodística, tal como advierte el Apéndice F del artículo.

## Benchmarks y rendimiento

| Métrica | Resultado | Intervalo de confianza 95 % |
|---|---|---|
| Precisión de pares retenidos (objetivo a nivel de recuento) | 87,45 % | [86,24, 88,62] |
| Precisión de pares retenidos (objetivo a nivel de par, adaptador comparado) | 86,55 % | [85,27, 87,79] |
| Diferencia entre objetivos | +0,90 puntos | [-0,17, +2,01] |

La comparación registrada no cumple el criterio preinscrito (intervalo excluyendo cero). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; el modelo base Qwen3-8B-Base requiere aproximadamente 16 GB en FP16 y alrededor de 6-8 GB en cuantización de 4 bits, aunque estos valores no se confirman en la información proporcionada.
- GPU recomendadas: el entrenamiento se realizó en Apple silicon con MLX; para inferencia con mlx-lm se requiere hardware Apple. No se documenta soporte para CUDA.
- GPU de consumo: el adaptador en sí ocupa 0,2 GB; el base de 8.000 M de parámetros puede caber en GPUs de consumo con cuantización, pero no se especifica compatibilidad.
- Opciones de despliegue: mlx-lm (único framework documentado); no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato no PEFT dificulta su uso en esos entornos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| upworthy-count-objective-qwen3-8b-lora | LoRA sobre Qwen3-8B-Base | Adaptador (base ~8.000 M) | No disponible | 87,45 % precisión de pares | CC BY 4.0 | Hugging Face |
| Adaptador de objetivo a nivel de par (mismo autor) | LoRA sobre Qwen3-8B-Base | Adaptador | No disponible | 86,55 % precisión de pares | No disponible | Referenciado en la model card |
| Qwen3-8B-Base | Transformer decoder | ~8.000 M | No disponible | No aplica (modelo general) | Apache 2.0 | Hugging Face |

No se dispone de información sobre otros adaptadores comparables de predicción de titulares en la documentación proporcionada.

## Limitaciones y advertencias

- Entrenado con los tests de titulares de un único editor (Upworthy, 2013-2015); la generalización a otros medios o épocas no está validada.
- Solo inglés; no soporta otros idiomas.
- Las puntuaciones ordenan titulares dentro de un mismo test y no son tasas de clic calibradas.
- Los clics no equivalen a beneficio para el lector; optimizar esta métrica puede favorecer el click-bait (Apéndice F del artículo).
- No debe usarse para decidir contenidos para audiencias reales sin nuevos tests.
- Es un adaptador de investigación, no un modelo completo; requiere el base Qwen3-8B-Base (Apache 2.0) y mlx-lm.
- El formato no es PEFT, lo que limita su integración con herramientas estándar de Hugging Face.
- La comparación registrada contra el objetivo a nivel de par no alcanza significación estadística.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; el dominio restringido reduce la exposición, pero no la elimina.
- Uso comercial: la licencia CC BY 4.0 lo permite con atribución, pero el propósito declarado es solo investigación.

## Enlaces

- Hugging Face: https://huggingface.co/lark-anon-27/upworthy-count-objective-qwen3-8b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Upworthy Research Archive: https://osf.io/jd64p/
- Artículo: Matias, Munger, Le Quere y Ebersole (2021), "The Upworthy Research Archive, a time series of 32,487 experiments in U.S. media", Scientific Data 8:195
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
