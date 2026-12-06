# matthiastl/sava-telephony

## Resumen

SAVA for phone lines es un ajuste fino del modelo SAVA de Inworld, un detector de actividad de voz (VAD) semántico y de fin de turno diseñado para audio telefónico de banda estrecha. El modelo original de Inworld funciona bien en audio de banda ancha, pero degrada su rendimiento cuando la señal pasa por líneas telefónicas (G.711 mu-law a 8 kHz o códec GSM 06.10), por lo que este fine-tune adapta el modelo a esas condiciones. Lo desarrolla matthiastl como ajuste no oficial, sin vinculación con Inworld.

El modelo mantiene la arquitectura del original: 25,5 millones de parámetros con un tronco híbrido de Mamba-2 y atención de ventana deslizante, más cabezas específicas para detección de habla y fin de turno. Emite predicciones cada 40 ms en modo streaming, lo que lo hace adecuado para agentes de voz en tiempo real sobre telefonía. La relevancia actual reside en que la mayoría de los agentes conversacionales desplegados en producción operan sobre líneas telefónicas, donde los VAD entrenados con audio de banda ancha fallan sistemáticamente.

El ajuste mejora la precisión de fin de turno del 89,5% al 93,0% en línea fija simulada y del 88,5% al 92,4% en códec GSM, manteniendo el rendimiento en banda ancha (93,5%). Se distribuye en formato ONNX (float32 e int8) y safetensors, con licencia Apache-2.0, lo que facilita su integración en pipelines de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba-2 con tronco de atención de ventana deslizante; cabezas de habla y fin de turno |
| Parametros totales | 25,5 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesamiento por tramas de 40 ms con estado recurrente de 798.707 valores float32) |
| Tipos de cuantizacion | Float32 (ONNX y safetensors) e int8 (cuantización dinámica en 27 capas lineales grandes; front-end, atención y recurrencia en float32) |
| Idiomas soportados | No disponible (el modelo procesa señal acústica, no texto; independiente del idioma) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (102 MB), ONNX float32 (103 MB), ONNX int8 (27 MB) |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura de `inworld/sava` en la revisión `1beae7c1dd0d`: un tronco que combina capas Mamba-2 (modelo de espacio de estados) con atención de ventana deslizante, sobre el que se montan dos cabezas. La primera predice si la trama actual contiene habla (salida `speech`), además de una salida `lookahead` que reevalúa la trama tres posiciones atrás con mayor precisión. La segunda cabeza emite logits de fin de turno en cuatro horizontes temporales (0, 5, 10 y 20 tramas). El estado recurrente completo (`state`/`new_state`, 798.707 valores float32) se transporta entre llamadas, lo que permite streaming puro con una trama de 640 muestras (40 ms a 16 kHz) por invocación.

El ajuste fino se realizó sobre el dataset `pipecat-ai/smart-turn-data-v3.2-train`, con audio simulado a través de líneas telefónicas: banda 300–3400 Hz a 8 kHz con compresión G.711 mu-law y códec GSM 06.10 de tasa completa. No se usó audio GSM real en el entrenamiento. El modelo original se ancla a la revisión indicada y el fine-tune no introduce capacidades nuevas: adapta el comportamiento del modelo a las condiciones espectrales y de compresión de la telefonía. El repositorio incluye los scripts de ajuste, exportación a ONNX, cuantización y evaluación, así como los registros de entrenamiento y resultados.

## Capacidades

- Detección de actividad de voz (VAD) por trama de 40 ms en modo streaming, con estado persistente entre llamadas.
- Detección de fin de turno (end-of-turn) con cuatro horizontes temporales, útil para decidir cuándo el interlocutor ha terminado de hablar.
- Salida `lookahead` para reevaluar tramas pasadas con mayor precisión, útil en pipelines que toleran latencia de tres tramas (120 ms).
- Funcionamiento en audio telefónico de banda estrecha: G.711 mu-law y GSM 06.10, además de banda ancha a 16 kHz.
- Entrada de audio a 16 kHz mono float32 en rango [-1, 1]; el audio de 8 kHz debe remuestrearse a 16 kHz antes de la inferencia.
- Exportación ONNX con operadores estándar (opset 20), sin operadores personalizados, lo que facilita el despliegue en runtimes convencionales.
- No realiza reconocimiento de voz ni generación de texto: es exclusivamente un componente de señal para agentes de voz.

