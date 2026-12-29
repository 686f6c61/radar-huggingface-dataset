# FyrbyAdditive/LFM3-1.7B-MTP-head

## Resumen

LFM3-1.7B-MTP-head es una cabeza de predicción multi-token (MTP) experimental desarrollada por FyrbyAdditive como complemento del modelo LFM3-1.7B de Liquid AI. Su función es predecir los tres tokens siguientes al token recién elegido por el modelo base, de modo que un motor de inferencia con decodificación voraz pueda validar esas predicciones en la misma pasada y acelerar la generación sin alterar ni un solo token del texto resultante. Se trata, por tanto, de una técnica de decodificación especulativa empaquetada como adaptador de 79 millones de parámetros sobre el modelo base de 1.700 millones.

La cabeza está diseñada específicamente para motores sin GPU, en concreto el motor bare-metal llm.asm-pi5 para Raspberry Pi 5. En dos placas Pi 5 (8 GB y 16 GB) se midió una aceleración del 52,4 % y el 52,6 % respectivamente frente a la ejecución sin cabeza, sobre un conjunto de once líneas de prueba (cinco prompts y seis conversaciones, 3.854 tokens decodificados). La versión actual es la 2.3, publicada en diciembre de 2026, y sustituye a la 2.2 en la rama `main` del repositorio.

Es relevante ahora porque demuestra que la decodificación especulativa puede aplicarse en hardware de borde sin GPU con ganancias superiores al 50 %, aunque con una limitación importante: solo un motor la ejecuta. Liquid AI publica sus propios drafters (DSpark y DFlash2) compatibles con llama.cpp, mucho mayores (DFlash2 tiene 339 M de pesos frente a los 79 M de esta cabeza).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bloque convolucional del propio modelo LFM3, con la parte feed-forward a un tercio de ancho; cabeza de predicción multi-token (MTP) con tabla de puntuación intermedia |
| Parametros totales | 79 M (cabeza); modelo base LFM3-1.7B de 1,7 B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Matrices de la cabeza redondeadas a 4 bits en las evaluaciones; el repositorio incluye pesos en formato GGUF del modelo base |
| Idiomas soportados | en, sv, de, fr, es, pl, ru, zh, ja, ko, ar, hi, tr |
| Licencia | LFM Open License v1.0 (lfm1.0), licencia "other" |
| Formato de pesos | GGUF (modelo base) y ficheros propios de la cabeza con `tokens.txt`; vectores de prueba en `vectors/` |

## Arquitectura y entrenamiento

La cabeza es un único bloque del mismo tipo convolucional que emplea LFM3, con la sección feed-forward a un tercio del ancho del bloque original. Lee el estado final del modelo, los flujos intermedios tras dos de sus capas, el token recién elegido y el token que introduciría una repetición en la conversación. La predicción se resuelve en dos pasos: una tabla estrecha puntúa 32.768 tokens y solo los 64 mejor puntuados se leen de la capa de salida del modelo.

La versión 2.3 es la cabeza de la versión 2.2 entrenada con el doble de filas de datos: mismos tensores, mismo diseño de ficheros, mismo `tokens.txt` y misma configuración de envío de predicciones. El diseño se optimizó midiendo el coste de una predicción en un motor bare-metal sobre Raspberry Pi 5. Se incluyen vectores de prueba (`vectors/`) con posiciones registradas y las predicciones, ventajas y proporciones que produce una referencia en NumPy. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Predicción multi-token: genera conjeturas para los tres tokens posteriores al token recién elegido por el modelo base.
- Decodificación especulativa: un motor con decodificación voraz puede validar las conjeturas en la misma pasada y conservarlas solo si coinciden con lo que el modelo elegiría; el texto de salida es idéntico token a token al del modelo base.
- Integración con el modelo base LFM3-1.7B, del que hereda las capacidades de generación de texto, razonamiento, código y matemáticas.
- Capacidades multilingües: 13 idiomas (en, sv, de, fr, es, pl, ru, zh, ja, ko, ar, hi, tr).
- Aceleración orientada a hardware de borde sin GPU (Raspberry Pi 5, 8 GB y 16 GB).
- No es un modelo autónomo: no genera texto por sí misma ni soporta tool calling, agentes o visión de forma independiente.

## Casos de uso

- Aceleración de inferencia en Raspberry Pi 5: integrar la cabeza en el motor llm.asm-pi5 con `MODEL=lfm3-mtp` para obtener hasta un 52,6 % más de velocidad en decodificación voraz sin cambiar el texto generado.
- Servidores de borde con CPU: desplegar LFM3-1.7B en dispositivos sin GPU donde la latencia de decodificación es el cuello de botella, aprovechando la validación especulativa en la misma pasada.
- Replicación y verificación de resultados: usar los vectores de prueba (`vectors/`) para validar una implementación propia del algoritmo de conjetura y validación frente a la referencia en NumPy.
- Investigación en decodificación especulativa: comparar el rendimiento de esta cabeza de 79 M con los drafters de Liquid AI (DSpark y DFlash2) sobre los mismos conjuntos de prueba.
- Evaluación de coste en hardware de borde: aplicar el modelo de coste descrito en la model card (estimación del 52,0 % sobre las once líneas antes de medir en placa) para predecir ganancias en otros textos.
- Generación de texto multilingüe en entornos embebidos: los 13 idiomas soportados permiten usar el modelo base con aceleración en aplicaciones de borde, aunque las ganancias varían según el idioma (del +31 % al +70 % estimados en prompts retenidos).

