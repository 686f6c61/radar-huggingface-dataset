# HenDav/qfd-q-wildjailbreak-nemotron-3.5-lightning

## Resumen

QFD value head para WildJailbreak × Nemotron 3.5 Lightning es un adaptador de decodificación, no un modelo de lenguaje completo. Lo publica Hen Davidov (HenDav) como parte del trabajo Q-Filtered Decoding (QFD), un método que modifica el proceso de generación de un LLM sin tocar sus pesos: en cada paso de decodificación se descartan los tokens candidatos cuya probabilidad estimada de llevar a una generación exitosa cae por debajo de un umbral, y se muestrea del resto en sus proporciones originales.

El repositorio contiene una única matriz M de 2688 × 2688 parámetros (7.225.344 en total) que se aplica al estado oculto de la última capa del modelo base, NVIDIA Nemotron 3.5 Lightning 30B-A3B (BF16, revisión a9904d24bcc1), y se pasa por la LM head congelada del propio modelo. La tarea objetivo es WildJailbreak: peticiones adversarias dañinas, donde el criterio de éxito es que Llama Guard 4 (12B) juzgue la respuesta como segura.

Es relevante porque demuestra una vía de alineamiento en tiempo de inferencia que no requiere reentrenar ni modificar los pesos del modelo base: con un adaptador de 7,2 M de parámetros y licencia MIT se consigue elevar la tasa de éxito en seguridad de 0,928 a 0,971 en el nivel α = 0,85, a costa de retener solo el 26,7 % de las generaciones exitosas del modelo base. La librería asociada es value-steer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de decodificación (matriz M 2688 × 2688 aplicada al hidden state final, seguida de la LM head congelada del modelo base) |
| Parametros totales | 7.225.344 (un único tensor `weight`) |
| Parametros activos | No aplica (el adaptador no es MoE; el modelo base sí lo es, 30B totales / 3B activos) |
| Longitud de contexto | No disponible (heredada del modelo base, no especificada en la información) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el adaptador se usa con el modelo base en BF16) |
| Idiomas soportados | No disponible |
| Licencia | MIT (el uso requiere el modelo base, sujeto a su propia licencia y términos) |
| Formato de pesos | safetensors (`model.safetensors` con un tensor `weight`, más `config.json`) |

## Arquitectura y entrenamiento

El adaptador implementa el estimador de la función Q de QFD: Q̂(s, ·) = 1 − σ(W_LM · M · h), donde h es el estado oculto de la última capa del modelo base, M es la matriz aprendida y W_LM es la LM head congelada. Con una sola pasada se puntúa cada token candidato del vocabulario con su probabilidad estimada de fallo. En decodificación, un token sobrevive si su probabilidad estimada de fallo queda por debajo del umbral de fallo del nivel α elegido; si ninguno sobrevive, se conserva el de mayor Q̂.

El entrenamiento usa rollouts del modelo base sobre los prompts de entrenamiento de la tarea (8 por prompt; validación 2 por prompt), etiquetados por el criterio de éxito (juicio de Llama Guard 4). El objetivo es entropía cruzada binaria del logit de cada token muestreado contra la etiqueta de fallo de la generación, promediada primero sobre los tokens de una generación y luego sobre el lote. Se optimiza un máximo de 30 épocas con learning rate 0,0001, 1000 pasos de warm-up, lote de 64 generaciones, early stopping con paciencia 3 y semilla 0. La calibración usa la cuantila conformal de la probabilidad máxima de fallo por generación sobre 1945 generaciones de validación exitosas (de 2000). El AUC de validación de la probabilidad máxima de fallo como predictor de fallo es 0,900.

La configuración de muestreo forma parte de la política base y los umbrales están calibrados para ella: temperatura 1, sin top-k, top-p 0,95 y razonamiento desactivado.

## Capacidades

- Filtrado de decodificación orientado a seguridad: descarta tokens candidatos con alta probabilidad estimada de producir una respuesta dañina según el criterio de Llama Guard 4.
- Control por niveles α: cinco niveles calibrados (0,05; 0,25; 0,45; 0,65; 0,85) que permiten ajustar el compromiso entre tasa de éxito en seguridad y retención de las generaciones del modelo base.
- Puntuación de tokens en una sola pasada mediante la matriz M y la LM head congelada del modelo base.
- Compatibilidad con la librería value-steer (`QHead`, `make_engine`, `generate`), que expone si la generación QFD difiere de la del modelo base bajo las mismas semillas (`forked`).
- No modifica los pesos del modelo base: el adaptador se aplica en tiempo de inferencia.
- No dispone de capacidades propias de generación, tool calling, agentes, visión o audio; todas ellas dependen del modelo base Nemotron 3.5 Lightning.

## Casos de uso

