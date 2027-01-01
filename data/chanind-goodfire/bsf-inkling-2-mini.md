# chanind-goodfire/bsf-inkling-2-mini

## Resumen

`chanind-goodfire/bsf-inkling-2-mini` es un conjunto de block-sparse featurizers (BSF) —una variante de autoencoder disperso con estructura de bloques— entrenados sobre las activaciones de entrada de la capa MLP del modelo `thinkingmachines/Inkling-2-Mini-Base`. Lo desarrolla el usuario `chanind-goodfire` y se publica bajo la librería SAELens, con 1.627 descargas registradas en el momento de la consulta. No es un modelo generativo: es una herramienta de interpretabilidad mecanicista que descompone activaciones del MLP en características dispersas legibles.

El problema que resuelve es el de identificar qué unidades semánticas se activan dentro de un MLP concreto de un modelo grande, en el punto de gancho que SAEDashboard y Neuronpedia denominan `blocks.N.mlp.hook_in` (la entrada del módulo `mlp` de una capa decodificadora, después de su `post_attention_layernorm`). La relevancia actual viene de que el modelo base evaluado emplea una arquitectura con bucles de capas: tiene 24 capas de pesos, pero ejecuta las capas 6-17 tres veces, de modo que cada token atraviesa 48 capas efectivas, algo poco común y de interés para estudios de comportamiento y trazabilidad.

El repositorio ocupa 241,7 GB y contiene numerosas variantes (carpetas por capa desenrollada, tamaño de bloques y nivel de dispersión L0), con latentes de hasta 393.216 unidades y valores FVU en torno a 0,08-0,45 según variante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Block-sparse featurizer (BSF) sobre activaciones de entrada de MLP; entrenado con arquitectura tipo SAE de bloques (JumpReLU) |
| Parametros totales | No disponible (depende de la variante; número de latentes entre 65.536 y 393.216 por carpeta) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (es una herramienta de interpretabilidad, no un modelo generativo) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | No disponible en la información proporcionada (cargable con SAELens 6.61.0 o posterior) |

## Arquitectura y entrenamiento

Cada BSF es un block-sparse featurizer de tipo JumpReLU entrenado sobre las activaciones del punto de gancho `blocks.N.mlp.hook_in`, es decir, la entrada del módulo `mlp` de una capa del modelo `thinkingmachines/Inkling-2-Mini-Base` tras su normalización `post_attention_layernorm`. El repositorio agrupa variantes por capa desenrollada (`layer_N`), número de bloques (`blocks_16k`, `blocks_32k`, `blocks_65k`), tamaño de bloque (`size_4`, `size_8`, `size_12`) y nivel de dispersión objetivo (`l0_8`, `l0_32`). El número de latentes por variante va desde 65.536 (16k bloques × tamaño 4) hasta 393.216 (32k bloques × tamaño 12), con L0 medido entre aproximadamente 7,98 y 32,00 bloques activos, lo que corresponde a 31,9-384,0 latentes activos por token.

La numeración de capas es el detalle técnico más relevante: el modelo base tiene 24 capas de pesos pero ejecuta las capas 6-17 tres veces, por lo que cada token pasa por 48 capas. El autor numera estas 48 capas "desenrolladas" de 0 a 47 en orden de ejecución, de modo que `layer_10`, `layer_22` y `layer_34` corresponden a la capa de pesos 10 en su primera, segunda y tercera pasada respectivamente, y `layer_44` es la capa de pesos 20. Un gancho en una capa en bucle se dispara tres veces por pasada hacia adelante, por lo que hay que seleccionar la llamada correcta; el código de la model card proporciona una función `locate()` que mapea capa desenrollada a (capa de pesos, pasada de bucle) y un ejemplo de captura mediante `register_forward_pre_hook`. El escalado de entrada está plegado en los pesos, por lo que se deben pasar las activaciones en bruto.

