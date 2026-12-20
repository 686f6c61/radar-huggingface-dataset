# aangelakis/stoma-fastspeech2-M2

## Resumen

STOMA M2 (stoma-fastspeech2-M2) es un modelo de sintesis de voz (text-to-speech) para griego moderno desarrollado por Alexandros Angelakis. Se trata de un sistema acustico FastSpeech2 acoplado a un vocoder neuronal HiFi-GAN, entrenado sobre grabaciones de estudio del corpus STOMA y afinado a partir del modelo base stoma-fastspeech2-M. El modelo genera audio mono a 22.050 Hz a partir de fonemas griegos obtenidos con espeak-ng, incluyendo marcas de acentuacion.

El modelo es relevante porque cubre una lengua con recursos TTS abiertos limitados y lo hace con una huella muy reducida: 51,08 millones de parametros en total (37,16 M del modelo acustico y 13,93 M del generador HiFi-GAN), con un peso de 204,70 MB en disco. Esto permite desplegarlo en CPU o en GPUs de gama baja sin necesidad de infraestructura pesada.

Forma parte de una familia de seis voces (F, M, F1, F2, M1 y M2) liberadas bajo licencia CC BY 4.0. En concreto, M2 es una voz masculina afinada desde la voz principal M con 1.301 clips y 1 hora, 26 minutos y 43 segundos de audio, con una frecuencia fundamental media de 109,33 Hz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastSpeech2 (modelo acustico no autorregresivo) + vocoder HiFi-GAN |
| Parametros totales | 51,08 M (37,16 M FastSpeech2 + 13,93 M generador HiFi-GAN) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Griego moderno (codigo `el`) |
| Licencia | CC BY 4.0 |
| Formato de pesos | Pesos ESPnet (checkpoint de inferencia de espnet2; tamano del repo 0,2 GB) |
| Frecuencia de salida | 22.050 Hz, mono |
| Entrada | Fonemas griegos de espeak-ng con marcas de acento |
| Dataset de entrenamiento | aangelakis/STOMA (1.301 clips, 1:26:43 de habla leida) |
| Modelo base | aangelakis/stoma-fastspeech2-M (finetune) |
| Libreria | espnet |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

El sistema sigue el esquema clasico de dos etapas para TTS neuronal. En la primera, un modelo acustico FastSpeech2 no autorregresivo convierte la secuencia de fonemas en caracteristicas acusticas; las duraciones se derivan de un modelo profesor Tacotron2. En la segunda, un vocoder HiFi-GAN transforma esas caracteristicas en forma de onda a 22.050 Hz. El vocoder se entreno con el hablante principal masculino del corpus.

El modelo M2 se obtuvo mediante fine-tuning del modelo base stoma-fastspeech2-M (voz masculina principal, entrenada desde cero con 4.674 clips y 8:53:37 de audio) sobre 1.301 clips y 1:26:43 de habla leida correspondientes a un hablante masculino secundario, con F0 media de 109,33 Hz. La entrada de texto se convierte a fonemas con el tokenizador `espeak_ng_greek` de ESPnet, que aplica marcas de acento. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa, algo por otra parte ajeno a un sistema TTS de estas caracteristicas.

## Capacidades

- Sintesis de voz en griego moderno a partir de texto plano, con salida de audio mono a 22.050 Hz.
- Conversion grafema-fonema mediante espeak-ng con marcado de acentos para el griego.
- Generacion de habla leida con prosodia natural para frases declarativas y preguntas sencillas.
- Control de duraciones aprendido de un profesor Tacotron2, lo que aporta estabilidad ritmica.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio de entrada.
- Multilingue limitado: solo griego moderno; palabras en ingles, abreviaturas y numeros poco frecuentes pueden pronunciarse de forma incorrecta.

## Casos de uso

