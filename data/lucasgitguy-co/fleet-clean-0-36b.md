# Lucasgitguy-co/Fleet-Clean-0.36B

## Resumen

Fleet-Clean-0.36B es un sistema de limpieza de transcripciones de voz desarrollado por Lucasgitguy-co, empaquetado como un único repositorio de Hugging Face. No es un modelo de reconocimiento de voz en sentido estricto: combina dos modelos abiertos que suman 363 millones de parámetros. El primero, Fleet-2 (56M, arquitectura Cactus Whistle), transcribe el audio; el segundo es un etiquetador de palabras (307M) construido sobre el encoder de convaiinnovations/laya-multilingual (mmBERT) con una cabeza nueva que decide, para cada palabra, si se conserva o se elimina, qué signo de puntuación la sigue y si cambia la mayúscula inicial.

El problema que resuelve es la limpieza de habla disfluente: muletillas, marcadores discursivos, repeticiones y falsos arranques que aparecen en transcripciones automáticas. La innovación clave es que el etiquetador nunca genera palabras propias, solo borra o repuntúa las de Fleet-2, lo que elimina por diseño el riesgo de que invente contenido o responda a lo dictado. Soporta ocho idiomas (inglés, alemán, francés, español, italiano, neerlandés, polaco y coreano) con licencia Apache 2.0.

Es relevante porque aborda un paso intermedio habitualmente descuidado en pipelines de ASR: convertir una transcripción literal en texto limpio y publicable sin recurrir a un LLM generativo, con menor coste computacional y comportamiento determinista en cuanto a contenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de dos modelos: Fleet-2 (Cactus Whistle, ASR) + etiquetador token-classification sobre encoder mmBERT de laya-multilingual |
| Parametros totales | 363M (56M Fleet-2 + 307M etiquetador) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 512 tokens en el etiquetador; clips de audio de hasta 30 s por llamada |
| Tipos de cuantizacion | No disponible (existe version GGUF en Fleet-Clean-0.36B-GGUF) |
| Idiomas soportados | en, de, fr, es, it, nl, pl, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 1.3 GB); version GGUF disponible por separado |

## Arquitectura y entrenamiento

El sistema encadena dos componentes. Fleet-2 es un modelo ASR de 56M parámetros basado en el motor nativo Cactus (Whistle) que transcribe audio de 16 kHz y detecta el idioma automáticamente. Su salida alimenta a un etiquetador de 307M parámetros que reutiliza el encoder de laya-multilingual (mmBERT) y añade una cabeza de clasificación por token con tres decisiones: mantener o eliminar la palabra, asignar signo de puntuación (ninguno, coma, punto, interrogación, exclamación) y cambiar la capitalización de la primera letra.

Los datos de entrenamiento se generaron transcribiendo con Fleet-2 varios corpus: DisfluencySpeech (train/validación/test), VoxPopuli de validación en siete idiomas, Zeroth-Korean y FLEURS coreano, excluyendo las filas que Fleet-2 ya había visto en su entrenamiento. Las etiquetas de eliminación en inglés se obtuvieron alineando cada palabra de Fleet-2 con la transcripción literal de DisfluencySpeech y mapeándola a su versión limpia; la puntuación y las mayúsculas provienen de la referencia humana cuando la palabra coincide. Zeroth carece de puntuación, por lo que sus filas solo enseñan eliminación. El umbral de borrado (0,5) se calibró en validación para preservar el habla fluida.

## Capacidades

- Transcripción de voz a texto con detección automática de idioma en ocho idiomas.
- Eliminación de disfluencias: muletillas, marcadores discursivos, repeticiones, falsos arranques y autocorrecciones.
- Repuntuación y corrección de mayúsculas por palabra.
- Etiquetado por palabra exportable en JSON (transcripción cruda, limpia y etiquetas individuales).
- Modo `--punct full` para repuntuar también palabras alejadas de las eliminaciones.
- Umbral de borrado configurable (`--threshold`).
- No genera texto nuevo: solo elimina o modifica palabras existentes de la transcripción.
- No dispone de tool calling, capacidad de agentes ni razonamiento multi-paso.

## Casos de uso

- Limpieza de actas de reuniones: se transcribe el audio con Fleet-2 y el etiquetador elimina repeticiones y muletillas antes de publicar el acta, manteniendo la fidelidad al contenido dictado.
- Subtitulado y transcripción de entrevistas: convierte habla coloquial en texto legible con puntuación correcta, útil para medios y podcasts.
- Pipelines de atención al cliente: transcripción de llamadas con habla natural donde las muletillas degradan la lectura posterior; el umbral ajustable permite priorizar precisión en habla fluida.
- Preprocesado para sistemas downstream: alimentar bases de datos o motores de búsqueda con texto limpio reduce ruido y mejora la recuperación.
- Transcripción de notas de voz en aplicaciones móviles: el tamaño de 363M parámetros y la existencia de GGUF facilitan despliegue local en dispositivos.
- Investigación en ASR multilingüe: corpus de etiquetas por palabra (fleet-clean-tags) para entrenar o evaluar otros limpiadores de disfluencias.
- Procesado de habla disfluente en inglés clínico o de accesibilidad: el modelo está evaluado en DisfluencySpeech, con reducción de WER del 18,8% al 14,6%.