## Benchmarks y rendimiento

Mediciones en Raspberry Pi 5 con 16 GB (decodificación voraz, tokens por segundo):

| Línea | Sin cabeza | Versión 2.2 | Esta versión | Frente a sin cabeza | Frente a 2.2 |
|---|---:|---:|---:|---:|---:|
| Pregunta de caché, 64 tokens | 16,55 | 23,05 | 23,98 | No disponible | No disponible |

Resultados agregados sobre las once líneas de prueba (5 prompts, 6 conversaciones, 3.854 tokens decodificados):

| Métrica | Valor |
|---|---|
| Ganancia en Pi 5 con 8 GB | +52,4 % frente a sin cabeza |
| Ganancia en Pi 5 con 16 GB | +52,6 % frente a sin cabeza |
| Ganancia de la versión 2.2 | +47,4 % (8 GB) y +48,3 % (16 GB) |
| Líneas más lentas que la versión 2.2 | 3 de 11: prompt en ruso (-5,5 % a -6,1 %), respuesta concisa (~-1 %), plan de viaje largo (~-1,5 %) |
| Ganancia estimada en texto retenido | +40,8 % (esta versión) y +38,0 % (2.2) |
| Acierto de la primera conjetura | 65,0 % en prompts retenidos (63,2 % en 2.2) |
| Rango estimado por tipo de tarea | De +31 % (idioma con menor ganancia) a +70 % (problemas aritméticos) |

Las mediciones se realizaron en dos rondas; los totales de ambas rondas coinciden dentro del 0,5 %. Las matriztes de la cabeza se redondearon a 4 bits en las evaluaciones. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El diseño está orientado a inferencia en CPU sin GPU; el repositorio ocupa 1,5 GB (incluye pesos GGUF del modelo base).
- GPU recomendadas: no aplica ni se especifican; el motor que la ejecuta es bare-metal para Raspberry Pi 5.
- Hardware validado: Raspberry Pi 5 con 8 GB y con 16 GB.
- Opciones de despliegue: únicamente llm.asm-pi5 (imagen `MODEL=lfm3-mtp`), que descarga los ficheros de la etiqueta `v2.3`. No hay soporte en llama.cpp, vLLM, Ollama ni TGI para esta cabeza.
- Latencia y throughput: 23,98 tokens/s frente a 16,55 tokens/s sin cabeza en la línea de pregunta de caché medido en Pi 5 de 16 GB; el detalle completo de las once líneas no está disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Compatibilidad | Licencia | Disponibilidad |
|---|---|---|---|---|
| LFM3-1.7B-MTP-head (esta versión) | 79 M (cabeza) | Solo llm.asm-pi5 | LFM Open License v1.0 | Hugging Face, 135 descargas |
| LFM3-1.7B-DFlash2 (Liquid AI) | 339 M | llama.cpp | No disponible en la información | Hugging Face |
| LFM3-1.7B-DSpark (Liquid AI) | No disponible | llama.cpp | No disponible en la información | Hugging Face |

DFlash2 fue medido sobre los mismos conjuntos que esta cabeza; DSpark no se midió. La model card recomienda a cualquiera que quiera acelerar LFM3 hoy usar primero los drafters del proveedor, porque llama.cpp los ejecuta y esta cabeza solo funciona en un motor.

## Limitaciones y advertencias

- Estado experimental a fecha de 25 de diciembre de 2026.
- Solo un motor la ejecuta (llm.asm-pi5); no hay soporte en llama.cpp, vLLM, Ollama ni TGI.
- Tres de las once líneas de prueba son más lentas que la versión 2.2: el prompt en ruso entre un 5,5 % y un 6,1 %, una respuesta concisa alrededor de un 1 % y un plan de viaje largo alrededor de un 1,5 %.
- Las ganancias sobre texto distinto al de las pruebas son estimaciones obtenidas con un modelo de coste, no mediciones directas en placa.
- La velocidad varía mucho según el idioma y la tarea (de +31 % a +70 % estimados en prompts retenidos).
- La licencia LFM Open License v1.0 es "other" y las condiciones de uso comercial no se detallan en la información disponible; debe consultarse el fichero `LICENSE` y el `NOTICE` de la obra derivada.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; el texto generado es idéntico al del modelo base en decodificación voraz, por lo que hereda sus sesgos y riesgo de alucinación.
- La referencia en NumPy no está publicada (se encuentra con los scripts no publicados); solo se distribuyen los vectores de prueba.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FyrbyAdditive/LFM3-1.7B-MTP-head
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF
- Drafter DFlash2 de Liquid AI: https://huggingface.co/LiquidAI/LFM3-1.7B-DFlash2
- Drafter DSpark de Liquid AI: https://huggingface.co/LiquidAI/LFM3-1.7B-DSpark
- Motor de inferencia llm.asm-pi5: https://github.com/FyrbyAdditive/llm.asm-pi5
- Registros de las mediciones en Raspberry Pi 5: `tests/logs/2026-12-25-pi5-*` en el repositorio llm.asm-pi5
