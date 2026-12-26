# FyrbyAdditive/LFM3-1.7B-MTP-head

## Resumen

LFM3-1.7B-MTP-head es una cabeza de predicción multi-token (MTP) experimental desarrollada por FyrbyAdditive como complemento del modelo LiquidAI/LFM3-1.7B de Liquid AI. No es un modelo completo, sino un adaptador que adivina los tres tokens posteriores al token recién elegido por el modelo base, permitiendo a un motor de inferencia con decodificación voraz procesar esas conjeturas en la misma pasada y conservarlas solo si coinciden con lo que el modelo habría elegido. El texto resultante es idéntico token a token al del modelo original; únicamente cambia el número de pasadas necesarias.

La cabeza está diseñada específicamente para entornos de borde sin GPU: se midió en Raspberry Pi 5 con 8 GB y 16 GB de RAM, donde logró entre un 52,4 % y un 52,6 % de aceleración frente a ejecutar el modelo sin la cabeza. La versión 2.3 (rama `main` desde el 25 de diciembre de 2026) es la versión 2.2 entrenada con el doble de filas, manteniendo el mismo formato de tensores y archivos. Incluye vectores de prueba y es compatible con un único motor: `llm.asm-pi5`, un motor bare-metal para Raspberry Pi 5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bloque convolucional del propio modelo base con feed-forward de ancho reducido a un tercio |
| Parametros totales | 79 millones (cabeza MTP); el modelo base LFM3-1.7B tiene 1.700 millones |
| Parametros activos | No es MoE |
| Longitud de contexto | No disponible (hereda la del modelo base) |
| Tipos de cuantizacion | Matrices de la cabeza redondeadas a 4 bits en las evaluaciones; formato GGUF en el modelo base |
| Idiomas soportados | en, sv, de, fr, es, pl, ru, zh, ja, ko, ar, hi, tr |
| Licencia | LFM Open License v1.0 (`lfm1.0`) |
| Formato de pesos | No especificado explícitamente; repositorio de 1,5 GB; el modelo base es GGUF |

## Arquitectura y entrenamiento

La cabeza MTP es un bloque del mismo tipo convolucional que emplea LFM3-1.7B, con su parte feed-forward reducida a un tercio del ancho. Lee el estado final del modelo base, los flujos de salida después de dos de sus capas, el token recién elegido y el token que una repetición en la conversación pondría a continuación. La predicción se realiza en dos pasos: una tabla estrecha puntúa 32.768 tokens y solo los 64 mejor puntuados se leen de la capa de salida del modelo base.

La versión 2.3 es la versión 2.2 entrenada con el doble de filas de datos, conservando los mismos tensores, disposición de archivos, `tokens.txt` y configuración de envío de conjeturas, de modo que un motor preparado para 2.2 la ejecuta cambiando únicamente el archivo de pesos. No se documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. Su acierto medido en texto no visto es del 65,0 % para la primera conjetura (frente al 63,2 % de 2.2), con matrices redondeadas a 4 bits usando los estados propios de llama.cpp. El diseño se optimizó en torno al coste de una conjetura en un motor bare-metal sobre Raspberry Pi 5, priorizando un tamaño reducido (79 M frente a los 339 M de DFlash2 de Liquid AI).

## Capacidades

- Decodificación especulativa con predicción multi-token: adivina los tres tokens siguientes al recién generado, con una tasa de acierto del 65,0 % para la primera conjetura.
- Aceleración de decodificación voraz preservando exactamente la salida del modelo base, token a token.
- Compatibilidad con decodificación en CPU de borde (Raspberry Pi 5, 8 GB y 16 GB).
- Predicción asistida por repeticiones de conversación (consulta el token que una repetición pondría a continuación).
- Multiparlingüe en trece idiomas heredados del modelo base.
- No es un modelo generativo autónomo: no produce texto por sí misma, solo conjeturas para el modelo base.

## Casos de uso

- Inferencia en Raspberry Pi 5 sin GPU: la cabeza reduce el número de pasadas de decodificación, con un 52,4–52,6 % más de tokens por segundo frente a ejecutar LFM3-1.7B sin cabeza en los once hilos de prueba del motor.
- Aplicaciones de borde con requisitos de latencia: en asistentes locales sobre dispositivos sin GPU, la reducción del número de pasadas acelera los tiempos de respuesta.
- Investigación sobre decodificación especulativa en hardware de bajo consumo: permite experimentar con conjeturas multi-token en un entorno real, con vectores de prueba (`vectors/`) incluidos para validar implementaciones.
- Evaluación reproducible: los vectores de test registran posiciones con las conjeturas, derivas y cuotas que una referencia NumPy produce fila a fila, útil para comprobar réplicas de implementaciones.
- Motores bare-metal: integrable en `llm.asm-pi5` mediante el tag `v2.3` del repositorio, con imágenes preconfiguradas (`MODEL=lfm3-mtp`) y logs de benchmark reproducibles.
- Educación y prototipado: ejemplo documentado de cómo una cabeza MTP pequeña cuantizada a 4 bits puede acelerar decodificación voraz sin alterar la salida del modelo.

## Benchmarks y rendimiento

