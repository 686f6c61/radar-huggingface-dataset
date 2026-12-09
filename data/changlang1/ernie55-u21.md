# Changlang1/ernie55-u21

## Resumen

ERNIE-5.5 Flash `u21` es una cuantización mixta de los pesos maestros (BF16) del modelo `baidu/ERNIE-5.5-Flash-Preview`, publicada por el usuario Changlang1. No se trata de un modelo entrenado desde cero, sino de una conversión de precisión reducida diseñada específicamente para el motor de inferencia Radiance sobre cuatro GPU AMD RX 9070 de 16 GB (arquitectura gfx1201). El objetivo es hacer viable el despliegue de un modelo de mezcla de expertos (MoE) de gran tamano en hardware de consumo, manteniendo la fidelidad respecto a los maestros originales.

La innovación principal es el esquema de cuantización por tasas mixtas que da nombre al fichero: el 21 % de las celdas de expertos MoE, seleccionadas por tráfico servido y ordenadas según la métrica `p·g²·sig²`, se codifican a 4 bits (GPTQ u4, grupo 128, retícula de 8 niveles), mientras que el resto de expertos permanece en u3 uniforme. El `lm_head` y el router se calibran a IQ8R/i8, la proyección `attn_comp_proj` se mantiene en bf16 y el resto del tronco en i8. El resultado es un contenedor de 121,44 GiB en formato `.rad`.

La relevancia actual radica en que el autor reporta la mejor fidelidad de todas las variantes medidas sobre el mismo corpus público: KLD medio de 0,067085 frente a 0,093402 del contenedor uniforme publicado, con una mejora del 28,2 % en KLD emparejado por bloques de documento (p < 0,001). Es, por tanto, una pieza de infraestructura de cuantización más que un modelo nuevo, y su utilidad depende de disponer del motor Radiance y del hardware AMD indicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) heredada de ERNIE-5.5 Flash Preview; detalles completos del tronco no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (configurado en el ejemplo de servicio con `max-model-len: 32768`) |
| Tipos de cuantizacion | Mixta: GPTQ u4 (grupo 128, retícula de 8) en el 21 % de celdas de expertos; u3 uniforme en el resto de expertos; IQ8R/i8 en `lm_head` y `ernie_router`; bf16 en `attn_comp_proj`; i8 en el resto del tronco |
| Idiomas soportados | no disponible |
| Licencia | other (se aplican los términos de licencia originales de ERNIE-5.5 a los pesos derivados) |
| Formato de pesos | Radiance `.rad` (121,44 GiB) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer con mezcla de expertos (MoE), según indican las etiquetas y la descripción del contenedor. La model card no detalla el número de capas, la dimensión oculta, el número total de expertos ni el número de expertos activos por token; tampoco especifica el volumen de tokens de entrenamiento ni la composición del dataset. Lo que sí se documenta es el proceso de cuantización: los expertos se ordenan mediante una métrica de tráfico (`p·g²·sig²`) y se aplica un relleno hidráulico (water-fill) por rangos bajo una puerta de estabilidad de corpus, en un plan de nueve pasos. Cada nivel se valoró mediante KLD contra controles del mismo motor antes de publicarse.

La innovación técnica destacable no está en el entrenamiento sino en la compresión: la asignación no uniforme de bits a los expertos según su tráfico real de servicio, la calibración GPTQ de `lm_head` y del router a IQ8R/i8, y la decisión de mantener `attn_comp_proj` en bf16 porque su coste en calidad es menor que el de cuantizarlo a i8 (+0,15 GiB). El autor menciona que el fichero arranca y descuantiza correctamente sobre la build `radiance:ernie-mixed-h8-260` antes de la subida. No se documentan fases de RLHF ni DPO en esta ficha.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base ERNIE-5.5 Flash Preview; las capacidades concretas del base no se detallan en la información disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (los idiomas no figuran en la model card).
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Servicio con paralelismo de tensor TP4 y colocación `expert_tiered` con `weights-disk-tier` habilitado, lo que permite descargar pesos a disco y repartir expertos por niveles.

## Casos de uso

- Despliegue de ERNIE-5.5 Flash en hardware de consumo AMD: el contenedor está dimensionado para 4 × RX 9070 de 16 GB (64 GB de VRAM total) con TP4, lo que permite ejecutar un MoE grande en estaciones de trabajo con GPU de gama alta de consumo en lugar de aceleradores de centro de datos.
- Investigación en cuantización: el fichero sirve como referencia reproducible para estudiar el efecto de tasas mixtas por experto, ya que el autor publica métricas de KLD, ratio de perplejidad, top-1 y p99 frente a controles del mismo motor.
- Evaluación comparativa de contenedores: al existir otras variantes (`iq3r-v2`, `iq3rs-iq8r-h8-dspark-experimental`, `iq3rs-dspark`), se puede usar para medir el impacto de distintas estrategias de bits sobre el mismo corpus de 24 documentos y 2.023 posiciones.
- Servicio de inferencia con contexto de 32K: adecuado para tareas que requieran ventanas largas (análisis de documentos extensos, resumen de conversaciones) siempre que se acepte la latencia de un despliegue TP4 con tiering de expertos.
- Pruebas de integración del motor Radiance: el contenedor exige una build con los declares de tasa mixta e IQ8R-trio (rama mixta 2.4.1 o superior), por lo que es útil para validar dichas builds en pipelines de CI del propio motor.
- Benchmarking de fidelidad de cuantizaciones: dado que el autor reporta intervalos de confianza bootstrap, el modelo puede emplearse como punto de comparación en estudios de degradación de calidad por compresión.

