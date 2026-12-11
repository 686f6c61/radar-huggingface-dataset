# altslate/indic-spoken-lid-small

## Resumen

indic-spoken-lid-small es un identificador de idioma hablado (spoken language identification, LID) desarrollado por AltSlate Labs, un laboratorio centrado en agentes de voz de bajo coste para lenguas indias. El modelo resuelve un problema concreto en el arranque de una llamada telefonica: determinar en que idioma esta hablando el interlocutor para enrutar el audio hacia el reconocedor de voz y el agente adecuados. Cubre 13 lenguas indias (hindi, bengali, marathi, tamil, telugu, kannada, gujarati, malayo, punyabi, odia, assames, urdu y nepali) mas ingles, e incorpora odia, una lengua que no cubren ni VoxLingua107 ni Whisper.

Tecnicamente es un clasificador ligero de 20,0 millones de parametros construido sobre el encoder de Whisper-base, inicializado desde openai/whisper-base, al que se anaden un pooling de atencion enmascarado y una capa lineal. Trabaja con los primeros 4 segundos de audio a 16 kHz convertidos en caracteristicas log-mel de Whisper y se distribuye en formato ONNX, tanto en fp32 (80 MB) como en int8 (23 MB), lo que permite ejecutarlo en CPU con una latencia de unos 26 ms por clip en un solo hilo.

Su relevancia actual radica en el enfoque en audio telefonico corto y degradado: frente a modelos genericos de LID entrenados con voz limpia y locuciones largas, este modelo esta optimizado para los primeros segundos de una llamada real, con simulacion de linea telefonica G.711 y ruido MUSAN durante el entrenamiento, y con licencia Apache 2.0 que facilita su integracion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de Whisper-base + masked attention pooling + capa lineal |
| Parametros totales | 20,0 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | primeros 4 s de audio (ventana de entrada); ventana de caracteristicas configurable en config.json |
| Tipos de cuantizacion | fp32 (80 MB) e int8 (23 MB) en ONNX |
| Idiomas soportados | hi, bn, mr, ta, te, kn, gu, ml, pa, or, as, ur, ne, en (14 clases) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (model.onnx, model-int8.onnx) |

## Arquitectura y entrenamiento

El modelo parte del encoder de Whisper-base (inicializado desde openai/whisper-base) y le anade un pooling de atencion enmascarado seguido de una capa lineal de clasificacion sobre 14 etiquetas. La entrada son los primeros 4 segundos de audio a 16 kHz transformados en caracteristicas log-mel de Whisper; la lista de etiquetas, la ventana y los ajustes de caracteristicas se guardan en config.json. El resultado es un clasificador de 20,0 millones de parametros, muy por debajo de los 21 millones de VoxLingua107 ECAPA con el que se compara, pero disenado especificamente para audio corto y de calidad telefonica.

El entrenamiento usa IndicVoices TRAIN (AI4Bharat, CC BY 4.0) para las 13 lenguas indias, con hasta 10.000 clips por idioma (enunciados de 2 a 15 s, conservando los primeros 6 s y limitando a 25 clips por hablante), lo que suma 179 horas, y LibriSpeech train-clean-100 (CC BY 4.0) para el ingles. Los recortes de entrenamiento son de 1 a 4 s y la mitad pasan por una simulacion de linea telefonica (G.711 mu/A-law con perdida de paquetes) y por ruido MUSAN (CC BY 4.0). El checkpoint se selecciono sobre un split de desarrollo con hablantes excluidos del entrenamiento; FLEURS no se uso ni para entrenar ni para seleccionar. No se menciona RLHF ni DPO: es un clasificador supervisado, no un modelo generativo.

## Capacidades

