# neilonix88/DuplexTurn

## Resumen

DuplexTurn es una familia de modelos de clasificación de audio especializada en la detección de turno de palabra (turn-taking) para agentes de voz. La desarrolla el autor independiente neilonix88 y se distribuye bajo licencia Apache-2.0. Resuelve un problema específico de los sistemas conversacionales de voz: decidir cuándo el usuario ha terminado de hablar (end-of-turn), cuándo se produce una interrupción real (barge-in) y cómo distinguirla de un eco del propio agente, todo ello con latencia muy baja.

La familia consta de tres niveles. DuplexTurn-Nano es un modelo de 22,9 millones de parámetros cuantizado a INT8 (21-24 MB) que se ejecuta en CPU en torno a 10 ms con 4 hilos de ONNX Runtime, sin dependencia de PyTorch. DuplexTurn-Small y DuplexTurn-Large completan la gama, siendo este último un modelo de 1,7 mil millones de parámetros orientado a GPU. Todos comparten una arquitectura de dos etapas con un clasificador semántico de end-of-turn de tres clases y un adaptador duplex para detección de barge-in con cancelación de eco.

Su relevancia actual radica en que ofrece una alternativa ligera y de licencia permisiva a modelos como Pipecat Smart Turn v3.2 o VoxTurn, con integración directa en Pipecat y ejecución en navegador mediante ONNX Runtime Web. La ventana de contexto de audio no está expresada en tokens sino en ventanas de audio (hasta 6 segundos por canal en los ejemplos de la model card).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de dos etapas: clasificador semantico de end-of-turn (3 clases) + adaptador duplex con backbone congelado para barge-in; exportada a ONNX |
| Parametros totales | Nano: 22,9 M; Large: 1,7 B; Small: no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventanas de audio de hasta 6 s por canal (16 kHz mono float32); no aplica contexto en tokens |
| Tipos de cuantizacion | INT8 (Nano, 21-24 MB); pesos completos para Small y Large |
| Idiomas soportados | ar, de, en, es, fr, hi, id, it, ja, ko, nl, pt, tr, zh (14 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (Nano, incluido WASM), safetensors (Small y Large) |

## Arquitectura y entrenamiento

La familia comparte una arquitectura de dos etapas disenada para evitar interferencias entre tareas: la etapa 1 es un clasificador semantico de end-of-turn de tres clases (COMPLETE, INCOMPLETE_HOLD y FILLER_HESITATION) que opera sobre 14 idiomas, y la etapa 2 es un DuplexAdapter que trabaja sobre un backbone congelado para deteccion de barge-in en dos canales (voz del usuario y loopback del agente). La model card indica que la interferencia entre etapas es nula (max |delta p_eou| = 0.0 entre etapa 1 y etapa 2).

El modelo Nano se distribuye como ONNX INT8 y funciona con numpy y onnxruntime exclusivamente, sin PyTorch. Incluye un detector de streaming con un mecanismo basado en reglas de dos fases (PREFILL y COMMIT) y una compuerta de energia RMS a -60 dBFS. La variante duplex incorpora un modelo de proyeccion de actividad de voz (VAP) de 256 clases y deteccion de barge-in a prueba de eco entrenada contra sesiones del AEC-Challenge. No se detalla en la informacion disponible el numero de tokens de audio de entrenamiento ni la composicion exacta del dataset; la model card menciona calibracion de umbral sobre MINDS-14 y HarperValley-EN.

## Capacidades

- Clasificacion de end-of-turn en 14 idiomas con tres clases semanticas (completa, incompleta en espera, relleno o hesitacion).
- Deteccion de barge-in (interrupcion del usuario) a prueba de eco, con dos canales de entrada.
- Modelo de proyeccion de actividad de voz (VAP) de 256 clases para anticipar la actividad del hablante.
- Deteccion de streaming por fragmentos de 80 ms con disparador de dos fases (PREFILL y COMMIT).
- Ejecucion en CPU sin PyTorch (Nano) y en navegador mediante ONNX Runtime Web WASM.
- Integracion directa en Pipecat mediante la clase DuplexTurnNanoTurnAnalyzer, que hereda de BaseSmartTurn.
- Entrada de audio a 16 kHz mono float32; se recomienda 16 kHz o superior.
- No es un modelo generativo: no produce texto ni razonamiento; su salida son probabilidades de clasificacion.

## Casos de uso

- Atencion al cliente con agentes de voz: el modelo decide en unos 10 ms si el usuario ha terminado de hablar, lo que permite respuestas mas naturales y reduce los cortes prematuros en conversaciones multi-turno.
- Integracion en pipelines de Pipecat: sustituye LocalSmartTurnAnalyzerV3 en una linea y aprovecha la deteccion de barge-in para gestionar interrupciones del usuario durante la respuesta del agente.
- Deteccion de interrupciones reales en llamadas telefonicas: el modelo duplex distingue la voz del usuario del eco del agente (398/400 detecciones en el conjunto de prueba AEC), lo que evita falsos barge-in en entornos con altavoz.
- Asistentes de voz en navegador sin servidor: la variante Nano se ejecuta en WASM en el navegador, lo que permite prototipos de microfono y demos interactivas sin backend.
- Aplicaciones moviles de voz: la app iOS del proyecto integra el modelo para gestionar turnos en conversaciones en tiempo real en el dispositivo.
- Sistemas de transcripcion con diarizacion: el VAP de 256 clases puede alimentar decisiones de actividad de voz para segmentar y etiquetar hablantes en reuniones o grabaciones.
- Telefonia y VoIP con cancelacion de eco: el modelo complementa el AEC del cliente para decidir si una interrupcion es genuina antes de cortar la respuesta del agente.

## Benchmarks y rendimiento

| Modelo | Licencia | Runtime | eot-bench v1.1 14 idiomas (c300 / c600, menor es mejor) | Ingles completo v1.1 (2.288 filas, menor es mejor) | Barge-in a prueba de eco (AUC, mayor es mejor) |
|---|---|---|---|---|---|
| DuplexTurn-Nano (22,9 M, INT8 21-24 MB) | Apache-2.0 | CPU 10,3 ms (4 hilos), WASM | 19,45 % / 7,37 % | 24,79 % / 10,66 % | 0,9991 (2/400 FPR, 398/400 DT) |
| Pipecat Smart Turn v3.2 (8 M, INT8 8,3 MB) | BSD-2-Clause | CPU 6,7 ms (4 hilos) | 35,93 % / 12,82 % | 44,58 % / 21,50 % | solo EoU |
| VoxTurn v1 (unos 0,8 B) | CC-BY-NC-4.0 | GPU | 19,27 % / 6,98 % | 21,13 % / 11,72 % | no disponible |
| DuplexTurn-Large (1,7 B) | Apache-2.0 | RTX 5090 14,2 ms | 13,78 % / 5,43 % | 17,66 % / 7,28 % | 0,9985 (0/400 FPR, 390/400 DT) |

La model card advierte de que el empate de Nano con VoxTurn solo se sostiene en la media de las 14 configuraciones; por idioma, Nano es peor que VoxTurn en en v1.0 (+6,38), en_all_v11 (+3,66), zh (+8,39), tr (+4,96) y de (+3,64), y mejor en hi (-15,76). Tambien es peor que el modelo GPU turn-1 (+4,72) y que Legacy (+3,91). Smart Turn v3.2 es aproximadamente 1,5 veces mas rapido en CPU (6,70 frente a 10,29 ms con 4 hilos), cubre 23 idiomas y gana en su propio conjunto de prueba con un 96 % de datos sinteticos. El test de eco AEC es de mismo corpus reservado; no se han probado otros dispositivos ni AEC real en el bucle.

## Requisitos de hardware

- Nano (INT8, 21-24 MB): inferencia en CPU en torno a 10,3 ms con 4 hilos de ONNX Runtime; aproximadamente 12,8 ms en modo duplex de dos canales.
- Nano en navegador: WASM de un solo hilo en Chromium en torno a 340 ms por actualizacion sin cabeceras COOP/COEP; con cabeceras y multihilo el rendimiento mejora.
- Large (1,7 B): pensado para GPU; 14,2 ms en una RTX 5090 segun la model card.
- Consumer GPU: Nano cabe en cualquier CPU moderna sin GPU; Large requiere GPU dedicada (RTX 5090 o superior en la referencia). Small: no disponible.
- Opciones de despliegue: ONNX Runtime (CPU), onnxruntime-web (navegador), onnxruntime-node, FastAPI WebSocket demo, integracion con Pipecat; para Small y Large se requiere PyTorch y transformers.
- Latencia: Nano en torno a 10 ms por prediccion de 6 s de audio; Smart Turn v3.2 es mas rapido en CPU (6,7 ms), pero Nano ofrece mejor tasa de corte en la mayoria de idiomas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Rendimiento EoU (14 idiomas, c300) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DuplexTurn-Nano | 22,9 M | 6 s de audio | 19,45 % | Apache-2.0 | ONNX, WASM, Pipecat |
| Pipecat Smart Turn v3.2 | 8 M | no disponible | 35,93 % | BSD-2-Clause | CPU |
| VoxTurn v1 | unos 0,8 B | no disponible | 19,27 % | CC-BY-NC-4.0 | GPU |
| DuplexTurn-Large | 1,7 B | 6 s de audio | 13,78 % | Apache-2.0 | GPU |

La ventaja principal de DuplexTurn frente a VoxTurn es la licencia Apache-2.0 (VoxTurn es CC-BY-NC-4.0, no comercial) y la ejecucion en CPU. Frente a Smart Turn v3.2, Nano mejora la tasa de corte pero es mas lento en CPU y cubre menos idiomas (14 frente a 23). Large es el unico de la comparativa que combina la mejor tasa de corte con licencia permisiva, a costa de requerir GPU.

## Limitaciones y advertencias

- La ventaja de Nano sobre VoxTurn solo se sostiene en la media de 14 configuraciones; por idioma pierde en en, zh, tr y de.
- Smart Turn v3.2 es mas rapido en CPU y cubre mas idiomas (23 frente a 14).
- El test de eco AEC es de mismo corpus reservado; no se ha validado con otros dispositivos ni con AEC real en el bucle.
- El backend WASM del navegador puede diferir ligeramente en probabilidades INT8 brutas respecto a Python ORT.
- El demo en navegador sin cabeceras COOP/COEP se ejecuta en un solo hilo a unos 340 ms por actualizacion, lo que limita su uso en produccion.
- No es un modelo generativo: no razona ni produce texto; su utilidad depende de integrarse en un pipeline de voz.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si puede producir falsos positivos o negativos en la clasificacion de turno.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte indicados en la model card.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere poca validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/neilonix88/DuplexTurn
- Web y demo en navegador: https://duplexturn.ai
- Codigo en GitHub: https://github.com/rittim/DuplexTurn
- App iOS: https://github.com/rittim/DuplexTurn-iOS