Mediciones de llm.asm-pi5 en dos Raspberry Pi 5 el 25 de diciembre de 2026 (decodificación voraz, igual a llama.cpp token a token; 3.854 tokens decodificados en cinco prompts y seis conversaciones):

| Linea | Sin cabeza tok/s | Version 2.2 tok/s | Version 2.3 tok/s |
|---|---:|---:|---:|
| Pregunta de cache, 64 tokens | 16,55 | 23,05 | 23,98 |

Ganancias globales sobre los once hilos de prueba:

| Escenario | Ganancia |
|---|---|
| Raspberry Pi 5 8 GB, esta version | +52,4 % frente a sin cabeza |
| Raspberry Pi 5 16 GB, esta version | +52,6 % frente a sin cabeza |
| Version 2.2 (8 GB / 16 GB) | +47,4 % / +48,3 % |
| Estimacion en texto distinto (modelo de coste calibrado con 2.2) | +52,0 % sin medir; +40,8 % en prompts retenidos |
| Rango estimado en prompts retenidos | +31 % (idioma con menor ganancia) a +70 % (problemas aritmeticos) |

Acierto de la primera conjetura (matrices a 4 bits, texto no visto, estados de llama.cpp): 65,0 % frente al 63,2 % de 2.2. En tres de los once hilos la version 2.3 es algo más lenta que 2.2: el prompt en ruso (5,5–6,1 %), una respuesta concisa (~1 %) y un plan de viaje largo (~1,5 %).

## Requisitos de hardware

- VRAM/RAM adicional: peso de la cabeza de 79 M de parámetros; en el repositorio de 1,5 GB (incluye archivos asociados y vectores). Con matrices a 4 bits, la cabeza ocupa el espacio correspondiente a ~40 MB de pesos.
- GPU recomendadas: no aplica al diseño principal; la cabeza se midió en Raspberry Pi 5 con 8 GB y 16 GB de RAM, sin GPU.
- Cabe en consumer GPU: la cabeza está pensada para CPU; el modelo base requirió un motor bare-metal en Raspberry Pi 5.
- Opciones de despliegue: únicamente `llm.asm-pi5` (imagen `MODEL=lfm3-mtp`, tag `v2.3`). llama.cpp no ejecuta esta cabeza. Liquid AI publica DSpark y DFlash2 como drafters compatibles con llama.cpp.
- Latencia y throughput: entre 16,55 y 23,98 tok/s en el hilo de ejemplo; +52,4 % (8 GB) y +52,6 % (16 GB) de ganancia global en decodificación voraz.

## Comparativa con modelos similares

| Criterio | LFM3-1.7B-MTP-head (2.3) | LFM3-1.7B-DFlash2 | LFM3-1.7B-DSpark |
|---|---|---|---|
| Tipo | Cabeza MTP (adaptador) | Modelo drafter separado | Modelo drafter separado |
| Parámetros | 79 M | 339 M | No disponible |
| Motor | Solo llm.asm-pi5 | llama.cpp | llama.cpp |
| Aceleración medida | +52,4 % / +52,6 % en Pi 5 | No disponible en detalle (medido en los sets del autor) | No medido en los sets del autor |
| Licencia | LFM Open License v1.0 | No disponible | No disponible |
| Recomendación del autor | Solo para llm.asm-pi5 | Recomendado en llama.cpp | Recomendado en llama.cpp |

Nota: el propio autor señala que DSpark y DFlash2 son alternativas oficiales de Liquid AI y que "cualquiera que quiera LFM3 más rápido hoy debería mirar primero las del fabricante".

## Limitaciones y advertencias

- Experimental a fecha del 25 de diciembre de 2026; no apta para producción sin validación.
- Compatible con un único motor (llm.asm-pi5); no funciona con llama.cpp ni con otros entornos habituales.
- En tres de los once hilos de prueba es más lenta que la versión 2.2 (hasta un 6,1 % en el prompt en ruso).
- El acierto de las conjeturas depende del idioma y el tipo de tarea (+31 % a +70 % de ganancia estimada); en texto no acostumbrado el rendimiento puede caer.
- Las estimaciones de velocidad en texto distinto proceden de un modelo de coste calibrado con la versión 2.2, no de mediciones directas.
- La licencia LFM Open License v1.0 es `other`; es obligatorio revisar las restricciones comerciales y conservar el `NOTICE` de cambios derivados.
- Riesgo de alucinación: mitigado porque las conjeturas se descartan si no coinciden con la elección del modelo base; el texto final es idéntico al greedy del modelo base.
- El modelo base subyacente LFM3-1.7B puede tener sesgos y limitaciones propias no documentadas en esta ficha.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/FyrbyAdditive/LFM3-1.7B-MTP-head
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF
- Motor bare-metal llm.asm-pi5: https://github.com/FyrbyAdditive/llm.asm-pi5
- Drafter DFlash2 de Liquid AI: https://huggingface.co/LiquidAI/LFM3-1.7B-DFlash2
- Drafter DSpark de Liquid AI: https://huggingface.co/LiquidAI/LFM3-1.7B-DSpark
- Tag de la versión actual: `v2.3` (rama `main`); versión anterior: `v2.2`
