# chanind-goodfire/bsf-gemma-2-2b

## Resumen

`chanind-goodfire/bsf-gemma-2-2b` es un repositorio de block-sparse featurizers (BSF) entrenados sobre el flujo residual del modelo `google/gemma-2-2b`. No es un modelo de lenguaje generativo, sino un conjunto de diccionarios interpretables tipo SAE (sparse autoencoder) con activaciones JumpReLU y estructura por bloques, pensados para descomponer las activaciones internas de Gemma 2 2B en características dispersas y analizables. Lo publica el usuario `chanind-goodfire` y se carga con la librería SAELens (versión 6.61.0 o superior) mediante la API `SAE.from_pretrained`.

La propuesta técnica es nueva respecto a los SAE convencionales: cada latente se agrupa en bloques de 4, 8 o 12 componentes y se fuerza la dispersión a nivel de bloque (L0 medido en bloques activos, que se traduce en un número concreto de latentes activos). El repositorio incluye 40 variantes que cubren tres capas (1, 6 y 12), tres tamaños de diccionario (16k, 32k y 65k bloques) y varios niveles de dispersión, con métricas de reconstrucción (FVU y dCE en nats) y recuento de latentes muertos e inertes.

Es relevante ahora porque ofrece un conjunto amplio y sistemático de BSFs para un modelo abierto pequeño y muy usado en interpretabilidad, con métricas comparables entre capas y configuraciones. El tamaño del repositorio es de 302,1 GB, lo que refleja la cantidad de variantes empaquetadas más que el tamaño de un único artefacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Block-sparse featurizer (SAE con activacion JumpReLU y agrupacion por bloques) sobre el flujo residual de `google/gemma-2-2b` |
| Parametros totales | No disponible como cifra global; por variante, el diccionario tiene entre 65 536 y 393 216 latentes segun la carpeta |
| Parametros activos | No aplica (no es MoE); L0 efectivo por variante entre 32,0 y 384,8 latentes activos |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No disponible en la informacion proporcionada (carga via SAELens 6.61.0 o superior) |

Detalle por capa y configuracion (segun la model card):

| Capa | Hook point | Bloques | Tamano de bloque | Latentes |
|---|---|---|---|---|
| 1 | `blocks.1.hook_resid_post` | 16 384 / 32 768 / 65 536 | 4, 8 o 12 | 65 536 / 131 072 / 196 608 / 262 144 / 393 216 |
| 6 | `blocks.6.hook_resid_post` | 16 384 / 32 768 / 65 536 | 4, 8 o 12 | 65 536 / 131 072 / 196 608 / 262 144 / 393 216 |
| 12 | `blocks.12.hook_resid_post` | 16 384 | 4, 8 o 12 | 65 536 / 131 072 / 196 608 |

## Arquitectura y entrenamiento

Cada featurizer es un diccionario disperso con activacion JumpReLU entrenado sobre la salida posterior del bloque residual (`hook_resid_post`) de `google/gemma-2-2b`. A diferencia de un SAE clásico con latentes independientes, la unidad de dispersión es el bloque: se activan o desactivan grupos de 4, 8 o 12 componentes a la vez, y la métrica L0 se reporta en bloques activos (L0 blocks) y en latentes activos equivalentes (L0 latents). Por ejemplo, la variante `layer_1/blocks_16k_size_4/l0_8` activa 8,03 bloques de 4 componentes, es decir, 32,1 latentes de media, sobre un diccionario de 65 536 latentes.

La model card documenta, por selección de capa, tamaño de bloque y nivel de dispersión, cuatro métricas: FVU (fracción de varianza no explicada), dCE en nats (cambio en la pérdida de entropía cruzada del modelo al intervenir con la reconstrucción), número de latentes muertos y número de latentes inertes. No se especifica en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de ajuste adicionales. La tendencia observada en las métricas: FVU y dCE mejoran al aumentar el número de bloques del diccionario y al reducir el tamaño de bloque; las capas 1 y 6 reconstruyen sustancialmente mejor que la capa 12 (por ejemplo, en capa 1 con 32k bloques de 12 y L0 de 32, FVU 0,037 y dCE 0,006 nats; en capa 12 con 16k bloques de 12 y L0 de 32, FVU 0,175 y dCE 0,067 nats).

## Capacidades

- No genera texto ni es un modelo de inferencia lingüística: es un artefacto de interpretabilidad para el modelo `google/gemma-2-2b`.
- Descomposición de activaciones del flujo residual en características dispersas mediante bloques de 4, 8 o 12 latentes.
- Extracción de características interpretables en tres capas (1, 6 y 12) con hook points `blocks.{1,6,12}.hook_resid_post`.
- Soporta análisis comparativo de dispersión frente a reconstrucción mediante las métricas FVU y dCE incluidas por variante.
- Integración directa con SAELens (versión 6.61.0 o superior) mediante `sae_lens.SAE.from_pretrained`.
- No dispone de tool calling, agentes, capacidades multilingües, visión ni audio; no aplica a este tipo de artefacto.

## Casos de uso

