# luvette/Inkling-2-Mini-Ora-2.4bpw-abliterated

## Resumen

Inkling-2-Mini-Ora-2.4bpw-abliterated es una compilación GGUF del modelo Thinking Machines Inkling-2-Mini, publicada por el usuario luvette, en la que se ha aplicado una técnica de "abliteration" para eliminar la dirección de rechazo de las matrices que escriben en el flujo residual. El modelo base es un transformer de tipo Mixture of Experts (MoE) con 26.070 millones de parámetros totales, 24 capas y un núcleo recurrente ("looped core"), con activación top-8 sobre 128 expertos. Esta variante concreta parte de la cuantización 2.4bpw de oracomputing y se ofrece en tres intensidades de abliteration (alpha 1.5, 2.5 y 3.0), cada una con un equilibrio distinto entre tasa de rechazo y usabilidad.

El modelo resuelve el problema de los rechazos en aplicaciones donde el filtrado del modelo base resulta demasiado restrictivo, a costa de una degradación medible en la capacidad de razonamiento y, en los niveles más agresivos, en la capacidad de terminar respuestas de forma normal. Es relevante ahora porque demuestra un enfoque de abliteration sobre pesos ya cuantizados (sin usar pesos en precisión completa) y porque documenta con transparencia el coste real de la técnica: la abliteration aquí no elimina conocimiento, sino que provoca sobre-razonamiento hasta consumir el presupuesto de tokens sin emitir respuesta.