## Benchmarks y rendimiento

Datos medidos por el autor sobre un corpus público de 24 documentos y 2.023 posiciones, tomando como referencia los maestros BF16 originales:

| Modelo | KLD medio | Ratio PPL | Top-1 | p99 | Tamano (GiB) |
|---|---|---|---|---|---|
| `ernie55-iq3r-v2` (u3 uniforme publicado) | 0,093402 | ×1,07463 | 92,437 % | 1,2359 | 116,30 |
| `ernie55-iq3rs-iq8r-h8-dspark-experimental` (gusta77) | 0,086016 | ×1,04078 | 92,684 % | 1,1676 | 120,12 |
| `ernie55-iq3rs-dspark` (eniga) | 0,078895 | ×1,06930 | 92,882 % | 1,0828 | 120,12 |
| **`u21` (este fichero)** | **0,067085** | **×1,04957** | **93,574 %** | **0,9295** | 121,44 |

El autor indica además que `u21` obtiene el KLD más bajo (0,056892) en un juez independiente de 66 documentos y 40.723 posiciones, disjunto de todo el tráfico de calibración, y que es la variante más cercana al release oficial MXFP4 de entre las medidas en ese mismo juez. La comparación emparejada por bloques de documento frente al contenedor publicado arroja −28,2 % de KLD medio, IC 95 % [−0,0400, −0,0160], 22 de 24 documentos, p < 0,001. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el contenedor ocupa 121,44 GiB en disco; con TP4 sobre 4 × RX 9070 de 16 GB (64 GB de VRAM) el autor emplea `expert_tiered` y `weights-disk-tier`, por lo que parte de los pesos se sirve desde disco y no reside íntegramente en VRAM.
- GPU recomendadas: 4 × AMD RX 9070 de 16 GB (gfx1201) según la configuración validada por el autor. No se documenta soporte para A100, H100 ni RTX 4090.
- GPU de consumo: sí, en el escenario de cuatro RX 9070 indicado; no se especifica compatibilidad con otras GPU de consumo ni con CUDA.
- Opciones de despliegue: exclusivamente el motor Radiance, con una build que incluya los declares de tasa mixta e IQ8R-trio (rama mixta 2.4.1 o superior). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | KLD medio | Ratio PPL | Top-1 | p99 | Tamano (GiB) | Licencia |
|---|---|---|---|---|---|---|
| `u21` (este fichero) | 0,067085 | ×1,04957 | 93,574 % | 0,9295 | 121,44 | other |
| `iq3r-v2` (uniforme u3) | 0,093402 | ×1,07463 | 92,437 % | 1,2359 | 116,30 | other |
| `iq3rs-iq8r-h8-dspark-experimental` | 0,086016 | ×1,04078 | 92,684 % | 1,1676 | 120,12 | other |
| `iq3rs-dspark` | 0,078895 | ×1,06930 | 92,882 % | 1,0828 | 120,12 | other |

Las cuatro variantes derivan del mismo modelo base (`baidu/ERNIE-5.5-Flash-Preview`) y comparten formato `.rad`, por lo que la comparación es directa en fidelidad y tamano. No se dispone de datos para comparar con contenedores de otros formatos (GGUF, safetensors) ni con modelos de otros autores.

## Limitaciones y advertencias

- Dependencia exclusiva del motor Radiance: el fichero no es utilizable con vLLM, llama.cpp, Ollama, TGI ni transformers sin conversión adicional, que no se documenta.
- Requiere una build concreta de Radiance (rama mixta 2.4.1 o superior) con los declares de tasa mixta e IQ8R-trio; versiones anteriores no podrán cargarlo.
- El hardware validado es específico (4 × RX 9070, gfx1201); no hay evidencia de funcionamiento en otras GPU ni en CUDA.
- Licencia "other": se aplican los términos originales de ERNIE-5.5 a los pesos derivados, por lo que el uso comercial queda sujeto a dicha licencia, cuyos detalles no se reproducen en la model card.
- Riesgo de alucinación y sesgos: no documentados para esta variante; al ser una cuantización, hereda los del modelo base, que tampoco se detallan.
- Idiomas soportados no especificados, lo que impide garantizar calidad multilingüe.
- El método de selección de expertos depende del tráfico de calibración; un cambio de distribución de uso podría degradar la ventaja de fidelidad reportada.
- Los benchmarks publicados son de fidelidad (KLD, PPL) frente a los maestros, no de capacidad en tareas estándar.
- El modelo tiene 0 descargas y 0 likes en Hugging Face, y fue creado y actualizado el mismo día (2026-12-09), por lo que carece de validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Changlang1/ernie55-u21
- Modelo base: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
