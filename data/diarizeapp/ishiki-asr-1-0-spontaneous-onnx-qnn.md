# diarizeapp/ishiki-asr-1.0-spontaneous-onnx-qnn

## Resumen

Ishiki-ASR-1.0 (spontaneous_stream) en formato ONNX QNN es una compilación precompilada del modelo de reconocimiento automático del habla (ASR) `ishiki-labs/ishiki-asr-1.0`, empaquetada por el usuario `diarizeapp` para ejecutarse sobre la NPU Hexagon del Qualcomm Snapdragon X Elite (SM8380). El modelo base deriva de la familia Qwen3-ASR (etiqueta `qwen3-asr` en el repositorio) y está especializado en habla espontánea, con un frontend mel (`frontend.mel_fb_qwen`) que mantiene paridad 1:1 con la implementación de referencia.

El artefacto no es un modelo entrenado desde cero, sino una exportación con contexto de ejecución (`EPContext`) generada con QAIRT `2.52.0.261104115025`, con decodificador cuantizado en w8a16m y `lm_head` desacoplado (`untied`). Su propósito es permitir inferencia local de ASR en portátiles con Snapdragon X Elite sin depender de GPU dedicada ni de servicios en la nube.

La relevancia actual radica en que demuestra la viabilidad de ejecutar ASR de calidad media en NPU de consumo: sobre 10 clips de evaluación reporta un CER macro de 0.2057, un RTF medio de 0.34 y 10.9 tokens/s. El repositorio ocupa 6.2 GB y se distribuye bajo licencia CC-BY-4.0, con soporte declarado únicamente para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | derivada de Qwen3-ASR (transformer encoder-decoder para ASR); variante `spontaneous_stream` con frontend mel `frontend.mel_fb_qwen` |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | decodificador w8a16m (pesos 8 bits, activaciones 16 bits mixtas); exportacion ONNX QNN con `EPContext` |
| Idiomas soportados | ingles (`en`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX con contexto de ejecucion QNN (`EPContext`), precompilado para SM8380 |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a la familia Qwen3-ASR, un modelo encoder-decoder orientado a reconocimiento de voz, del que esta compilación toma la variante `spontaneous_stream`. El frontend de extracción de características mel mantiene paridad 1:1 con `frontend.mel_fb_qwen`, lo que garantiza que las representaciones de entrada coincidan con las del modelo original. El decodificador se ha exportado con `lm_head` no atado (`untied`) y cuantizado en w8a16m, una configuración pensada para reducir el coste de memoria preservando precisión en las activaciones.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF o DPO en el modelo base. La exportación se realizó con QAIRT `2.52.0.261104115025` y está ligada específicamente al SoC Snapdragon X Elite (SM8380); el paquete incluye un `THIRD_PARTY_NOTICES.md` con las atribuciones correspondientes. La innovación técnica destacable es el uso de `EPContext` precompilado, que evita la compilación en tiempo de ejecución en la NPU Hexagon y reduce la latencia de arranque.

## Capacidades

- Reconocimiento automático del habla (ASR) en inglés sobre audio de habla espontánea.
- Salida de transcripción en streaming (`spontaneous_stream`), adecuada para dictado y subtitulado incremental.
- Ejecución acelerada en NPU Hexagon de Snapdragon X Elite mediante el backend QNN de ONNX Runtime.
- Extracción de características mel compatible con el pipeline Qwen3-ASR estándar.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas al inglés.
- No se documentan modos especiales como thinking, visión o audio-video conjunto.

## Casos de uso

- Dictado local en portátiles Snapdragon X Elite: el modelo se ejecuta íntegramente en la NPU, lo que permite transcripción en tiempo real sin enviar audio a la nube y con un consumo energético inferior al de una GPU dedicada.
- Subtitulado de reuniones y videollamadas: el modo streaming y el RTF de 0.34 permiten generar subtítulos con retardo reducido durante sesiones largas en inglés.
- Transcripción de notas de voz en aplicaciones de productividad: la integración vía ONNX Runtime QNN permite embeber el modelo en aplicaciones de escritorio nativas para Windows on ARM.
- Indexación y búsqueda de archivos de audio: el modelo puede procesar lotes de grabaciones para generar transcripciones sobre las que construir índices de texto.
- Asistentes de voz embebidos: al ejecutarse en NPU, encaja en asistentes de escritorio que requieren baja latencia y funcionamiento offline.
- Evaluación de pipelines ASR en entornos sin GPU: sirve como referencia de calidad en hardware ARM para comparar contra implementaciones FP32 en CPU.
- Prototipado de aplicaciones de accesibilidad: transcripción en vivo para personas con discapacidad auditiva en equipos ligeros.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| CER macro | 0.2057 | 10 clips, comparado con grafos FP32 en CPU |
| CER peor clip | 0.86 | mismo conjunto de evaluacion |
| RTF medio | 0.34 | inferencia en NPU SM8380 |
| Throughput | 10.9 tokens/s | inferencia en NPU SM8380 |

No se han publicado resultados de benchmarks estandar (MLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- NPU Hexagon del Qualcomm Snapdragon X Elite (SM8380) como destino de ejecucion; el artefacto esta precompilado para ese SoC y no es portable a otras NPU sin recompilacion.
- QAIRT `2.52.0.261104115025` como toolchain de referencia.
- ONNX Runtime con backend QNN para cargar el `EPContext`.
- VRAM: no aplica; el modelo consume memoria unificada del SoC. El repositorio ocupa 6.2 GB, aunque la huella en ejecucion depende de la cuantizacion w8a16m y no se detalla.
- No cabe en GPU consumer convencionales por formato: al ser un artefacto QNN, no se puede ejecutar en CUDA sin reexportar el modelo base a otro backend.
- Opciones de despliegue: ONNX Runtime + QNN Execution Provider en Windows on ARM; para otros entornos seria necesario partir del modelo base `ishiki-labs/ishiki-asr-1.0` y reexportar.
- Latencia y throughput medidos: RTF 0.34 y 10.9 tokens/s en el hardware objetivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| diarizeapp/ishiki-asr-1.0-spontaneous-onnx-qnn | no disponible | no disponible | en | CC-BY-4.0 | ONNX QNN (SM8380) |
| ishiki-labs/ishiki-asr-1.0 (modelo base) | no disponible | no disponible | en | no disponible en la informacion | no disponible |
| Whisper large-v3 (referencia de categoria) | 1.55B | 30 s de audio por ventana | multilingue | MIT | safetensors, GGUF, ONNX |
| Qwen3-ASR (familia de origen) | no disponible | no disponible | multilingue | no disponible en la informacion | no disponible |

La comparacion cuantitativa de calidad no es posible con los datos disponibles: solo se reporta CER sobre 10 clips internos frente a FP32 en CPU, sin comparacion con Whisper u otros ASR en el mismo conjunto.

## Limitaciones y advertencias

- Solo soporta ingles; no se debe usar para otros idiomas.
- El CER macro de 0.2057 sobre 10 clips es elevado y el peor clip alcanza 0.86, lo que indica alta variabilidad y riesgo en audio dificil (ruido, acentos, solapamientos).
- La evaluacion se limita a 10 clips, muestra demasiado pequena para conclusiones robustas en produccion.
- El artefacto esta ligado al SoC SM8380 y a QAIRT `2.52.0.261104115025`; no es portable a otras NPU ni a GPU sin recompilacion.
- El modelo base puede presentar sesgos de dominio y de hablantes no representados en su dataset de entrenamiento; no se documentan analisis de sesgo.
- Riesgo de alucinacion en transcripciones de audio con silencios largos o ruido de fondo, comun en modelos ASR.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; es necesario conservar y respetar `THIRD_PARTY_NOTICES.md`.
- No se documentan limites de longitud de audio ni de contexto; conviene validar el comportamiento en grabaciones largas antes de desplegar.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validacion comunitaria independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/diarizeapp/ishiki-asr-1.0-spontaneous-onnx-qnn
- Modelo base: https://huggingface.co/ishiki-labs/ishiki-asr-1.0
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
