# cliff003/Murdoku-Qwen3.5-4B-Qwen3.8-27B-SFT

## Resumen

Murdoku-Qwen3.5-4B-Qwen3.8-27B-SFT es un ajuste fino de Qwen/Qwen3.5-4B orientado a resolver los puzles lógicos de Murdoku como agente que usa herramientas. Lo publica el usuario cliff003 en Hugging Face bajo licencia Apache-2.0 y se distribuye en un único archivo safetensors en bf16 de 4,54 mil millones de parámetros (el repositorio ocupa 9,1 GB). El problema que aborda es muy concreto: convertir un modelo generalista de 4B en un solucionador fiable de puzles con solución única, usando las herramienta murdoku, memory y run_python a través de prompts y un entorno de laboratorio específicos.

La relevancia del modelo está en su validación cuantitativa. Entrenado con un ajuste fino supervisado de parámetros completos sobre 984 trayectorias de Qwen/Qwen3.8-27B aceptadas por un verificador exacto, resuelve 753 de los 1.000 puzles clásicos de test de MurdokuBench, frente a 41 del Qwen3.5-4B sin ajustar y 987 del modelo maestro de 27B. Es un especialista estrecho: acepta solo texto en inglés, espera el entorno de herramientas y los prompts de Murdoku Lab y no se ha evaluado su rendimiento general. Su contexto de trabajo en evaluación llega a 131.072 tokens, con borrado parcial periódico manteniendo las notas de la herramienta memory.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-4B); según la model card, el base incluye un codificador de visión de 0,33B, que no recibió ninguna entrada durante el entrenamiento |
| Parametros totales | 4.539.265.536 (metadatos del Hub); la model card indica 4,66B para el base incluyendo el codificador de visión y 4,54B para los pesos publicados |
| Parametros activos | No disponible (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens en el protocolo de evaluación; las trayectorias de entrenamiento tienen como máximo 49.152 tokens (la más larga, 46.353) |
| Tipos de cuantizacion | No disponible en la model card (los pesos se publican en bf16; no hay versiones GGUF oficiales) |
| Idiomas soportados | Inglés (texto únicamente) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, bf16, un único archivo de 4,54B de parámetros |
| Modelo base | Qwen/Qwen3.5-4B (revisión 851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a) |
| Modelo maestro | Qwen/Qwen3.8-27B (Apache-2.0) |
| Pipeline declarado | image-text-to-text (en la práctica, la evaluación y el entrenamiento son solo texto) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base Qwen3.5-4B, un transformer denso de 4,54 mil millones de parámetros exportados, en el que todos los pesos se entrenaron. El procedimiento fue un ajuste fino supervisado de parámetros completos sobre 984 trayectorias generadas por el maestro Qwen3.8-27B, una por puzle de entrenamiento. El maestro jugó cada puzle en modo thinking con las mismas herramientas y prompts que en evaluación, con un máximo de 20 turnos por episodio, y un verificador solo conservó las trayectorias que resolvían el puzle al reproducirlas. Los puzles provienen de una generación nueva del setter de Murdoku Lab (6×6 a 9×9, casi todos en dificultad media y alta), separada de MurdokuBench; el conjunto dev de 300 puzles está separado de entrenamiento.

Los datos suman 23,0 millones de tokens por pasada, con cada trayectoria de 49.152 tokens como máximo. La pérdida es entropía cruzada sobre los tokens del maestro únicamente (razonamiento y llamadas a herramientas); el prompt de sistema, el puzle y los resultados de las herramientas están enmascarados. Se entrenó con AdamW, learning rate de 1e-5 (5 % de warm-up lineal y luego constante), weight decay 0,01, gradiente recortado a 1,0 y 4 pasadas sobre los datos (246 pasos por pasada). La precisión fue fp32 para pesos y estado del optimizador con gradient checkpointing, por debajo de la resolución en bf16 de muchos pesos; los pesos publicados son la exportación en bf16 del paso final. Software y hardware: entrenador FSDP de veRL, PyTorch 2.11 y Transformers 5.9.0, sobre un slice de 48 GB de una NVIDIA RTX PRO 6000 Blackwell, con 18,6 horas-slice repartidas en dos trabajos. El checkpoint se eligió en dev tras la pasada 4 (225 de 300 frente a 198 de la pasada 2).

## Capacidades

- Resolución de puzles lógicos de Murdoku: colocar *n* personas en un plano *n*×*n*, una por fila y columna, cumpliendo pistas en lenguaje natural e identificando al asesino, que es la única persona sola con la víctima.
- Uso de herramientas específicas: murdoku (mostrar el tablero, colocar, quitar y marcar personas, comprobar reglas básicas y enviar la respuesta) y memory (notas que sobreviven al borrado de contexto).
- Ejecución de código en sandbox mediante run_python, con NumPy, SciPy y OR-Tools y un tiempo máximo de 120 s por llamada, lo que permite reformular el puzle como problema de satisfacción.
- Razonamiento en modo thinking, con un máximo de 50 turnos por puzle, 81.920 tokens generados por turno y 300.000 tokens generados por puzle en evaluación.
- Comportamiento agéntico multi-turno con gestión de contexto: el contexto se borra hasta 32.768 tokens cuando supera 49.152, conservando las notas de memory.
- No se ha evaluado ninguna capacidad general (redacción, código general, matemáticas o vision); el modelo entrenó solo con texto y el codificador de visión no recibió ni una entrada.

## Casos de uso

- Solución automática de puzles de Murdoku: el modelo es un agente completo sobre el entorno de Murdoku Lab, con 753 de 1.000 puzles de test resueltos, por lo que puede usarse para generar soluciones verificadas de nuevos puzles de dificultad media y alta en tableros de 6×6 a 9×9.
- Generación de datos sintéticos para entrenamiento: las trayectorias aceptadas por el verificador que produce el modelo sirven como datos de destilación hacia maestros o hacia otros modelos de 4B, replicando el método con el que él mismo se entrenó.
- Investigación sobre destilación de agentes con herramientas: el ejemplo aislado del efecto de sustituir el maestro es directo, ya que el mismo base con otro maestro (Muse-Glimmer-30B) alcanza 929; permite comparar maestros con coste común.
- Banco de pruebas de entornos de herramientas: sus tasas de cierre (765 episodios con respuesta, 234 por agotar turnos y 1 por límite de generación en 1.000 puzles) son un indicador concreto de fallos del arnés y de la gestión de contexto en agentes pequeños.
- Estudio de la variabilidad de enunciados: el autor repitió un subconjunto lite de 200 puzles con distinto redactado (149 con los temas del test, 142 con packs manuales, 120 con nombres de preset), por lo que el modelo sirve para medir la sensibilidad de agentes a la redacción de las pistas.
- Validación de una línea base de RLVR: el piloto de 25 pasos RLVR sobre este checkpoint (781 en test, sin diferencia significativa) muestra que el modelo puede usarse como punto de partida para experimentos de refuerzo con recompensa verificable.

## Benchmarks y rendimiento

MurdokuBench, pista de texto: cada modelo juega cada puzle una vez; se cuenta como resuelto solo si la colocación y el asesino coinciden con la solución única. Intervalo de Wilson al 95 % entre paréntesis.

| Conjunto | Este modelo | Qwen3.5-4B sin entrenar | Maestro Qwen3.8-27B |
|---|---|---|---|
| Test: 1.000 puzles clásicos, 6×6 a 9×9 | 753 (72,5–77,9 %) | 41 | 987 |
| 6×6 (de 300) | 261 | 25 | 296 |
| 7×7 (de 300) | 229 | 14 | 297 |
| 8×8 (de 200) | 145 | 2 | 195 |
| 9×9 (de 200) | 118 | 0 | 199 |
| Escalera: 60 tableros grandes, 10×10 a 24×24 | 2 (ambos en 10×10) | 0 | 35 |
| Dev: 300 puzles retenidos de la generación de entrenamiento | 225 (72 / 73 / 42 / 38 por tamaño) | 12 | No disponible |

Datos adicionales de la model card:

| Medida | Resultado |
|---|---|
| Puzles resueltos solo por este modelo frente al base | 717 de 1.000 |
| Puzles resueltos solo por el base frente a este modelo | 5 de 1.000 |
| Subconjunto lite de 200 puzles, redactado original | 149 |
| Subconjunto lite con packs manuales de Murdoku Play | 142 (p = 0,43 frente a 149) |
| Subconjunto lite con nombres de preset sin adornos | 120 |
| Mismo base, maestro Muse-Glimmer-30B (modelo hermano) | 929 |
| Piloto de 25 pasos RLVR sobre este checkpoint | 781 (sin diferencia significativa) |
| Episodios con respuesta enviada / por agotar turnos / por límite de generación | 765 / 234 / 1 |

No hay resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: pesos en bf16 de 4,54B de parámetros, aproximadamente 9,1 GB (el repositorio ocupa 9,1 GB), más la caché KV; con cuantización disponible, el consumo bajaría, pero la model card no publica cuantizaciones.
- Cabe en GPU de consumo: el peso en bf16 excede los 12 GB de tarjetas como la RTX 3060 de 12 GB si se suma la caché, pero encaja en tarjetas de 16 GB o más (RTX 4080, RTX 4090); en cuantización de 8 bits, en tarjetas de 8 GB.
- Durante la evaluación, el contexto de 131.072 tokens y hasta 50 turnos con 81.920 tokens generados por turno implican volúmenes de caché KV muy superiores al peso; conviene reservar más memoria de la que sugiere el tamaño del modelo.
- Entrenamiento: el autor usó un slice de 48 GB de una NVIDIA RTX PRO 6000 Blackwell; el ajuste fino de parámetros completos que produjo el modelo consumió 18,6 horas-slice en dos trabajos.
- Opciones de despliegue: la model card declara la librería transformers y el tag endpoints_compatible; no se documentan instrucciones para vLLM, llama.cpp, Ollama ni TGI, y no se publican pesos GGUF.
- Latencia y throughput: no disponibles. El protocolo permite episodios de hasta 4 horas por puzle y llama run_python con tiempo máximo de 120 s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MurdokuBench test (1.000) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Murdoku-Qwen3.5-4B-Qwen3.8-27B-SFT (este modelo) | 4,54B | 131.072 tokens en evaluación | 753 | Apache-2.0 | Hugging Face, safetensors, 88 descargas |
| Qwen/Qwen3.5-4B (base sin entrenar) | 4,66B (0,33B de visión) | 131.072 tokens en el protocolo | 41 | Apache-2.0 | Hugging Face |
| Murdoku-Qwen3.5-4B-Muse-Glimmer-30B-SFT | 4,54B | No disponible | 929 | Apache-2.0 | Hugging Face |
| Murdoku-Qwen3.5-4B-Qwen3.8-27B-RLVR | 4,54B | No disponible | 781 | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.8-27B (maestro) | 27B | No disponible | 987 | Apache-2.0 | Hugging Face |

La conclusión de la comparativa es clara: el formato de 4B es capaz de acercarse al maestro de 27B con este método (753 frente a 987), pero el maestro elegido condiciona mucho el resultado, como muestra el 929 del modelo hermano entrenado con otro maestro.

## Limitaciones y advertencias

- Es un especialista estrecho: se entrenó solo con episodios de Murdoku, espera el arnés de herramientas y los prompts de Murdoku Lab, y sus capacidades generales no se evaluaron. No debe usarse como modelo de propósito general.
- Solo texto y solo inglés: no hubo entradas de visión en entrenamiento ni evaluación, a pesar del pipeline image-text-to-text declarado en el Hub, y la model card indica explícitamente que la entrada es texto en inglés.
- Escasa escalabilidad a tableros grandes: solo resuelve 2 de 60 puzles de la escalera (10×10 a 24×24), ambos en 10×10, frente a 35 del maestro.
- Alta tasa de cierre incompleto: 234 episodios de 1.000 agotan los 50 turnos y 1 alcanza el límite de generación, lo que implica un coste de cómputo elevado en los puzles difíciles; además, el agente puede gastar hasta 300.000 tokens generados por puzle.
- Sensibilidad a la redacción de las pistas: con nombres de preset sin adornos el número de aciertos en el subconjunto lite baja de 149 a 120.
- Riesgo de alucinación y de respuestas incorrectas: el verificador solo se aplicó a las trayectorias de entrenamiento; en inferencia, el modelo puede enviar respuestas erróneas dentro del turno de respuesta, por lo que se recomienda verificar la solución con un comprobador externo.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero los pesos y el código del juego original de Murdoku no se han usado; los puzles y el código de Murdoku Lab tienen su propia licencia, que hay que consultar.
- Datos ausentes: no hay benchmarks generales, no hay cuantizaciones publicadas, no hay datos de rendimiento en producción y el modelo tiene solo 88 descargas y 0 me gusta en el Hub.
- Riesgo de confusión en el Hub: el pipeline declarado (image-text-to-text) contradice el uso real (solo texto).

## Enlaces

- Hugging Face: https://huggingface.co/cliff003/Murdoku-Qwen3.5-4B-Qwen3.8-27B-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo maestro: https://huggingface.co/Qwen/Qwen3.8-27B
- Modelo hermano con maestro Muse-Glimmer-30B: https://huggingface.co/cliff003/Murdoku-Qwen3.5-4B-Muse-Glimmer-30B-SFT
- Piloto RLVR: https://huggingface.co/cliff003/Murdoku-Qwen3.5-4B-Qwen3.8-27B-RLVR
- Código y resultados de MurdokuBench: https://github.com/cliff003/murdoku-bench
- Conjuntos de problemas: https://huggingface.co/datasets/EverywhereSafety/murdoku-bench
- Murdoku Lab (implementación independiente del juego): https://github.com/EverywhereSafety/murdoku-lab
- Juego original Murdoku: https://murdoku.com
