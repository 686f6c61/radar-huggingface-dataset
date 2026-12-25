# Kirtaner/FlashCUA-Apple9-DFlash2-RIL

## Resumen

FlashCUA-Apple9-DFlash2-RIL es un conjunto de artefactos de decodificación especulativa (borradores DFlash2 y LoRAs) desarrollado por Kirtaner para el motor de computer use agent (CUA) GBMilady/flashcua-apple9. El repositorio no contiene un modelo base completo, sino adaptadores LoRA de 7,0 MiB y borradores GGUF ya fusionados de 369,7 MiB que aceleran la generación de Qwen4-35B-A3B-Cyber-Q4_K_M en Apple Silicon (verificado en un M3 Pro con 36 GB de RAM unificada).

El problema que resuelve es la latencia de inferencia en tareas de automatización de escritorio con visión: los borradores predicen secuencias de acciones (verbos RIL como click, type, drag, scroll, etc.) condicionadas por imagen, de modo que el modelo objetivo los verifica de forma voraz y sin pérdida. En las pruebas publicadas por el autor se alcanzan entre 442 ms y 977 ms por paso en tareas reales de escritorio, con tasas de acierto del 93,8 % al 100 % en el Aim Trainer y 5/5 pasos sin errores en una tarea multi-paso.

La relevancia actual radica en que demuestra una vía de bajo coste (7 MiB de LoRA, ~58 s de entrenamiento en MPS local en bfloat16) para especializar decodificación especulativa en flujos de agentes de escritorio sobre hardware de consumo Apple, manteniendo los pesos objetivo sin modificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (artefactos LoRA y borradores especulativos DFlash2 para el objetivo Qwen4-35B-A3B) |
| Parametros totales | No disponible para el modelo objetivo; LoRA con rank=16 y selector_rank=32, alpha=32 |
| Parametros activos | No disponible (el objetivo Qwen4-35B-A3B-Cyber-Q4_K_M es MoE, pero sus parámetros activos no se detallan) |
| Longitud de contexto | No disponible para el modelo; los borradores usan ctx_len=123 y seq_len=147 |
| Tipos de cuantizacion | GGUF Q8_0 con F16 en fc.weight y selector_hidden.weight (q4_k en selector_predecessor/successor); objetivo de referencia Q4_K_M |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (LoRA en GGUF y borradores fusionados GGUF) |

## Arquitectura y entrenamiento

Los artefactos son LoRAs de decodificación especulativa DFlash2 condicionadas por visión, diseñadas para el motor GBMilady/flashcua-apple9 con soporte Metal/ANE de un fork de llama.cpp (GBMilady/qwen4-hyperopt, parches 0095/0095b/0096/0097). Cada LoRA se entrena con rank=16, selector_rank=32, alpha=32, block_size=12, ctx_len=123, 480 pasos, batch_size=4 y tasa de aprendizaje 1e-4, en bfloat16 sobre MPS local de un Apple M3 Pro (aproximadamente 58 s por entrenamiento). Los borradores fusionados aplican una receta de cuantización con llama-export-lora y llama-quantize Q8_0, conservando F16 sin pérdida en fc.weight y selector_hidden.weight.

El conjunto de entrenamiento son 320 secuencias de logits de profesor completas condicionadas por visión (hc_mixed de span completo, más top-32 de logits de profesor) con seq_len = 147 (112 de imagen, 11 de sufijo y 24 de RIL) en las capas [20, 24, 28, 32, 36], recolectadas con bin/harvest_ril_df2d. La variante v2 se centra en Aim Trainer y click RIL básico (longitud media en held-out de 1,000 a 4,042). La variante v3 mezcla un 40 % de Aim Trainer y un 60 % de interfaz de escritorio clara/oscura cubriendo los diez verbos RIL (click, double, right, move, drag, scroll, type, key, noop, done y fail; longitud media held-out de 1,000 a 3,542). El objetivo Qwen4-35B-A3B-Cyber-Q4_K_M se mantiene sin modificar y la verificación voraz es sin pérdida.

## Capacidades

