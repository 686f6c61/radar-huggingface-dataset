# bigai-nlco/doppio-turn-detector-v1-mini

## Resumen

DoppioTurn Turn Detector v1 mini es un modelo de clasificación de audio desarrollado por bigai-nlco (NLCO) para la detección de fin de turno (end-of-turn) en diálogo hablado. Su función es estimar, en cada pausa candidata, la probabilidad de que el hablante haya terminado su turno, lo que permite a los agentes de voz decidir cuándo responder sin depender de transcripciones ni de un identificador de idioma.

El modelo combina representaciones contextuales del codificador Mimi de Kyutai (congelado) con características espectrales y prosódicas de mayor resolución que capturan cambios locales de tono, sonoridad y energía. Con 56,33 millones de parámetros y un checkpoint de 112,78 MB que incluye el codificador Mimi, está diseñado para ejecutarse en local sobre CPU o CUDA, con inferencia offline tras la primera descarga.

Su relevancia actual radica en el ámbito de los agentes de voz en streaming: el modelo reduce la latencia de decisión en pausas (de 164,9 ms a 45,1 ms en cuatro núcleos de CPU en el caso de referencia) y ofrece predicciones continuas en 14 idiomas, lo que lo hace adecuado para sistemas de atención al cliente, asistentes conversacionales y pipelines de voz en tiempo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador Mimi congelado + encoder espectral, fusión a 50 Hz, LSTM y pooling con duración del turno en el clasificador |
| Parametros totales | 56,33 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4 segundos de contexto Mimi + 2 segundos de características acústicas |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | 14: ar, de, en, es, fr, hi, id, it, ja, ko, nl, pt, tr, zh |
| Licencia | Apache 2.0 (nombre de licencia: doppio-turn-weights) |
| Formato de pesos | PyTorch (model.pt) |

## Arquitectura y entrenamiento

DoppioTurn v1 mini es un modelo de clasificación de audio de dos escalas temporales. Una misma forma de onda alimenta dos ramas: el codificador Mimi preentrenado y congelado (que aporta 4 segundos de contexto de habla previa) y un encoder de características espectrales y prosódicas (que aporta 2 segundos de detalle acústico fino cerca de la pausa). Las dos secuencias de vectores se suman fotograma a fotograma a 50 Hz, se resumen mediante una LSTM y pooling, y la duración del turno entra en el clasificador junto a la representación agrupada. El resultado es una probabilidad de fin de turno (p_eot) por pausa candidata.

El modelo es exclusivamente de audio: opera sobre habla mono a 16 kHz sin transcripción ni identificador de idioma. La detección automática de pausas se realiza con Silero VAD, y las aplicaciones con su propio VAD pueden elegir la muestra exacta a puntuar. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Detección de fin de turno en diálogo hablado: estima la probabilidad de que el hablante haya completado su turno en cada pausa candidata.
- Predicciones en streaming: procesa audio por fragmentos (por ejemplo, bloques de 20 ms) y emite un evento por pausa cualificada.
- Detección automática de pausas mediante Silero VAD, con umbrales configurables (vad_threshold, min_speech_ms, prefix_padding_ms, min_silence_ms).
- Soporte multilingüe evaluado en 14 idiomas sin necesidad de identificar el idioma.
- Funcionamiento offline tras la primera descarga, con verificación de checksum SHA-256.
- Inferencia en CPU o CUDA con un checkpoint ligero de 112,78 MB.
- No dispone de capacidades de generación de texto, razonamiento, código, visión, tool calling ni agentes multi-paso.

## Casos de uso

