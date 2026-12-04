# GRRNMAKE/Sunny

## Resumen

Sunny es un modelo multimodal any-to-any publicado por el usuario GRRNMAKE bajo el identificador GRRNMAKE/Sunny. Se presenta como un modelo de streaming en vivo y full-duplex, capaz de recibir video en directo, imágenes, audio y texto, y de emitir a su vez voz neuronal a 24 kHz, texto y tokens de control de turno de conversación. El modelo se distribuye en un formato propietario denominado `.symb` (SYNAXIM), cuantizado en INT4, con un vocabulario unificado de 684.289 tokens, y requiere un motor de inferencia específico llamado Cognitus, empaquetado en el paquete `axim-os`.

La propuesta diferencial es la integración de control de turno conversacional mediante tokens explícitos como `[SILENCE]`, `[STOP_BARGE_IN]`, `[BACKCHANNEL_MMHM]`, `[PAUSE_EMPATHY]` o `[RESPOND]`, orientados a interacción por voz en tiempo real con gestión de barge-in. El modelo no genera vídeo: según la model card, la generación texto-a-vídeo y vídeo-a-vídeo residen en un motor separado del mismo ecosistema.

La información pública disponible es muy limitada: el repositorio no registra descargas ni likes, no se publican detalles de arquitectura interna, número de parámetros, datos de entrenamiento ni resultados de benchmarks. El tamaño del repositorio es de 39,5 GB y la licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (formato nativo SYNAXIM `.symb`, multimodal any-to-any) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (vocabulario unificado de 684.289 tokens) |
| Tipos de cuantizacion | INT4 (formato nativo `.symb`) |
| Idiomas soportados | ingles y multilingue (sin listado de idiomas concreto) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.symb` (SYNAXIM nativo, INT4); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo: no se especifica si se trata de un transformer, un modelo híbrido o una arquitectura propia, ni se detalla el número de parámetros, capas o mecanismos de atención. La model card únicamente indica que el modelo es "SYNAXIM NATIVE 100%" y que opera sobre un vocabulario unificado de 684.289 tokens que cubre texto, audio y otras modalidades.

Tampoco se documentan los datos de entrenamiento (número de tokens, composición del corpus, proporción de audio, vídeo o texto), ni si se aplicaron etapas de ajuste supervisado, RLHF o DPO. La única innovación técnica descrita de forma explícita es el control de turno full-duplex mediante tokens especiales, junto con la emisión de voz neuronal a 24 kHz en streaming y el soporte de entradas de vídeo en directo.

## Capacidades

- Entrada multimodal: vídeo en directo, imágenes, audio y voz en streaming, y texto.
- Salida multimodal: voz neuronal a 24 kHz, texto y tokens de control de turno.
- Conversación full-duplex con gestión de barge-in mediante tokens como `[STOP_BARGE_IN]`.
- Control de turno y prosodia conversacional: `[SILENCE]`, `[BACKCHANNEL_MMHM]`, `[PAUSE_EMPATHY]`, `[RESPOND]`.
- Procesamiento de audio y voz en tiempo real (streaming).
- Soporte multilingüe declarado, sin detalle de cobertura por idioma.
- No soporta generación ni salida de fotogramas de vídeo; esa funcionalidad se atribuye a un motor de generación separado.

## Casos de uso

- Asistentes de voz en tiempo real: el modelo puede mantener una conversación hablada full-duplex, emitir voz a 24 kHz y gestionar interrupciones del usuario mediante `[STOP_BARGE_IN]`, lo que lo hace adecuado para interfaces conversacionales de baja latencia.
- Atención al cliente telefónica: los tokens de control de turno permiten simular escucha activa (`[BACKCHANNEL_MMHM]`) y pausas empáticas (`[PAUSE_EMPATHY]`), mejorando la naturalidad en llamadas automatizadas.
- Análisis de videollamadas o retransmisiones en directo: al aceptar vídeo y audio en streaming, puede procesar la señal en vivo y responder por voz o texto durante la sesión.
- Descripción de imágenes y asistencia visual por voz: combinando entrada de imagen con salida de voz, encaja en aplicaciones de accesibilidad para personas con discapacidad visual.
- Agentes conversacionales con control de turno: los tokens `[RESPOND]` y `[SILENCE]` permiten construir lógica de diálogo que decide cuándo hablar y cuándo callar, útil en sistemas de agentes integrados en dispositivos.
- Transcripción y respuesta hablada en entornos de manos libres: entrada de voz continua y salida de audio permiten su uso en quioscos, automoción o domótica, siempre que se valide la latencia del motor Cognitus.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 39,5 GB en INT4, por lo que se requiere al menos una GPU con 40 GB o más para cargar los pesos completos sin fragmentación.
- GPU recomendadas: no especificadas por el autor; por tamaño, encajan A100 40/80 GB, H100 y L40S. No se confirma compatibilidad con GPUs de consumo.
- Cabeza en GPU de consumo: improbable con los datos disponibles; una RTX 4090 (24 GB) no podría alojar los 39,5 GB de pesos sin técnicas de offloading no documentadas.
- Opciones de despliegue: el autor recomienda exclusivamente el motor Cognitus (`pip install axim-os`) con el runner `runtime.sunny_streaming_runner.SunnyStreamingModel`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Formato |
|---|---|---|---|---|---|
| Sunny (GRRNMAKE) | no disponible | no disponible | audio, vision, texto, video en directo (entrada) | Apache 2.0 | `.symb` INT4 |
| Qwen2.5-Omni | 7B / 3B | 32k aprox. | audio, vision, texto, voz | Apache 2.0 | safetensors, GGUF |
| Moshi (Kyutai) | 7B | no disponible | audio full-duplex, texto | Apache 2.0 | safetensors |
| MiniCPM-o 2.6 | 8B | 8k aprox. | audio, vision, texto, voz | Apache 2.0 | safetensors |

Nota: los datos de los modelos comparativos corresponden a conocimiento general y pueden variar; la columna de Sunny refleja únicamente lo publicado en su model card.

## Limitaciones y advertencias

- Ausencia total de documentación técnica: no se publican parámetros, arquitectura, datos de entrenamiento ni evaluación, lo que impide validar el rendimiento real.
- Formato propietario `.symb` y dependencia del motor Cognitus (`axim-os`): no hay soporte en ecosistemas estándar como transformers, vLLM o llama.cpp, lo que limita la portabilidad y la auditabilidad.
- Riesgo elevado de alucinación no cuantificado: al no existir benchmarks ni evaluaciones publicadas, no puede estimarse la fiabilidad en producción.
- Licencia Apache 2.0 declarada, que permite uso comercial, pero el cumplimiento depende de que los pesos y el código del motor se distribuyan bajo esa misma licencia, extremo no verificado.
- Cobertura idiomática incierta: se declara multilingüe sin listado de idiomas ni evaluación por idioma.
- No genera vídeo: cualquier caso de uso que requiera salida de vídeo queda fuera del alcance de este modelo.
- Repositorio sin descargas ni validación comunitaria (0 descargas, 0 likes), lo que supone un riesgo de madurez y soporte.
- Fecha de creación del repositorio no verificable de forma independiente; conviene comprobar la integridad de los pesos antes de desplegarlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GRRNMAKE/Sunny
- No se han encontrado en la búsqueda web papers, blogs, repositorios o demos adicionales asociados al modelo.
