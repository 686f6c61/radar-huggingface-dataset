# jjtwitt/sherpa-onnx-nemo-fastconformer-ctc-en-80ms-ccby

## Resumen

Este repositorio contiene una conversión a ONNX del modelo de reconocimiento de voz `nvidia/stt_en_fastconformer_hybrid_large_streaming_multi`, publicada por el usuario jjtwitt. Se trata de un FastConformer híbrido (Transducer/CTC) de NVIDIA del que se ha exportado únicamente la rama CTC, con una ventana de look-ahead de 80 ms, para su uso con el runtime sherpa-onnx en modo streaming. No es un modelo nuevo ni reentrenado: es exclusivamente una conversión de formato y una cuantización de pesos.

El interés práctico reside en que permite desplegar un ASR en inglés de calidad industrial en entornos donde no se dispone de PyTorch ni de NeMo, usando el motor ligero sherpa-onnx, disponible para C++, Python, Android, iOS y WebAssembly. El tamaño del repositorio es de 0,1 GB, lo que lo hace apto para dispositivos con recursos limitados.

La relevancia es acotada: al no haber sido entrenado de nuevo, sus capacidades son las del checkpoint original de NVIDIA, y la licencia CC BY 4.0 obliga a atribuir a NVIDIA y no implica su respaldo. Con 0 descargas y 0 likes en el momento de la consulta, es un artefacto de nicho orientado a pipelines de transcripción en tiempo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (Conformer con atención de submuestreo rápida), híbrido Transducer/CTC; aquí solo rama CTC exportada |
| Parametros totales | no disponible (repo de 0,1 GB tras cuantización int8; el checkpoint original es "large") |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica en el sentido de LLM; ventana de streaming con look-ahead de 80 ms (`att_context_size [70, 1]`) |
| Tipos de cuantizacion | int8 dinámica, salvo la primera convolución del front-end (`/pre_encode/conv/conv.0/Conv`) que se mantiene en precisión completa |
| Idiomas soportados | inglés (`en`) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (`model.f_conv0.onnx`), más `tokens.txt` |

## Arquitectura y entrenamiento

El modelo subyacente es un FastConformer de NVIDIA, una variante de Conformer con submuestreo de atención que reduce el coste computacional en secuencias largas. La versión original es híbrida, es decir, comparte encoder entre un decodificador Transducer y una cabeza CTC. En esta conversión solo se ha exportado la rama CTC, configurada con `att_context_size [70, 1]`, que corresponde a un look-ahead de 80 ms y permite decodificación en streaming con latencia baja.

No se ha realizado entrenamiento adicional ni ajuste fino: la model card indica explícitamente que es "a file-format conversion only". Los pesos provienen del commit `ae981433` del repositorio de NVIDIA (SHA-256 del `.nemo` original empieza por `8db5289d`), exportados con NeMo 3.0.0 mediante el script `scripts/nemo/fast-conformer-hybrid-transducer-ctc/export-onnx-ctc.py` del proyecto sherpa-onnx. La cuantización int8 dinámica se aplicó a todos los pesos excepto la primera convolución del pre-encoder, que se conserva en precisión completa por su sensibilidad. No se documentan en la información disponible los datos de entrenamiento originales (número de horas, composición del corpus, uso de especulación aumentada o técnicas de regularización).

## Capacidades

- Reconocimiento automático de voz (ASR) en inglés, en modo streaming con 80 ms de look-ahead.
- Decodificación CTC, adecuada para transcripción incremental con sherpa-onnx (ventana de 25 frames, salto de 16 frames).
- Funcionamiento en tiempo real sobre audio continuo, con salida parcial a medida que llega el audio.
- Ejecución en dispositivos sin GPU y sin dependencias de PyTorch/NeMo, gracias al runtime ONNX de sherpa-onnx.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio de entrada más allá de la propia señal de voz, ni generación de texto libre.
- Capacidad multilingüe: únicamente inglés.
- No dispone de modo "thinking" ni etiquetas think; es un modelo puramente acústico-secuencial.

## Casos de uso

