# avanevis/silero-vad-onnx

## Resumen

Silero VAD ONNX (copia de AvaNevis) es una réplica sin modificaciones del detector de actividad vocal (VAD) de Silero, versión 6.2, empaquetado en formato ONNX para su uso con la librería `onnx-asr`. El modelo original lo desarrolla el Silero Team y la copia la publica el usuario `istupakov` en Hugging Face; AvaNevis mantiene este espejo para garantizar que la configuración inicial de sus productos en Windows y Linux siga funcionando si los ficheros originales se mueven.

No es un modelo generativo ni un LLM: es un clasificador binario por tramas que determina si un fragmento de audio contiene voz humana o silencio/ruido. Su relevancia radica en que es un componente estándar en pipelines de reconocimiento de voz (ASR), diarización y asistentes de voz, con un fichero ONNX de apenas 2,3 MB que se ejecuta en CPU sin dependencias pesadas.

La ficha describe la copia alojada por AvaNevis; el modelo pertenece a sus autores originales y no cuenta con aval de AvaNevis.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para detección de actividad vocal (VAD) en formato ONNX; arquitectura interna no detallada en la información disponible |
| Parametros totales | No disponible (tamaño del fichero `silero_vad.onnx`: 2 327 524 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (opera sobre ventanas de audio; el tamaño de ventana no se especifica en la información proporcionada) |
| Tipos de cuantizacion | No disponible; se distribuye un único fichero ONNX |
| Idiomas soportados | No disponible (el VAD es independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | ONNX (`silero_vad.onnx`) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo (capas, tipo de red, mecanismo de atención) ni los datos de entrenamiento empleados por el Silero Team. Se trata de un modelo de detección de actividad vocal que procesa audio y emite una puntuación de probabilidad de voz por trama.

La copia de AvaNevis es byte a byte idéntica al original de `istupakov/silero-vad-onnx` en el commit `b3e3ee3cce4c11ceb63b1a0b229d916069c1ddf6`, correspondiente a la versión 6.2 de Silero VAD. No se han aplicado cambios, reentrenamientos ni ajustes. La integridad se verifica mediante SHA-256: `1a153a22f4509e292a94e67d6f9b85e8deb25b4988682b7e174c65279d8788e3`.

## Capacidades

- Detección de actividad vocal en audio: clasifica tramas de audio como voz o no voz.
- Ejecución en formato ONNX, compatible con runtimes ONNX (ONNX Runtime, `onnx-asr`).
- Funcionamiento en CPU sin GPU, adecuado para entornos de escritorio Windows y Linux.
- Integración como etapa de preprocesado en pipelines de ASR, diarización y asistentes de voz.
- No dispone de generación de texto, razonamiento, código, matemáticas ni visión.
- No soporta tool calling ni capacidades de agente.
- No se documentan capacidades multilingües específicas; el VAD es independiente del idioma.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Segmentación previa a ASR: el modelo identifica los tramos con voz para recortar el audio antes de pasarlo a un sistema de reconocimiento, reduciendo el coste computacional y las transcripciones espurias en silencios.
- Asistentes de voz en escritorio: en aplicaciones Windows y Linux, el VAD detecta cuándo el usuario empieza y termina de hablar, activando la captura de micrófono solo cuando hay voz.
- Diarización y análisis de reuniones: como primera etapa para separar intervenciones de hablantes en grabaciones largas antes de aplicar modelos de diarización.
- Filtrado de ruido en grabaciones: descartar segmentos sin voz en corpus de audio para entrenamiento o evaluación de modelos de habla.
- Detección de presencia en sistemas de atención telefónica: activar la grabación o el procesamiento solo cuando hay actividad vocal en la línea.
- Pipelines de subtitulado automático: alinear y segmentar audio de vídeo para generar subtítulos sincronizados, evitando procesar silencios.
- Integración en `onnx-asr`: usar el VAD como componente de la librería para preprocesar audio antes de la transcripción en aplicaciones de línea de comandos o servidores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; el modelo se ejecuta en CPU.
- GPU recomendadas: no requiere GPU; funciona en cualquier CPU x86 o ARM con ONNX Runtime.
- Cabe en cualquier equipo consumer: el fichero ONNX ocupa 2,3 MB y el consumo de memoria en ejecución es mínimo.
- Opciones de despliegue: ONNX Runtime, `onnx-asr`, y cualquier runtime compatible con ONNX (por ejemplo, integraciones en Python, C++ o .NET).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|
| Silero VAD ONNX (esta copia, v6.2) | VAD | MIT | ONNX | Hugging Face (`avanevis/silero-vad-onnx`) |
| Silero VAD original (`istupakov/silero-vad-onnx`) | VAD | MIT | ONNX | Hugging Face |
| Silero VAD (repositorio oficial `snakers4/silero-vad`) | VAD | MIT | PyTorch / ONNX | GitHub |

La copia de AvaNevis es idéntica al original de `istupakov`; la diferencia es únicamente el alojamiento. No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Es una copia no oficial: el modelo pertenece al Silero Team y a `istupakov`; AvaNevis no lo respalda ni ofrece soporte.
- No se documentan sesgos específicos, pero como clasificador de voz puede comportarse de forma distinta según idioma, acento, calidad de micrófono y ruido de fondo.
- Riesgo de falsos positivos en audio con música o ruido que imite características vocales, y de falsos negativos en voz muy baja o susurrada; no hay métricas publicadas en la información disponible.
- No se especifican limitaciones de contexto ni de idioma; el VAD no depende del idioma, pero tampoco se detallan condiciones de uso.
- Licencia MIT: permite uso comercial con atribución y conservación del aviso de copyright; el texto completo está en `LICENSE`.
- Para versiones nuevas, preguntas o usos distintos, la model card remite al repositorio original.
- Verificar la integridad del fichero con SHA-256 antes de usarlo en producción, ya que se trata de un espejo de terceros.

## Enlaces

- Hugging Face (esta copia): https://huggingface.co/avanevis/silero-vad-onnx
- Copia original de istupakov: https://huggingface.co/istupakov/silero-vad-onnx
- Commit de origen: https://huggingface.co/istupakov/silero-vad-onnx/tree/b3e3ee3cce4c11ceb63b1a0b229d916069c1ddf6
- Repositorio oficial de Silero VAD: https://github.com/snakers4/silero-vad
- Sitio de AvaNevis: https://avanevis.com