- Análisis de mecanismos en Gemma 2 2B: cargar una variante de capa 1 o 6 y estudiar qué características se activan en prompts concretos para localizar circuitos internos o direcciones de representación.
- Evaluación comparativa de SAE frente a BSF: usar las métricas FVU y dCE ya publicadas para cada carpeta y comparar el compromiso entre dispersión por bloques y reconstrucción frente a SAE estándar entrenados sobre el mismo modelo.
- Monitorización de características en producción de un pipeline que usa Gemma 2 2B: aplicar intervenciones con la reconstrucción del featurizer para medir el impacto (dCE en nats) de latentes o bloques concretos sobre la salida.
- Investigación en seguridad y alineamiento: identificar y abortar direcciones asociadas a comportamientos no deseados mediante edición de activaciones del flujo residual en capas tempranas, donde el repositorio da variantes de menor FVU.
- Selección de configuración según presupuesto de cómputo: elegir entre 16k, 32k y 65k bloques y entre bloques de 4, 8 o 12 según el equilibrio necesario entre granularidad de la interpretación y coste de carga y análisis.
- Replicación de metodología: emplear las 40 variantes publicadas como referencia para entrenar BSFs propios sobre otros modelos o sobre otras capas de Gemma 2 2B, calibrando niveles L0 de bloques y tamaño de bloque.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de modelos generativos (MMLU, HumanEval, GSM8K) porque el artefacto no es un modelo de lenguaje. Las métricas publicadas son de reconstrucción de características y se resumen a continuación (extracto representativo; la model card contiene la tabla completa de 40 variantes).

| Variante | Capa | Bloques | Tamano bloque | Latentes | L0 bloques | L0 latentes | FVU | dCE (nats) | Muertos | Inertes |
|---|---|---|---|---|---|---|---|---|---|---|
| `layer_1/blocks_16k_size_4/l0_8` | 1 | 16 384 | 4 | 65 536 | 8,03 | 32,1 | 0,112 | 0,037 | 8 | 21 |
| `layer_1/blocks_16k_size_4/l0_96` | 1 | 16 384 | 4 | 65 536 | 96,11 | 384,4 | 0,060 | 0,010 | 13 | 28 |
| `layer_1/blocks_16k_size_12/l0_32` | 1 | 16 384 | 12 | 196 608 | 32,07 | 384,8 | 0,047 | 0,008 | 4 | 14 |
| `layer_1/blocks_32k_size_12/l0_32` | 1 | 32 768 | 12 | 393 216 | 32,09 | 385,1 | 0,037 | 0,006 | 19 | 36 |
| `layer_6/blocks_16k_size_4/l0_8` | 6 | 16 384 | 4 | 65 536 | 8,00 | 32,0 | 0,198 | 0,081 | 2 | 16 |
| `layer_6/blocks_32k_size_12/l0_32` | 6 | 32 768 | 12 | 393 216 | 31,90 | 382,8 | 0,081 | 0,012 | 7 | 24 |
| `layer_12/blocks_16k_size_4/l0_8` | 12 | 16 384 | 4 | 65 536 | 7,99 | 32,0 | 0,285 | 0,241 | 4 | 7 |
| `layer_12/blocks_16k_size_8/l0_32` | 12 | 16 384 | 8 | 131 072 | 31,99 | 255,9 | 0,161 | 0,051 | 2 | 4 |

Observaciones de los datos: el FVU mínimo publicado es 0,037 (capa 1, 32 768 bloques de 12, L0 32) y el dCE mínimo 0,006 nats (misma variante); la capa 12 empeora notablemente en ambas métricas en todas las configuraciones disponibles. El peor recuento de latentes muertos aparece en `layer_1/blocks_65k_size_4/l0_96` con 319 muertos y 359 inertes.

## Requisitos de hardware

- VRAM de inferencia: no disponible de forma explícita en la información proporcionada. Depende de la variante; el repositorio completo ocupa 302,1 GB y contiene 40 featurizers, pero el tamaño de un único diccionario no se detalla.
- GPU recomendadas: no disponible. El artefacto requiere ejecutar al mismo tiempo `google/gemma-2-2b` para extraer activaciones, por lo que la huella conjunta excede la del featurizer.
- GPU de consumo: plausible en GPUs de consumo con 24 GB o más para el modelo base en precisión reducida más una variante pequeña (16k bloques de 4, 65 536 latentes), aunque no se indica en la información disponible.
- Opciones de despliegue: carga mediante SAELens 6.61.0 o superior (`SAE.from_pretrained`). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos sobre BSFs o SAE comparables para `google/gemma-2-2b` de otros autores, ni de sus métricas (FVU, dCE, L0) para establecer una comparación cuantitativa.

| Alternativa | Parametros | Contexto | Rendimiento (FVU/dCE) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `chanind-goodfire/bsf-gemma-2-2b` | 65 536 a 393 216 latentes por variante | No aplica | FVU 0,037 a 0,285; dCE 0,006 a 0,241 nats | No disponible | Publico en Hugging Face (8 704 descargas) |
| Otras alternativas de interpretabilidad | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El artefacto está acoplado a `google/gemma-2-2b`: no es utilizable con otros modelos ni como generador de texto.
- Las métricas de reconstrucción empeoran de forma significativa en la capa 12; usar variantes de capa 12 reduce la fidelidad de la interpretación.
- Algunas variantes presentan latentes muertos e inertes elevados (hasta 319 muertos y 359 inertes en `layer_1/blocks_65k_size_4/l0_96`), lo que reduce la cobertura útil del diccionario.
- La licencia no está indicada en la información disponible: es necesario verificarla antes de cualquier uso comercial o redistribución.
- No se informa de sesgos, riesgos de alucinación ni cobertura idiomática del modelo base en esta ficha; conviene consultar la model card de `google/gemma-2-2b` y sus términos de licencia.
- El repositorio agrupa 40 variantes y pesa 302,1 GB: es necesario descargar solo la carpeta deseada y gestionar el almacenamiento en consecuencia.
- Se requiere SAELens 6.61.0 o superior; versiones anteriores pueden no cargar correctamente este formato de bloque disperso.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/chanind-goodfire/bsf-gemma-2-2b
- Modelo base: https://huggingface.co/google/gemma-2-2b
- Librería SAELens: no disponible en la información proporcionada