## Benchmarks y rendimiento

Evaluación en habla disfluente real en inglés (DisfluencySpeech, 250 clips, comparando con la transcripción limpia `transcript_c`, puntuación ignorada):

| Metrica | Fleet-2 solo | Fleet-Clean |
|---|---:|---:|
| WER frente a `transcript_c` | 18,8% | 14,6% |
| F1 de puntuación frente a `transcript_c` | 0,6700 | 0,6695 |

Habla fluida (FLEURS test, 100 clips por idioma):

| Idioma | Palabras eliminadas | WER antes | WER despues |
|---|---:|---:|---:|
| Ingles | 0,47% | 14,5% | 14,3% |
| Aleman | 0,05% | 22,0% | 22,0% |
| Frances | 0,04% | 24,9% | 25,0% |
| Espanol | 0,05% | 11,9% | 11,9% |
| Italiano | 0,06% | 16,7% | 16,7% |
| Neerlandes | 0,19% | 30,1% | 30,0% |
| Polaco | 0,29% | 41,6% | 41,6% |
| Coreano | 0,27% | 42,8% (CER) | 42,9% (CER) |

Disfluencias sinteticas (filas de test de etiquetas retenidas):

| Idioma | Delete F1 | Precision | Recall |
|---|---:|---:|---:|
| Ingles | 0,981 | 0,967 | 0,996 |
| Aleman | 0,984 | 0,968 | 1,000 |
| Frances | 0,970 | 0,946 | 0,995 |
| Espanol | 0,971 | 0,978 | 0,964 |
| Italiano | 0,969 | 0,959 | 0,979 |
| Neerlandes | 0,952 | 0,920 | 0,986 |
| Polaco | 0,990 | 0,980 | 1,000 |
| Coreano | 0,979 | 0,975 | 0,984 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 363M parámetros totales, el modelo en fp16 ocupa aproximadamente 0,7 GB de pesos, y en cuantización de 4 bits alrededor de 0,2 GB (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible. Por tamaño, es viable en GPUs consumer de gama media y baja (por ejemplo, RTX 3060 o superiores) y en CPU.
- Cabe en GPU consumer: sí, por el tamaño reducido del modelo.
- Opciones de despliegue: el autor documenta `cactus-compute`, `torch`, `transformers>=5` y `safetensors`; existe una version GGUF para motores compatibles con llama.cpp.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos de limpieza de disfluencias en la informacion disponible. Como referencia de la categoria, se compara con el propio componente ASR y con el encoder base:

| Modelo | Parametros | Contexto | Tarea | Licencia |
|---|---|---|---|---|
| Fleet-Clean-0.36B | 363M | 512 tokens / clips de 30 s | ASR + limpieza de disfluencias | Apache 2.0 |
| Fleet-2 | 56M | clips de 30 s | ASR multilingue | no disponible |
| convaiinnovations/laya-multilingual | no disponible | no disponible | encoder multilingue (base del etiquetador) | no disponible |

## Limitaciones y advertencias

- El habla disfluente real solo se ha evaluado en inglés; los otros siete idiomas se entrenaron y probaron con disfluencias sintéticas, por lo que sus métricas no reflejan conversacion real.
- Fleet-2 ya omite la mayoria de "uh/um" por su entrenamiento con transcripciones de Whisper; lo que queda por limpiar son sobre todo "you know", "I mean", "like", repeticiones y reinicios.
- Los errores de reconocimiento persisten: el etiquetador solo puede borrar o repuntuar palabras, no corregir una palabra mal oida.
- Los clips deben ser de hasta 30 s por llamada; el etiquetador lee hasta 512 tokens y deja sin cambios lo que exceda ese limite.
- El F1 de puntuacion no mejora respecto a Fleet-2 solo (0,6695 frente a 0,6700).
- El umbral de borrado de 0,5 esta calibrado para habla fluida; un umbral mas agresivo puede eliminar palabras validas en conversacion.
- No se han publicado datos sobre sesgos, y el modelo no tiene capacidad de generar contenido, lo que limita su uso a tareas de limpieza.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base laya-multilingual tiene licencia no disponible en la informacion proporcionada, lo que conviene verificar antes de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/Fleet-Clean-0.36B
- Version GGUF: https://huggingface.co/Lucasgitguy-co/Fleet-Clean-0.36B-GGUF
- Modelo base Fleet-2: https://huggingface.co/Lucasgitguy-co/Fleet-2
- Modelo base laya-multilingual: https://huggingface.co/convaiinnovations/laya-multilingual
- Dataset de etiquetas: https://huggingface.co/datasets/Lucasgitguy-co/fleet-clean-tags
- Coleccion de reconocimiento de voz: https://huggingface.co/collections/Lucasgitguy-co/speech-recognition-6aef2dcbe0ea208136b0ddc9
- Datasets de entrenamiento citados: amaai-lab/DisfluencySpeech, facebook/voxpopuli, Bingsu/zeroth-korean, google/fleurs