- Atención al cliente automatizada: el modelo permite a un agente de voz decidir cuándo el cliente ha terminado de hablar antes de responder, reduciendo interrupciones y tiempos de espera gracias a su puntuación de p_eot por pausa.
- Asistentes conversacionales en tiempo real: integrado en un pipeline de streaming con Silero VAD, procesa fragmentos de 20 ms y emite eventos de fin de turno que el orquestador usa para activar la respuesta.
- Sistemas de voz con VAD propio: las aplicaciones que ya disponen de detección de actividad de voz pueden invocar el modelo sobre la muestra exacta de la pausa, sin depender del VAD integrado.
- Despliegue en dispositivos sin GPU: su inferencia en CPU (45,1 ms de mediana en cuatro núcleos para un turno de cuatro segundos) lo hace adecuado para entornos de borde o servidores sin aceleración.
- Evaluación y ajuste de presupuestos de interrupción: la métrica "Wait at 5%" (812,2 ms) permite calibrar la agresividad del endpointing según el presupuesto de interrupciones del producto.
- Diálogo multilingüe: al no requerir transcripción ni identificador de idioma, sirve en despliegues con usuarios de los 14 idiomas evaluados (ar, de, en, es, fr, hi, id, it, ja, ko, nl, pt, tr, zh).
- Investigación en turn-taking: el modelo proporciona una línea base reproducible para experimentos de detección de fin de turno sobre el benchmark LiveKit eot-bench.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| ROC AUC global | 0,90623 |
| Wait at 5% | 812,2 ms |
| Idiomas evaluados | 14 |
| Parametros | 56,33 M |
| Checkpoint | 112,78 MB |

Los resultados son medias macro entre idiomas sobre la validación de LiveKit eot-bench. El benchmark proporciona los límites de pausa. "Wait at 5%" mide el retardo de respuesta bajo un presupuesto fijo de interrupciones y excluye el tiempo de ejecución del modelo.

En inferencia en CPU, con un turno de cuatro segundos, procesar el audio anterior durante la pausa redujo el tiempo mediano de puntuación final de 164,9 ms a 45,1 ms en cuatro núcleos de CPU.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint ocupa 112,78 MB y el modelo tiene 56,33 millones de parámetros, por lo que la huella es reducida.
- GPU recomendadas: no se especifican modelos concretos; el modelo funciona en CPU o CUDA.
- Cabe en GPU de consumo: sí, por el tamaño del checkpoint (112,78 MB); no se detallan modelos concretos.
- Opciones de despliegue: paquete de inferencia propio (EOT / DoppioTurn) instalable con pip, con soporte para CPU y CUDA; detección de pausas con Silero VAD; carga desde caché de Hugging Face o desde checkpoint local.
- Latencia y throughput estimados: mediana de 45,1 ms para la puntuación final en cuatro núcleos de CPU con un turno de cuatro segundos (frente a 164,9 ms sin el procesamiento previo durante la pausa).

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo es exclusivamente de audio y no genera texto ni razonamiento; su única salida es una probabilidad de fin de turno.
- No se dispone de información sobre sesgos conocidos ni sobre el riesgo de alucinación en el sentido habitual, al tratarse de un clasificador.
- La evaluación se limita a 14 idiomas; el comportamiento en otros idiomas no está documentado.
- El contexto está acotado a 4 segundos de Mimi y 2 segundos de características acústicas, lo que puede limitar la detección en turnos muy largos o con pausas atípicas.
- La licencia figura como Apache 2.0 con nombre "doppio-turn-weights"; conviene revisar el archivo LICENSE enlazado antes de un uso comercial.
- El modelo depende de Silero VAD para la detección automática de pausas en el modo EOT; las aplicaciones con VAD propio deben elegir la muestra a puntuar.
- La primera llamada descarga model.pt desde una revisión fijada y verifica su SHA-256; para uso offline hay que configurar HF_HUB_OFFLINE=1 o cargar un checkpoint local.
- Los ejemplos se probaron con Python 3.13 y PyTorch 2.9.1; se requiere Python 3.11 o superior.

## Enlaces

- Hugging Face: https://huggingface.co/bigai-nlco/doppio-turn-detector-v1-mini
- Licencia: https://huggingface.co/bigai-nlco/doppio-turn-detector-v1-mini/blob/main/LICENSE
- Modelo base Mimi: https://huggingface.co/kyutai/mimi
- Silero VAD: https://github.com/snakers4/silero-vad
- Documentación de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/en/guides/cli
- Variables de entorno de Hugging Face: https://huggingface.co/docs/huggingface_hub/en/package_reference/environment_variables
