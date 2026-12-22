# cstr/Haas-ja-v1.5-GGUF

## Resumen

Haas-ja-v1.5-GGUF es la conversión a formato GGUF del modelo de reconocimiento automático del habla (ASR) Haas-ja-v1.5, desarrollado originalmente por Third Intelligence y convertido por el usuario cstr para su uso con el runtime CrispASR. Se trata de un modelo especializado en transcripción de audio en japonés, basado en una arquitectura FastConformer con decodificador TDT (Token-and-Duration Transducer) y aproximadamente 616 millones de parámetros.

El modelo resuelve la transcripción offline de audio en japonés con dos estilos de salida: modo "verbatim" (conserva muletillas y reinicios) y modo "intended" (texto depurado). Su relevancia radica en que ofrece una alternativa ligera y cuantizada (desde 386 MB en Q4_K) para transcripción en japonés, ejecutable en hardware modesto mediante el backend `haas` de CrispASR.

La ficha se centra en la versión GGUF distribuida por cstr, que cuantiza el modelo base `third-intelligence/Haas-ja-v1.5` (revisión `47249ad0723ee1c8863f5c992325f7e83c69c6d0`) bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con decodificador TDT (Token-and-Duration Transducer) |
| Parametros totales | 615.896.736 (~616 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; decodificación offline con chunking de audio largo) |
| Tipos de cuantizacion | F16, Q8_0, Q4_K |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (ficheros: `haas-ja-v1.5-f16.gguf`, `haas-ja-v1.5-q8_0.gguf`, `haas-ja-v1.5-q4_k.gguf`) |

## Arquitectura y entrenamiento

El modelo base es un sistema ASR de tipo FastConformer (variante de Conformer optimizada para velocidad) con decodificador TDT, una arquitectura transducer que predice simultáneamente tokens y su duración. La model card de la conversión GGUF menciona 24 bloques de encoder, una red de predicción con vector de modo y un módulo de joint, lo que confirma la estructura transducer. El modelo original se distribuye en formato NeMo (`Haas-ja-v1.5.nemo`).

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO. La model card de la conversión indica que la validación se realizó contra el modelo original ejecutado en fp32 mediante el código Haas-ASR de Third Intelligence, comparando etapa por etapa (mel, 24 bloques de encoder, paso inicial de la red de predicción con vector de modo y joint). Los ficheros F16 y Q8_0 producen ids de tokens greedy idénticos al original; Q4_K difiere únicamente en puntuación (CER estricto 0,0196; CER insensible a puntuación 0,0000) sobre un único clip de 14 s.

## Capacidades

- Reconocimiento automático del habla en japonés (transcripción de audio a texto).
- Dos modos de salida: `verbatim` (por defecto, conserva muletillas y reinicios) e `intended` (texto depurado), seleccionables mediante la variable de entorno `CRISPASR_HAAS_MODE`.
- Decodificación offline con contexto completo y chunking automático para audio largo.
- Inferencia sin condicionamiento de hablante (el modo "focus", que usa huella de voz ReDimNet2-B6 más FiLM en el bloque 0 del encoder, no está incluido en estos ficheros).
- No implementa streaming (el modo "unified" con búfer del modelo original no está soportado en CrispASR).
- No es un modelo de texto generativo: no soporta tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Transcripción de reuniones y entrevistas en japonés: el modelo procesa audio offline con contexto completo y chunking para grabaciones largas, produciendo transcripciones en modo `intended` sin muletillas.
- Subtitulado de vídeo y podcasts en japonés: la cuantización Q8_0 (656 MB) permite generar transcripciones en máquinas sin GPU dedicada mediante CrispASR.
- Archivado y búsqueda de contenido audiovisual: transcripción por lotes de grabaciones japonesas para indexar y hacer recuperable el contenido textual.
- Análisis de llamadas de atención al cliente: el modo `verbatim` conserva reinicios y muletillas, útil para estudios de habla espontánea; el modo `intended` sirve para extraer el contenido semántico.
- Investigación lingüística sobre japonés hablado: la comparación entre modos `verbatim` e `intended` permite estudiar fenómenos de disfluencia.
- Integración en pipelines de datos de voz: al ser GGUF y Apache-2.0, puede desplegarse en entornos de procesamiento batch con requisitos de memoria reducidos (386 MB en Q4_K).
- Transcripción en dispositivos con recursos limitados: el tamaño Q4_K (386 MB) facilita ejecución en CPU o GPUs de gama baja.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única validación documentada es una comprobación de paridad de un solo clip de 14 s (`reazon_baseball_14s`) frente al modelo original en fp32, con los resultados de CER descritos en la sección de arquitectura. La propia model card advierte que esta comprobación no constituye un benchmark de precisión.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por tamaño de fichero, F16 requiere aproximadamente 1,2 GB de memoria para los pesos, Q8_0 unos 656 MB y Q4_K unos 386 MB, más overhead de activaciones y audio.
- GPU recomendadas: no especificadas en la información disponible; el modelo es lo bastante pequeño para ejecutarse en GPUs consumer de gama media o baja.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con 2 GB o más de VRAM en cuantización Q4_K o Q8_0.
- Opciones de despliegue: CrispASR con backend `haas` (`crispasr --backend haas -m <fichero>.gguf -f audio.wav`). Los GGUF de Third Intelligence (`third-intelligence/Haas-ja-v1.5-GGUF`) usan otro layout de tensores y runtime (`haas-gguf`), por lo que no son intercambiables con estos ficheros.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de benchmarks ni de especificaciones de modelos comparables (por ejemplo, otros ASR en japonés como Whisper o modelos NeMo). La comparativa se limita a las variantes del propio modelo:

| Variante | Tamano | Precisión | Paridad con original |
|---|---|---|---|
| `haas-ja-v1.5-f16.gguf` | 1233 MB | F16 | Idéntica en el clip de validación |
| `haas-ja-v1.5-q8_0.gguf` | 656 MB | Q8_0 | Idéntica en el clip de validación |
| `haas-ja-v1.5-q4_k.gguf` | 386 MB | Q4_K | Diferencia solo en puntuación (CER estricto 0,0196) |

## Limitaciones y advertencias

- Solo soporta japonés; no es multilingüe.
- No incluye el modo "focus" (condicionamiento por hablante con ReDimNet2-B6 y FiLM), por lo que la transcripción se ejecuta sin condicionar al hablante.
- No implementa streaming; la decodificación es offline con contexto completo y chunking.
- Los ficheros GGUF de cstr no cargan en el runtime `haas-gguf` de Third Intelligence, y los GGUF de Third Intelligence no cargan en CrispASR; hay que elegir el runtime correspondiente.
- La validación documentada se basa en un único clip de 14 s; no hay evaluación de precisión a escala publicada en la información disponible.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada.
- Licencia Apache-2.0: permite uso comercial con atribución y cumplimiento de las condiciones de la licencia.
- Para audio largo, depende del chunking de CrispASR; no se documentan límites máximos de duración.

## Enlaces

- Repositorio Hugging Face (esta conversión): https://huggingface.co/cstr/Haas-ja-v1.5-GGUF
- Modelo base: https://huggingface.co/third-intelligence/Haas-ja-v1.5
- GGUF oficiales de Third Intelligence: https://huggingface.co/third-intelligence/Haas-ja-v1.5-GGUF
- Runtime CrispASR: https://github.com/CrispStrobe/CrispASR
- Código Haas-ASR de Third Intelligence: https://github.com/third-intelligence/Haas-ASR
- Organización Third Intelligence en Hugging Face: https://huggingface.co/third-intelligence
