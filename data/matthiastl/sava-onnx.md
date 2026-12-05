# matthiastl/sava-onnx

## Resumen

SAVA-ONNX es la conversión no oficial a formato ONNX de SAVA (Semantic Audio Voice Activity), el modelo de detección de actividad de voz y de fin de turno desarrollado por Inworld. El modelo original en PyTorch responde cada 40 ms a dos preguntas sobre audio en directo: si alguien está hablando y si su turno ha terminado. Esta versión exportada permite ejecutar el modelo con `onnxruntime` y `numpy` exclusivamente, sin dependencia de PyTorch, lo que facilita su despliegue en entornos ligeros, aplicaciones móviles y navegador.

La arquitectura combina un tronco Mamba-2 con atención de ventana deslizante, y cuenta con 25,5 millones de parámetros organizados en cabezas de detección de habla y de fin de turno. El grafo ONNX incluye el front-end log-mel interno: recibe directamente audio PCM de 16 kHz y devuelve logits por fotograma junto con el estado recurrente que debe realimentarse en la siguiente llamada. Se distribuye en dos variantes: float32 (103 MB) e int8 (26,5 MB).

La relevancia de esta ficha radica en que ofrece una alternativa práctica para sistemas de diálogo por voz que necesitan detección de turno en tiempo real con latencias muy bajas (1,2-2,2 ms por fotograma en hardware Apple nativo) y sin infraestructura de GPU. Es una conversión no oficial, no avalada por Inworld, publicada bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba-2 con atención de ventana deslizante; cabezas de habla y fin de turno |
| Parametros totales | 25,5 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; procesamiento en streaming por fotogramas de 40 ms con estado recurrente de 798.707 valores float32 |
| Tipos de cuantizacion | float32 (103 MB) e int8 dinámica (26,5 MB) |
| Idiomas soportados | no disponible (modelo de audio, independiente del idioma) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 20, operadores estándar) |

## Arquitectura y entrenamiento

El modelo emplea un tronco híbrido basado en Mamba-2 (modelo de espacio de estados) combinado con atención de ventana deslizante, del que emergen dos cabezas: una de detección de habla y otra de fin de turno. El grafo ONNX integra el front-end log-mel, de modo que la entrada es directamente audio PCM mono a 16 kHz en el rango [-1, 1], en fotogramas de 640 muestras (40 ms). La salida incluye un logit de habla, un logit de lookahead (que evalúa el fotograma tres posiciones atrás), cuatro logits de fin de turno para horizontes de 0, 5, 10 y 20 fotogramas, y el nuevo estado recurrente que debe pasarse en la siguiente invocación.

La información disponible no detalla el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card indica que la conversión reproduce los logits de referencia del paquete upstream con una tolerancia de 4e-5 y que la versión int8 aplica cuantización dinámica de ONNX Runtime sobre las 27 capas lineales grandes, manteniendo en float32 el front-end mel, los productos de atención y la recurrencia. El modelo base es `inworld/sava` en la revisión `1beae7c1dd0d`.

## Capacidades

- Detección de actividad de voz (VAD) por fotograma de 40 ms sobre audio en streaming.
- Detección semántica de fin de turno con cuatro horizontes temporales (0, 5, 10 y 20 fotogramas).
- Salida de lookahead con mayor precisión para la clasificación de habla.
- Procesamiento en tiempo real con estado recurrente explícito entre llamadas.
- Funcionamiento con `onnxruntime` y `numpy`, sin PyTorch.
- Ejecución en aplicaciones móviles nativas (iOS) y en navegador vía WebAssembly.
- Robustez ante canal telefónico simulado (8 kHz, 300-3400 Hz, G.711 mu-law).
- No soporta tool calling, agentes ni generación de texto; es un modelo puramente acústico.

## Casos de uso

- Detección de turno en asistentes de voz: el modelo permite decidir cuándo el usuario ha terminado de hablar para activar la respuesta del sistema, con una latencia de 1,2-2,2 ms por fotograma en hardware nativo, lo que evita cortes prematuros en conversaciones naturales.
- Atención al cliente telefónica: su evaluación específica sobre canal telefónico simulado (89,36-89,52% de precisión en fin de turno) lo hace adecuado para integrarse en centralitas y sistemas IVR que operan sobre líneas de banda estrecha.
- Aplicaciones móviles de dictado o notas de voz: la variante int8 de 26,5 MB cabe holgadamente en un dispositivo iOS y procesa audio 33 veces más rápido que el tiempo real en un iPhone 17 Pro.
- Sistemas de transcripción en streaming: al proporcionar marcas de habla por fotograma, puede segmentar el audio antes de enviarlo a un motor ASR, reduciendo el coste de transcripción de silencios.
- Interfaces de voz en navegador: aunque el rendimiento en WebAssembly es limitado (6-9 ms por fotograma en Chromium sobre M4 Max y sin alcanzar tiempo real en el navegador de iPhone probado), puede emplearse en escenarios de baja concurrencia o con WebGPU en el futuro.
- Moderación y análisis de audio: la detección de actividad de voz permite filtrar segmentos sin habla en pipelines de análisis de reuniones, podcasts o grabaciones de call center.
- Sistemas embebidos y edge computing: al no requerir GPU ni PyTorch, puede desplegarse en dispositivos con CPU modesta usando ONNX Runtime.

