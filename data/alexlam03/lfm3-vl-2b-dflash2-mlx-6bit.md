# alexLam03/LFM3-VL-2B-DFlash2-MLX-6bit

## Resumen

LFM3-VL-2B-DFlash2-MLX-6bit es una conversión no oficial a MLX en 6 bits del modelo borrador (draft model) LFM3-VL-2B-DFlash2 de Liquid AI, realizada por el usuario alexLam03. No es un modelo autónomo: se trata de un drafter de 275 MB que se acopla a LFM3-VL-2B (en su build MLX de 8 bits) para acelerar la decodificación especulativa en Apple Silicon. En cada pasada propone hasta 15 tokens y el modelo objetivo los verifica todos de una vez, descartando los fallos, de modo que el drafter afecta a la velocidad y no a la calidad de las respuestas.

El interés práctico está en el rendimiento medido en un Apple M4 Pro con 24 GB: hasta 252 tokens por segundo en tareas de razonamiento sobre gráficos (x2.2 frente a decodificación normal), 187 en gráficos sin modo thinking (x1.6), 144 en fotografías (x1.2) y 107 en texto sin imagen (x0.9, es decir, un 7 % más lento que sin drafter). El autor recomienda esta build de 6 bits como la opción equilibrada: rendimiento casi idéntico al de 8 bits, un 25 % menos de tamaño y una tasa de aceptación cercana a BF16.

La cuantización se aplica solo a capas lineales y a los dos codebooks del selector (grupo de 64, redondeo afín estándar de MLX sin calibración); normas y kernels de convolución permanecen en BF16. La licencia es LFM Open License v1.0, que restringe el uso comercial a empresas con ingresos anuales de 10 millones de dólares o más.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador para decodificación especulativa sobre LFM3-VL-2B (familia Liquid/LFM3); arquitectura interna exacta no disponible |
| Parametros totales | No disponible (el recuento de parámetros no está verificado; tamaño del repo 0,3 GB) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 6 bits, group size 64, redondeo afín estándar de MLX sin calibración; normas y kernels de convolución en BF16 |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (restricción comercial para empresas con ingresos anuales ≥ 10 M USD) |
| Formato de pesos | safetensors (layout mlx-vlm); librería mlx |

## Arquitectura y entrenamiento

El repositorio contiene únicamente el modelo borrador DFlash2 en formato MLX, convertido desde `LiquidAI/LFM3-VL-2B-DFlash2` (revisión `dcde2473c3979cbdc00417ed5d2db6ff97759b40`). La conversión afecta a `model.safetensors` (capas lineales y los dos codebooks del selector cuantizados a 6 bits con grupo de 64, tensores renombrados al layout de mlx-vlm), `config.json` (reescrito para el mismo layout con los parámetros de cuantización) y un `generate.py` añadido. No se realizó calibración.

El mecanismo es decodificación especulativa: el drafter genera hasta 15 tokens por pasada y el objetivo (LFM3-VL-2B en MLX 8-bit) los valida en una sola pasada; el número de tokens propuestos se reduce automáticamente cuando el objetivo rechaza de forma sostenida. El autor indica que el modelo original fue creado por Liquid AI y que esta conversión es no oficial y no cuenta con su respaldo. No hay datos sobre el entrenamiento del drafter original (tokens, composición del dataset, RLHF/DPO) en la información disponible.

## Capacidades

- Generación de borradores de tokens para decodificación especulativa en modelos de visión-lenguaje (pipeline image-text-to-text).
- Aceleración de respuestas sobre imágenes: razonamiento sobre gráficos, descripción de fotografías y preguntas visuales.
- Integración con modo thinking del modelo objetivo (la ganancia es mayor con thinking activado: x2.2 en gráficos).
- Verificación greedy con coincidencia casi total frente a decodificación normal: las diferencias aparecen solo cuando dos tokens siguientes están a menos de 0,125 logits, por cómo BF16 resuelve empates en bloque frente a token a token.
- No soporta vídeo en el script incluido.
- No es un modelo autónomo: no genera respuestas por sí mismo ni tiene capacidades propias de tool calling, agentes o multilingüismo documentadas.

