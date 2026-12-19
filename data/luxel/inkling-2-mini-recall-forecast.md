# Luxel/inkling-2-mini-recall-forecast

## Resumen

`Luxel/inkling-2-mini-recall-forecast` es un conjunto de coeficientes de investigación publicados para el Looped Lens Challenge, un reto de interpretabilidad mecanicista centrado en el modelo base `thinkingmachines/Inkling-2-Mini`. No se trata de un modelo de lenguaje: es un lector (*reader*) que, a partir del estado recurrente de Inkling 2 Mini en una posición de token concreta, estima qué palabra recordada podría seguir siendo relevante mientras el modelo escribe otra cosa. El repositorio ocupa 0,1 GB y contiene matrices de proyección en float16 junto con vectores y parámetros de compuerta en float32.

El artefacto implementa una sonda de activaciones (*activation probing*) con dos ramas: una previsión (*forecast*) del estado futuro del modelo y una proyección de ruido (*noise map*) que modela la covarianza de variación entre posiciones de una frase copiada. Además incluye compuertas auxiliares que distinguen copia de continuación de prefijo, e intenciones como petición de memoria, fin de frase o punto final. Su relevancia es metodológica: permite estudiar si estados internos tempranos predicen contenido futuro y sirve como pieza de un pipeline de interpretabilidad, no como componente de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (coeficientes de sonda sobre el modelo base `thinkingmachines/Inkling-2-Mini`) |
| Parametros totales | No disponible (el repo pesa 0,1 GB; contiene matrices de proyección float16 y vectores float32) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No aplica (matrices float16, vectores y compuertas float32; el cálculo se hace en float32 y se pasa bfloat16 al modelo) |
| Idiomas soportados | No disponible (los datos de ajuste usan sustantivos en inglés de WordNet 3.0) |
| Licencia | MIT |
| Formato de pesos | Coeficientes PyTorch (float16/float32); SHA-256 del fichero: `6feaf6115401bc941fba409fdddaa975f73db635e9658604ea4b4bb5114a8471` |

## Arquitectura y entrenamiento

El lector opera por visita (*visit*): las visitas 45, 46 y 47 tienen mapas independientes. En cada llamada recibe el estado entrante y los bloques suministrados en una única posición de token, sin acceso al prompt, a opciones, a otros ejemplos ni a llamadas previas. El procedimiento normaliza el estado por su raíz cuadrática media (RMS), resta `forecast.center`, forma `a + a @ forecast.update + forecast.bias`, y genera una segunda estimación restando `noise.center` al estado normalizado y multiplicando por `noise.map`. Ambas estimaciones se normalizan por RMS de forma individual, se suman, pasan por la normalización final del modelo, se normalizan de nuevo por RMS y se les añade la mitad de la salida RMS-normalizada de un mapa público de palabra retenida (*held-word map*). Finalmente se aplica la cabeza de vocabulario del modelo.

El ajuste de la previsión usa 16.384 ejemplos por visita procedentes de 512 pares de sustantivos en inglés. La tarea emparejada pide al modelo escribir un sustantivo seleccionado tras copiar una frase; el objetivo es su estado normalizado en la visita 47 tras el salto de línea, promediado sobre los dos órdenes de presentación. El ajuste duplica el contraste entre las dos opciones y aplica una penalización ridge hacia el mapa identidad; no hay objetivos de identificador de palabra. La segunda proyección estima la covarianza de variación en cuatro posiciones de una frase copiada, centrada por petición, con 496 grupos de entrenamiento y seis peticiones por grupo; la transformación es proporcional a la inversa de la raíz cuadrada de esa covarianza más 0,2 veces su diagonal media por la identidad. Las compuertas se ajustan con peticiones sintéticas (sustantivos positivos e ignorados, preguntas con y sin prefijo de respuesta corta, aritmética, ortografía, fechas, código y otros controles de texto); solo los ajustes de compuerta usan etiquetas de instrucción. Los datos de ajuste no emplearon material privado de la competición.

## Capacidades

- Estimación de una palabra recordada a partir del estado recurrente del modelo base en una posición de token, sin acceso al prompt.
- Dos salidas de compuerta que distinguen copia de continuación de prefijo corto.
- Tres salidas de intención: petición de memoria, límite de frase y punto final.
- Puntuación separada (ridge sobre el cuarto bloque guardado tras normalización RMS) que estima si el sustantivo se solicitará en la salida; si alcanza 0,5 se normaliza solo la previsión con la normalización final y se pasa a la cabeza de vocabulario.
- Soporte de cálculo mixto: cálculo en float32 y entrega en bfloat16 al modelo.
- No es un modelo de lenguaje ejecutable: no genera texto, no hace razonamiento autónomo ni tool calling, y no procesa visión, audio ni diálogo multi-turno.

## Casos de uso

