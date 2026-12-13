# ianakiaradavid/ft-inkling-sys1

## Resumen

`ft-inkling-sys1` es un adaptador LoRA (PEFT) sobre el modelo base `thinkingmachines/Inkling-2-Mini`, publicado por el usuario `ianakiaradavid`. No es un modelo independiente: es un ajuste fino orientado a un problema muy concreto, la emisión de decisiones tipadas ("typed decisions") en formato JSON compacto y de un solo disparo, junto con la calibración de las probabilidades del siguiente token sobre un conjunto cerrado de opciones válidas. El adaptador forma parte de la pista de trabajo `ft-inkling` del entorno denominado Halo.

El objetivo declarado es mejorar la precisión y, sobre todo, la calibración de las respuestas en tareas de decisión sintéticas, manteniendo el modo de razonamiento desactivado (`reasoning_effort=none`). El checkpoint seleccionado (`armB2_ckpt70`) se congeló en el paso 70 de una planificación coseno de 140 pasos, tras selección sobre `dev_select`. La relevancia actual reside en que demuestra una metodología reproducible de ajuste fino con dos rutas de supervisión (KL sobre opciones y entropía cruzada ponderada por valor en JSON) y con métricas de calibración (ECE, Brier, KL) reportadas con intervalos de confianza pareados.

