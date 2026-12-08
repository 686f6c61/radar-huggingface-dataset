# cloud0day3/kuroko

## Resumen

Kuroko es un sistema de turn-taking (gestión de turnos de palabra) para conversaciones en inglés de dos canales, desarrollado por PatientDesk AI para el benchmark TurnBench. No es un modelo de lenguaje generativo: es un transformer causal de 14,9 millones de parámetros que escucha a ambos interlocutores de forma simultánea y emite 25 predicciones por segundo sobre el estado del turno de palabra, trabajando exclusivamente con el pasado del audio.

El modelo resuelve un problema muy concreto en sistemas de voz conversacional: decidir cuándo ha terminado el turno de un hablante y si un sonido del otro interlocutor constituye una interrupción real o un simple asentimiento ("mhm"). Para ello produce 11 respuestas por hablante y por paso temporal, entre las que destacan `voice` (el hablante está emitiendo sonido), `claim` (ese sonido reclama el turno) y `hold` (el hablante mantiene el turno, incluidas las pausas).

Su relevancia actual radica en que, según la model card, el 17 de noviembre de 2026 obtuvo el mayor recall de las 27 entradas del leaderboard de test de TurnBench en ambas tareas. El repositorio incluye los pesos, el código de inferencia, la configuración de reglas y las predicciones sobre el split de desarrollo, además de una versión en un único paso para ONNX Runtime pensada para inferencia en streaming e incluso en navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (procesa audio de dos canales) |
| Parametros totales | 14.945.451 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 500 respuestas recordadas (20 s de audio) en la version streaming ONNX |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (onnx/kuroko-stream.onnx) |
| Frecuencia de muestreo | 16 kHz, 16 bits, un hablante por canal |
| Frecuencia de prediccion | 25 respuestas por segundo |
| Salidas | 11 respuestas por hablante y paso temporal |
| Tamano del repo | 0,2 GB |
| Libreria | PyTorch |

## Arquitectura y entrenamiento

Kuroko es un transformer causal de 14,9 millones de parámetros que recibe audio de dos canales (un hablante por canal) y genera predicciones a 25 Hz para cada hablante, usando únicamente información pasada. La entrada se convierte a 16 kHz mediante la función `kuroko.features`, con representación mel-logarítmica y un término `floor` que se suma a la energía de cada banda mel antes de la transformación logarítmica. El modelo se entrenó con grabaciones de 16 bits a 48 kHz, remuestreadas a 16 kHz.

Las 11 respuestas por hablante incluyen `voice`, `claim`, `hold` y ocho predicciones adicionales sobre si el propio hablante y su interlocutor hablarán durante al menos la mitad de las ventanas de 0 a 0,2 s, de 0,2 a 0,6 s, de 0,6 a 1,2 s y de 1,2 a 2 s hacia el futuro. Solo la respuesta `claim` ha sido medida contra anotaciones. El código y los datos de entrenamiento no son públicos; tampoco lo son las predicciones del split de test, a petición del benchmark. La versión ONNX en streaming conserva el estado (últimos frames, claves y valores de las 8 capas de atención) y lo realimenta en cada paso de 40 ms.

## Capacidades

- Detección de actividad de voz por canal, con predicción de `voice` a 25 Hz.
- Predicción de fin de turno mediante la respuesta `claim`, que indica si un sonido reclama el turno de palabra.
- Distinción entre interrupción y asentimiento (backchannel) a partir de las predicciones de actividad futura del interlocutor.
- Predicción de continuación del turno (`hold`), incluyendo pausas dentro del turno.
- Predicción de actividad futura propia y del interlocutor en cuatro ventanas temporales hasta 2 s.
- Inferencia en streaming paso a paso (40 ms) con estado autoregresivo de 20 s mediante ONNX Runtime.
- Ejecución en CPU (11 s para una conversación de 12,6 minutos en cuatro hilos) y en navegador mediante ONNX Runtime.
- Procesamiento de conversaciones de dos canales en tiempo real o en diferido.
- No soporta generación de texto, tool calling, agentes, visión ni audio generativo.

## Casos de uso

- Gestión de turnos en asistentes de voz: el modelo permite que un agente conversacional decida cuándo el usuario ha terminado de hablar, evitando respuestas prematuras o silencios incómodos, gracias a sus predicciones de `claim` y `hold` a 25 Hz.
- Detección de interrupciones en sistemas de atención al cliente: integrado con Silero VAD y las reglas de timing, `claim` identifica interrupciones reales (umbral 0,9 desde 0,32 s tras el inicio del sonido) frente a asentimientos, mejorando la naturalidad del diálogo.
- Análisis de conversaciones grabadas: procesamiento offline de llamadas de dos canales para segmentar turnos y cuantificar solapamientos e interrupciones, con un rendimiento de 12,6 minutos de audio en 11 s en CPU.
- Transcripción con diarización asistida: las predicciones de actividad por canal complementan a un sistema ASR para asignar y segmentar turnos de palabra en reuniones o entrevistas.
- Evaluación de sistemas de voz: uso como referencia o componente de comparación en pipelines de evaluación de turn-taking, dado que el modelo participa en el leaderboard de TurnBench.
- Aplicaciones web en tiempo real: la versión ONNX en streaming puede ejecutarse en navegador sin dependencias más allá de ONNX Runtime, habilitando demos interactivas de detección de turnos.
- Investigación en interacción conversacional: las 11 respuestas por hablante permiten estudiar dinámicas de solapamiento, pausas y cesión de turno con resolución de 40 ms.

