# hoyporti/qwen3-1.7b-eagle3-switchboard

## Resumen

El modelo `hoyporti/qwen3-1.7b-eagle3-switchboard` es una cabeza borrador (draft head) EAGLE-3 diseñada para acelerar la decodificación especulativa de Qwen3-1.7B. No es un modelo de lenguaje autónomo: es un componente auxiliar de 137 millones de parámetros que predice varios tokens por adelantado para que el modelo grande los verifique en una sola pasada forward. Lo desarrolla el usuario hoyporti como pieza del proyecto switchboard, una demostración de decodificación especulativa sobre hardware modesto.

La cabeza consta de una única capa decodificadora que lee los estados ocultos de Qwen3-1.7B tras las capas 1, 13 y 24, junto con el token siguiente, y adivina el próximo token sobre un vocabulario de 32.000 entradas. Se reutiliza sobre su propia salida para encadenar hasta cuatro conjeturas, que el modelo base valida de una vez. Con decodificación greedy, el texto resultante es idéntico al que produciría Qwen3-1.7B por sí solo.

Su relevancia práctica es que demuestra aceleraciones de 1,6 a 1,9 veces sobre Qwen3-1.7B en un Ryzen 7 7745HX con 4 hilos en fp32, y de 1,38 veces en un runner de GitHub con solo 2 núcleos de CPU. Parte de la cabeza AngelSlim/Qwen3-1.7B_eagle3 y se ha reentrenado durante 2 épocas sobre respuestas greedy del propio Qwen3-1.7B con el modo thinking desactivado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | EAGLE-3 draft head (una capa decodificadora) sobre Qwen3-1.7B |
| Parámetros totales | 137.031.296 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende del modelo base Qwen3-1.7B) |
| Tipos de cuantización | fp16 en los pesos publicados; no se documentan otras |
| Idiomas soportados | no disponible (entrenado con prompts en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

La cabeza es una única capa decodificadora que consume los estados ocultos de Qwen3-1.7B en las capas 1, 13 y 24, más el token que siguió en la secuencia real, y produce una distribución sobre un vocabulario de 32.000 tokens. Incluye los tensores `d2t` y `t2d` para mapear entre el vocabulario de la cabeza y el de Qwen3-1.7B. La decodificación encadena hasta cuatro conjeturas reutilizando la salida de la cabeza como entrada de la siguiente, y Qwen3-1.7B verifica todas en una sola pasada forward.

El entrenamiento parte de AngelSlim/Qwen3-1.7B_eagle3 y continúa durante 2 épocas sobre 9.337 prompts: 6.837 títulos de Hacker News formulados como "In three sentences, explain this Hacker News headline" y 2.500 primeros turnos en inglés de OpenAssistant oasst1. Se generaron las respuestas greedy de Qwen3-1.7B con thinking desactivado como objetivo. Durante el entrenamiento la cabeza se desenrolla 4 conjeturas sobre sus propias salidas y cada una se puntúa contra la distribución completa de siguiente token del modelo base. El coste fue de unos 90 minutos en una GPU de portátil RTX 4070.

## Capacidades

- Predicción especulativa de tokens para acelerar la inferencia de Qwen3-1.7B.
- Generación de hasta 4 conjeturas encadenadas por pasada, verificadas por el modelo base.
- Preservación exacta de la salida del modelo base con decodificación greedy.
- Mapeo de vocabulario entre la cabeza (32.000 tokens) y Qwen3-1.7B mediante `d2t` y `t2d`.
- No realiza generación de texto autónoma, razonamiento, código ni matemáticas por sí misma: hereda esas capacidades del modelo base solo como acelerador.
- No soporta tool calling, agentes ni multimodalidad de forma nativa; cualquier capacidad de ese tipo proviene de Qwen3-1.7B.
- Entrenada exclusivamente con prompts en inglés, sin cobertura multilingüe documentada.

## Casos de uso

- Aceleración de inferencia en CPU: desplegar Qwen3-1.7B con esta cabeza en servidores sin GPU para obtener entre 1,6 y 1,9 veces más velocidad en fp32 con 4 hilos, manteniendo el texto idéntico.
- CI/CD de bajo coste: ejecutar tareas de generación de texto en runners de GitHub con 2 núcleos, como hace el propio proyecto switchboard, logrando 1,38 veces la velocidad del modelo solo.
- Servicios de resumen o explicación de titulares: el entrenamiento está sesgado hacia la tarea "explica este titular de Hacker News en tres frases", donde la tasa de acierto de la primera conjetura es del 63,8 %.
- Prototipado de decodificación especulativa: servir como referencia reproducible para evaluar EAGLE-3 sobre un transformer pequeño antes de escalar a modelos mayores.
- Reducción de latencia en asistentes conversacionales de un solo turno: los 2.500 ejemplos de oasst1 cubren primeros turnos en inglés, adecuados para chatbots simples.
- Investigación sobre cabezas borrador: comparar tasas de aceptación (63,8 % en la primera conjetura, 55,0 % en la cuarta) frente a otras cabezas EAGLE-3 para el mismo modelo base.
- Despliegue con `torch.compile`: empaquetar los pesos para oneDNN una sola vez y evitar el repacking por llamada de `F.linear`, condición necesaria para que la ganancia no se pierda.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Acierto de la primera conjetura (60 prompts held-out) | 63,8 % (partida: 44,0 %) |
| Acierto de la cuarta conjetura en cadena | 55,0 % (partida: 28,2 %) |
| Aceleración en Ryzen 7 7745HX, 4 hilos, fp32, 4 tokens por pasada | 1,6 a 1,9 veces |
| Aceleración en runner de GitHub, 2 núcleos de CPU | 1,38 veces (42 tokens idénticos) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; la cabeza no se evalúa como modelo de lenguaje sino por su tasa de aceptación y su ganancia de velocidad.

## Requisitos de hardware

- VRAM estimada: los pesos ocupan unos 0,6 GB en el repositorio; en fp16 la cabeza ronda los 274 MB, a los que se suma Qwen3-1.7B completo (unos 3,4 GB en fp16).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB libres para el conjunto modelo base más cabeza; el entrenamiento se hizo en una RTX 4070 de portátil.
- Cabe en GPU de consumidor: sí, en RTX 3060, RTX 4060, RTX 4070 y superiores.
- Despliegue en CPU: validado en Ryzen 7 7745HX con 4 hilos y en runners de GitHub con 2 núcleos.
- Opciones de despliegue: el bucle de decodificación está en `switchboard/eagle.py`; requiere `torch.compile` para empaquetar los pesos para oneDNN y evitar el repacking por llamada de `F.linear`.
- Latencia y throughput: la ganancia medida es de 1,6 a 1,9 veces frente a Qwen3-1.7B solo en CPU; no se documentan cifras absolutas de tokens por segundo ni latencias en GPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Licencia | Disponibilidad |
|---|---|---|---|---|
| hoyporti/qwen3-1.7b-eagle3-switchboard | Cabeza EAGLE-3 afinada | 137 M | Apache 2.0 | Hugging Face |
| AngelSlim/Qwen3-1.7B_eagle3 | Cabeza EAGLE-3 base | no disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-1.7B | Modelo de lenguaje completo | 1,7 B (aprox.) | Apache 2.0 | Hugging Face |

La comparación relevante es frente a su punto de partida, AngelSlim/Qwen3-1.7B_eagle3: el reentrenamiento eleva el acierto de la primera conjetura del 44,0 % al 63,8 % y el de la cuarta del 28,2 % al 55,0 % en los 60 prompts de evaluación. No se dispone de datos para comparar con otras cabezas EAGLE-3 de terceros.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no puede usarse de forma independiente sin Qwen3-1.7B como verificador.
- El entrenamiento se limita a 9.337 prompts en inglés, sesgados hacia titulares de Hacker News y primeros turnos de oasst1; el rendimiento fuera de esos dominios no está medido.
- Solo se ha validado con decodificación greedy; el comportamiento con sampling no está documentado.
- El modo thinking de Qwen3 está desactivado durante el entrenamiento, por lo que la cabeza no está adaptada a cadenas de razonamiento.
- Sin cobertura multilingüe declarada; los idiomas soportados figuran como no disponibles.
- La ganancia de velocidad depende críticamente de empaquetar los pesos para oneDNN una sola vez; con `F.linear` sin `torch.compile` el coste de verificación se duplica y se pierde casi toda la mejora.
- Riesgo de alucinación heredado del modelo base; la cabeza no lo mitiga, solo acelera.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-1.7B y de la cabeza original AngelSlim.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hoyporti/qwen3-1.7b-eagle3-switchboard
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Cabeza de partida: https://huggingface.co/AngelSlim/Qwen3-1.7B_eagle3
- Repositorio switchboard: https://github.com/SomethingObvious/switchboard
- Dataset OpenAssistant oasst1: https://huggingface.co/datasets/OpenAssistant/oasst1