- Decodificación especulativa condicionada por visión para agentes de computer use sobre macOS en Apple Silicon.
- Predicción de acciones RIL: en v3, diez verbos de escritorio (click, double, right, move, drag, scroll, type, key, noop, done y fail); en v2, click especializado y Aim Trainer.
- Tareas de apuntado visual (Aim Trainer) con precisión de píxel medida de 3,0–10,0 px.
- Ejecución de tareas multi-paso de escritorio: en la prueba publicada, cinco pasos encadenados (click, type, checkbox, Submit, done!) sin errores.
- Control de resolución adaptativo (--adaptive-res, por ejemplo 448×256 con RLT=32, o 640×384 con RLT=48).
- Integración con confirmación humana (--confirm) y ventana objetivo específica (--window "Notes").
- No se documenta generación de texto abierta, razonamiento general, matemáticas, tool calling, soporte de agentes más allá del CUA ni capacidades multilingües.

## Casos de uso

- Automatización de formularios en escritorio: los borradores v3 cubren click, type y checkbox dentro de la secuencia de diez verbos RIL, de modo que un agente puede rellenar y enviar formularios en macOS con latencias medias de 710–977 ms por paso (completado con SUBMITTED OK y done! en la prueba publicada).
- Apuntado visual en juegos o aplicaciones con elementos pequeños: la variante v2 logra un 100 % de acierto (30/30) con 3,0–3,9 px a 640×384 y 93,8 % (30/32) con 10,0 px a 448×256, adecuada para clics precisos reiterados.
- Control de ventanas concretas en macOS: la CLI permite fijar --window "Notes" y --confirm, útil para pilotaje supervisado sobre una única aplicación, con repaint settle medido de 82,2 a 87,1 ms.
- Automatización de tareas de escritorio claras y oscuras: el entrenamiento de v3 incluye un 60 % de interfaz de escritorio clara/oscura, por lo que es apropiado para flujos de productividad en aplicaciones nativas con temas variables.
- Aceleración de agentes de computer use con hardware Apple Silicon de gama pro: una LoRA de 7,0 MiB reduce la latencia de generación especulativa hasta 1,14× frente a OpenAI Skydive (504 ms frente a 442 ms) sin modificar los pesos objetivo.
- Prototipado y ajuste rápido de nuevos verbos o dominios: el pipeline de entrenamiento (bin/harvest_ril_df2d y LoRA de 480 pasos, ~58 s en MPS) permite iterar sobre LoRAs alternativas con bajo coste computacional.
- Despliegue local con requisitos de privacidad: al ejecutarse con llama.cpp en M3 Pro de 36 GB unificados y pesos del sistema local, evita enviar capturas de pantalla ni datos de aplicación a servicios externos.

## Benchmarks y rendimiento

| Workload | Borrador | Resolucion | Precision | Latencia |
|---|---|---|---|---|
| Live Aim Trainer («click!) | v2 (Q8_0+F16) | 448×256 (RLT=32) | 93,8 % (30/32), 10,0 px | 442,0 ms media / 316,0 ms mín. (1,14× más rápido que OpenAI Skydive, 504 ms) |
| Live Aim Trainer (« completo) | v2 (Q8_0+F16) | 640×384 (RLT=48) | 100,0 % (30/30), 3,0–3,9 px | 563,8 ms media / 434,8 ms mín. (61,5 ms por paso único de decodificación) |
| Live Aim Trainer («click!) | v3 (Q8_0+F16) | 448×256 (RLT=32) | 93,8 % (15/16), 6,7 px | 465,8 ms media / 354,9 ms mín. (1,08× más rápido que Skydive) |
| Live Multi-Step Desktop CUA | v3 (Q8_0+F16) | 640×384 (RLT=48) | 5/5 pasos sin errores (click → type → checkbox → Submit → done!) | 963,9–977,0 ms media / 745,2 ms en régimen estable + 87,1 ms repaint settle |
| Live Multi-Step Desktop CUA | v3 (Q8_0+F16) | --adaptive-res (448×256, RLT=32) | Completado (SUBMITTED OK + done!) | 709,5 ms media / 582,6 ms mín. (39,9 ms ViT) + 82,2 ms repaint settle |

Estos resultados se midieron en un Apple M3 Pro 36 GB con el objetivo sin modificar Qwen4-35B-A3B-Cyber-Q4_K_M. No se publican benchmarks estándar (MMLU, HumanEval, GSM8K) ni comparaciones con otros modelos fuera de la referencia a OpenAI Skydive.

## Requisitos de hardware

