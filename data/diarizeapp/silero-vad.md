# diarizeapp/silero-vad

## Resumen

Este repositorio contiene una conversión de los pesos del detector de actividad de voz (VAD) Silero VAD v6.3 a un formato propietario denominado `SLVAD001`, empaquetado en un único fichero `silero_vad.vadw` de tipo "zero-ONNX". El objetivo es permitir la ejecución del modelo en CPU con instrucciones SIMD desde Rust puro, sin depender del runtime de ONNX ni de librerías nativas externas. Lo publica el usuario `diarizeapp`, presumiblemente como artefacto de soporte para una herramienta de diarización de hablantes.

No se trata de un modelo de lenguaje ni de un modelo generativo: es un clasificador binario de tramas de audio (voz / no voz) que opera sobre ventanas de 16 kHz y 8 kHz incluidas ambas en el mismo paquete de pesos. La relevancia es de nicho: resulta útil para proyectos en Rust que necesiten segmentación de voz en tiempo real con dependencias mínimas, pero no aporta ninguna innovación algorítmica respecto al Silero VAD original.

La información disponible es muy limitada: el repositorio no tiene descargas ni interacciones, el tamaño es de 0,0 GB (posiblemente por metadatos incompletos) y la model card se reduce a la licencia, las etiquetas y el hash SHA-256 del fichero de pesos. Todo lo que no figure en esa información se marca como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal recurrente ligera para clasificación de voz (arquitectura exacta del Silero VAD original, no detallada en la model card); empaquetado `SLVAD001` "zero-ONNX" |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; procesa ventanas de audio a 16 kHz y 8 kHz (tamaño de ventana no especificado) |
| Tipos de cuantizacion | no disponible (formato de pesos propietario `SLVAD001`) |
| Idiomas soportados | no disponible (el VAD es independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | `.vadw` (formato binario propietario `SLVAD001`), fichero `silero_vad.vadw` con SHA-256 `22cef17340377017049e08649f7f021c76972bd8acfc849ca9fa341b90140815` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna ni el proceso de entrenamiento. Por las etiquetas y el nombre, se trata de una reimplementación de los pesos de Silero VAD v6.3, un detector de actividad de voz de dominio público ampliamente usado, convertidos a un formato binario propio (`SLVAD001`) que elimina la dependencia de ONNX. El paquete incluye simultáneamente las ramas de 16 kHz y 8 kHz.

La innovación declarada es el empaquetado "zero-ONNX" y la orientación a ejecución en CPU con SIMD desde Rust puro. No se indica el número de tokens de audio usados en el entrenamiento original, la composición del dataset, ni si hubo ajuste fino adicional. Tampoco se documenta el esquema de conversión ni la equivalencia numérica con los pesos originales de Silero.

## Capacidades

- Detección de actividad de voz (clasificación binaria voz / no voz) sobre flujo de audio.
- Soporte de dos frecuencias de muestreo en un único paquete de pesos: 16 kHz y 8 kHz.
- Ejecución en CPU con instrucciones SIMD, sin runtime de ONNX ni dependencias nativas.
- Integración prevista en herramientas de diarización de hablantes (etiqueta `diarize`).
- No soporta generación de texto, razonamiento, código, matemáticas, visión ni tool calling.
- No dispone de modo de razonamiento ni capacidades multilingües en el sentido de un LLM.
- No se documenta soporte de streaming por bloques ni latencia de decisión.

## Casos de uso

- Segmentación de voz en pipelines de diarización: el modelo actúa como etapa previa que separa tramas con voz de silencio o ruido antes de ejecutar el clustering de hablantes, reduciendo el cómputo en las etapas posteriores.
- Detección de turnos en transcripción en tiempo real: al ejecutarse en CPU con SIMD y sin ONNX, puede integrarse en un servicio Rust que consuma audio de un micrófono y marque los intervalos de habla con dependencias mínimas.
- Filtrado de silencios en grabaciones de reuniones: permite recortar automáticamente los tramos sin voz antes de enviar el audio a un modelo de reconocimiento del habla, ahorrando ancho de banda y coste de inferencia.
- Puerta de activación en asistentes por voz embebidos: el VAD decide cuándo hay habla para despertar al reconocedor, reduciendo consumo en dispositivos con CPU limitada.
- Procesamiento de audio telefónico a 8 kHz: la rama de 8 kHz permite usarlo directamente sobre streams de telefonía sin remuestreo previo.
- Herramientas de anotación de corpus de audio: marcado automático de regiones con voz para revisión manual posterior en proyectos de investigación.
- Preprocesado en sistemas de cancelación de ruido o mejora de voz: la máscara de actividad de voz sirve para condicionar el procesado solo en tramas activas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo está diseñado para ejecución en CPU.
- GPU recomendadas: no aplica; no se documenta soporte de GPU.
- Cabe en cualquier CPU moderna; el consumo de memoria del fichero de pesos no se especifica (el tamaño del repo figura como 0,0 GB, probablemente por metadatos incompletos).
- Opciones de despliegue: ejecución mediante el runtime Rust propio del formato `SLVAD001`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un VAD).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Frecuencias | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| diarizeapp/silero-vad (este repo) | VAD | 16 kHz y 8 kHz | `.vadw` propietario | MIT | Hugging Face, 0 descargas |
| Silero VAD original (snakers4) | VAD | 8 kHz y 16 kHz | ONNX, JIT | MIT | Ampliamente usado, muy extendido |
| WebRTC VAD | VAD | 8, 16, 32, 48 kHz | C nativo | BSD | Integrado en WebRTC |
| pyannote/segmentation | Segmentación de voz | 16 kHz | PyTorch | MIT (con condiciones) | Hugging Face |

La comparativa se limita a alternativas de la misma tarea, ya que no hay datos de rendimiento publicados para este paquete. El Silero VAD original es la referencia directa; este repositorio solo cambia el formato de empaquetado y el runtime de ejecución.

## Limitaciones y advertencias

- No hay datos de benchmarks ni verificación publicada de que los pesos convertidos reproduzcan el comportamiento del Silero VAD original.
- El formato `SLVAD001` es propietario y específico de este proyecto; no es portable a otros runtimes sin herramientas de conversión.
- El repositorio no tiene descargas ni interacciones, lo que dificulta evaluar su madurez o mantenimiento.
- La model card no documenta sesgos, tasa de error, robustez frente a ruido ni comportamiento en idiomas concretos.
- Al ser un VAD, puede producir falsos positivos en presencia de música o ruido no estacionario y falsos negativos en voz muy baja; no se cuantifica en la información disponible.
- Aunque la licencia es MIT, conviene verificar la procedencia y licencia de los pesos originales de Silero VAD antes de un uso comercial.
- No se documenta el tamaño real del fichero de pesos, por lo que no se puede estimar el consumo de memoria en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/diarizeapp/silero-vad
- Silero VAD original (referencia, no enlazado en la información proporcionada): https://github.com/snakers4/silero-vad
