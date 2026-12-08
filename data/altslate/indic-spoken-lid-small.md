# altslate/indic-spoken-lid-small

## Resumen

indic-spoken-lid-small es un identificador de idioma hablado (spoken language identification, LID) desarrollado por AltSlate Labs, un laboratorio centrado en agentes de voz de bajo coste para lenguas indias. El modelo resuelve un problema concreto en el despliegue de agentes telefónicos multilingües: determinar en los primeros segundos de una llamada qué idioma está hablando el usuario para enrutarlo al reconocedor de voz y al agente adecuados. Cubre 13 lenguas indias (hindi, bengalí, maratí, tamil, telugu, canarés, gujarati, malabar, panyabí, odia, asamés, urdu y nepalí) más inglés.

Técnicamente es un clasificador ligero de 20,0 millones de parámetros construido sobre el encoder de Whisper-base (inicializado desde openai/whisper-base), con pooling de atención enmascarado y una capa lineal final. Consume los primeros 4 segundos de audio a 16 kHz convertidos en características log-mel de Whisper. Se distribuye en ONNX en fp32 (80 MB) e int8 (21 MB), lo que permite ejecutarlo en CPU con una latencia de unos 24 ms por clip en un solo hilo.

Su relevancia radica en el enfoque en audio telefónico corto y degradado (8 kHz, líneas μ-law, ruido), un régimen donde los LID genéricos como VoxLingua107 rinden notablemente peor. Incluye odia, una lengua no cubierta por VoxLingua107 ni por Whisper, y publica resultados desglosados por duración de audio y tipo de canal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de Whisper-base + pooling de atención enmascarado + capa lineal |
| Parametros totales | 20,0 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4 s de audio de entrada (ventana fija) |
| Tipos de cuantizacion | fp32 (ONNX, 80 MB) e int8 (ONNX, 21 MB) |
| Idiomas soportados | hi, bn, mr, ta, te, kn, gu, ml, pa, or, as, ur, ne, en (14 clases) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (model.onnx y model-int8.onnx) |

## Arquitectura y entrenamiento

El modelo reutiliza el encoder de Whisper-base como extractor de características, inicializado desde los pesos de openai/whisper-base. Sobre las representaciones del encoder aplica un pooling de atención enmascarado y una capa lineal que produce la distribución sobre las 14 clases de idioma. La entrada es una ventana de 4 s de audio a 16 kHz convertida a log-mel de Whisper; el modelo solo procesa esos primeros 4 segundos, también cuando se evalúa con clips completos.

El entrenamiento usa IndicVoices TRAIN (AI4Bharat, CC BY 4.0) para las 13 lenguas indias, con hasta 10.000 clips por idioma (enunciados de 2 a 15 s, conservando los primeros 6 s y un máximo de 25 clips por hablante), sumando 179 horas. Para inglés se emplea LibriSpeech train-clean-100. Los recortes de entrenamiento son de 1 a 4 s y la mitad pasan por una línea telefónica simulada (G.711 μ/A-law, pérdida de paquetes) más ruido MUSAN. El checkpoint se seleccionó sobre un split de desarrollo con hablantes excluidos del entrenamiento; FLEURS no se usó ni para entrenar ni para seleccionar. No se documenta uso de RLHF ni DPO, al tratarse de una tarea de clasificación.

## Capacidades

- Identificación de idioma hablado entre 14 clases (13 lenguas indias más inglés) a partir de los primeros 4 s de audio.
- Robustez a audio telefónico: evaluación específica en llamadas reales a 8 kHz y en líneas μ-law.
- Funcionamiento con audio corto: resultados publicados para ventanas de 1,5 s y 3 s, además del clip completo.
- Inferencia en CPU: variante int8 de 21 MB con unos 24 ms por clip en un solo hilo.
- Salida de distribución de probabilidad sobre las clases, útil para umbrales y enrutamiento condicional.
- Cubre odia, lengua ausente en VoxLingua107 y en Whisper.
- No soporta tool calling, agentes ni generación de texto: es un clasificador de audio, no un modelo generativo.

## Casos de uso

- Enrutamiento de llamadas en centros de atención: en los primeros 3 s de la llamada el modelo identifica el idioma y deriva al ASR y al agente adecuados, con una precisión del 0,893 en llamadas reales a 3 s.
- Agentes de voz para lenguas indias: AltSlate lo concibe como pieza de sus pipelines de voz de bajo coste, seleccionando el reconocedor antes de transcribir.
- Despliegue en CPU y entornos con recursos limitados: la variante int8 de 21 MB y 24 ms por clip permite ejecutarlo en servidores sin GPU o en el borde.
- Triaje de grabaciones telefónicas: clasificar lotes de llamadas por idioma para enrutar revisiones humanas o entrenar modelos posteriores.
- Detección temprana de idioma en asistentes IVR: con ventanas de 1,5 s se obtiene una primera estimación (0,735 en llamadas reales) y se refina a los 3 s.
- Filtrado previo en pipelines de ASR multilingüe: elegir el modelo de reconocimiento correcto entre varios desplegados por idioma.
- Análisis de audiencias: agregar estadísticas de idioma en grabaciones de soporte para dimensionar la cobertura lingüística.

## Benchmarks y rendimiento

Precisión sobre llamadas telefónicas reales (IndicVoices VALID, "Conversation" a 8 kHz; 13 lenguas × 150 clips):

