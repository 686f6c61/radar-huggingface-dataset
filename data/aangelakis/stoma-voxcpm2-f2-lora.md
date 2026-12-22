# aangelakis/STOMA-VoxCPM2-F2-LoRA

## Resumen

STOMA-VoxCPM2-F2-LoRA es un adaptador LoRA publicado por el usuario aangelakis que especializa el modelo de síntesis de voz VoxCPM2 (de openbmb) en la voz de una hablante concreta, identificada como F2, procedente del corpus de voz en griego STOMA. No es un modelo independiente: contiene únicamente los pesos del adaptador y requiere cargar el modelo base VoxCPM2 para funcionar.

El adaptador se entrena sobre 681 clips de audio en griego de lectura (aproximadamente 1,06 horas) de una única hablante, con clips de entre 3 y 30 segundos, remuestreados a 16 kHz para el codificador AudioVAE del modelo base, que genera salida a 48 kHz. La arquitectura subyacente combina un modelo de lenguaje y un transformer de difusión (DiT), y el LoRA se aplica a ambos componentes (`enable_lm: true`, `enable_dit: true`) con rango 8 y alpha 16.

Su relevancia es acotada pero clara: demuestra que es posible adaptar un TTS multilingüe de código abierto a una voz griega concreta con recursos muy limitados (un solo GPU de 12 GB) y publicar el resultado con licencia Apache-2.0. El checkpoint liberado corresponde al paso 1500 de un entrenamiento planificado de 2000 pasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre VoxCPM2 (modelo de lenguaje + transformer de difusion, AudioVAE) |
| Parametros totales | no disponible (solo pesos del adaptador; el repo ocupa 0.0 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | griego (el) |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (compatible con la libreria `voxcpm` y `huggingface_hub`) |

## Arquitectura y entrenamiento

El adaptador se construye sobre VoxCPM2, un sistema de síntesis de voz que integra un modelo de lenguaje, un transformer de difusión y un codificador/decodificador de audio (AudioVAE). El LoRA se aplica con rango 8, alpha 16 y dropout 0.0, activando las capas del modelo de lenguaje y del DiT pero no las de proyección (`enable_proj: false`).

El entrenamiento utilizó la hablante F2 del corpus STOMA: 681 clips de voz leída en griego, con duraciones de 3 a 30 segundos, un total aproximado de 1,06 horas. El audio se remuestreó a 16 kHz para el codificador AudioVAE, mientras que la salida del modelo se mantiene a 48 kHz. Hiperparámetros: tasa de aprendizaje 1e-4, weight decay 0.01, warm-up de 100 pasos y `max_batch_tokens: 4096`, todo ello en una única RTX 4070 Ti de 12 GB. El preprocesado de texto normalizó espacios y mapeó letras latinas visualmente similares a caracteres griegos (por ejemplo «H» u «O») a sus equivalentes griegos, dejando intactos extranjerismos y siglas reales. La validación empleó sesiones de grabación completas reservadas (aproximadamente el 5 % de los grupos de sesión), de modo que ninguna frase de validación comparte sesión con el entrenamiento.

## Capacidades

- Síntesis de voz en griego con la voz de la hablante F2 del corpus STOMA.
- Generación de audio a 48 kHz (la calidad y el ancho de banda los determina principalmente el decodificador de VoxCPM2).
- Carga y descarga del adaptador en tiempo de ejecución mediante `model.load_lora(...)`, `model.unload_lora()` y `model.set_lora_enabled(False)`.
- Entrada de texto en griego con números escritos en palabras y caracteres griegos correctos (no homoglifos latinos).
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada; es un modelo exclusivamente text-to-speech.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Audiolibros y narración en griego: el adaptador genera voz femenina consistente para textos largos en griego, útil para convertir artículos o libros en audio con una voz estable.
- Locuciones para contenidos educativos: el modelo permite producir explicaciones en griego para cursos, pódcast o vídeos formativos con una voz concreta y reproducible.
- Accesibilidad y lectura de pantalla en griego: integrado en aplicaciones que leen textos en griego para personas con discapacidad visual, aprovechando la salida a 48 kHz.
- Prototipado de asistentes de voz en griego: permite evaluar interfaces conversacionales en griego con una voz realista antes de invertir en un TTS comercial.
- Investigación en síntesis de voz de bajos recursos: sirve como referencia reproducible de adaptación LoRA de un TTS multilingüe a un idioma y una hablante concreta con un solo GPU de 12 GB.
- Generación de material de evaluación y datasets sintéticos: el adaptador puede producir audio etiquetado como sintético para entrenar o validar sistemas de reconocimiento de voz en griego.
- Doblaje y locución de bajo presupuesto: para proyectos en griego que necesitan una voz femenina consistente sin contratar grabaciones, siempre etiquetando el audio como generado por IA.

## Benchmarks y rendimiento

Evaluación de inteligibilidad sobre 40 frases de validación reservadas de la hablante F2, transcritas con `openai/whisper-large-v3-turbo` sin ajuste fino y puntuadas con CER y WER tras pasar a minúsculas y eliminar acentos y puntuación.

| Sistema | CER | WER |
|---|---|---|
| Grabaciones reales (suelo del evaluador) | 2,85 % | 8,94 % |
| Modelo base VoxCPM2 | 3,19 % | 12,20 % |
| Este adaptador (paso 1500) | 1,91 % | 7,86 % |

La muestra es pequeña (40 frases), por lo que diferencias de unas décimas de punto están dentro del ruido. Que el adaptador puntúe por debajo de las grabaciones reales indica que el transcriptor no cometió más errores con el audio sintético que con las grabaciones, no que la salida supere a una voz humana. La tarjeta del modelo solo informa de inteligibilidad; no se realizó ninguna prueba de escucha formal.

## Requisitos de hardware

- Entrenamiento: una única RTX 4070 Ti de 12 GB con `max_batch_tokens: 4096`, según la tarjeta del modelo.
- Inferencia: no se especifica VRAM concreta; al requerir el modelo base VoxCPM2, el consumo vendrá determinado por este, no por el adaptador (que ocupa 0.0 GB en el repo).
- GPU recomendadas: no disponibles en la información proporcionada; el entrenamiento se validó en una GPU de consumo de 12 GB, lo que sugiere que la inferencia cabe en GPUs de gama media-alta, aunque no se confirma.
- Opciones de despliegue: librería `voxcpm` (con `VoxCPM.from_pretrained` y `lora_weights_path`), más `huggingface_hub` y `soundfile`. En Windows puede fallar `torch.compile` o Triton; en ese caso se recomienda pasar `optimize=False`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| STOMA-VoxCPM2-F2-LoRA | LoRA sobre TTS | Griego | Apache-2.0 | Hugging Face | Requiere VoxCPM2 base |
| VoxCPM2 (base) | TTS multilingüe | no disponible | Apache-2.0 | Hugging Face | Modelo base sin adaptar |
| Otros TTS en griego | no disponible | Griego | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

No se dispone de datos suficientes para comparar con alternativas concretas de la misma categoría; la única comparación documentada es frente al propio modelo base VoxCPM2, recogida en la sección de benchmarks.

## Limitaciones y advertencias

- Entrenado con voz leída de una sola hablante y una sola configuración de grabación; no se ha probado con otros estilos, emociones ni condiciones ruidosas.
- La pronunciación de números, abreviaturas y nombres extranjeros puede ser poco fiable.
- Las entradas muy cortas (una sola palabra) no se vieron en entrenamiento (clips de 3 a 30 s) y pueden ser menos estables.
- La calidad y el ancho de banda del audio dependen en gran medida del decodificador de VoxCPM2; el adaptador solo modifica el modelo de lenguaje y el transformer de difusión.
- Riesgo de alucinación y sesgos: no documentados específicamente; al ser un TTS, el riesgo principal es la pronunciación incorrecta y la reproducción de una voz real.
- El adaptador reproduce la voz de una persona real grabada para STOMA; debe usarse con respeto y etiquetando el audio como generado por IA.
- La licencia Apache-2.0 del adaptador hereda la del modelo base, que prohíbe su uso para suplantación de identidad, fraude o desinformación.
- El corpus STOMA está bajo CC-BY-4.0 y debe acreditarse.
- El checkpoint publicado es el paso 1500 de un entrenamiento planificado de 2000 pasos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aangelakis/STOMA-VoxCPM2-F2-LoRA
- Modelo base VoxCPM2: https://huggingface.co/openbmb/VoxCPM2
- Dataset STOMA: https://huggingface.co/datasets/aangelakis/STOMA
- Artículo del corpus STOMA: Raptakis et al., «STOMA: a multi-speaker Greek speech corpus», Language Resources and Evaluation, 2026, doi:10.1007/s10579-026-0