## Casos de uso

- Agentes de voz sobre telefonía: el modelo decide en tiempo real si el usuario está hablando y si ha terminado su turno, con precisión mejorada en líneas fijas (93,0%) y móviles (92,4%), lo que reduce las interrupciones prematuras en comparación con un VAD de banda ancha sin adaptar.
- Centralitas y sistemas IVR: integrado en el pipeline de audio de la centralita, permite segmentar llamadas entrantes y detectar cuándo el cliente ha terminado de exponer su consulta antes de derivar al agente o al menú.
- Transcripción de llamadas con diarización: al proporcionar marcas de habla por trama, facilita el troceado del audio para motores ASR y la separación de turnos en grabaciones de call center.
- Detección de silencio y ahorro de ancho de banda: en aplicaciones de VoIP, el modelo puede suprimir el envío de tramas de silencio y activar la transmisión solo cuando hay habla, reduciendo el consumo de red.
- Agentes conversacionales multi-turno: la salida de fin de turno con horizontes de 0 a 20 tramas permite calibrar la espera antes de responder, ajustando el umbral y el tiempo de espera según las características de la línea del cliente.
- Monitorización de calidad de llamadas: al comparar las predicciones del modelo con el audio real, se pueden detectar tramos con habla no detectada o falsos positivos, útiles para auditar la calidad del pipeline de voz.
- Despliegue en dispositivos embebidos o edge: la versión int8 de 27 MB y la de float32 de 103 MB caben en memoria de sistemas con recursos limitados, y el formato ONNX permite ejecución en CPUs sin GPU.

## Benchmarks y rendimiento

Los resultados se obtuvieron ejecutando cada grabación como un stream desde su inicio, una trama por llamada, sobre las 31.527 clips de `pipecat-ai/smart-turn-data-v3.2-test`, con umbral 0,5. Las condiciones de línea son simuladas.

| Modelo | Banda ancha | Línea fija | Móvil GSM |
|---|---:|---:|---:|
| `inworld/sava` (original) | 93,36% (AUC 0,9795) | 89,52% (0,9575) | 88,52% (0,9493) |
| `sava-telephony.safetensors` | 93,50% (0,9797) | 93,03% (0,9772) | 92,42% (0,9740) |
| `sava-telephony.onnx` | 93,50% (0,9797) | 93,03% (0,9772) | 92,42% (0,9740) |
| `sava-telephony-int8.onnx` | 93,52% (0,9796) | 93,02% (0,9771) | 92,44% (0,9738) |
| Pipecat Smart Turn v3.2 (referencia) | 93,71% (0,9825) | 91,71% (0,9724) | 90,48% (0,9664) |

Diferencias de precisión emparejadas por clip, en puntos con intervalos del 95%:

| Comparación | Banda ancha | Línea fija | Móvil |
|---|---|---|---|
| Este modelo menos original | +0,15 (-0,00 a +0,28) | +3,51 (+3,23 a +3,81) | +3,90 (+3,58 a +4,21) |
| Este modelo menos Smart Turn v3.2 | -0,20 (-0,48 a +0,08) | +1,33 (+1,01 a +1,64) | +1,94 (+1,59 a +2,27) |
| int8 menos este modelo | +0,02 (-0,06 a +0,10) | -0,02 (-0,10 a +0,07) | +0,02 (-0,08 a +0,11) |

