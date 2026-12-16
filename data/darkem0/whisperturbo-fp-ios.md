# darkem0/whisperturbo-fp-ios

## Resumen

WhisperTurbo-FP V48-MB es una exportación en formato ONNX Runtime para iOS de un modelo de reconocimiento automático del habla (ASR) en turco, derivado del checkpoint `darkem0/whisperturbo-fp`. Lo publica el usuario darkem0 bajo licencia Apache 2.0 y está pensado para inferencia en dispositivo (on-device) en móviles, tanto Android como iOS, con el objetivo de ejecutar transcripción de voz sin depender de la nube.

El modelo sigue la familia Whisper (arquitectura encoder-decoder transformer con decoder autorregresivo y caché KV) y se distribuye como grafos ONNX móviles que incluyen el encoder, un decoder fusionado con caché KV, los recursos del tokenizador, metadatos de exportación y sumas de verificación. Esta página concreta es una página de formato que apunta a los binarios alojados en el repositorio canónico `darkem0/whisperturbo-fp`, sin duplicar los pesos.

Su relevancia actual radica en el despliegue móvil de ASR en turco con ONNX Runtime: el autor indica que la ruta publicada y validada es el Execution Provider de CPU en iOS, mientras que la aceleración con Core ML/ANE no ha sido validada. No se han publicado datos de benchmarks (WER) ni métricas de rendimiento en móvil en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer con decoder de caché KV fusionada) exportado a ONNX |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el paquete se describe como exportación móvil ONNX; no se detallan precisiones) |
| Idiomas soportados | turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX Runtime móvil (grafos encoder + decoder con caché KV fusionada, tokenizador y metadatos) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia Whisper: un encoder que procesa la señal de audio y un decoder autorregresivo que genera tokens de texto, aquí exportado a ONNX Runtime con el decoder y la caché KV fusionados para reducir el coste de inferencia en móvil. El paquete de exportación incluye el encoder, el decoder con caché KV, los recursos del tokenizador, metadatos de exportación y checksums.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas específicas del fine-tuning. El modelo base es `darkem0/whisperturbo-fp`, del que esta página es una variante de formato para iOS; los detalles de entrenamiento y la evidencia de benchmarks se remiten al repositorio principal.

## Capacidades

- Reconocimiento automático del habla (ASR) en turco, con salida de texto a partir de audio.
- Inferencia on-device en iOS mediante ONNX Runtime (ruta CPU EP publicada).
- Exportación móvil con encoder y decoder de caché KV fusionada, orientada a reducir el coste de memoria y cómputo en dispositivos.
- Compatibilidad con el ecosistema ONNX Runtime móvil (Android e iOS, según las etiquetas del modelo).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio más allá de la transcripción ASR.
- No se documenta un modo de "thinking" ni etiquetas think.

## Casos de uso

- Transcripción de voz en aplicaciones iOS sin conexión: el modelo se integra como grafo ONNX en una app nativa y ejecuta ASR en el dispositivo con CPU EP, evitando enviar audio a servidores y reduciendo la latencia de red.
- Dictado por voz en apps de notas o mensajería en turco: el encoder-decoder Whisper permite transcribir fragmentos cortos de audio capturados por el micrófono directamente en el teléfono.
- Subtitulado o transcripción de reuniones en dispositivos Apple: al ejecutarse on-device, permite procesar audio localmente sin salida de datos, útil en entornos con requisitos de privacidad.
- Asistentes de voz integrados en apps móviles: el modelo actúa como primer eslabón (voz a texto) antes de pasar la transcripción a un módulo de intención o a un LLM local.
- Accesibilidad: transcripción en tiempo real de conversaciones para personas con discapacidad auditiva en apps iOS, aprovechando la ejecución local.
- Procesamiento por lotes en el dispositivo de grabaciones cortas (notas de voz, entrevistas) en turco, con la ventaja de no requerir conectividad.
- Evaluación y prototipado de pipelines ASR móviles: el paquete ONNX con checksums y metadatos de exportación facilita reproducir la exportación y comparar rutas de ejecución (CPU EP frente a Core ML).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que la prueba de humo publicada es un único clip y que no constituye un resultado de WER ni un benchmark de teléfono. La evidencia de benchmarks se remite al repositorio principal `darkem0/whisperturbo-fp`.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: no disponible; al ser un modelo móvil ONNX, se ejecuta en memoria del dispositivo, pero no se publican cifras de consumo.
- GPU recomendadas: no aplica para la ruta publicada; el autor indica que la ruta validada es CPU EP en iOS y que Core ML/ANE no ha sido validado.
- Cabe en GPU de consumo: no disponible; el objetivo declarado es ejecución en móvil (Android/iOS), no en GPU de escritorio.
- Opciones de despliegue: ONNX Runtime móvil (iOS y Android); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este formato.
- Latencia y throughput estimados: no disponibles; no se publican métricas de rendimiento en dispositivo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WhisperTurbo-FP V48-MB (iOS ONNX) | no disponible | no disponible | sin benchmarks publicados | Apache 2.0 | Hugging Face (página de formato; binarios en repo canónico) |
| Whisper base/small (OpenAI) | 74M / 244M | 30 s de audio (ventana estándar Whisper) | WER público en múltiples idiomas | MIT | Hugging Face, ONNX, múltiples runtimes |
| Whisper large-v3 (OpenAI) | 1.55B | 30 s de audio | WER público, mejor precisión multilingüe | MIT | Hugging Face, múltiples runtimes |

La comparativa se limita a la familia Whisper por ser el origen arquitectónico declarado; no se dispone de datos de parámetros ni de rendimiento del modelo concreto para una comparación cuantitativa.

## Limitaciones y advertencias

- Solo soporta turco (`tr`); no se documenta multilingüismo.
- No hay resultados de WER ni benchmarks publicados en esta página; la única prueba de humo es un clip y no es representativa.
- La aceleración con Core ML/ANE no ha sido validada; la ruta soportada es CPU EP, lo que puede limitar el rendimiento en dispositivos Apple.
- No se detallan precisiones de cuantización ni tamaño de los grafos ONNX, lo que dificulta estimar memoria y latencia.
- Riesgo de alucinación típico de los modelos Whisper en audio ruidoso o silencioso; no se documentan mitigaciones específicas.
- Sesgos conocidos: no disponibles.
- Licencia Apache 2.0: permite uso comercial con atribución y aviso de licencia; no se documentan restricciones adicionales.
- El paquete no contiene los binarios en esta página; hay que descargarlos del repositorio canónico `darkem0/whisperturbo-fp`, con checksums mantenidos allí.
- Para producción conviene validar el rendimiento real en el dispositivo objetivo, dado que no hay métricas publicadas.

## Enlaces

- Página del modelo: https://huggingface.co/darkem0/whisperturbo-fp-ios
- Repositorio canónico: https://huggingface.co/darkem0/whisperturbo-fp
- Archivos ONNX móviles: https://huggingface.co/darkem0/whisperturbo-fp/tree/main/formats/onnx-mobile
- Descarga con CLI: `hf download darkem0/whisperturbo-fp --include "formats/onnx-mobile/*" --local-dir ./whisperturbo-fp-ios`