El entrenamiento se realizó con SAELens (se requiere 6.61.0 o posterior) y los resultados se miden con FVU, dCE en nats, porcentaje de latentes muertos (`dead %`) y porcentaje de latentes inertes (`inert %`). El autor advierte que en este sitio de gancho sustituir la activación por su media eleva la pérdida de siguiente token en `mean_ablation_dce_nats`, un múltiplo pequeño del dCE propio del BSF, lo que indica que la entrada del MLP tiene un efecto pequeño sobre la salida del modelo.

## Capacidades

- Extracción de características dispersas interpretables a partir de activaciones del MLP del modelo base.
- Soporte de ganchos de capa intermedia mediante SAELens (`SAELens 6.61.0+`) y del proxy `LoopedHookedProxyLM` de SAEDashboard para resolver nombres de capas en bucle.
- Descomposición en bloques contiguos de características, con tamaños de bloque de 4, 8 y 12; no es un SAE de neuronas individuales.
- Variantes con niveles de dispersión calibrados (L0 de bloques 8 o 32) para explorar el compromiso entre reconstrucción (FVU) y selectividad.
- Integración con flujos de trabajo de interpretabilidad existentes: SAEDashboard, Neuronpedia y la librería `sae_lens`.
- No es un modelo generativo: no produce texto, código, matemáticas ni visión.
- No dispone de tool calling, agentes ni capacidades multilingües, al ser un componente de análisis.
- El contexto de aplicación depende del modelo base (`thinkingmachines/Inkling-2-Mini-Base`), no de la herramienta de interpretabilidad en sí.

## Casos de uso

- Análisis de mecanismos del MLP en un modelo con capas en bucle: entrenar y consultar BSFs sobre `blocks.N.mlp.hook_in` para separar el efecto de la primera, segunda y tercera pasada de las capas 6-17 y comprender cómo el modelo reutiliza circuitos a lo largo de la profundidad.
- Auditoría de características en Neuronpedia: servir los BSFs mediante SAELens para inspeccionar qué bloques de características se activan ante prompts concretos, con el objetivo de documentar unidades semánticas.
- Detección de características tóxicas o sesgadas: analizar los latentes activos en dominios concretos (por ejemplo, género o nacionalidad) para localizar bloques asociados a estereotipos y aplicar técnicas de ablación dirigida.
- Monitorización de producción en modelos base: usar BSFs de baja L0 (`l0_8`) con FVU moderado (0,13-0,45) para señalar activaciones anómalas en tiempo de inferencia, siempre teniendo en cuenta el pequeño dCE observado en este sitio.
- Investigación de razonamiento multi-paso: elegir variantes de capas desenrolladas intermedias (`layer_10`, `layer_22`, `layer_34`) para rastrear cómo la información se transforma entre pasadas del bucle en tareas de razonamiento.
- Comparación metodológica SAE vs BSF: usar el mismo punto de gancho que los SAE de Neuronpedia para evaluar si la estructura por bloques reduce el FVU frente a la dispersión por neuronas individuales.
- Educación y divulgación técnica: emplear la captura de activaciones con `register_forward_pre_hook` y `SAE.from_pretrained(...)` como ejemplo reproducible de interpretabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (no se proporcionan métricas de MMLU, HumanEval, GSM8K ni similares, al no ser un modelo generativo). Los datos cuantitativos disponibles son las métricas de reconstrucción de cada BSF, resumidas de forma representativa:

| Carpeta | Capa | Latentes | L0 bloques | L0 latentes | FVU | dCE (nats) | dead % | inert % |
|---|---|---|---|---|---|---|---|---|
| `layer_1/blocks_16k_size_4/l0_8` | 1 | 65.536 | 7,98 | 31,9 | 0,224 | 0,000 | 0,01 | 0,23 |
| `layer_1/blocks_32k_size_12/l0_32` | 1 | 393.216 | 32,00 | 384,0 | 0,082 | 0,000 | 0,10 | 0,70 |
| `layer_10/blocks_16k_size_4/l0_8` | 10 | 65.536 | 8,00 | 32,0 | 0,454 | 0,001 | 0,00 | 0,00 |
| `layer_10/blocks_32k_size_8/l0_32` | 10 | 262.144 | 31,91 | 255,3 | 0,277 | 0,001 | 0,00 | 0,00 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio completo ocupa 241,7 GB y cada variante cargable puede contener entre 65.536 y 393.216 latentes, con 16.384-65.536 bloques y tamaños de bloque de 4-12.
- GPU recomendadas: se recomienda una GPU con memoria suficiente para el tamaño del diccionario y las activaciones del modelo base; el ejemplo de la model card usa `device="cuda"` con `dtype=torch.bfloat16` y `device_map="cuda"`.
- Cabeza en GPU de consumo: no se aportan datos; se requiere comprobar la variante y el modelo base antes de asumir que cabe.
- Opciones de despliegue: `sae_lens` 6.61.0 o posterior con `SAE.from_pretrained("chanind-goodfire/bsf-inkling-2-mini", ...)`, y soporte de `LoopedHookedProxyLM` de SAEDashboard para resolver capas en bucle.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Punto de gancho | Latentes | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `chanind-goodfire/bsf-inkling-2-mini` | BSF (block-sparse featurizer) | `blocks.N.mlp.hook_in` | 65.536-393.216 | no disponible | Hugging Face, 1.627 descargas |
| `neuronpedia/inkling-2-mini-saes` | SAE | mismo punto de gancho (referencia del autor) | no disponible | no disponible | Hugging Face (referenciado) |
| Otros BSF/SAE de SAELens | SAE/BSF | segun modelo base | no disponible | no disponible | ecosistema SAELens |

La alternativa directa citada por el autor son los SAE de Neuronpedia para el mismo modelo base, que comparten numeración de capas desenrolladas y permiten comparar la reconstrucción por neuronas individuales frente a la estructura por bloques.

## Limitaciones y advertencias

- No es un modelo generativo: no debe emplearse para tareas de texto, código o multimodalidad; su uso fuera de la interpretabilidad carece de sentido.
- Licencia no disponible: no se puede confirmar el permiso para uso comercial ni las obligaciones de atribución.
- El efecto del sitio de gancho sobre la salida es pequeño: el autor indica que sustituir la activación por su media eleva la pérdida de siguiente token en un múltiplo pequeño del dCE del BSF, así que las ablaciones deben interpretarse con cautela.
- Capas en bucle: un gancho sobre una capa 6-17 se dispara tres veces por forward pass; usar el índice incorrecto produce características de la pasada equivocada. Es imprescindible aplicar `locate()` o usar `LoopedHookedProxyLM`.
- El escalado de entrada está plegado en los pesos: pasar activaciones ya escaladas altera la reconstrucción.
- Tamaño de diccionario muy elevado en las variantes grandes: hasta 393.216 latentes, con FVU muy diferentes entre capas (0,082 en `layer_1` frente a 0,454 en `layer_10`).
- Dependencia de versión: se requiere SAELens 6.61.0 o superior.
- Riesgo de interpretar características de forma excesivamente literal; los porcentajes `dead %` y `inert %` indican que algunas unidades no son útiles (por ejemplo, 1,30 % de inertes en `layer_1/blocks_65k_size_4/l0_8`).
- No se han publicado datos de sesgo, alucinación ni evaluación multilingüe del propio BSF; cualquier conclusión sobre el modelo base debe validarse con otras herramientas.

## Enlaces

- [Hugging Face: chanind-goodfire/bsf-inkling-2-mini](https://huggingface.co/chanind-goodfire/bsf-inkling-2-mini)
- [Neuronpedia: Inkling 2 Mini SAEs](https://huggingface.co/neuronpedia/inkling-2-mini-saes)
- [Modelo base: thinkingmachines/Inkling-2-Mini-Base](https://huggingface.co/thinkingmachines/Inkling-2-Mini-Base)
- [SAELens (librería)](https://github.com/safety-research/sae-lens)
- [SAEDashboard](https://github.com/safety-research/sae-dashboard)
