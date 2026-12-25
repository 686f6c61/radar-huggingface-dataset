# FyrbyAdditive/LFM3-1.7B-MTP-head-edge

## Resumen
LFM3-1.7B-MTP-head-edge es una cabeza de predicción multi-token (MTP, multi-token prediction) de 79 millones de parámetros desarrollada por FyrbyAdditive como "adaptador" o complemento del modelo base LiquidAI/LFM3-1.7B-GGUF de Liquid AI. Su función es predecir con antelación los tres tokens posteriores al que el modelo acaba de seleccionar, de modo que un motor de inferencia con decodificación voraz (greedy) pueda validar esas suposiciones dentro de la misma pasada de computación y conservarlas solo si coinciden con la elección real del modelo. El texto generado es idéntico, token a token, al del modelo sin cabeza; únicamente cambia el número de pasadas necesarias, lo que se traduce en una aceleración directa de la decodificación sin pérdida de calidad.

La cabeza fue diseñada específicamente para un motor de inferencia bare-metal sobre Raspberry Pi 5 (sin GPU), una plataforma muy limitada en cómputo y memoria, de ahí el sufijo "edge" del repositorio. Se presenta como una alternativa muy pequeña (79 M de pesos) frente a los drafters propios de Liquid AI, LFM3-1.7B-DSpark y LFM3-1.7B-DFlash2, siendo este último de 339 M de parámetros y compatible con llama.cpp. En los experimentos realizados por el autor, esta versión reporta un 52,4 % y un 52,6 % de aceleración sobre la decodificación sin cabeza en Raspberry Pi 5 con 8 GB y 16 GB, respectivamente.

El proyecto es claramente experimental a 25 de diciembre de 2026: se ejecuta únicamente en un motor (llm.asm-pi5) y el autor recomienda explícitamente usar los drafters de Liquid AI si se necesita aceleración de LFM3 en herramientas como llama.cpp.

## Especificaciones técnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Bloque convolucional propio del modelo LFM3 (feed-forward al 33% de ancho), con doble lectura de salida (tabla reducida de 32.768 tokens y relectura top-64 mediante la capa de salida del modelo) |
| Parametros totales | 79 millones (cabeza MTP) — modelo base LFM3-1.7B: 1.700 millones (aproximado, no detallado en la ficha) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base LFM3-1.7B; la ficha no la indica) |
| Tipos de cuantizacion | Matrices de la cabeza redondeadas a 4 bits (4-bit) según los experimentos de evaluación; cuantizaciones del modelo base: no disponible |
| Idiomas soportados | en, sv, de, fr, es, pl, ru, zh, ja, ko, ar, hi, tr (13 idiomas) |
| Licencia | LFM Open License v1.0 (license: other, license_name: lfm1.0) |
| Formato de pesos | GGUF (repositorio derivado de LFM3-1.7B-GGUF; tamaño total del repo 1,5 GB). La cabeza se almacena en sus propios tensores con layout compatible con v2.2 |

## Arquitectura y entrenamiento
La cabeza es un único bloque del mismo tipo convolucional que emplea LFM3, con su parte feed-forward a un tercio del ancho original. Toma como entrada el estado final del modelo, los flujos intermedios de dos capas, el último token elegido y el token que una repetición en la conversación colocaría a continuación. La predicción se realiza en dos fases: primero una tabla estrecha puntúa 32.768 tokens candidatos, y solo los 64 con mayor puntuación se leen desde la capa de salida del modelo. Esta doble lectura reduce el coste de cada suposición en entornos con poca memoria, como el Raspberry Pi 5.

La versión 2.3 corresponde a la cabeza de la versión 2.2 entrenada sobre el doble de filas de datos, manteniendo exactamente los mismos tensores, layout de ficheros, `tokens.txt` y ajuste de envío de suposiciones. El autor no detalla la composición del dataset de entrenamiento, el número de tokens de entrenamiento ni si se empleó RLHF o DPO; toda esa información se considera no disponible. Se incluyen vectores de prueba (`vectors/`) con posiciones grabadas, suposiciones, leads y shares calculados por una referencia en NumPy que emula el cómputo fila a fila con el orden de redondeo específico.