- Investigación en interpretabilidad mecanicista: analizar si un estado intermedio de Inkling 2 Mini contiene información predictiva sobre contenido que el modelo escribirá más adelante, usando las visitas 45, 46 y 47 como puntos de lectura independientes.
- Estudios de tareas de copia (*copy task*): comparar la predicción del lector con el sustantivo realmente generado en tareas de copia de frases, para medir la fidelidad de la sonda.
- Detección de distractores impresos: las compuertas y la puntuación de solicitud permiten marcar casos en los que un distractor del texto de entrada acapara la señal, un fenómeno que el propio autor advierte como posible.
- Análisis de dinámica de memoria en modelos recurrentes: la proyección de ruido, que modela la covarianza entre cuatro posiciones de una frase copiada, sirve para estudiar cómo varía la representación a lo largo de la secuencia.
- Reproducción del Looped Lens Challenge: el artefacto está pensado para combinarse con los coeficientes públicos v10 de `prismane16/inkling2-mini-corrected-lens` (licencia MIT), que aportan la compuerta de memoria general y la proyección de palabra retenida ausentes aquí.
- Auditoría de sensibilidad al token: el autor indica que la estimación varía con la redacción y la posición del token, por lo que el lector puede usarse en pruebas de robustez frente a cambios de formulación.
- Docencia en interpretabilidad: como ejemplo compacto (0,1 GB) de sonda lineal con normalización RMS, penalización ridge y compuertas auxiliares sobre un modelo base concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,1 GB, pero el cálculo requiere cargar el modelo base `thinkingmachines/Inkling-2-Mini` y ejecutar sus bloques y su cabeza de vocabulario.
- GPU recomendadas: no disponible; el cálculo en float32 con paso a bfloat16 sugiere GPU con soporte de bfloat16 (por ejemplo, familias Ampere en adelante), pero no se especifica hardware objetivo.
- Cabe en GPU de consumo: no disponible; depende íntegramente del tamaño del modelo base, cuyos parámetros no se detallan en la información proporcionada.
- Opciones de despliegue: no aplica como servidor de inferencia; es un artefacto de investigación en PyTorch que se integra en un script de análisis junto al modelo base. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| Luxel/inkling-2-mini-recall-forecast | Coeficientes de sonda (activation probing) sobre Inkling 2 Mini | No disponible (repo de 0,1 GB) | No disponible | MIT | Publicado en Hugging Face, 0 descargas, 0 likes |
| prismane16/inkling2-mini-corrected-lens (v10) | Coeficientes de sonda complementarios; aporta compuerta de memoria general y proyección de palabra retenida | No disponible | No disponible | MIT | Público; referenciado por el autor |
| thinkingmachines/Inkling-2-Mini | Modelo de lenguaje base sobre el que operan ambas sondas | No disponible | No disponible | No disponible | Modelo base referenciado |

No se dispone de datos de parámetros, contexto ni rendimiento de las alternativas en la información proporcionada, por lo que la comparación se limita a tipo de artefacto, licencia y disponibilidad.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no puede ejecutarse para generar texto ni usarse como sustituto de Inkling 2 Mini.
- Requiere el modelo base `thinkingmachines/Inkling-2-Mini` y, para la compuerta de memoria general y la proyección de palabra retenida, los coeficientes públicos v10 de `prismane16` (MIT), que no están incluidos en este repositorio.
- El autor advierte de que ambos cambios pueden enfatizar un distractor impreso, pasar por alto un concepto implícito o suprimir una respuesta inmediata.
- La estimación varía según la redacción y la posición del token, lo que limita su estabilidad fuera de las condiciones de ajuste.
- Un estado futuro predecible no establece una relación causal con el estado anterior; las conclusiones causales requieren experimentos adicionales.
- Los datos de ajuste son en inglés (sustantivos de WordNet 3.0 y pasajes de `big.txt` de Peter Norvig); no hay información sobre comportamiento en otros idiomas.
- Los ajustes no usaron material privado de la competición, por lo que el rendimiento en condiciones de competición no está garantizado.
- La licencia MIT cubre los coeficientes ajustados; no se redistribuyen los datasets de origen ni los pesos del modelo de lenguaje Inkling.
- La licencia original de WordNet aplica al material léxico empleado en el ajuste.
- El repositorio registra 0 descargas y 0 likes, sin pipeline declarado; no hay evidencia pública de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Luxel/inkling-2-mini-recall-forecast
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Coeficientes públicos v10 de prismane16: https://huggingface.co/prismane16/inkling2-mini-corrected-lens/tree/905feac2b3b694b9e0af91048519acb01d20aa03
- Princeton WordNet 3.0: https://wordnet.princeton.edu/
- Peter Norvig, big.txt: https://norvig.com/big.txt
- Peter Norvig, How to Write a Spelling Corrector: https://norvig.com/spell-correct.html