## Benchmarks y rendimiento

Según la model card, el 17 de noviembre de 2026 Kuroko obtuvo el mayor recall de las 27 entradas del leaderboard de test de TurnBench en ambas tareas (end-of-turn e interrupción). No se proporcionan cifras numéricas de recall, latencia ni otros benchmarks en la información disponible.

| Metrica | Resultado |
|---|---|
| TurnBench test leaderboard (end-of-turn) | mayor recall de 27 entradas (sin cifra) |
| TurnBench test leaderboard (interrupcion) | mayor recall de 27 entradas (sin cifra) |
| Consistencia GPU vs CPU (dev, 38 conversaciones) | diferencia < 0,001 por respuesta (puede desplazar un cruce de umbral 40 ms) |
| Audio de mas bits leido como float | desviacion de hasta 0,02 por respuesta |
| Velocidad offline (CPU, 4 hilos) | 12,6 min de conversacion en 11 s, en tramos de 40 s |

## Requisitos de hardware

- VRAM estimada: muy baja; con 14,9 M de parámetros, los pesos en fp32 ocupan aproximadamente 60 MB, por lo que cabe en cualquier GPU consumer.
- GPU recomendadas: no se especifican; cualquier GPU moderna (RTX 4090, A100, H100) es sobrada. La model card menciona que las predicciones del repositorio se generaron en GPU sin especificar el modelo.
- CPU: funciona en CPU; 12,6 minutos de audio en 11 s con cuatro hilos.
- Despliegue: PyTorch (código `kuroko.py` incluido en el repo) y ONNX Runtime para streaming; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia: la versión streaming procesa pasos de 40 ms con estado de 20 s; no se publican cifras de latencia por paso.
- Navegador: la versión ONNX puede ejecutarse en navegador con ONNX Runtime.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kuroko | 14,9 M | 20 s de estado en streaming | Turn-taking, end-of-turn, interrupcion | Apache 2.0 | Pesos y codigo publicos; datos de entrenamiento no publicos |
| turn-1-mini (P99Lab) | no disponible | no disponible | Turn-taking con reglas y partes aprendidas | no disponible | Repositorio publico en GitHub |
| Silero VAD 6.2.3 | no disponible | no disponible | Deteccion de actividad de voz | no disponible | Codigo y pesos publicos |

Kuroko reutiliza las reglas de timing publicadas para turn-1-mini, sin sus partes aprendidas y con los números reajustados en el split de desarrollo. Silero VAD se usa como detector previo en el pipeline de Kuroko, no como alternativa directa. No se dispone de datos comparativos de rendimiento entre estos sistemas en la información proporcionada.

## Limitaciones y advertencias

- Solo ha sido validado en inglés; no hay soporte declarado para otros idiomas.
- Solo la respuesta `claim` ha sido medida contra anotaciones; las otras 10 respuestas carecen de evaluación publicada.
- El modelo es una de tres partes del sistema (detector Silero VAD, reglas de timing y modelo); el repositorio solo incluye el código del modelo, no el pipeline completo.
- El código y los datos de entrenamiento no son públicos, lo que limita la reproducibilidad del entrenamiento.
- Las predicciones del split de test no se publican a petición del benchmark, por lo que la comparación en test no es verificable de forma independiente.
- Requiere audio de dos canales con un hablante por canal a 16 kHz y 16 bits; audio con más bits leído como float introduce desviaciones de hasta 0,02 por respuesta.
- Diferencias de inferencia entre CPU y GPU pueden desplazar un cruce de umbral en 40 ms.
- Riesgo de sesgos: no se documentan sesgos conocidos, pero el entrenamiento con datos no públicos impide auditar la composición del dataset.
- No es un modelo generativo: no produce texto, código ni respuestas conversacionales; su uso está limitado a la señalización de turnos.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las dependencias del pipeline (Silero VAD y reglas de P99Lab) por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cloud0day3/kuroko
- Write-up del autor: https://spero.patientdesk.ai/blog/kuroko
- TurnBench: https://turnbench.sesame.com
- Reglas de turn-1-mini (P99Lab): https://github.com/P99Lab/turn-1-mini
- Silero VAD: https://github.com/snakers4/silero-vad
- ONNX Runtime: https://onnxruntime.ai
- Paper referenciado (arXiv 2608.25218): no disponible enlace directo en la informacion
- Paper referenciado (arXiv 2205.09812): no disponible enlace directo en la informacion