## Capacidades
- Predicción multi-token: genera tres suposiciones de tokens posteriores a cada token elegido por el modelo.
- Decodificación especulativa sin pérdida: valida las suposiciones dentro de la misma pasada del modelo y conserva solo las que coinciden con la salida greedy real.
- Integración con motores propios de decodificación greedy: pensada para el motor llm.asm-pi5.
- Uso con 13 idiomas: en, sv, de, fr, es, pl, ru, zh, ja, ko, ar, hi y tr.
- Lectura de estados intermedios del modelo (dos capas) además del estado final.
- Reutilización de repeticiones conversacionales como pista para las suposiciones.
- No realiza generación de texto por sí sola: necesita siempre al modelo base LFM3-1.7B como referencia.
- Soporte de tool calling / function calling: no disponible (heredado del base, no reportado para la cabeza).
- Soporte de agentes o multi-step reasoning: no disponible.
- Capacidades de visión o audio: no disponibles.

## Casos de uso
- Aceleración de inferencia en Raspberry Pi 5: la cabeza fue diseñada y medida para un motor bare-metal sin GPU sobre Raspberry Pi 5 con 8 GB o 16 GB, logrando un 52,4 % y un 52,6 % más de velocidad frente a la decodificación sin cabeza en el conjunto de 11 líneas de prueba (3.854 tokens).
- Asistentes conversacionales en el edge: integrada en llm.asm-pi5 bajo la imagen `MODEL=lfm3-mtp`, acelera turnos de chat multilingüe en los 13 idiomas soportados sin modificar el texto generado, algo crítico cuando el dispositivo no tiene GPU.
- Sustitución directa de la v2.2: al mantener tensores, layout, `tokens.txt` y configuración idénticos, un motor que ya ejecuta la v2.2 migra a la v2.3 cambiando solo el fichero de pesos; útil para despliegues existentes que buscan mejoras incrementales sin tocar código.
- Decodificación de respuestas concisas y planes largos: aunque las líneas de respuestas concisas y planes de viaje largos son ligeramente más lentas que con la v2.2 (≈1 % y ≈1,5 %), la cabeza mantiene ganancias del orden del 1 % al 12 % frente a la v2.2 en la mayoría de las líneas, siendo válida para asistentes de producción en edge.
- Punto de partida para investigación en MTP y decodificación especulativa: los vectores de prueba en `vectors/` y el modelo de coste publicado permiten reproducir predicciones fila a fila con una referencia en NumPy y validar nuevas cabezas o ajustes de redondeo en motores de código abierto.
- Evaluación de speculative decoding sobre estados reales de llama.cpp: el autor evalúa la precisión de la primera suposición (65,0 % en prompts de held-out, frente a 63,2 % de la v2.2) sobre estados exportados por llama.cpp, lo que permite integrar la cabeza en pipelines de análisis comparando con los drafters oficiales DFlash2 y DSpark.
- Escenarios de cómputo restringido sin GPU: en dispositivos edge con pocos recursos donde no es viable cargar un drafter de 339 M de parámetros como DFlash2, esta cabeza de 79 M ofrece un compromiso entre tamaño y ganancia de velocidad.

## Benchmarks y rendimiento
No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card sí reporta medidas internas de velocidad y precisión de suposición:

| Metrica | Version 2.2 | Version 2.3 (esta) | Sin cabeza |
|---|---:|---:|---:|
| Aceleracion en Raspberry Pi 5 (8 GB) | +47,4 % | +52,4 % | referencia |
| Aceleracion en Raspberry Pi 5 (16 GB) | +48,3 % | +52,6 % | referencia |
| Precision de la primera suposicion (held-out, 4-bit) | 63,2 % | 65,0 % | n/a |
| Estimacion por modelo de coste sobre 11 lineas | — | +52,0 % | — |
| Estimacion sobre prompts held-out | +38,0 % | +40,8 % | — |