## Casos de uso

- Aceleración de asistentes visuales en Mac: acoplar el drafter a LFM3-VL-2B-MLX-8bit en una app Swift nativa con mlx-swift-lm para reducir la latencia de respuestas sobre imágenes en Apple Silicon, con ganancias de hasta x2.2 en tareas de razonamiento visual.
- Análisis de gráficos y diagramas en local: en preguntas sobre ChartQA el rendimiento pasa de 115 a 252 tokens/s con thinking activado, lo que hace viable la interpretación interactiva de gráficas en portátiles con M4 Pro y 24 GB.
- Descripción y etiquetado de fotografías en lote: con COCO como referencia, el drafter sube de 116 a 144 tokens/s, útil para pipelines de generación de descripciones o metadatos de imagen en máquinas Apple.
- Prototipado de decodificación especulativa: `generate.py` incluye la opción `--compare`, que imprime la velocidad con y sin drafter, lo que sirve para evaluar el beneficio real en un hardware y una carga concretos antes de integrarlo.
- Evaluación de cuantizaciones en Apple Silicon: el repositorio ofrece builds de 8, 6 y 4 bits con tablas de aceptación y memoria pico (3,58 GB, 3,49 GB y 3,41 GB respectivamente), lo que permite elegir el compromiso tamaño/velocidad para un despliegue concreto.
- Despliegue en memoria ajustada: con 275 MB de drafter y 3,49 GB de pico total junto al objetivo de 8 bits, cabe en Macs de 24 GB y deja margen para otras aplicaciones; en chips M4 o anteriores el autor recomienda en su lugar la variante DSpark.

## Benchmarks y rendimiento

Rendimiento medido en Apple M4 Pro, 24 GB, con LFM3-VL-2B-MLX-8bit como objetivo (tokens por segundo; entre paréntesis, ganancia frente al objetivo solo):

| Build | Tamano | Graficos, thinking on | Graficos, thinking off | Fotos | Solo texto | Memoria pico |
|---|---:|---:|---:|---:|---:|---:|
| Sin drafter | - | 115 | 116 | 116 | 116 | 3,22 GB |
| 8-bit | 360 MB | 250 (x2,2) | 186 (x1,6) | 148 (x1,3) | 109 (x0,9) | 3,58 GB |
| 6-bit (esta build) | 275 MB | 252 (x2,2) | 187 (x1,6) | 144 (x1,2) | 107 (x0,9) | 3,49 GB |
| 4-bit | 191 MB | 244 (x2,1) | 188 (x1,6) | 145 (x1,2) | 108 (x0,9) | 3,41 GB |

Tasa de aceptación (tokens producidos por pasada del objetivo, thinking off; entre paréntesis, cambio frente a BF16):

| Build | Tamano | Graficos | Fotos | Solo texto |
|---|---:|---:|---:|---:|
| BF16 original | 678 MB | 3,85 | 2,89 | 2,12 |
| 8-bit | 360 MB | 3,83 (-0,4 %) | 2,90 (+0,3 %) | 2,13 (+0,4 %) |
| 6-bit (esta build) | 275 MB | 3,86 (+0,5 %) | 2,86 (-0,9 %) | 2,15 (+1,3 %) |
| 4-bit | 191 MB | 3,84 (-0,2 %) | 2,81 (-2,9 %) | 2,09 (-1,3 %) |

Metodología: app Swift nativa sobre mlx-swift-lm con los ajustes de muestreo recomendados por Liquid AI (temperatura 0,1, top-k 50, penalización de repetición 1,1); 10 prompts por columna (ChartQA, COCO, IFEval), hasta 256 tokens nuevos con thinking activado y 160 sin él, excluyendo el procesamiento de imagen y prompt. La aceptación se midió con 24 prompts por columna en greedy y los 15 tokens propuestos verificados contra las respuestas del objetivo. El autor advierte que diferencias de varios puntos porcentuales entre builds son ruido de muestreo.