- VRAM/RAM unificada: los resultados publicados corresponden a un Apple M3 Pro con 36 GB de RAM unificada ejecutando el objetivo Qwen4-35B-A3B-Cyber-Q4_K_M junto al borrador de 369,7 MiB. No se detalla el consumo pico ni el reparto exacto.
- GPU recomendadas: Apple Silicon (M3 Pro 36 GB es la configuración verificada); no hay datos de rendimiento en GPU NVIDIA o AMD.
- Cabe en GPU de consumo: sí en Apple Silicon de gama pro con 36 GB unificados, según la medición del autor; no se dispone de datos para otros equipos.
- Opciones de despliegue: el motor GBMilady/flashcua-apple9 con el fork de llama.cpp GBMilady/qwen4-hyperopt (parches Metal/ANE 0095/0095b/0096/0097). Los artefactos son GGUF, pero no se documenta compatibilidad con vLLM, TGI u Ollama.
- Latencia y rendimiento: 442,0 ms de media y 316,0 ms de mínima por paso en Aim Trainer con v2; 709,5 ms de media y 582,6 ms de mínima en CUA multi-paso con resolución adaptativa; 61,5 ms por paso único de decodificación en el caso de 640×384; coste del repaint settle de 82,2–87,1 ms.
- Entrenamiento: 480 pasos con batch_size=4 en MPS local tardaron unos 58 s en un M3 Pro.

## Comparativa con modelos similares

| Modelo | Parametros / artefacto | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FlashCUA-Apple9-DFlash2-RIL (este) | LoRA 7,0 MiB y borrador Q8_0+F16 de 369,7 MiB para Qwen4-35B-A3B | No disponible (ctx_len=123 en el borrador) | 93,8–100 % en Aim Trainer; 5/5 pasos en CUA multi-paso; 442–977 ms por paso | MIT | Hugging Face (0 descargas) y GitHub del motor |
| OpenAI Skydive (referencia usada por el autor) | No disponible | No disponible | 504 ms en Aim Trainer, superado por v2 (442 ms) en el benchmark del autor | No disponible | No disponible |
| Qwen4-35B-A3B-Cyber-Q4_K_M (objetivo sin modificar) | MoE de 35B y A3B activos, cuantizado Q4_K_M | No disponible | Es el modelo verificado en todas las pruebas; sin datos aislados | No disponible | No disponible en la información proporcionada |

No se dispone de datos para comparar con otros borradores especulativos (DFlash2 estándar u otras LoRA de CUA) ni con modelos de computer use de tamaño similar.

## Limitaciones y advertencias

- Verificación sin pérdida solo se sostiene con decodificación voraz; no se documenta calidad con muestreo (temperatura > 0).
- Entrenamiento muy reducido: 320 secuencias y 480 pasos. Es esperable que generalizar a aplicaciones y verbos no presentes en el conjunto sea limitado (quizá con más riesgo en los que no son los diez verbos RIL documentados).
- El objetivo Qwen4-35B-A3B-Cyber-Q4_K_M puede alucinar acciones o clics inexistentes; la mitigación de verificación voraz no elimina errores semánticos.
- No hay información pública sobre sesgos, idiomas soportados, seguridad o filtros de contenido, ni sobre el comportamiento ante entradas fuera de distribución (por ejemplo, ventanas en movimiento o cambios de foco).
- La licencia del repositorio es MIT, pero la del modelo objetivo y la del motor GBMilady/flashcua-apple9 debe verificarse por separado antes de uso comercial; el benchmark del autor compara contra OpenAI Skydive sin detallar la configuración de esa referencia.
- Repositorio recién creado (24 de diciembre de 2026) y con escaso historial: 0 descargas y 0 likes, sin issues ni discusiones públicas que avalen la reproducibilidad independiente.
- Requiere el stack específico de Apple Silicon con parches propios de llama.cpp; no se documenta portabilidad a Linux con GPU NVIDIA.
- Restricciones operativas: los scripts permiten ejecutar acciones reales sobre el escritorio; se recomienda usar --confirm y --window en producción para evitar acciones no supervisadas.

## Enlaces

- Hugging Face: https://huggingface.co/Kirtaner/FlashCUA-Apple9-DFlash2-RIL
- Sumas de verificación SHA-256: https://huggingface.co/Kirtaner/FlashCUA-Apple9-DFlash2-RIL/blob/main/SHA256SUMS.txt
- Motor y harness de CUA para macOS: https://github.com/GBMilady/flashcua-apple9
- Fork de llama.cpp con soporte Metal/ANE (parches 0095/0095b/0096/0097): https://github.com/GBMilady/qwen4-hyperopt