## Benchmarks y rendimiento

**Fin de turno** (31.527 clips de `pipecat-ai/smart-turn-data-v3.2-test`, umbral 0,5):

| Modelo | Precision | AUC | Precision, linea telefonica | AUC, linea telefonica |
|---|---:|---:|---:|---:|
| PyTorch upstream | 93,36% | 0,9795 | 89,52% | 0,9575 |
| `sava.onnx` | 93,36% | 0,9795 | 89,52% | 0,9575 |
| `sava-int8.onnx` | 93,41% | 0,9793 | 89,36% | 0,9561 |

**Deteccion de habla** (30 grabaciones etiquetadas de TEN-VAD, 6.570 fotogramas):

| Modelo | AUC | F1 | AUC, linea telefonica | F1, linea telefonica |
|---|---:|---:|---:|---:|
| PyTorch upstream | 0,9768 | 0,955 | 0,9298 | 0,882 |
| `sava.onnx` | 0,9768 | 0,955 | 0,9298 | 0,882 |
| `sava-int8.onnx` | 0,9771 | 0,956 | 0,9204 | 0,867 |

**Velocidad** (ms por fotograma de 40 ms, un hilo de CPU):

| Dispositivo | Runtime | `sava.onnx` | `sava-int8.onnx` |
|---|---|---:|---:|
| iPhone 17 Pro, iOS 27.2 | ONNX Runtime 1.30 nativo | 2,2 ms | 1,2 ms |
| Apple M4 Max | ONNX Runtime 1.32 nativo | 1,5 ms | 1,2 ms |
| Apple M4 Max | onnxruntime-web 1.31, WebAssembly, Chromium | 6,0 ms | 9,0 ms |
| iPhone 17 Pro, iOS 27.2 | onnxruntime-web 1.31, WebAssembly, Arc | 89 ms | 146 ms |

La versión int8 cambia la decisión de fin de turno en el 0,5% de los clips limpios y el 1,1% de los clips telefónicos. La conversión float32 reproduce los logits de referencia con un error máximo de 4e-5.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en CPU. El estado recurrente ocupa 798.707 valores float32 (aproximadamente 3,2 MB) por flujo.
- GPU: no requerida ni evaluada en la información disponible.
- Consumer GPU: irrelevante; el modelo está pensado para CPU y dispositivos móviles.
- Despliegue: ONNX Runtime nativo (escritorio y móvil) y onnxruntime-web (WebAssembly) en navegador. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia: 1,2-2,2 ms por fotograma en iPhone 17 Pro y M4 Max nativo; 6-9 ms en Chromium WebAssembly sobre M4 Max; 89-146 ms en el navegador de iPhone probado (no alcanza tiempo real).
- Almacenamiento: 103 MB (float32) o 26,5 MB (int8); el repositorio completo ocupa 0,1 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision fin de turno | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SAVA-ONNX (esta ficha) | 25,5 M | streaming por fotogramas | 93,36-93,41% (smart-turn v3.2) | Apache-2.0 | ONNX en HF |
| SAVA (Inworld, PyTorch) | 25,5 M | streaming por fotogramas | 93,35% publicado | Apache-2.0 (según upstream) | PyTorch en HF |
| TEN-VAD | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos con otros detectores de fin de turno (como los basados en Silero VAD o Pipecat Smart Turn) en la información proporcionada.

## Limitaciones y advertencias

- Conversión no oficial: no está hecha ni avalada por Inworld; para producción conviene validar contra el modelo upstream.
- La versión int8 degrada ligeramente la precisión en canal telefónico (-0,16 puntos en fin de turno, -0,0094 en AUC de habla).
- En WebAssembly sobre el navegador de iPhone probado, ninguno de los dos archivos mantiene el tiempo real; los datos de navegador son ejecuciones únicas y no se probaron WebGPU ni WebAssembly multihilo.
- El modelo no genera texto ni razona semánticamente sobre el contenido; solo clasifica habla y fin de turno a partir de características acústicas.
- No se documentan sesgos, composición del dataset de entrenamiento ni comportamiento en idiomas distintos del inglés.
- El estado recurrente debe gestionarse correctamente entre llamadas; un reinicio mal secuenciado produce los valores de lookahead -30 en los tres primeros fotogramas.
- Licencia Apache-2.0 permite uso comercial, pero debe conservarse el NOTICE de Inworld para los pesos upstream.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/matthiastl/sava-onnx
- Modelo base upstream: https://huggingface.co/inworld/sava
- Repositorio upstream de Inworld (referenciado en la model card): no disponible como URL directa en la información proporcionada
- Dataset de evaluación de fin de turno: `pipecat-ai/smart-turn-data-v3.2-test` (referenciado, sin URL en la información)
- Dataset de evaluación de habla: TEN-VAD test set (referenciado, sin URL en la información)
