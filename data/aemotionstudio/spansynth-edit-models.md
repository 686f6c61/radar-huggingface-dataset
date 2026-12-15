# AEmotionStudio/spansynth-edit-models

## Resumen

SpanSynth-Edit es un modelo generativo de audio orientado a la síntesis y edición de música a partir de MIDI. Desarrollado originalmente por el equipo de mimbres y redistribuido aquí como espejo por Æmotion Studio, resuelve un problema concreto: generar una grabación de audio fiel a una partitura MIDI, o regenerar únicamente una región de una grabación existente para que coincida con un MIDI editado mientras el audio circundante define el timbre. Está pensado para flujos de producción musical donde se necesita coherencia tímbrica entre regiones editadas y no editadas.

Técnicamente es un modelo de flow matching (velocity model) de 480,8 M de parámetros en fp32, acompañado de un códec de audio escalar (HeartCodec SQ) de 168,1 M de parámetros que actúa como encoder/decoder. Opera a 48 kHz en mono y procesa un recorte de hasta 20,48 segundos por ejecución. El repositorio espejo pesa 2,6 GB y contiene únicamente el layout nativo de pesos (safetensors), sin la copia en formato diffusers.

Su relevancia actual radica en que cubre una tarea poco común —edición localizada de audio condicionada por MIDI con preservación de timbre— y lo hace con pesos abiertos bajo licencia Apache 2.0, lo que facilita su integración en herramientas de DAW y pipelines de generación musical.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow matching (velocity model) + codec de audio escalar (HeartCodec SQ) |
| Parametros totales | 480,8 M (velocity model) + 168,1 M (codec) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio de hasta 20,48 s por ejecución) |
| Tipos de cuantizacion | No disponible (pesos en fp32) |
| Idiomas soportados | No disponible (modelo de audio, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout nativo) |

## Arquitectura y entrenamiento

El modelo principal es un velocity model de flow matching de 480,8 M de parámetros (checkpoint V8, step 127750) que genera o edita audio en el espacio latente definido por el códec. El códec HeartCodec SQ (168,1 M de parámetros) proporciona el encoder y decoder escalares que convierten entre audio PCM a 48 kHz mono y representaciones latentes. La inferencia se realiza sobre recortes de hasta 20,48 segundos.

Los tensores del códec fueron extraídos por los autores de SpanSynth a partir de HeartMuLa/HeartCodec-oss-20260123 (Apache 2.0 en la versión utilizada). El parser de MIDI y la agrupación de instrumentos adaptan código de YourMT3 (Apache 2.0). No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO; la model card únicamente advierte que los datos de entrenamiento conservan sus propias licencias, incluidos los términos CC BY-NC-SA 4.0 de MAESTRO.

## Capacidades

- Síntesis de audio musical a partir de MIDI (midi-to-audio).
- Edición localizada de audio (audio-to-audio): regenera una región de una grabación para que coincida con un MIDI editado, usando el audio circundante como referencia de timbre.
- Preservación de coherencia tímbrica entre la región regenerada y el resto de la grabación.
- Procesamiento de audio a 48 kHz en mono, con recortes de hasta 20,48 s por ejecución.
- Soporte de agrupación de instrumentos y parsing de MIDI heredado de YourMT3.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio de entrada en lenguaje natural ni modo de pensamiento.

## Casos de uso

- Edición de tomas en producción musical: tras corregir notas en un MIDI, el modelo regenera solo el fragmento afectado de la grabación manteniendo el timbre del resto de la pista, evitando rehacer la interpretación completa.
- Generación de maquetas a partir de partituras MIDI: convertir una composición MIDI en una grabación de audio de referencia para preproducción o demos, con control directo sobre las notas.
- Integración en DAW y herramientas de edición: el modelo puede actuar como motor de "render" de regiones MIDI dentro de un flujo de trabajo de estación de audio digital, procesando recortes de hasta 20,48 s.
- Reemplazo de instrumentos manteniendo la interpretación: al editar la asignación de instrumento en el MIDI, el modelo regenera la región con el nuevo timbre condicionado por el audio circundante.
- Corrección de errores de interpretación: si una nota se tocó mal en una grabación, se corrige en el MIDI y se regenera únicamente esa región sin alterar el resto de la pista.
- Prototipado rápido de arreglos: evaluar variaciones de arreglo editando el MIDI y regenerando secciones concretas para comparar resultados sin regrabar.
- Pipeline de generación musical automatizada: uso como componente midi-to-audio en sistemas que producen audio a partir de datos simbólicos, con la ventaja de pesos abiertos y licencia Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en fp32 suman aproximadamente 649 M de parámetros (480,8 M + 168,1 M), lo que equivale a unos 2,6 GB solo en pesos; con activaciones y buffers de audio se estima un consumo en torno a 4-6 GB en fp32, aunque no se dispone de cifras oficiales.
- GPU recomendadas: no disponible en la documentación; por tamaño, cabría en GPUs de gama media con al menos 8 GB de VRAM.
- Compatibilidad con GPU de consumo: previsiblemente sí en tarjetas con 8 GB o más (por ejemplo, RTX 3060/4060 en adelante), aunque no está confirmado oficialmente.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no son aplicables a un modelo de audio); el despliegue se realiza mediante el código de referencia del repositorio upstream.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SpanSynth-Edit | 480,8 M + 168,1 M (codec) | Hasta 20,48 s de audio | MIDI-to-audio y edición audio-to-audio | Apache 2.0 | Hugging Face (upstream y espejo) |
| HeartCodec-oss-20260123 | 168,1 M (codec) | No disponible | Códec de audio | Apache 2.0 | Hugging Face |
| YourMT3 | No disponible | No disponible | Transcripción y parsing MIDI | Apache 2.0 | GitHub |

No se dispone de información sobre otros modelos comparables de edición de audio condicionada por MIDI en la documentación proporcionada.

## Limitaciones y advertencias

- Ventana de audio limitada a 20,48 s por ejecución; grabaciones más largas requieren segmentación.
- Audio en mono a 48 kHz; no se documenta soporte estéreo ni otras frecuencias de muestreo.
- Los datos de entrenamiento conservan sus propias licencias, incluidos los términos CC BY-NC-SA 4.0 de MAESTRO; la licencia Apache 2.0 de código y pesos no sustituye esas condiciones, lo que puede restringir usos comerciales derivados del entrenamiento.
- Riesgo de artefactos o alucinaciones de audio en regiones editadas, especialmente con MIDIs muy alejados de la distribución de entrenamiento; no se documentan evaluaciones al respecto.
- No se dispone de información sobre sesgos del modelo ni sobre su comportamiento con instrumentos o géneros poco representados.
- El espejo no está afiliado a los autores originales de SpanSynth; para soporte, paper y evaluación debe acudirse al repositorio upstream.
- No se incluye la copia en formato diffusers ni `pipeline.py` en este espejo, por lo que la integración debe hacerse con el layout nativo y el código de referencia.

## Enlaces

- Repositorio en Hugging Face (espejo): https://huggingface.co/AEmotionStudio/spansynth-edit-models
- Repositorio upstream: https://huggingface.co/mimbres/spansynth-edit
- Código de referencia: https://github.com/mimbres/spansynth-edit
- Códec base HeartCodec: https://huggingface.co/HeartMuLa/HeartCodec-oss-20260123
- YourMT3 (parser MIDI): https://github.com/mimbres/YourMT3
- Dataset MAESTRO y su licencia: https://magenta.tensorflow.org/datasets/maestro#license
- Paper (arXiv 2609.25546): no se proporciona URL directa en la información disponible.