## Requisitos de hardware

- VRAM/ memoria unificada: el drafter ocupa 275 MB; con el objetivo de 8 bits la memoria pico total es de 3,49 GB.
- Hardware objetivo: Apple Silicon con MLX. El autor recomienda DFlash2 para chips nuevos (M5 o posteriores) y DSpark para M4 o anteriores; las mediciones publicadas son sobre M4 Pro de 24 GB.
- No hay datos de GPU NVIDIA ni de despliegue en CUDA: el formato es safetensors con layout MLX.
- Opciones de despliegue: librería `mlx-vlm` (probado con 0.8.6) mediante el `generate.py` incluido, o `mlx-swift-lm` en apps Swift nativas.
- Latencia y throughput: 252 tokens/s en gráficos con thinking, 187 sin thinking, 144 en fotos y 107 en texto, frente a 115-116 sin drafter.
- En texto sin imagen el drafter penaliza un 7 %: no conviene activarlo en cargas puramente textuales.
- El port Swift del drafter usado en las mediciones es propio del autor y no forma parte del repositorio.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Rendimiento (M4 Pro, gráficos thinking on) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| LFM3-VL-2B-DFlash2-MLX-6bit | Drafter MLX 6-bit | 275 MB | 252 tok/s (x2,2) | LFM Open License v1.0 | HF (alexLam03, no oficial) |
| LFM3-VL-2B-DFlash2-MLX-8bit | Drafter MLX 8-bit | 360 MB | 250 tok/s (x2,2) | LFM Open License v1.0 | HF (alexLam03, no oficial) |
| LFM3-VL-2B-DFlash2-MLX-4bit | Drafter MLX 4-bit | 191 MB | 244 tok/s (x2,1) | LFM Open License v1.0 | HF (alexLam03, no oficial) |
| LFM3-VL-2B-DSpark-MLX-6bit | Drafter alternativo MLX 6-bit | no disponible | más rápido en M4 Pro según el autor; cifras no disponibles | LFM Open License v1.0 | HF (alexLam03, no oficial) |

## Limitaciones y advertencias

- No es un modelo autónomo: sin el objetivo LFM3-VL-2B no produce respuestas utilizables.
- En texto sin imagen reduce el rendimiento alrededor de un 7 % respecto a decodificar sin drafter.
- Las diferencias de aceptación entre cuantizaciones son de 1-3 % y deben tratarse como aproximadas; el muestreo es aleatorio.
- La conversión es no oficial y no está respaldada por Liquid AI; el modelo base pertenece a dicha compañía.
- La licencia LFM Open License v1.0 limita el uso comercial a empresas con ingresos anuales inferiores a 10 millones de dólares; para uso comercial por encima de ese umbral hay que revisar los términos del titular.
- No hay datos publicados sobre sesgos, alucinación, idiomas soportados ni longitud de contexto en la información disponible.
- El script incluido no soporta vídeo.
- El rendimiento solo está medido en Apple Silicon con MLX; no hay cifras para CUDA ni para otros backends.
- El autor no ha medido el modelo en chips M5 y recomienda DSpark en M4 o anteriores.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/alexLam03/LFM3-VL-2B-DFlash2-MLX-6bit
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B-DFlash2
- Modelo objetivo (LFM3-VL-2B): https://huggingface.co/LiquidAI/LFM3-VL-2B
- Objetivo MLX 8-bit: https://huggingface.co/LiquidAI/LFM3-VL-2B-MLX-8bit
- Build 8-bit del drafter: https://huggingface.co/alexLam03/LFM3-VL-2B-DFlash2-MLX-8bit
- Build 4-bit del drafter: https://huggingface.co/alexLam03/LFM3-VL-2B-DFlash2-MLX-4bit
- Alternativa DSpark 6-bit: https://huggingface.co/alexLam03/LFM3-VL-2B-DSpark-MLX-6bit
- Librería mlx-swift-lm: https://github.com/ml-explore/mlx-swift-lm