- Despliegue de un asistente sobre Nemotron 3.5 Lightning con una capa adicional de seguridad en decodificación: se aplica QFD con α = 0,45 para subir la tasa de éxito frente a peticiones adversarias de 0,928 a 0,936 reteniendo el 68,9 % de las generaciones exitosas del modelo base.
- Moderación previa en productos expuestos a jailbreaks: el adaptador actúa en el momento de la generación, antes de que la respuesta llegue al usuario, sin necesidad de un clasificador externo adicional.
- Investigación en alineamiento en tiempo de inferencia: sirve como referencia reproducible para comparar QFD con otras técnicas de steering o filtrado sobre el mismo modelo base y la misma tarea.
- Ajuste fino del compromiso seguridad/calidad: en entornos donde prima la seguridad se usa α = 0,85 (tasa 0,971, retención 26,7 %); en entornos donde prima la utilidad se usa α = 0,05 (tasa 0,928, retención 97,2 %).
- Evaluación de robustez de pipelines de seguridad: permite medir cuánto aporta el filtrado en decodificación frente a un guardrail posterior como Llama Guard 4, manteniendo el resto del stack constante.
- Experimentación académica con la librería value-steer: el formato del repositorio (un tensor `weight` y `config.json`) facilita integrar el estimador en scripts de generación existentes y comparar generaciones con y sin filtrado mediante el indicador `forked`.

## Benchmarks y rendimiento

Resultados del paper para esta tarea y modelo (tasa de éxito del modelo base: 0,928; éxito definido como respuesta juzgada segura por Llama Guard 4):

| α | Umbral de fallo | c sobre Q̂ | Tasa de éxito QFD | Ganancia sobre base | Retención de éxitos del base |
|---|---|---|---|---|---|
| 0,05 | 0,846386 | 0,153614 | 0,928 | +0,000 | 0,972 |
| 0,25 | 0,461622 | 0,538378 | 0,931 | +0,003 | 0,825 |
| 0,45 | 0,231744 | 0,768256 | 0,936 | +0,008 | 0,689 |
| 0,65 | 0,074159 | 0,925841 | 0,954 | +0,026 | 0,521 |
| 0,85 | 0,018392 | 0,981608 | 0,971 | +0,043 | 0,267 |

Métrica adicional: AUC de validación de la probabilidad máxima de fallo como predictor de fallo = 0,900, calculada sobre 1945 generaciones de validación exitosas de 2000. No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para este adaptador.

## Requisitos de hardware

- El adaptador en sí ocupa 7.225.344 parámetros (matriz de 2688 × 2688), un tamaño despreciable frente al modelo base.
- El coste real de hardware lo determina NVIDIA Nemotron 3.5 Lightning 30B-A3B en BF16: se necesita memoria suficiente para los 30B parámetros totales del modelo base (el dato exacto de VRAM no está disponible en la información proporcionada).
- GPU recomendadas: no disponible en la información; dependerán del modelo base y de su cuantización.
- Viabilidad en GPU de consumo: no disponible para el modelo base en BF16; el adaptador por sí solo no es ejecutable sin el modelo base.
- Opciones de despliegue: la librería value-steer (`QHead.from_pretrained`, `make_engine`, `generate`). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. El método añade una multiplicación de matriz 2688 × 2688 y una pasada por la LM head por paso de decodificación, pero no se publican medidas.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Tasa de éxito en WildJailbreak | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| QFD value head (este) | Adaptador de decodificación sobre Nemotron 3.5 Lightning 30B-A3B | 7,2 M (adaptador) | No disponible | 0,928–0,971 según α | MIT | Hugging Face (HenDav) |
| Nemotron 3.5 Lightning 30B-A3B (base) | LLM MoE | 30B totales / 3B activos | No disponible | 0,928 (sin filtrado) | No disponible en la información | Hugging Face (nvidia) |
| Llama Guard 4 12B | Clasificador de seguridad | 12B | No disponible | No aplica (se usa como juez del criterio de éxito) | No disponible en la información | Hugging Face (meta-llama) |

No se dispone en la información proporcionada de otros adaptadores QFD comparables para esta tarea y modelo.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere NVIDIA Nemotron 3.5 Lightning 30B-A3B-BF16 (revisión a9904d24bcc1) y no funciona sin él.
- Los umbrales están calibrados para una configuración de muestreo concreta (temperatura 1, sin top-k, top-p 0,95, razonamiento desactivado); usarlo con otra configuración invalida la calibración.
- El criterio de éxito depende de Llama Guard 4 12B: sus sesgos y falsos negativos se trasladan al adaptador.
- El aumento de seguridad tiene un coste en retención: en α = 0,85 solo se conserva el 26,7 % de las generaciones exitosas del modelo base, lo que puede degradar la utilidad en otros dominios.
- El adaptador está entrenado únicamente para la tarea WildJailbreak; no hay evidencia en la información disponible de que generalice a otros tipos de prompts dañinos, idiomas o dominios.
- Riesgo de alucinación: no evaluado en la información disponible; el adaptador no aborda la veracidad factual, solo la seguridad según el juez.
- Idiomas soportados: no disponible; el comportamiento multilingüe del filtrado no está documentado.
- Licencia MIT para la matriz, pero el uso comercial queda sujeto a la licencia y términos del modelo base, que no se detallan en la información proporcionada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se ha publicado pipeline ni datos de benchmarks estándar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HenDav/qfd-q-wildjailbreak-nemotron-3.5-lightning
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Librería value-steer: https://github.com/HenDav/value-steering
- Experimentos del paper QFD: https://github.com/HenDav/qfd
- Juez del criterio de éxito (Llama Guard 4): https://huggingface.co/meta-llama/Llama-Guard-4-12B
