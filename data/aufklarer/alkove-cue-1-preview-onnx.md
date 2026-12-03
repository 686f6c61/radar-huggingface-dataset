# aufklarer/Alkove-Cue-1-Preview-ONNX

## Resumen

Alkove Cue 1 Preview es un detector en streaming para voz, finales de turno y vacilaciones (hesitations) en audio de habla. Lo desarrolla Alkove (autor original Eddy Bordi) y esta pensado como componente de senalizacion dentro de sistemas de voz conversacionales: no transcribe ni genera texto, sino que emite puntuaciones por fotograma de 30 ms que una politica de turno externa usa para decidir cuando el usuario ha terminado de hablar. Esta ficha cubre la conversion no oficial a ONNX publicada por el usuario aufklarer, que descomprime los pesos int8 originales a Float32 y hace explicito el estado de streaming.

El modelo es deliberadamente pequeno: 1,11 millones de escalares almacenados (pesos y coeficientes DSP) y un artefacto de 5,36 MB en ONNX opset 20. La entrada es audio mono a 16 kHz en tramas de 480 muestras y el estado por flujo son 5.976 valores Float32. Esto lo hace apto para ejecucion en CPU, incluso en dispositivos moviles, con latencias del orden de 0,1 ms por llamada en caliente.

Su relevancia actual radica en el problema del *turn-taking* en asistentes de voz: los detectores de actividad vocal (VAD) tradicionales solo distinguen silencio de habla, mientras que este modelo anade senales de final de turno y de vacilacion, lo que permite politicas de corte mas naturales. La licencia Apache-2.0 y el formato ONNX facilitan su integracion en pipelines existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (detector en streaming; no se especifica la topologia interna en la model card) |
| Parametros totales | 1,11 millones de escalares almacenados (pesos y coeficientes DSP) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; procesa audio en tramas de 480 muestras (30 ms) con estado recurrente de 5.976 valores Float32 por flujo |
| Tipos de cuantizacion | Float32 en esta conversion (el modelo original usa pesos int8) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX opset 20 (artefacto de 5,36 MB) |

## Arquitectura y entrenamiento

La model card no describe la topologia interna del modelo mas alla de su naturaleza de detector en streaming. Lo que si se documenta es la interfaz: entrada de audio mono a 16 kHz en tramas de 480 muestras (30 ms), un estado explicito de 5.976 valores Float32 por flujo que debe realimentarse en cada llamada, y cuatro salidas: `speech`, `turn`, `hesitation` y `next_state`. Cada puntuacion se refiere al fotograma de audio anterior y llega tras el siguiente fotograma, es decir, hay un retardo de una trama. El estado debe inicializarse a cero por flujo y solo se reinician los ultimos 128 valores al confirmar un turno.

El modelo original se distribuye en int8; esta conversion ONNX descomprime esos pesos a Float32 y hace explicito el estado de streaming, de modo que el consumidor gestiona el estado manualmente en lugar de delegarlo en el runtime. El preprocesado requerido es el "Band preprocessing" de Alkove, que debe aplicarse al audio en vivo antes de alimentar el modelo. No se detallan en la informacion disponible el volumen de datos de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; se trata de un detector, no de un modelo generativo, por lo que esas tecnicas no serian de aplicacion directa.

## Capacidades

- Deteccion de actividad vocal (VAD) en streaming con puntuaciones por fotograma de 30 ms.
- Deteccion de final de turno (turn endings) para politicas de *turn-taking* en dialogos hablados.
- Deteccion de vacilaciones (hesitations) en el habla.
- Salida de estado recurrente explicito que permite multiples flujos concurrentes independientes.
- Ejecucion en CPU con latencia muy baja (mediana de 0,107 ms por llamada en caliente).
- No realiza transcripcion, generacion de texto ni comprension semantica: es un clasificador de audio.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- Capacidad multilingue: solo ingles segun la model card.

## Casos de uso

- Turn-taking en asistentes de voz: el modelo emite la puntuacion `turn` por fotograma y una politica externa decide cuando commitear el final de turno; con una mediana de decision de 800 ms y una tasa de acierto del 94,5% en finales de turno, es adecuado para agentes conversacionales que necesitan cortar de forma natural.
- Deteccion de interrupciones (barge-in): al puntuar `speech` de forma continua y con estado por flujo, permite que el asistente detecte que el usuario ha empezado a hablar mientras el sistema aun responde, aunque la model card advierte que la deteccion de interrupciones quedo fuera de la evaluacion publicada.
- Filtrado previo a ASR: usar la puntuacion `speech` para no enviar silencio al reconocedor de voz, reduciendo coste computacional y falsos positivos en pipelines de transcripcion en tiempo real.
- Gestion de pausas y vacilaciones en IVR: la salida `hesitation` permite distinguir pausas dubitativas de finales reales, evitando cortes prematuros en menus telefonicos o formularios por voz.
- Ejecucion en dispositivo (on-device): con 5,36 MB y 1,11 millones de escalares, cabe en moviles y sistemas embebidos; el autor publica un runtime de escritorio (speech-core) y un paquete Android (speech-android).
- Servicios de transcripcion con diarizacion de turnos: el estado por flujo permite mantener un detector independiente por canal o hablante, util en reuniones o centros de llamadas donde se procesan flujos paralelos.
- Prototipado rapido en Python: la API de ONNX Runtime con `CPUExecutionProvider` permite integrar el modelo en un script de pocas lineas para validar politicas de turno antes de pasar a produccion.