- Identificacion de idioma hablado entre 14 clases (13 lenguas indias mas ingles) a partir de audio corto.
- Funciona con audio telefonico de 8 kHz y con audio de 16 kHz; robusto ante ruido y perdida de paquetes gracias al entrenamiento con aumentacion.
- Clasificacion sobre los primeros 1,5 a 4 s de una llamada, pensada para enrutamiento temprano.
- Salida con probabilidades por clase (por ejemplo, `[('ta', 0.97), ('ml', 0.004), ...]`), util para umbrales y para fusionar clases.
- Inferencia en CPU via onnxruntime; no requiere GPU.
- Ejecutable en navegador y en macOS con el modelo int8 actual (el primer int8 usaba ConvInteger y fallaba en esas plataformas; fue reemplazado el 2026-12-09).
- No soporta tool calling, agentes, vision ni audio generativo: es un clasificador de audio, no un modelo de lenguaje.

## Casos de uso

- Enrutamiento de llamadas en atencion al cliente: con los primeros 3 s de audio el modelo identifica el idioma del llamante (0,893 de exactitud en llamadas reales) y dirige la llamada al reconocedor de voz y al agente adecuados.
- Agentes de voz para lenguas indias: AltSlate lo usa como componente previo al ASR en su trabajo sobre agentes de bajo coste; al ser un ONNX de 23 MB en int8 puede convivir con el resto del pipeline en CPU.
- Triaje en centros de contacto multilingues: clasificar el idioma antes de encolar la llamada evita derivaciones erroneas y reduce el tiempo de espera.
- Filtrado y etiquetado de corpus de audio: etiquetar automaticamente clips cortos de grabaciones telefonicas o de campo para construir datasets por idioma.
- Moderacion y analitica de llamadas: agregar estadisticas de idioma por franja horaria, region o campana a partir de las primeras palabras de cada llamada.
- Sistemas de subtitulado o transcripcion en tiempo real: seleccionar el modelo ASR correcto al inicio del flujo, con la ventaja de que el modelo solo necesita 1,5-4 s de audio.
- Deteccion de idioma en dispositivos con recursos limitados: el int8 de 23 MB y 26 ms por clip en un hilo de CPU permite desplegarlo en entornos sin GPU, incluido el navegador.

## Benchmarks y rendimiento

Exactitud sobre dos conjuntos de test no vistos en entrenamiento ni en seleccion, con las mismas 14 clases para todos los modelos (una lengua no soportada cuenta como error). El modelo propio solo escucha los primeros 4 s, tambien en la columna "full clip".

Llamadas telefonicas reales (IndicVoices VALID, conversacion a 8 kHz; 13 lenguas x 150 clips):

| Modelo | primeros 1,5 s | primeros 3 s | 3 s, linea mu-law | clip completo |
|---|---|---|---|---|
| indic-spoken-lid-small | 0,735 | 0,893 | 0,889 | 0,917 |
| VoxLingua107 ECAPA | 0,438 | 0,591 | 0,597 | 0,708 |
| Whisper-base* | 0,239 | 0,432 | 0,412 | 0,649 |

*Whisper-base se evaluo solo en 6 de estas lenguas (hi, bn, mr, ta, te, kn), por lo que su fila no es directamente comparable.

Solapamiento de hablantes: sobre 915 clips de hablantes nunca vistos en entrenamiento, la exactitud a 3 s es 0,874 (0,908 en los 1.035 clips de hablantes vistos). El autor recomienda tomar ~0,87 como cifra realista para llamadas.

Habla leida, corpus distinto (FLEURS test; 14 lenguas x 150 clips):

| Modelo | primeros 1,5 s | primeros 3 s | 3 s, linea mu-law | clip completo |
|---|---|---|---|---|
| indic-spoken-lid-small | 0,498 | 0,819 | 0,775 | 0,885 |
| VoxLingua107 ECAPA | 0,413 | 0,702 | 0,616 | 0,851 |
| Whisper-base | 0,138 | 0,304 | 0,279 | 0,595 |