- Transcripción en tiempo real de reuniones y videollamadas: el look-ahead de 80 ms permite mostrar subtítulos con latencia muy baja, integrándose en clientes de videoconferencia mediante el binding de sherpa-onnx para C++ o WebAssembly.
- Subtitulado en directo de emisiones y eventos: la rama CTC y la ventana de streaming facilitan la generación incremental de subtítulos en inglés sin necesidad de GPU dedicada.
- Asistentes de voz en dispositivos embebidos: el repositorio de 0,1 GB y la cuantización int8 permiten desplegar el modelo en Raspberry Pi, móviles Android o navegadores, usando sherpa-onnx como motor de inferencia.
- Dictado por voz en aplicaciones de escritorio: integración en editores de texto o herramientas de productividad mediante el binding Python de sherpa-onnx, con transcripción conforme se habla.
- Preprocesado de audio para pipelines de NLP: transcripción por lotes de grabaciones en inglés como paso previo a análisis de sentimiento, resumen o indexación de contenido, usando la rama CTC en modo offline.
- Sistemas de atención al cliente con IVR: reconocimiento de comandos y frases en inglés en flujos telefónicos, con requisitos de latencia bajos y sin GPU.
- Investigación en ASR en streaming: servir de referencia reproducible para comparar variantes de look-ahead y cuantización sobre el mismo checkpoint de NVIDIA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de WER, latencia ni throughput, y al ser una conversión de formato sin reentrenamiento, los resultados serían los del checkpoint original de NVIDIA, que tampoco se citan en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,1 GB, por lo que la huella en memoria es del orden de cientos de MB en CPU.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. En caso de usar GPU, cualquier tarjeta con soporte ONNX Runtime (por ejemplo, RTX 4090, A100, H100) serviría, aunque no se documentan aceleraciones específicas.
- Cabe en GPU de consumo: sí, con margen amplio, e incluso en dispositivos sin GPU dedicada.
- Opciones de despliegue: sherpa-onnx (C++, Python, Android, iOS, WebAssembly, C#), con ONNX Runtime como backend. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles; el look-ahead de 80 ms acota la latencia algorítmica de streaming, pero no se publican cifras de RTF ni de velocidad de decodificación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / look-ahead | Idioma | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| jjtwitt/sherpa-onnx-nemo-fastconformer-ctc-en-80ms-ccby | no disponible (repo 0,1 GB, int8) | 80 ms look-ahead, streaming | en | CC BY 4.0 | ONNX | Hugging Face, 0 descargas |
| nvidia/stt_en_fastconformer_hybrid_large_streaming_multi (original) | "large", no disponible en detalle | múltiples configuraciones de look-ahead, streaming | en | CC BY 4.0 | NeMo (.nemo) | Hugging Face, NVIDIA |
| whisper-large-v3 (OpenAI) | 1550 M | 30 s de audio por ventana, no streaming nativo | multilingüe | MIT | safetensors, GGUF, etc. | Hugging Face, amplia adopción |

La comparación con Whisper es pertinente por categoría (ASR en inglés), pero conviene señalar que Whisper no está diseñado para streaming de baja latencia y su licencia y ecosistema de despliegue son distintos. Frente al checkpoint original de NVIDIA, esta conversión pierde la rama Transducer y la flexibilidad de configuraciones de look-ahead, a cambio de un despliegue mucho más ligero.

## Limitaciones y advertencias

- Solo inglés: no admite otros idiomas, lo que limita su uso en entornos multilingües.
- Solo rama CTC: se ha descartado la rama Transducer del modelo híbrido original, lo que puede reducir la calidad frente a la decodificación híbrida en algunos dominios.
- Cuantización int8 dinámica: aunque se preserva la primera convolución en precisión completa, puede introducir una degradación de WER no cuantificada en la información disponible.
- No es un modelo de propósito general: no genera texto libre, no razona, no soporta tool calling ni agentes.
- Riesgo de alucinación: en ASR se manifiesta como transcripciones plausibles pero incorrectas en audio ruidoso, con acentos no vistos o con solapamiento de hablantes; no se documentan mitigaciones.
- Sesgos: no se documentan sesgos demográficos, acústicos ni de dominio en la model card; al heredar el checkpoint de NVIDIA, arrastra los sesgos de su corpus original, no descritos aquí.
- Licencia CC BY 4.0: permite uso comercial con atribución a NVIDIA, pero la model card aclara que NVIDIA no respalda esta copia ni los productos que la usen; es obligatorio mantener la atribución.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria ni informes independientes de calidad.
- Fecha de creación indicada como 2026-12-04, posterior a la fecha habitual de consulta; conviene verificar la vigencia del artefacto antes de integrarlo en producción.
- No se especifican requisitos de versión de sherpa-onnx ni de ONNX Runtime más allá de la mención a NeMo 3.0.0 para la exportación.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jjtwitt/sherpa-onnx-nemo-fastconformer-ctc-en-80ms-ccby
- Modelo base de NVIDIA: https://huggingface.co/nvidia/stt_en_fastconformer_hybrid_large_streaming_multi
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Proyecto sherpa-onnx (runtime y scripts de exportación): no disponible en la información proporcionada como enlace directo, pero se cita el script `scripts/nemo/fast-conformer-hybrid-transducer-ctc/export-onnx-ctc.py` del proyecto sherpa-onnx.
