# istupakov/silero-vad-onnx

## Resumen

Silero VAD ONNX es una exportación al formato ONNX del detector de actividad de voz (VAD, voice activity detection) Silero VAD, mantenida por el desarrollador istupakov para su uso dentro del ecosistema de la librería onnx-asr. No es un modelo de lenguaje ni un sistema de reconocimiento de voz: es un clasificador binario que identifica, en una señal de audio, qué intervalos contienen voz humana y cuáles corresponden a silencio, ruido o música. La versión publicada en la rama principal es la 6.3, mientras que la 6.2 sigue accesible mediante la etiqueta `v6.2`.

El modelo resuelve un problema previo y complementario a la transcripción: segmentar audio largo en fragmentos con habla antes de pasarlos a un sistema ASR. Esto reduce cómputo, evita alucinaciones del ASR en tramos sin voz y mejora el alineamiento temporal de las transcripciones. Su empaquetado como ONNX permite ejecutarlo en CPU, CUDA, TensorRT, WebGPU o MLX sin depender del framework original de PyTorch.

La relevancia actual del artefacto es fundamentalmente práctica: ofrece una distribución lista para producción, con licencia MIT, integrada de forma nativa en onnx-asr mediante `load_vad("silero-vad")`, lo que simplifica la construcción de pipelines de transcripción con detección de voz. El repositorio es muy ligero (0,0 GB reportados) y acumula más de 26.000 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal ligera de detección de voz exportada a ONNX (arquitectura interna del Silero VAD original no detallada en la información disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica; procesa ventanas de audio (tamaño de ventana no detallado en la información disponible) |
| Tipos de cuantizacion | no disponible (el repositorio se distribuye en ONNX; variantes de exportación no detalladas) |
| Idiomas soportados | no disponible (la detección de voz es en principio independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo más allá de que se trata de una exportación ONNX del Silero VAD original (versión 6.3 en la rama principal). Silero VAD es conocido en el ecosistema como un detector de voz extremadamente ligero, pensado para ejecutarse en tiempo real incluso en CPU, pero la model card no especifica capas, número de parámetros, tamaño de ventana de análisis ni estrategia de agregación temporal.

Tampoco se documentan en la información proporcionada los datos de entrenamiento (horas de audio, composición del dataset, idiomas de origen) ni si hubo ajuste fino o destilación durante la exportación. La innovación principal del artefacto no es algorítmica sino de empaquetado: la conversión a ONNX permite desplegar el detector con onnx-asr y acelerar la inferencia mediante backends como CUDA, TensorRT, WebGPU o MLX, según el modelo y la variante de exportación.

## Capacidades

- Detección de actividad de voz: identifica intervalos con habla en archivos de audio y devuelve marcas de inicio y fin en segundos.
- Segmentación de audio largo: permite dividir grabaciones extensas en fragmentos con voz para su posterior transcripción.
- Integración con ASR: se combina con modelos de reconocimiento mediante `model.with_vad(vad).recognize(...)` en onnx-asr.
- Ejecución multiplataforma: al estar en ONNX, puede ejecutarse en CPU, CUDA, TensorRT, WebGPU y MLX (la disponibilidad depende del modelo y la variante de exportación).
- Procesamiento en tiempo real: por la naturaleza ligera del detector, es apto para flujos de audio en directo (latencia concreta no disponible).
- Independencia del idioma: no se documentan restricciones idiomáticas para la detección de voz.
- No soporta generación de texto, tool calling, agentes ni visión; no es un modelo de lenguaje.

## Casos de uso

- Preprocesado de transcripciones ASR: se ejecuta el VAD sobre un WAV largo y se pasan solo los segmentos con voz al modelo de reconocimiento, reduciendo cómputo y evitando transcripciones espurias en silencios.
- Transcripción de reuniones y entrevistas: la segmentación por voz facilita la división en turnos y el alineamiento temporal de cada intervención en la salida final.
- Filtrado de audio en pipelines de datos: en la construcción de corpus de voz, el VAD descarta grabaciones o tramos sin habla antes de etiquetar o entrenar modelos.
- Detección de silencio en sistemas de atención al cliente: permite identificar cuándo el usuario ha dejado de hablar para activar la respuesta del sistema o cerrar el turno.
- Procesamiento de llamadas y centros de contacto: combinado con ASR en onnx-asr, permite transcribir conversaciones largas y obtener marcas temporales por segmento.
- Aplicaciones de voz en el navegador o en dispositivos: gracias a la exportación ONNX y a backends como WebGPU o MLX, puede integrarse en clientes ligeros para activar la captura solo cuando hay voz.
- Moderación y análisis de contenido audiovisual: localizar tramos con voz para su revisión o subtitulado selectivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamaño del repositorio (0,0 GB) y la naturaleza del detector, el consumo de memoria es muy reducido, pero no se aportan cifras.
- GPU recomendadas: no se especifican; la model card menciona aceleración mediante CUDA, TensorRT, WebGPU y MLX, sin lista de GPU concretas.
- Compatibilidad con GPU de consumo: previsiblemente sí por el reducido tamaño del modelo, aunque no se confirma en la información disponible.
- Opciones de despliegue: onnx-asr (con extra `[cpu,hub]` o variantes de aceleración), y en general cualquier runtime compatible con ONNX.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|
| Silero VAD ONNX (istupakov) | ONNX | MIT | Detección de voz, integración con onnx-asr | Hugging Face |
| Silero VAD original (snakers4) | PyTorch | MIT | Detección de voz de referencia | GitHub |
| WebRTC VAD | C/C++ | BSD | Detección de voz clásica basada en energía/espectral | Librería WebRTC |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no responde preguntas; su única función es clasificar tramos de audio con o sin voz.
- Umbrales y sensibilidad: la información disponible no documenta parámetros de configuración ni su comportamiento ante ruido, música o voces superpuestas.
- Idiomas: no se especifican restricciones, pero el rendimiento en idiomas o acentos poco representados en el entrenamiento original no está documentado.
- Alucinación: no aplica en el sentido habitual; el riesgo es clasificar erróneamente un tramo (falsos positivos o negativos), lo que afectaría a la transcripción posterior.
- Licencia MIT: permite uso comercial y modificación, pero conviene conservar el aviso de copyright correspondiente.
- Dependencia de onnx-asr: la integración documentada presupone el uso de esa librería; otros consumidores deben gestionar directamente el grafo ONNX.
- Fechas del repositorio: la información indica fechas de creación y actualización futuras (2026), lo que conviene verificar en la página del modelo antes de fijar una versión en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/istupakov/silero-vad-onnx
- Versión 6.2 (etiqueta): https://huggingface.co/istupakov/silero-vad-onnx/tree/v6.2
- Repositorio onnx-asr: https://github.com/istupakov/onnx-asr
- Documentación de onnx-asr: https://istupakov.github.io/onnx-asr/
- Guía de uso: https://istupakov.github.io/onnx-asr/usage/
- Opciones de VAD: https://istupakov.github.io/onnx-asr/usage/#vad-voice-activity-detection
- Aceleración por hardware: https://istupakov.github.io/onnx-asr/installation/#hardware-acceleration
- Silero VAD original: https://github.com/snakers4/silero-vad