La información pública disponible es escasa: el repositorio pesa 0,0 GB (probablemente solo contiene los pesos del adaptador, de pocos megabytes), no declara pipeline ni idiomas, y no hay resultados de benchmarks generales del modelo base en la model card. La ficha se completa con los datos disponibles y marca explícitamente lo que no se conoce.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer `thinkingmachines/Inkling-2-Mini`; el modelo base usa atención eager y convolución causal nativa (`native_causal_conv1d`) |
| Parametros totales | No disponible (el adaptador LoRA es de rango reducido; el tamaño del repo es 0,0 GB) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible (el modelo base no la declara en la model card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (adaptador PEFT: `adapter_model.safetensors` + `adapter_config.json`) |

## Arquitectura y entrenamiento

El adaptador añade actualizaciones LoRA al modelo base `Inkling-2-Mini` en la revisión `fcd43a4241eb71e9f56f5f4d4bb125438cc613d9`. El método de entrenamiento, denominado Halo, combina dos rutas de supervisión con `reasoning_effort=none` en ambas. La primera, **Option-KL**, normaliza la probabilidad del siguiente token sobre las opciones de respuesta válidas y minimiza la divergencia KL respecto a la distribución objetivo del profesor. La segunda, **entropía cruzada JSON ponderada por valor**, supervisa una respuesta JSON minificada para el caso completo y asigna mayor peso a los tokens que contienen el valor de la respuesta que a los tokens de sintaxis.

El checkpoint se congeló en el paso 70 de una planificación coseno de 140 pasos, seleccionado sobre `dev_select`. El recibo de entrenamiento registra 1.353 segundos hasta el checkpoint seleccionado y 2.620 segundos de tiempo de ejecución del Trainer para la planificación completa en una GPU RTX PRO 6000. El adaptador incluye huellas SHA-256 tanto de `adapter_config.json` (`878cb94d...`) como de `adapter_model.safetensors` (`22acef83...`), y un `checkpoint_fingerprint` congelado (`530f3b20...`), lo que facilita la verificación de integridad en producción.

## Capacidades

- Generación de decisiones tipadas en JSON compacto y de un solo disparo, con cumplimiento estricto del esquema (1.0000 de cumplimiento estricto en la evaluación codiciosa).
- Calibración de probabilidades sobre conjuntos cerrados de opciones válidas (modo `logprob`), con KL respecto al objetivo reducida de 2,241 a 0,101.
- Razonamiento de un solo paso sin cadena de pensamiento (`reasoning_effort=none`); no está diseñado para razonamiento multi-paso ni para agentes.
- No se declara soporte de tool calling ni de function calling en la información disponible.
- Capacidades multilingües: no disponibles en la model card.
- Capacidades de visión o audio: no disponibles.
- Modo de razonamiento configurable en el modelo base (`reasoning_effort` con valores `none` y `low` según los experimentos reportados).

## Casos de uso

- **Clasificación y enrutamiento de tickets con probabilidades calibradas**: el adaptador devuelve una distribución sobre opciones válidas (por ejemplo, categorías de incidencia) con ECE de 0,142 en el modo `logprob`, lo que permite fijar umbrales de confianza y derivar a revisión humana los casos con probabilidad baja.
- **Extracción de campos estructurados en pipelines de ingesta**: la ruta `json_case` produce JSON minificado con cumplimiento estricto del esquema del 100 % en la evaluación codiciosa, adecuado para alimentar sistemas posteriores que exigen un contrato de datos fijo.
- **Decisión de workflow sintético en un solo disparo**: dado un caso y un conjunto cerrado de acciones posibles, el modelo selecciona una acción y emite un JSON con el valor elegido; la ponderación por valor en la supervisión reduce errores en el campo decisivo frente a los tokens de sintaxis.
- **Sistemas de moderación con umbral de confianza**: la mejora del Brier score (de 0,328 a 0,055 en `logprob`) permite usar las probabilidades como señal de riesgo en lugar de solo la etiqueta argmax.
- **Evaluación de calibración en investigación**: el adaptador y sus recibos de evaluación (con intervalos de confianza pareados y semillas fijas) sirven como referencia reproducible para estudiar métodos de calibración sobre modelos pequeños.
- **Prototipado rápido en GPU de consumo**: al ser un adaptador LoRA sobre un modelo Mini, el coste de almacenamiento y de carga es bajo (repo de 0,0 GB), lo que facilita experimentar con el ajuste sin replicar el entrenamiento completo.
- **Verificación de integridad en despliegue**: los digests SHA-256 publicados permiten validar que los pesos servidos en producción coinciden con los evaluados antes de habilitar el adaptador.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test retenido de decisiones tipadas (400 casos, 2.000 decisiones), con tres pasadas deterministas y atención eager más convolución causal nativa. Valores redondeados a seis decimales según el recibo original.

| Modo | Métrica | Base | Base con prompt | LoRA | Δ vs base [IC 95 %] |
|---|---|---|---|---|---|
| `logprob` | Precisión | 0,687000 | 0,704000 | 0,779500 | +0,092500 [+0,069500, +0,114500] |
| `logprob` | KL respecto al objetivo | 2,241151 | 2,484628 | 0,101383 | -2,139768 [-2,273894, -2,000276] |
| `logprob` | Brier | 0,327859 | 0,318492 | 0,054671 | -0,273187 [-0,292192, -0,254555] |
| `logprob` | ECE | 0,240876 | 0,227143 | 0,142182 | -0,098694 [-0,132566, -0,065882] |
| `json_case` | Precisión | 0,680500 | 0,702500 | 0,767500 | +0,087000 [+0,061500, +0,110500] |
| `json_case` | KL respecto al objetivo | 0,376927 | 0,306837 | 0,236732 | -0,140195 [-0,163780, -0,117013] |
| `json_case` | Brier | 0,189919 | 0,150928 | 0,094626 | -0,095293 [-0,108472, -0,083162] |
| `json_case` | ECE | 0,110380 | 0,063530 | 0,108935 | -0,001445 [-0,036450, +0,032110] |

Generación JSON codiciosa (semilla 101):

| Métrica | Base | Base con prompt | LoRA |
|---|---|---|---|
| Cumplimiento estricto del caso | 1,0000 | 1,0000 | 1,0000 |
| Generación en el límite | 0,0000 | 0,0000 | 0,0000 |
| Media de tokens nuevos | 117,4725 | 117,4675 | 117,6425 |

Pantalla general de 500 ítems (MMLU y AQuA-RAT) con `reasoning_effort=low`, una pasada por escalón de límite:

| Límite K | Estricto base / LoRA | Δ | En el límite base / LoRA | Sin límite (n) base → LoRA | Veredicto |
|---|---|---|---|---|---|
| 1.024 | 0,8760 / 0,8640 | -0,0120 | 20/500 (4,0 %) / 33/500 (6,6 %) | 464 · 0,924569 → 0,928879 | `REGRESSION_FAIL` |
| 4.096 | 0,8940 / 0,8960 | +0,0020 | 4/500 (0,8 %) / 9/500 (1,8 %) | 490 · 0,902041 → 0,912245 | `REGRESSION_FAIL` |
| 8.192 | 0,8940 / 0,8980 | +0,0040 | 2/500 (0,4 %) / 5/500 (1,0 %) | 495 · 0,896970 → 0,907071 | `NON_REGRESSION_PASS` |

La evaluación de paridad en frío del modelo base reprodujo `logprob` 0,6870 y `json_case` 0,6805, con un pico de 96.264 MiB de memoria GPU y 885,74 segundos de evaluación (976 segundos totales).

## Requisitos de hardware

- Memoria GPU: la evaluación en frío del modelo base alcanzó un pico de 96.264 MiB (unos 94 GB), lo que sitúa la inferencia en el rango de GPUs de centro de datos de gran capacidad.
- GPU recomendadas: RTX PRO 6000 (usada para el entrenamiento, con 2.620 segundos de planificación completa); por el pico de memoria medido, se requiere una GPU con al menos 96 GB, como A100 80 GB en configuración ajustada o H100 80/96 GB.
- GPU de consumo: no cabe en GPUs de consumo tipo RTX 4090 (24 GB) con la configuración evaluada; no se dispone de datos de cuantización que permitan reducir el requisito.
- Opciones de despliegue: no se documentan en la model card; el adaptador se carga mediante PEFT sobre el modelo base, y la evaluación se ejecuta con el entorno bloqueado de Halo y el comando `python -m scripts.ft_inkling_sys1.judge_eval`.
- Latencia y throughput: no disponibles; solo se conoce el tiempo de evaluación (885,74 segundos para 400 casos y 2.000 decisiones, aproximadamente 2,2 segundos por caso en la configuración medida).

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Precisión en decisiones tipadas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `ft-inkling-sys1` (este adaptador) | LoRA sobre Inkling-2-Mini | No disponible | No disponible | 0,7795 (`logprob`) / 0,7675 (`json_case`) | Apache 2.0 | Hugging Face |
| `thinkingmachines/Inkling-2-Mini` (base) | Transformer Mini | No disponible | No disponible | 0,6870 (`logprob`) / 0,6805 (`json_case`) | No disponible | Hugging Face |
| `thinkingmachines/Inkling-2-Mini` con prompt | Transformer Mini | No disponible | No disponible | 0,7040 (`logprob`) / 0,7025 (`json_case`) | No disponible | Hugging Face |

No se dispone de información sobre otros adaptadores o modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- El adaptador está especializado en decisiones tipadas de un solo disparo con `reasoning_effort=none`; no se ha validado para razonamiento multi-paso, agentes ni tool calling.
- En la pantalla general de 500 ítems, los dos primeros escalones del límite superaron la guarda del 1 % y se marcaron como `REGRESSION_FAIL`; solo el escalón de 8.192 alcanzó `NON_REGRESSION_PASS`. El adaptador puede degradar ligeramente el rendimiento en tareas generales con límites de generación cortos.
- En el modo `json_case`, la ECE no mejora de forma significativa frente al modelo base (Δ -0,001445 con intervalo que cruza cero) e incluso empeora frente al modelo base con prompt (Δ +0,045405). La calibración en esa ruta no está garantizada.
- No se declaran idiomas soportados ni sesgos conocidos; al ser un ajuste sobre un modelo Mini sin documentación de composición del dataset de entrenamiento, el riesgo de alucinación y de sesgos heredados del modelo base no puede evaluarse.
- La licencia Apache 2.0 del adaptador no cubre necesariamente el modelo base; debe verificarse la licencia de `thinkingmachines/Inkling-2-Mini` antes de uso comercial.
- El repositorio no incluye pipeline, idiomas ni datos de cuantización; el despliegue en producción requiere validar el entorno de evaluación (atención eager y `native_causal_conv1d`) para reproducir las métricas reportadas.
- Los resultados provienen de un conjunto de test sintético de 400 casos; la generalización a distribuciones reales de decisión no está demostrada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ianakiaradavid/ft-inkling-sys1
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Revisión del modelo base citada: `fcd43a4241eb71e9f56f5f4d4bb125438cc613d9`
- Repositorio o paper del método Halo: no disponible en la información proporcionada
- Blog o demo: no disponible en la información proporcionada