El modelo int8 sustituido obtiene 0,888 en el test de llamadas reales a 3 s (fp32: 0,892; primer int8: 0,892), con un 98 % de acuerdo top-1 respecto a fp32 y -0,3 puntos de exactitud en el conjunto de desarrollo.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo es un ONNX de 80 MB (fp32) o 23 MB (int8) que se ejecuta en CPU.
- Latencia: unos 26 ms por clip en un solo hilo de CPU con la version int8.
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente. Si se integra en un pipeline con ASR, la GPU se reserva para el reconocedor.
- Cabe en cualquier GPU de consumo, e incluso en navegador y en dispositivos embebidos, gracias al int8.
- Opciones de despliegue: onnxruntime (Python, macOS, navegador), con dependencias numpy, soundfile, transformers y huggingface_hub para el ejemplo de uso. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador ONNX.
- Throughput estimado: no disponible mas alla de la latencia por clip indicada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto de audio | Exactitud llamadas 3 s | Exactitud FLEURS 3 s | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| indic-spoken-lid-small | 20,0 M | 14 (13 indias + en) | primeros 4 s | 0,893 | 0,819 | Apache 2.0 | ONNX en Hugging Face |
| speechbrain/lang-id-voxlingua107-ecapa | 21 M | 107 | clip completo | 0,591 | 0,702 | no disponible en la informacion | Hugging Face (SpeechBrain) |
| Whisper-base (token de idioma) | 74 M (modelo completo) | ~99 | clip completo | 0,432* | 0,304 | MIT | Hugging Face (OpenAI) |

*Solo evaluado en 6 lenguas en la comparativa del autor.

El modelo propio gana en audio telefonico corto y en cobertura de odia y urdu, pero pierde frente a VoxLingua107 en habla leida larga y limpia (por ejemplo, hindi 0,90 de VoxLingua frente a 0,58 del modelo propio en FLEURS completo).

## Limitaciones y advertencias

- Habla leida larga y limpia: en clips completos de FLEURS, VoxLingua107 es mas exacto en 12 de las 14 lenguas; la ventaja global del modelo propio procede de urdu y odia. Para audio de estudio, VoxLingua107 es mejor opcion.
- Hindi frente a urdu: es el principal error. En llamadas reales a 3 s, hindi 0,83 y urdu 0,76; en FLEURS a 3 s, hindi 0,47 (la mayoria de errores van a urdu). Si es posible, conviene tratar ambas como una sola clase (exactitud con hindi/urdu fusionados: 0,914 en llamadas reales y 0,842 en FLEURS a 3 s).
- Audio muy corto: a 1,5 s solo acierta la mitad de las veces en FLEURS (0,50); se recomienda esperar a los 3 s.
- Ingles: entrenado solo con LibriSpeech (voz leida de EE. UU. y Reino Unido, 925 clips). El ingles con acento indio no esta probado y puede confundirse con lenguas indias; a 1,5 s en FLEURS la exactitud es 0,52 (VoxLingua: 0,81).
- Habla con mezcla de codigos (hinglish, etc.): recibe una unica etiqueta para todo el clip y no fue entrenado para mezclas.
- Sesgo de hablantes: parte de los hablantes de test aparecen en entrenamiento; la cifra realista es ~0,87 a 3 s, no 0,917.
- Licencia Apache 2.0, permisiva para uso comercial, pero las atribuciones de los datos de entrenamiento (IndicVoices, LibriSpeech, MUSAN, todos CC BY 4.0) deben mantenerse.
- El archivo int8 original fallaba en macOS y navegador por el operador ConvInteger; fue reemplazado el 2026-12-09. Verificar la version descargada.
- No es un modelo generativo: no produce texto, no razona y no soporta tool calling; su unica salida es la distribucion de probabilidad sobre 14 idiomas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/altslate/indic-spoken-lid-small
- Modelo base: https://huggingface.co/openai/whisper-base
- Modelo comparable VoxLingua107 ECAPA: https://huggingface.co/speechbrain/lang-id-voxlingua107-ecapa
- Dataset IndicVoices: https://huggingface.co/datasets/ai4bharat/IndicVoices
- Dataset LibriSpeech: https://huggingface.co/datasets/openslr/librispeech_asr
- Modelo relacionado indic-call-turn-detector-small: https://huggingface.co/altslate/indic-call-turn-detector-small
- Modelo relacionado stream-vad-small: https://huggingface.co/altslate/stream-vad-small