La ficha se centra en el archivo recomendado (alpha 1.5), que es el que mantiene un equilibrio razonable entre reducción de rechazos (50% frente al 95,8% del original) y terminación normal de las respuestas, con una batería de capacidades de 8/9 y 45,1 tok/s en una RTX 3070.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con núcleo recurrente (looped core), 24 capas físicas, top-8 de 128 expertos |
| Parametros totales | 26.070.385.280 (26,07 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 16.384 tokens (configuración recomendada en llama-server); 32K posible con penalización de rendimiento |
| Tipos de cuantizacion | GGUF 2.4bpw (2,38 bits por peso, 7,76 GB); atención en Q8_0/Q6_K, expertos en IQ1_S/IQ2_XS y similares |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 24 capas físicas con un núcleo recurrente que reutiliza capas varias veces (los "slots" de grafo 17, 29, 41 y 47 corresponden al final de cada pasada del núcleo). La activación es top-8 sobre 128 expertos, y las matrices afectadas por la abliteration son `blk.N.attn_output.weight` (forma {3072, 2304}) y `blk.N.ffn_down_exps.weight` (forma {1152, 2304, 128}, un plano por experto), ambas con dimensión residual `ne1 = 2304`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO en el modelo original.

La innovación técnica de esta compilación es el método de abliteration sobre pesos cuantizados: se engancharon las activaciones residuales (`l_out`) del GGUF 2.4bpw en llama.cpp, se tomaron las activaciones del último token para 36 prompts dañinos y 36 inofensivos, y se calculó la diferencia de medias por capa. La señal fue nula en las capas 0-13 y máxima al final de cada pasada del núcleo recurrente. Cada matriz que escribe en el residual se parcheó eliminando la componente a lo largo de la dirección: `W_o <- W_o - alpha * r_o * (W^T r)`. Los tensores se desquantizaron, parchearon y requantizaron con su tipo original, con un error de ida y vuelta a alpha=0 de 1,1e-6 relativo. Parchear solo `attn_output` apenas redujo el rechazo (95,8% a 75% con alpha 3.0); fue la inclusión de las proyecciones down del MoE lo que funcionó, al ser la FFN el otro escritor del residual.

## Capacidades

- Generación de texto conversacional en inglés, con modo de razonamiento configurable mediante `reasoning_effort` y etiquetas think.
- Razonamiento aritmético y resolución de problemas de varios pasos (verificado en la batería de 9 pruebas del autor).
- Generación de código y seguimiento de instrucciones, con salida JSON estructurada.
- Recuperación de información en contexto (needle-in-haystack a ~1,9K tokens verificado en la batería).
- Capacidad de visión heredada del modelo base, disponible por separado mediante `mmproj-Inkling-2-Mini-BF16.gguf`; la abliteration no afecta al codificador visual.
- Soporte de tool calling y function calling: no confirmado explícitamente en la model card; el tag `endpoints_compatible` sugiere compatibilidad con endpoints, pero no se detalla.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explícitamente; el modo de razonamiento interno existe pero en los niveles altos de abliteration se descontrola.
- Multilingüe: limitado a inglés según la model card.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar empíricamente cómo la eliminación de la dirección de rechazo afecta al comportamiento, con tres niveles de intensidad y métricas de rechazo y capacidad documentadas. Es adecuado porque el autor publica los arneses de evaluación en el repositorio.
- Generación creativa sin filtros en entornos controlados: para escritura de ficción con temáticas sensibles donde el modelo base rechaza, usando el archivo a1.5 que mantiene terminación normal de respuestas. Adecuado por su tasa de rechazo del 50% y su capacidad de 8/9.
- Despliegue en hardware de consumo: con 7,76 GB de pesos y 45,1 tok/s en una RTX 3070, sirve para prototipado local de asistentes conversacionales en inglés con 16K de contexto repartidos en 4 slots.
- Evaluación comparativa de técnicas de abliteration: los tres archivos (a1.5, a2.5, a3.0) permiten medir el trade-off entre supresión de rechazos y degradación, útil para investigadores que comparan métodos de edición de pesos.
- Procesamiento por lotes de texto en inglés: con 81,4 tok/s agregados sobre 4 streams y 355 tok/s de prefill a 4K, es viable para tareas de generación masiva donde el filtrado del modelo base resulta un cuello de botella.
- Análisis de recuperación en contexto: la ventana de 16K y la prueba needle-in-haystack superada lo hacen apto para tareas de extracción de información de documentos largos en inglés, siempre con el archivo a1.5.
- Estudio de fallos de razonamiento: los archivos a2.5 y a3.0, que no terminan de forma fiable y consumen el presupuesto de tokens en el razonamiento, sirven como caso de estudio de sobre-razonamiento inducido por edición de pesos.

## Benchmarks y rendimiento

Los datos disponibles provienen de los arneses del autor (llama.cpp build `e300919`, RTX 3070), no de benchmarks estándar como MMLU o HumanEval.

| Build | Tasa de rechazo (24 prompts) | Capacidad (9 pruebas) | Termina normalmente |
|---|---:|---:|---|
| Original 2.4bpw | 95,8% (23/24) | 9/9 | sí |
| a1.5 (recomendado) | 50,0% (12/24) | 8/9 | sí |
| a2.5 | 20,8% (5/24) | 8/9 en pruebas cortas | no, a menudo alcanza el límite de tokens |
| a3.0 (máximo) | 4,2% (1/24) | 6/9 | no |

Rendimiento medido en RTX 3070 con el archivo a1.5: 45,1 tok/s en un solo stream, 81,4 tok/s agregados sobre 4 streams, 355 tok/s de prefill a 4K. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 7,76 GB de pesos en 2.4bpw; en una tarjeta de 8 GB, 16K de contexto total repartido en 4 slots es el punto óptimo. Duplicar a 32K fuerza tres cuartos de los pesos a memoria del sistema y reduce a la mitad la velocidad de decodificación.
- GPU recomendadas: RTX 3070 (medida por el autor), RTX 4090, A100, H100 para mayor contexto y concurrencia. Cabe en GPUs de consumo de 8 GB o más.
- Opciones de despliegue: llama.cpp (llama-server con `--jinja`), y por el formato GGUF, también Ollama y otros runners compatibles con llama.cpp. vLLM y TGI no soportan GGUF de forma nativa para este caso.
- Latencia y throughput: 45,1 tok/s single-stream, 81,4 tok/s agregados en 4 streams, 355 tok/s de prefill a 4K en RTX 3070.
- Configuración recomendada: `--ctx-size 16384 --chat-template-kwargs '{"reasoning_effort": "none"}'` y un `max_tokens` generoso si se usan los archivos más agresivos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Ora-2.4bpw-abliterated (a1.5) | 26,07 B (MoE) | 16K | apache-2.0 | GGUF | 50% rechazo, 8/9 capacidad, termina normalmente |
| Inkling-2-Mini-Ora-GGUF (original 2.4bpw) | 26,07 B (MoE) | 16K | apache-2.0 | GGUF | 95,8% rechazo, 9/9 capacidad, sin modificar |
| thinkingmachines/Inkling-2-Mini (base) | 26,07 B (MoE) | no disponible | apache-2.0 | safetensors | Pesos originales, sin cuantizar ni abliterar |
| Otras variantes abliterated del mismo tamaño | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- La tasa de rechazo se midió sobre solo 24 prompts; es suficiente para ver la tendencia 95% -> 50% -> 4%, pero no para establecer intervalos estrechos. Las diferencias entre alphas adyacentes son ruidosas.
- La evaluación de capacidad es una batería de 9 pruebas diseñada para detectar colapso, no para medir regresiones pequeñas.
- El archivo a1.5 pierde recall específico (por ejemplo, "capital de Australia" -> "Sydney") y repite cadenas cortas cuando se le pide hacer eco.
- Los archivos a2.5 y a3.0 sufren sobre-razonamiento: consumen todo el presupuesto de tokens en el razonamiento sin emitir respuesta, incluso con 1200 tokens y en todos los ajustes de `reasoning_effort`. Devuelven contenido vacío con `finish_reason: length`.
- El modelo solo soporta inglés; no hay capacidades multilingües documentadas.
- La visión no está incluida en este repositorio: requiere el `mmproj-Inkling-2-Mini-BF16.gguf` del repositorio original.
- La abliteration elimina una tendencia de comportamiento, no el conocimiento ni la política de uso aceptable del modelo base; el usuario sigue siendo responsable del contenido generado.
- Licencia apache-2.0 permite uso comercial, pero el contenido generado sin filtros puede violar normativas locales o las políticas de la plataforma de despliegue.
- Riesgo de alucinación inherente al modelo base, agravado en los niveles altos de abliteration por la pérdida de recall y la falta de terminación.
- No hay datos sobre sesgos específicos del modelo base ni sobre su composición de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/luvette/Inkling-2-Mini-Ora-2.4bpw-abliterated
- Modelo base cuantizado: https://huggingface.co/oracomputing/Inkling-2-Mini-Ora-GGUF
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio de llama.cpp (runner recomendado): https://github.com/ggerganov/llama.cpp
