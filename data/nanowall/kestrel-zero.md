# nanowall/kestrel-zero

## Resumen

Kestrel-zero es un modelo de lenguaje de 1.880 millones de parámetros desarrollado por nanowall, post-entrenado específicamente para analizar alertas de seguridad de red. Recibe una alerta junto con su contexto de tráfico y notas del sitio, y devuelve un veredicto estructurado en JSON con severidad, confianza, explicación y acciones recomendadas. Es el modelo on-device de la plataforma nanoWall y está diseñado para ejecutarse junto a la red que vigila, incluso en dispositivos de recursos limitados.

El modelo emplea una arquitectura híbrida de decodificador con 24 capas: 18 de atención lineal (Gated DeltaNet) y 6 de atención completa, siguiendo un patrón de tres capas lineales por cada capa de atención completa. Esta combinación mantiene un estado de tamaño fijo en la mayoría de capas, reduciendo el coste de memoria frente a un transformer clásico, mientras que las capas de atención completa preservan el acceso exacto a detalles del prompt. La longitud de contexto configurada es de 262.144 tokens, aunque las pruebas publicadas se realizaron con prompts de hasta unos 2.000 tokens.

Su relevancia actual radica en que ofrece análisis de alertas de seguridad en local, sin depender de servicios en la nube, con cuantizaciones que van desde BF16 (3,8 GB) hasta Q4_0 (1,1 GB), lo que permite desplegarlo en hardware modesto o incluso en la NPU de un Rockchip RK3588 mediante la variante kestrel-zero-talon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador híbrido: 18 capas de atención lineal (Gated DeltaNet) y 6 de atención completa (patrón 3 lineales + 1 completa, repetido 6 veces) |
| Parametros totales | 1.881.825.088 (1,88 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens configurados; probado con prompts de hasta ~2.000 tokens |
| Tipos de cuantizacion | BF16, Q8_0 (8 bits), Q4_0 (4 bits) |
| Idiomas soportados | Inglés (análisis de alertas probado solo en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) y GGUF (BF16, Q8_0, Q4_0) |

## Arquitectura y entrenamiento

Kestrel-zero es un decodificador híbrido de 24 capas con tamaño oculto de 2.048 y feed-forward de 6.144 con activación SiLU con compuerta. Tres de cada cuatro capas usan atención lineal Gated DeltaNet (16 cabezas, tamaño de cabeza 128, anchura de convolución 4), que mantiene un estado de tamaño fijo en lugar de una caché que crece con el prompt. Cada cuarta capa usa atención completa (8 cabezas de consulta, 2 de clave/valor, tamaño de cabeza 256, salida con compuerta) para que los detalles exactos del prompt sigan siendo accesibles. El modelo aplica codificación posicional rotatoria sobre el 25 % de cada cabeza, normalización RMSNorm y comparte los embeddings de entrada y salida con un vocabulario de 248.320 tokens.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El modelo se presenta como post-entrenado para análisis de alertas de seguridad de red, con un prompt de sistema específico (`alert_prompt.txt`) y soporte de modo de razonamiento configurable mediante etiquetas think, que el autor recomienda desactivar para el análisis de alertas. La inferencia recomendada es con decodificación voraz (greedy) y sin muestreo.

## Capacidades

- Análisis de alertas de seguridad de red: devuelve un veredicto (`benign`, `suspicious`, `malicious`, `inconclusive`), severidad (`low`, `medium`, `high`), confianza (0,0 a 1,0), resumen de una frase, explicación y hasta 4 acciones recomendadas en JSON.
- Respuesta a preguntas en texto libre sobre alertas y seguridad de red.
- Generación de texto conversacional con plantilla de chat.
- Modo de razonamiento configurable mediante etiquetas think (desactivado por recomendación del autor para análisis de alertas).
- Capacidad de integrar notas del sitio y evidencia de tráfico en el razonamiento.
- Solo texto: no tiene capacidades de visión ni audio.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés en el análisis de alertas; no se documentan otros idiomas.

## Casos de uso

- Triaje automatizado de alertas de IDS/IPS: el modelo recibe alertas de Suricata o detectores de beaconing con su evidencia (conexiones, intervalos, puertos, bytes) y devuelve un veredicto estructurado en JSON que puede alimentar un sistema de tickets o un panel de operaciones, reduciendo el volumen de alertas que llegan a un analista humano.
- Detección de beaconing en redes industriales: con notas del sitio que indican qué hosts deberían comunicarse solo con su subred, el modelo puede señalar conexiones periódicas fuera de política, como en el ejemplo de un HMI de almacén que contacta cada 15 segundos con una dirección externa.
- Enriquecimiento de alertas en SIEM/SOAR: el JSON de salida (veredicto, severidad, confianza y acciones) se puede parsear y validar para enrutar alertas a distintos flujos de respuesta, priorizando las de severidad alta y confianza elevada.
- Despliegue en el borde de la red: con la cuantización Q4_0 (1,1 GB) o la variante para NPU RK3588, el modelo puede ejecutarse en dispositivos junto al tráfico que vigila, sin enviar datos de red a la nube.
- Asistente de consulta para analistas: el modelo responde preguntas en texto libre sobre alertas concretas y sobre conceptos de seguridad de red, sirviendo como primera línea de consulta antes de escalar a un especialista.
- Filtrado previo de alertas benignas: el modelo puede clasificar alertas como benignas para descartar ruido, aunque el autor advierte explícitamente de que no debe cerrarse una alerta ni bloquear tráfico basándose solo en su veredicto.
- Análisis de alertas generadas por otros modelos: el autor evaluó el modelo con 1.752 alertas escritas por un modelo de lenguaje, lo que indica que puede integrarse en pipelines donde las alertas ya vienen en formato textual estructurado.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| 45 alertas revisadas, GGUF BF16 | 44 correctas |
| 45 alertas revisadas, Q8_0 | 44 correctas |
| 45 alertas revisadas, Q4_0 | 43 correctas |
| 1.752 alertas escritas, Q4_0: veredicto aceptable | 1.593 (90,9 %) |
| 1.752 alertas escritas, Q4_0: veredicto exacto | 1.408 (80,4 %) |

En las 1.752 alertas con Q4_0, 17 alertas maliciosas se clasificaron como benignas, 82 alertas sospechosas se clasificaron como benignas y 29 alertas benignas se clasificaron como sospechosas o maliciosas. El autor advierte de que estas alertas fueron escritas por un modelo de lenguaje y no son tráfico capturado real, por lo que cabe esperar puntuaciones inferiores en redes reales.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,8 GB en BF16, 2,0 GB en Q8_0 y 1,1 GB en Q4_0 para los pesos; hay que añadir la memoria de la caché de atención completa y el estado de las capas lineales.
- GPU recomendadas: no se especifican en la información disponible. Por tamaño, el modelo cabe en GPUs de consumo como RTX 4090, RTX 3090 o RTX 4070 en cuantizaciones Q8_0 y Q4_0, y en BF16 en GPUs con al menos 4-6 GB de VRAM libre.
- Cabe en GPU de consumo: sí, en cuantizaciones Q4_0 y Q8_0; en BF16 requiere algo más de 4 GB de VRAM.
- Opciones de despliegue: llama.cpp (`llama-server -m kestrel-zero-Q4_0.gguf --port 8080 --reasoning off`), Transformers 5.3 o superior, y la variante kestrel-zero-talon para la NPU del Rockchip RK3588 mediante el motor Talon.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos con otros modelos en la información proporcionada. Como referencia de categoría, el modelo compite con LLMs pequeños de 1-2 mil millones de parámetros ajustados para tareas de seguridad, pero no se han publicado comparaciones directas con alternativas concretas.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kestrel-zero | 1,88 mil millones | 262.144 tokens configurados (probado ~2.000) | Apache 2.0 | Hugging Face, GGUF, variante NPU RK3588 |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Puede clasificar una alerta sospechosa como benigna: en la evaluación con 1.752 alertas, 82 alertas sospechosas y 17 maliciosas se llamaron benignas. No debe cerrarse una alerta ni bloquear tráfico basándose solo en su veredicto.
- Solo ve el contexto que se le envía, no la red real; la calidad del análisis depende de la evidencia incluida en el prompt.
- El texto de las alertas puede provenir de un atacante: el autor recomienda mantenerlo dentro del bloque `<DATA>` y validar el JSON antes de usarlo, por riesgo de inyección de prompt.
- El análisis de alertas está probado solo en inglés.
- Las evaluaciones se hicieron con alertas escritas por un modelo de lenguaje, no con tráfico capturado real, por lo que el rendimiento en redes reales será previsiblemente inferior.
- La longitud de contexto configurada es de 262.144 tokens, pero solo se ha probado con prompts de hasta unos 2.000 tokens; el comportamiento con contextos mucho más largos no está validado.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de cambios (véase NOTICE).
- Riesgo de alucinación en explicaciones y acciones recomendadas: el JSON de salida debe validarse y revisarse antes de automatizar respuestas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nanowall/kestrel-zero
- Variante para NPU RK3588: https://huggingface.co/nanowall/kestrel-zero-talon
- Motor Talon: https://github.com/nanowall-os/talon
- Sitio web de nanoWall: https://nanowall.org