| Modelo | primeros 1,5 s | primeros 3 s | 3 s, línea μ-law | clip completo |
|---|---|---|---|---|
| indic-spoken-lid-small | 0,735 | 0,893 | 0,889 | 0,917 |
| VoxLingua107 ECAPA | 0,438 | 0,591 | 0,597 | 0,708 |
| Whisper-base* | 0,239 | 0,432 | 0,412 | 0,649 |

*Whisper-base se evaluó solo en 6 de las lenguas (hi bn mr ta te kn), por lo que su fila no es directamente comparable.

Precisión sobre habla leída (FLEURS test; 14 lenguas × 150 clips):

| Modelo | primeros 1,5 s | primeros 3 s | 3 s, línea μ-law | clip completo |
|---|---|---|---|---|
| indic-spoken-lid-small | 0,498 | 0,819 | 0,775 | 0,885 |
| VoxLingua107 ECAPA | 0,413 | 0,702 | 0,616 | 0,851 |
| Whisper-base | 0,138 | 0,304 | 0,279 | 0,595 |

Con solapamiento de hablantes corregido (915 clips de hablantes no vistos en entrenamiento), la precisión a 3 s en llamadas reales es 0,874, frente a 0,908 en los 1.035 clips de hablantes vistos. El autor recomienda tratar ~0,87 como el dato realista. Con hindi y urdu fusionados en una sola clase, la precisión sube a 0,914 en llamadas reales y 0,842 en FLEURS a 3 s.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo es un clasificador de 20,0 M de parámetros pensado para CPU.
- GPU recomendadas: no disponibles ni necesarias; cualquier GPU puede ejecutarlo, pero no es el objetivo del despliegue.
- Cabe en cualquier entorno: la variante int8 ocupa 21 MB y la fp32 80 MB.
- Opciones de despliegue: ONNX Runtime (la librería declarada), con el ejemplo `example.py` del repositorio; no se documentan integraciones con vLLM, llama.cpp ni Ollama, que no aplican a este tipo de modelo.
- Latencia: 24 ms por clip en un solo hilo de CPU con int8, según el autor.
- Precisión int8: 98 % de acuerdo top-1 con fp32 y −0,3 puntos de precisión en el conjunto de desarrollo del autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| indic-spoken-lid-small | 20,0 M | 14 (13 indias + inglés) | Audio corto y telefónico, ventana de 4 s | Apache 2.0 | ONNX en Hugging Face |
| speechbrain/lang-id-voxlingua107-ecapa | 21 M | 107 | LID genérico, orientado a clips completos | no disponible en la información | Hugging Face |
| Whisper-base (token de idioma) | 74 M | ~99 | ASR multilingüe con detección de idioma implícita | MIT (Whisper) | Hugging Face |

En llamadas reales a 3 s, indic-spoken-lid-small supera a VoxLingua107 ECAPA (0,893 frente a 0,591) y a Whisper-base (0,432, aunque con solo 6 lenguas evaluadas). En FLEURS con clips completos, VoxLingua107 es más preciso en 12 de las 14 lenguas (por ejemplo, hindi 0,90 frente a 0,58; canarés 0,99 frente a 0,88); la ventaja global del modelo de AltSlate en ese conjunto proviene de urdu (VoxLingua 0,41) y de odia, que VoxLingua no cubre.

## Limitaciones y advertencias

- Habla leída larga y limpia: VoxLingua107 es mejor opción; en clips completos de FLEURS gana en 12 de 14 lenguas.
- Confusión hindi-urdu: es el principal error, ya que ambas lenguas habladas son muy cercanas; se recomienda fusionarlas como una sola clase si el caso de uso lo permite.
- Audio muy corto: a 1,5 s la precisión en FLEURS cae al 0,498; conviene esperar a los 3 s.
- Inglés: entrenado solo con LibriSpeech (925 clips de habla leída de EE. UU. y Reino Unido); el inglés con acento indio no está probado y puede confundirse con lenguas indias. En FLEURS a 1,5 s el inglés obtiene 0,52 frente a 0,81 de VoxLingua.
- Habla con mezcla de códigos (hinglish, etc.): el modelo asigna una única etiqueta al clip completo y no se entrenó para mezclas.
- Solapamiento de hablantes: parte de los hablantes de validación aparecen en entrenamiento; el autor recomienda usar ~0,87 como cifra realista en llamadas reales.
- Licencia Apache 2.0: permite uso comercial, pero los datos de entrenamiento (IndicVoices, LibriSpeech, MUSAN) son CC BY 4.0 y requieren atribución.
- Es un clasificador, no un modelo generativo: no genera texto, no soporta tool calling y no debe usarse para transcripción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/altslate/indic-spoken-lid-small
- Modelo base: https://huggingface.co/openai/whisper-base
- Comparativa VoxLingua107 ECAPA: https://huggingface.co/speechbrain/lang-id-voxlingua107-ecapa
- Dataset IndicVoices: https://huggingface.co/datasets/ai4bharat/IndicVoices
- Dataset LibriSpeech: https://huggingface.co/datasets/openslr/librispeech_asr
- Modelo relacionado (detección de turnos de llamada): https://huggingface.co/altslate/indic-call-turn-detector-small
- Modelo relacionado (VAD en streaming): https://huggingface.co/altslate/stream-vad-small
- FLEURS (solo test): https://huggingface.co/datasets/google/fleurs