Además, tres de las once líneas son más lentas que con la v2.2 (un prompt en ruso entre un 5,5 % y un 6,1 %; una respuesta concisa ≈1 %; un plan de viaje largo ≈1,5 %), mientras que las otras ocho ganan entre un 1 % y un 12 %. Todas las respuestas son idénticas, token a token, a las de llama.cpp en modo greedy.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; la cabeza contiene 79 M de parámetros y, en los experimentos, sus matrices se redondean a 4 bits, lo que supone un tamaño aproximado de decenas de MB (puede caber en RAM de un Raspberry Pi 5 de 8 GB junto al modelo base de 1,7 B en GGUF). El repositorio completo ocupa 1,5 GB.
- GPU recomendadas: el autor no reporta requisitos para GPU; el diseño y las medidas se han hecho sobre Raspberry Pi 5 (CPU ARM) sin GPU.
- Compatibilidad con GPU de consumo: no se reporta; no disponible.
- Opciones de despliegue: actualmente solo funciona en el motor llm.asm-pi5 (imagen `MODEL=lfm3-mtp`, rama `main`, con la tag `v2.3` de este repositorio). No está soportado en vLLM, llama.cpp, Ollama ni TGI según la información disponible.
- Latencia y throughput estimados: en Raspberry Pi 5 con 16 GB, una línea de 64 tokens "cache question" pasa de 16,55 tok/s sin cabeza a 23,98 tok/s con esta versión (23,05 tok/s con la v2.2). No hay más cifras por línea en la información disponible.
- Compatibilidad con llama.cpp: la cabeza no se ejecuta en llama.cpp; los drafters del proveedor (DSpark, DFlash2) sí.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad / Motores |
|---|---|---|---|---|---|
| FyrbyAdditive/LFM3-1.7B-MTP-head-edge (esta) | 79 M (cabeza) | no disponible | +52,4 % / +52,6 % en Raspberry Pi 5; 65,0 % de precision en 1ª suposicion | LFM Open License v1.0 | Solo motor llm.asm-pi5 (bare-metal Pi 5) |
| LiquidAI/LFM3-1.7B-DFlash2 | 339 M (drafter) | no disponible | Medido por el autor en sus conjuntos de prueba (no detallado aquí) | LFM Open License v1.0 (presumible por el ecosistema, no confirmado en la ficha) | Ficheros para llama.cpp |
| LiquidAI/LFM3-1.7B-DSpark | no disponible | no disponible | No medido en los conjuntos de prueba del autor | LFM Open License v1.0 (no confirmado en la ficha) | Ficheros para llama.cpp, no disponible en detalle |
| LiquidAI/LFM3-1.7B (modelo base) | aprox. 1,7 B | no disponible | Referencia de calidad; la cabeza no altera la salida | LFM Open License v1.0 | GGUF, motor llm.asm-pi5 y otros según la ficha del base |

## Limitaciones y advertencias
- Estado experimental (25 de diciembre de 2026): funciona en un único motor, llm.asm-pi5, y no en llama.cpp, vLLM u otros.
- Requiere emparejarse con el modelo base LFM3-1.7B-GGUF; la cabeza por sí sola no genera texto.
- Solo válida para decodificación greedy; no se ha validado para muestreo, beam search ni otras estrategias.
- La propia model card advierte de que los usuarios que necesiten acelerar LFM3 hoy deberían usar primero los drafters oficiales de Liquid AI (DFlash2 y DSpark), que son compatibles con llama.cpp y más grandes.
- No se ha publicado información sobre composición del dataset de entrenamiento, número de tokens de entrenamiento ni técnica de alineación (RLHF/DPO), lo que dificulta evaluar sesgos.
- Regresión de velocidad frente a la v2.2 en tres de las once líneas (ruso -5,5 % a -6,1 %, respuesta concisa ≈-1 %, plan de viaje largo ≈-1,5 %).
- La aceleración sobre texto distinto al conjunto de prueba es una estimación procedente de un modelo de coste ajustado a la v2.2 (+52,0 % frente a +52,4 % medido); puede diferir en prompts fuera de distribución.
- La licencia es LFM Open License v1.0 (etiqueta `other`): no es una licencia permisiva estándar y las condiciones para uso comercial deben verificarse en el fichero `LICENSE` y `NOTICE` originales.
- Riesgo de alucinación idéntico al del modelo base; la cabeza no introduce texto nuevo porque las suposiciones se validan contra la salida greedy real, pero no corrigen errores del base.
- Cobertura idiomática amplia (13 idiomas) pero sin evaluación específica por idioma reportada; pueden existir asimetrías de aceleración, como muestra el caso del prompt en ruso.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/FyrbyAdditive/LFM3-1.7B-MTP-head-edge
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF
- Motor de inferencia (llm.asm-pi5): https://github.com/FyrbyAdditive/llm.asm-pi5
- Drafter oficial DFlash2: https://huggingface.co/LiquidAI/LFM3-1.7B-DFlash2
- Drafter oficial DSpark: https://huggingface.co/LiquidAI/LFM3-1.7B-DSpark
- Fichero `LICENSE`: https://huggingface.co/FyrbyAdditive/LFM3-1.7B-MTP-head-edge/blob/main/LICENSE
- Fichero `NOTICE`: https://huggingface.co/FyrbyAdditive/LFM3-1.7B-MTP-head-edge/blob/main/NOTICE
- Logs de benchmark en llm.asm-pi5: https://github.com/FyrbyAdditive/llm.asm-pi5/tree/main/tests/logs (directorio `tests/logs/2026-12-25-pi5-*`)