- Audiolibros y lectura automatica en griego: el modelo sintetiza texto largo en fragmentos sucesivos con prosodia estable gracias al control de duraciones de FastSpeech2, y su huella de 204,70 MB permite ejecutarlo en servidores modestos.
- Asistentes de voz y avisos en griego: integrado en un pipeline con espeak-ng para la G2P, genera locuciones cortas de forma rapida y con latencia baja al ser un modelo no autorregresivo.
- Accesibilidad para personas con discapacidad visual: convierte articulos, correos o documentos en audio griego de calidad de estudio, con la ventaja de que la licencia CC BY 4.0 permite redistribucion con atribucion.
- Sistemas de informacion publica y transporte: anuncios de megafonia, horarios o avisos de emergencia en griego, donde la voz masculina M2 encaja con el registro neutro de habla leida.
- Prototipado de interfaces conversacionales en griego: sirve como capa TTS en asistentes de voz para investigacion en HCI o linguistica, al ser un modelo pequeno y facil de desplegar en local.
- Generacion de datos sinteticos para entrenamiento de ASR en griego: permite ampliar corpus con audio etiquetado, siempre que se indique que el audio es sintetico y no se use para suplantacion.
- Doblaje y locucion de bajo coste: para videos divulgativos o contenidos educativos en griego donde no se requiere interpretacion emocional, dado que el modelo esta entrenado con habla leida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (ni MOS, ni metricas de inteligibilidad, ni comparativas objetivas).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el modelo completo ocupa 204,70 MB en disco (148,88 MB FastSpeech2 + 55,83 MB HiFi-GAN), por lo que cabe holgadamente en cualquier GPU con 2 GB o mas.
- GPU recomendadas: cualquier GPU moderna es suficiente; no requiere A100 ni H100. Una RTX 4090 o incluso una GTX 1650 ejecutan la inferencia sin cuello de botella.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo actual y tambien en CPU, ya que la carga computacional de FastSpeech2 + HiFi-GAN es reducida.
- Opciones de despliegue: ESPnet (espnet2.bin.tts_inference.Text2Speech), con dependencias torch, espnet, espnet_model_zoo, pyworld, phonemizer, h5py, soundfile y parallel_wavegan; requiere espeak-ng instalado en el sistema.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; al ser un modelo no autorregresivo, la sintesis es por lotes y no incremental.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| STOMA M2 (este modelo) | 51,08 M | No aplica (TTS) | Sin benchmarks publicados | CC BY 4.0 | Hugging Face (espnet) |
| STOMA M (voz base masculina) | 51,08 M (misma arquitectura) | No aplica (TTS) | Sin benchmarks publicados | CC BY 4.0 | Hugging Face (espnet) |
| STOMA M1 (voz masculina afinada) | 51,08 M (misma arquitectura) | No aplica (TTS) | Sin benchmarks publicados | CC BY 4.0 | Hugging Face (espnet) |
| STOMA F (voz femenina principal) | 51,08 M (misma arquitectura) | No aplica (TTS) | Sin benchmarks publicados | CC BY 4.0 | Hugging Face (espnet) |

Las alternativas directas dentro de la misma familia comparten arquitectura y tamano; la diferencia esta en el hablante y en el regimen de entrenamiento (desde cero frente a fine-tuning). No se dispone de datos de rendimiento comparativo entre ellas en la informacion proporcionada.

## Limitaciones y advertencias

- Solo griego moderno: palabras en ingles, abreviaturas y numeros poco frecuentes pueden pronunciarse mal.
- Entrenado con habla leida: no es adecuado para entrega conversacional ni expresividad emocional alta.
- La voz pertenece a un hablante real: no debe usarse para suplantar identidad ni para enganar; al compartir audio generado debe indicarse que es sintetico.
- Riesgo de alucinacion acustica: como todo TTS, puede producir artefactos o prosodia atipica en textos fuera de dominio.
- Licencia CC BY 4.0: permite uso comercial, pero exige atribucion y citar el corpus STOMA (Raptakis et al., 2026).
- Dependencia de espeak-ng para la G2P: en Windows hay que configurar la variable `PHONEMIZER_ESPEAK_LIBRARY` con la ruta de `libespeak-ng.dll`.
- Requiere una version concreta de dependencias (`setuptools<81`, `parallel_wavegan` sin aislamiento de build) y un parche de compatibilidad en `scipy.signal.kaiser`, lo que anade friccion al despliegue.
- No hay datos publicados de MOS ni de inteligibilidad, por lo que la calidad percibida debe validarse en el caso de uso concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aangelakis/stoma-fastspeech2-M2
- Modelo base: https://huggingface.co/aangelakis/stoma-fastspeech2-M
- Dataset STOMA: https://huggingface.co/datasets/aangelakis/STOMA
- Voz F: https://huggingface.co/aangelakis/stoma-fastspeech2-F
- Voz M: https://huggingface.co/aangelakis/stoma-fastspeech2-M
- Voz F1: https://huggingface.co/aangelakis/stoma-fastspeech2-F1
- Voz F2: https://huggingface.co/aangelakis/stoma-fastspeech2-F2
- Voz M1: https://huggingface.co/aangelakis/stoma-fastspeech2-M1
- espeak-ng: https://github.com/espeak-ng/espeak-ng
- Articulo del corpus STOMA (DOI): https://doi.org/10.1007/s10579-026-09973-1
