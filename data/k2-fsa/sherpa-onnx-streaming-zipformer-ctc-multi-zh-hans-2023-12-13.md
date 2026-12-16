# k2-fsa/sherpa-onnx-streaming-zipformer-ctc-multi-zh-hans-2023-12-13

## Resumen

El modelo `sherpa-onnx-streaming-zipformer-ctc-multi-zh-hans-2023-12-13` es un sistema de reconocimiento automático del habla (ASR) en streaming, desarrollado por el proyecto k2-fsa (grupo de investigación en procesamiento de voz y modelos end-to-end). Se distribuye en formato ONNX dentro del ecosistema sherpa-onnx, un runtime de inferencia en C/C++ y Python para modelos de voz en producción, orientado a dispositivos de borde y servidores.

El modelo emplea una arquitectura Zipformer con salida CTC (Connectionist Temporal Classification) y está diseñado para transcripción incremental de audio en tiempo real, con capacidad de procesar flujos de audio sin esperar a que termine la locución. Su nombre indica que es un modelo "multi-zh-hans", es decir, orientado a mandarín (chino simplificado) con posible cobertura multilingüe o multidiomática dentro de ese ámbito.

Su relevancia radica en que ofrece una alternativa ligera y desplegable en producción para ASR en streaming, con licencia Apache 2.0, sin dependencias de frameworks pesados de deep learning, y con soporte nativo en herramientas como sherpa-onnx, que permiten ejecución en CPU, GPU y dispositivos móviles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer (transformer eficiente con CTC) en streaming |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (streaming, ventana deslizante) |
| Tipos de cuantizacion | no disponible (formato ONNX; cuantización int8 posible en sherpa-onnx, no especificada en la model card) |
| Idiomas soportados | chino mandarín simplificado (zh-hans); cobertura multilingüe no detallada |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo se basa en Zipformer, una arquitectura de transformer eficiente propuesta por el equipo de k2-fsa que reduce el coste computacional mediante mecanismos de atención con downsampling jerárquico y reutilización de pesos entre capas. La salida es CTC, lo que permite decodificación sin necesidad de un módulo de atención autoregresivo, facilitando la inferencia en streaming con baja latencia.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. El modelo está empaquetado para sherpa-onnx, lo que implica que los pesos están optimizados para inferencia en producción con operadores ONNX estándar y soporte de streaming con estado interno.

## Capacidades

- Reconocimiento automático del habla (ASR) en streaming para chino mandarín simplificado.
- Transcripción incremental con baja latencia, adecuada para audio en tiempo real.
- Decodificación CTC sin módulo de atención autoregresivo.
- Ejecución en sherpa-onnx: soporte en C++, Python, y despliegue en dispositivos de borde.
- No se documentan capacidades de visión, audio generativo, tool calling ni razonamiento multi-paso.
- No se documenta soporte multilingüe más allá del mandarín simplificado.

## Casos de uso

- Transcripción en tiempo real de reuniones y llamadas: el modelo procesa audio en streaming y emite texto parcial conforme se habla, lo que permite subtitulado en vivo y actas automáticas con latencia reducida.
- Subtitulado automático para vídeo y streaming: al ser un modelo CTC en streaming, puede integrarse en pipelines de captura de audio y generar subtítulos sincronizados sin necesidad de esperar al final del segmento.
- Asistentes de voz en dispositivos de borde: su formato ONNX y el runtime sherpa-onnx permiten ejecución en Raspberry Pi, móviles o sistemas embebidos con CPU, sin GPU dedicada.
- Atención al cliente automatizada por voz: integración en IVR o chatbots de voz para transcribir la entrada del usuario en mandarín y alimentar un sistema de comprensión posterior.
- Indexación y búsqueda de contenido audiovisual: transcripción por lotes de archivos de audio en mandarín para generar índices searchables y sistemas de recuperación de información.
- Accesibilidad para personas con discapacidad auditiva: generación de subtítulos en directo en entornos educativos o conferencias en mandarín con requisitos de baja latencia.
- Análisis de llamadas y compliance: transcripción de grabaciones para auditoría, detección de palabras clave y análisis posterior en pipelines de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo está en ONNX y orientado a CPU, por lo que no requiere GPU.
- GPU recomendadas: no aplica para inferencia estándar; puede ejecutarse en CPU. Si se usa GPU, cualquier GPU con soporte ONNX Runtime (por ejemplo, RTX 4090, A100) es compatible, aunque no es necesario.
- Cabe en consumer GPU: sí, y también en CPU y dispositivos de borde.
- Opciones de despliegue: sherpa-onnx (C++, Python, Android, iOS, WebAssembly), ONNX Runtime.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sherpa-onnx-streaming-zipformer-ctc-multi-zh-hans-2023-12-13 | no disponible | streaming | no disponible | Apache 2.0 | Hugging Face, sherpa-onnx |
| Whisper (OpenAI) | 39M–1.55B | 30 s por segmento | benchmarks públicos | MIT | Hugging Face, múltiples runtimes |
| Zipformer (otros checkpoints k2-fsa) | variable | streaming | no disponible | Apache 2.0 | Hugging Face, sherpa-onnx |
| Wav2Vec2 (Meta) | 95M–1B | no streaming nativo | benchmarks públicos | MIT/Apache 2.0 | Hugging Face |

No se dispone de datos comparativos de rendimiento en la información proporcionada; la comparativa se limita a características estructurales y de licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; los modelos ASR pueden presentar sesgos según la composición del dataset de entrenamiento (acentos, dialectos, género, edad).
- Riesgo de alucinación: en ASR, el riesgo se manifiesta como transcripciones erróneas o sustituciones de palabras, especialmente en audio con ruido o acentos no representados.
- Limitaciones de contexto o idioma: el modelo está orientado a mandarín simplificado; no se documenta cobertura de otros idiomas o dialectos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de licencia.
- Caveats para producción: al ser un modelo CTC en streaming, la precisión puede ser inferior a modelos offline de mayor tamaño; se recomienda evaluar en el dominio específico antes de desplegar. No se documentan métricas de WER ni condiciones de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/k2-fsa/sherpa-onnx-streaming-zipformer-ctc-multi-zh-hans-2023-12-13
- Repositorio sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Repositorio k2-fsa: https://github.com/k2-fsa
- Documentación de sherpa-onnx: https://k2-fsa.github.io/sherpa/onnx/