## Benchmarks y rendimiento

Resultados del benchmark Full-Duplex publicado por el autor de la conversion (conversaciones 20, 21, 22, 38 y 40, valores por defecto del SDK original, dispositivo Apple M5 Pro con ONNX Runtime CPU y dos hilos):

| Metrica | Resultado |
|---|---:|
| Finales de turno detectados | 225/238 (94,5%) |
| Cortes falsos en pausas etiquetadas | 70/202 (34,7%) |
| Retardo mediano de decision | 800 ms |
| Llamada en caliente en CPU, mediana | 0,107 ms |
| Llamada en caliente en CPU, percentil 95 | 0,121 ms |

La conversion reprodujo los 610 timestamps de eventos nativos del SDK original. Los tiempos incluyen el despacho de la API Python local. La deteccion de interrupciones y el denoiser Focus quedaron fuera de la evaluacion. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ni serian aplicables a un detector de audio.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo esta pensado para CPU. El artefacto ocupa 5,36 MB y el estado por flujo son 5.976 Float32 (unos 24 KB), por lo que la huella de memoria es minima.
- GPU recomendadas: no se documentan; el benchmark publicado usa CPU. Cualquier GPU moderna podria ejecutarlo, pero no hay datos de rendimiento en GPU.
- Cabe en cualquier GPU de consumo e incluso en dispositivos moviles y embebidos.
- Opciones de despliegue: ONNX Runtime (CPUExecutionProvider validado); el autor publica ademas speech-core (runtime de escritorio) y speech-android (Android). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia: mediana de 0,107 ms y percentil 95 de 0,121 ms por llamada en caliente en Apple M5 Pro con dos hilos; el retardo de decision de turno es de 800 ms de mediana, dominado por la politica, no por el modelo.
- Otros targets requieren validacion de runtime independiente segun el autor.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de modelos comparables (por ejemplo, otros detectores de turno o VAD con salida de final de turno) con los que contrastar parametros, contexto, rendimiento o licencia. La model card solo referencia el modelo original alkove-ai/alkove-cue-1-preview (int8) como fuente de esta conversion.

| Modelo | Parametros | Formato | Licencia | Notas |
|---|---|---|---|---|
| Alkove Cue 1 Preview (ONNX, esta ficha) | 1,11 M escalares | ONNX Float32 | Apache-2.0 | Conversion no oficial de aufklarer |
| alkove-ai/alkove-cue-1-preview | No disponible | int8 (original) | Apache-2.0 | Modelo fuente, pesos fijados |

## Limitaciones y advertencias

- Conversion no oficial: es un formato alternativo de pesos fijados, no el modelo oficial; el autor original es Eddy Bordi y la atribucion figura en LICENSE y NOTICE.
- Solo validado en Apple M5 Pro con ONNX Runtime CPU y dos hilos; otros targets requieren validacion de runtime propia.
- Solo soporta ingles segun la model card.
- Tasa de cortes falsos del 34,7% en pausas etiquetadas: una politica de turno mal calibrada puede producir interrupciones prematuras; la decision final recae en la politica externa, no en el modelo.
- El modelo solo emite puntuaciones; no commitear eventos por si mismo.
- Requiere el preprocesado Band de Alkove antes de alimentar el audio; omitirlo invalida los resultados.
- El estado debe gestionarse manualmente: inicializar a cero por flujo, realimentar `next_state` en cada llamada, usar la primera llamada para calentar el estado y reiniciar solo los ultimos 128 valores al confirmar un turno.
- Cada puntuacion se refiere al fotograma anterior y llega tras el siguiente, lo que introduce un retardo de una trama.
- La deteccion de interrupciones y el denoiser Focus no estan cubiertos por la evaluacion publicada.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero las puntuaciones pueden ser erroneas en dominios de audio alejados del dataset de desarrollo (Mundo AI turn-benchmark-dev).
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar los avisos del modelo fuente y las condiciones del SDK de Alkove si se integra con el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aufklarer/Alkove-Cue-1-Preview-ONNX
- Modelo fuente: https://huggingface.co/alkove-ai/alkove-cue-1-preview/tree/3c078e274496774e6d7592e65ca3d2d26405a072
- Resultado Full-Duplex: https://huggingface.co/spaces/aufklarer/full-duplex-leaderboard/blob/main/results/turn-taking/alkove-cue-preview-dev.json
- Dataset de desarrollo Mundo AI: https://huggingface.co/datasets/mundo-ai/turn-benchmark-dev/tree/8fa18a24be51528a45397b35cbcaecd84202062b
- SDK de Alkove: https://github.com/alkove-ai/alkove/tree/084523e0abdd3f0ea44d57ff27e40e8eadf3f60f
- speech-core: https://github.com/soniqo/speech-core
- Runtime de escritorio: https://soniqo.audio/speech-core
- speech-android: https://github.com/soniqo/speech-android
- Guia Android: https://soniqo.audio/getting-started/android
- Sitio: https://soniqo.audio
- Blog: https://soniqo.audio/blog
