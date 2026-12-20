# aangelakis/stoma-fastspeech2-F2

## Resumen

STOMA F2 es un modelo de sintesis de voz (text-to-speech) para griego moderno, con voz femenina, desarrollado por el usuario aangelakis y publicado en Hugging Face. Combina un modelo acustico FastSpeech2 (37,16 M de parametros) con un vocoder HiFi-GAN (13,93 M de parametros), sumando 51,08 M de parametros y un tamano total de 204,71 MB. Se trata de un ajuste fino (finetune) del modelo base aangelakis/stoma-fastspeech2-F, entrenado sobre 1.301 clips (1:27:38 de voz leida) del corpus STOMA.

El modelo recibe como entrada fonemas del griego generados con espeak-ng (con marcas de acento) y produce audio mono a 22.050 Hz. Su relevancia radica en que el griego moderno cuenta con pocos recursos TTS abiertos de calidad, y este modelo ofrece una voz femenina con licencia permisiva (CC BY 4.0) y un pipeline de inferencia reproducible mediante ESPnet.

Al ser un modelo acustico ligero (51 M de parametros), puede ejecutarse en CPU y en GPUs de consumo, lo que lo hace adecuado para prototipado, accesibilidad y aplicaciones de sintesis en griego sin infraestructura pesada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastSpeech2 (modelo acustico no autorregresivo) + HiFi-GAN (vocoder) |
| Parametros totales | 51,08 M (37,16 M FastSpeech2 + 13,93 M HiFi-GAN) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | griego moderno (codigo: el) |
| Licencia | CC BY 4.0 |
| Formato de pesos | pesos ESPnet (checkpoint de ESPnet; tamano del repo 0,2 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura clasica de sintesis neuronal en dos etapas. La primera etapa es un FastSpeech2, un modelo acustico no autorregresivo que predice mel-espectrogramas a partir de fonemas; las duraciones se obtienen de un profesor Tacotron2. La segunda etapa es un vocoder HiFi-GAN que convierte el mel-espectrograma en forma de onda a 22.050 Hz. La entrada se tokeniza con espeak-ng en fonemas griegos con marcas de acento (tokenizador `espeak_ng_greek` de ESPnet).

El entrenamiento parte del modelo base aangelakis/stoma-fastspeech2-F (voz femenina principal, entrenada desde cero con 4.674 clips y 7:46:21 de audio) y se ajusta con 1.301 clips y 1:27:38 de voz leida del corpus STOMA. La frecuencia fundamental media de la voz resultante es de 187,29 Hz. El vocoder HiFi-GAN se entreno con la hablante femenina principal. No se dispone de informacion sobre el numero total de tokens de entrenamiento ni sobre el uso de tecnicas de RLHF o DPO, que no aplican a un modelo TTS.

## Capacidades

- Sintesis de voz (text-to-speech) en griego moderno a partir de texto.
- Voz femenina con frecuencia fundamental media de 187,29 Hz.
- Salida de audio mono a 22.050 Hz.
- Conversion de texto a fonemas griegos con espeak-ng, incluyendo marcas de acento.
- Inferencia mediante la libreria ESPnet (`Text2Speech.from_pretrained`).
- No soporta tool calling, function calling ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de modo thinking, vision ni audio de entrada.
- Capacidad multilingue limitada: solo griego moderno.

## Casos de uso

- Accesibilidad para personas con discapacidad visual: el modelo puede leer en voz alta contenido en griego (noticias, articulos, interfaces) generando audio a 22.050 Hz con una voz femenina natural, gracias a su reducido tamano que permite ejecucion en CPU.
- Sistemas de anuncios y locuciones en griego: integracion en aplicaciones de megafonia, transporte publico o interfaces de voz que requieran locuciones en griego moderno sin coste de licencia.
- Prototipado de asistentes de voz en griego: el modelo sirve como componente TTS en pipelines de dialogue systems para pruebas de concepto, ya que su inferencia con ESPnet es sencilla y ligera.
- Generacion de audiolibros y contenido educativo en griego: sintesis por lotes de textos largos en griego, aprovechando el bajo coste computacional de un modelo de 51 M de parametros.
- Investigacion en sintesis de voz: el modelo y el corpus STOMA permiten reproducir experimentos de FastSpeech2 + HiFi-GAN en griego y comparar con las otras cinco voces de la familia (F, M, F1, M1, M2).
- Pruebas de calidad de pronunciacion y fonetica griega: al usar fonemas de espeak-ng, puede emplearse para evaluar la cobertura fonetica del griego moderno en entornos academicos.
- Generacion de audio sintetico para contenidos multimedia: narracion de videos o presentaciones en griego, declarando que el audio es sintetico segun las recomendaciones del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (el modelo pesa 204,71 MB en disco); puede ejecutarse en CPU.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada puede ejecutar la inferencia.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo (por ejemplo, RTX 3060, RTX 4090) e incluso en CPU.
- Opciones de despliegue: ESPnet (`espnet2.bin.tts_inference.Text2Speech`), con dependencias torch, espnet, espnet_model_zoo, pyworld, phonemizer, h5py, soundfile y parallel_wavegan. Requiere espeak-ng instalado (en Windows, configurar `PHONEMIZER_ESPEAK_LIBRARY`).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| STOMA F2 (este modelo) | 51,08 M | no aplica (TTS) | no disponible | CC BY 4.0 | Hugging Face, ESPnet |
| STOMA F | no disponible en la informacion | no aplica (TTS) | no disponible | CC BY 4.0 | Hugging Face |
| STOMA F1 | no disponible en la informacion | no aplica (TTS) | no disponible | CC BY 4.0 | Hugging Face |
| STOMA M1 / M2 | no disponible en la informacion | no aplica (TTS) | no disponible | CC BY 4.0 | Hugging Face |

Las alternativas mas directas son las otras cinco voces de la misma familia STOMA (F, M, F1, M1, M2), que comparten arquitectura FastSpeech2 + HiFi-GAN y licencia CC BY 4.0, diferenciandose por el hablante y el conjunto de entrenamiento. No se dispone de datos de benchmarks para comparar el rendimiento objetivo entre ellas.

## Limitaciones y advertencias

- Solo griego moderno: palabras en ingles, abreviaturas y numeros poco habituales pueden pronunciarse de forma incorrecta.
- Entrenado con voz leida, por lo que no es adecuado para entregas conversacionales ni con alta carga emocional.
- La voz pertenece a una hablante real: no debe usarse para suplantar identidades ni para enganar, y debe indicarse que el audio es sintetico al compartirlo.
- Riesgo de alucinacion acustica: como todo modelo TTS, puede generar artefactos o prosodia incorrecta en textos fuera de dominio.
- Restricciones de licencia: CC BY 4.0 permite uso comercial con atribucion; es obligatorio citar el corpus STOMA (Raptakis et al., 2026) y respetar la atribucion.
- Requiere instalar espeak-ng y configurar correctamente el entorno (en Windows, `PHONEMIZER_ESPEAK_LIBRARY`), lo que anade friccion al despliegue.
- No se han publicado metricas objetivas (MOS, MCD, WER) en la informacion disponible, por lo que la calidad percibida no puede verificarse con datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aangelakis/stoma-fastspeech2-F2
- Modelo base: https://huggingface.co/aangelakis/stoma-fastspeech2-F
- Dataset STOMA: https://huggingface.co/datasets/aangelakis/STOMA
- Voz F: https://huggingface.co/aangelakis/stoma-fastspeech2-F
- Voz M: https://huggingface.co/aangelakis/stoma-fastspeech2-M
- Voz F1: https://huggingface.co/aangelakis/stoma-fastspeech2-F1
- Voz M1: https://huggingface.co/aangelakis/stoma-fastspeech2-M1
- Voz M2: https://huggingface.co/aangelakis/stoma-fastspeech2-M2
- Paper del corpus STOMA: https://doi.org/10.1007/s10579-026-09973-1
- espeak-ng: https://github.com/espeak-ng/espeak-ng