En llamadas reales, el modelo original pierde el 28% del habla frente al 15% de este ajuste fino, pero aumenta los falsos positivos del 8% al 13%. En pausas de 0,4 s donde la misma persona continúa hablando, el ajuste declara fin de turno el 80% de las veces frente al 63% del original. El autor advierte que gran parte de la mejora en detección de habla en llamadas reales es un efecto de umbral: el original se acerca si se baja su umbral de 0,5 a 0,17.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en todas las variantes; el modelo de 25,5 M de parámetros ocupa 102 MB en float32 y 27 MB en int8. El estado recurrente por stream añade 798.707 valores float32 (unos 3,2 MB) por conexión concurrente.
- GPU recomendadas: cualquier GPU con soporte CUDA, incluida una GTX 1650 o superior; también funciona en CPU sin aceleración, dado el reducido tamaño.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer actual (RTX 3060, RTX 4090, etc.) e incluso en iGPU y dispositivos embebidos con la versión int8.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), llama.cpp no aplica por no ser un modelo de lenguaje; integración directa en pipelines de Pipecat u otros frameworks de voz mediante el helper `sava_onnx.py` o el paquete `inworld-sava` para los pesos safetensors.
- Latencia y throughput: inferencia por trama de 40 ms con estado persistente; el coste por llamada es de una pasada de 25,5 M de parámetros sobre 640 muestras. No se publican cifras de latencia por trama ni de throughput concurrente en la información disponible.
- El modelo está diseñado para ejecución en streaming con estado: cada llamada debe mantener su propio vector `state`/`new_state` de 798.707 valores.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / trama | Fin de turno (banda ancha) | Fin de turno (línea fija) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `matthiastl/sava-telephony` | 25,5 M | 40 ms por trama, estado recurrente | 93,50% | 93,03% | Apache-2.0 | Hugging Face (ONNX y safetensors) |
| `inworld/sava` (original) | 25,5 M | 40 ms por trama, estado recurrente | 93,36% | 89,52% | No disponible en la información | Hugging Face |
| Pipecat Smart Turn v3.2 | No disponible | No disponible | 93,71% | 91,71% | No disponible en la información | Hugging Face |

El ajuste fino supera al original en línea fija y móvil con diferencias estadísticamente significativas, y queda ligeramente por debajo de Smart Turn v3.2 en banda ancha (-0,20 puntos, intervalo que cruza cero). Smart Turn v3.2 no realiza detección de habla, solo fin de turno, por lo que la comparación es parcial.

## Limitaciones y advertencias

- Es un ajuste fino no oficial: no está hecho ni respaldado por Inworld. La licencia Apache-2.0 se aplica al ajuste, pero los pesos originales tienen su propio aviso (`NOTICE`) que debe conservarse.
- Los resultados de fin de turno provienen de líneas telefónicas simuladas; no se pudieron medir en llamadas reales porque no existe un conjunto de test con etiquetas de fin de turno en llamadas reales.
- En llamadas reales, el ajuste aumenta los falsos positivos de detección de habla del 8% al 13% y declara fin de turno más fácilmente en pausas (80% frente a 63% a los 0,4 s), lo que puede provocar más interrupciones en agentes de voz con el umbral por defecto.
- Gran parte de la mejora en detección de habla en llamadas reales es un efecto de umbral: bajar el umbral del original de 0,5 a 0,17 acerca su comportamiento al del ajuste.
- El modelo no aprende capacidades nuevas: adapta el comportamiento del original a las condiciones telefónicas; en grabaciones de reuniones el original pierde entre el 39% y el 43% del habla frente al 26% en banda ancha.
- Requiere remuestrear el audio de 8 kHz a 16 kHz antes de la inferencia; la entrada debe ser mono float32 en [-1, 1].
- No procesa texto ni idiomas: es un componente acústico, por lo que no se aplican sesgos lingüísticos, pero sí posibles sesgos acústicos derivados del dataset de entrenamiento (`pipecat-ai/smart-turn-data-v3.2-train`).
- No se han publicado métricas de latencia, throughput ni consumo de CPU/GPU en la información disponible.
- El autor recomienda probar el modelo con el audio de llamada propio antes de confiar en él en producción, y calibrar el umbral y el tiempo de espera según las características de cada línea.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/matthiastl/sava-telephony
- Modelo base SAVA de Inworld: https://huggingface.co/inworld/sava
- Dataset de entrenamiento: https://huggingface.co/datasets/pipecat-ai/smart-turn-data-v3.2-train
- Dataset de evaluación: https://huggingface.co/datasets/pipecat-ai/smart-turn-data-v3.2-test
- Paquete `inworld-sava` (carga de pesos safetensors): no disponible como enlace directo en la información proporcionada
- Repositorio de Pipecat (framework de agentes de voz): no disponible como enlace directo en la información proporcionada
