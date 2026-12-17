# aangelakis/stoma-fastspeech2-M1

## Resumen

STOMA voice M1 es un modelo de sintesis de voz (text-to-speech) para griego moderno desarrollado por el usuario de Hugging Face aangelakis, construido con la arquitectura FastSpeech2 como modelo acustico y un vocoder HiFi-GAN. Se trata de un ajuste fino (fine-tune) del modelo base aangelakis/stoma-fastspeech2-M sobre el corpus STOMA, un conjunto de grabaciones de estudio de habla leida en griego. El modelo genera audio mono a 22.050 Hz a partir de fonemas griegos obtenidos con espeak-ng.

Con 51,08 millones de parametros en total (37,16 M del modelo acustico y 13,93 M del generador HiFi-GAN) y un peso de repositorio de aproximadamente 0,2 GB, es un modelo ligero orientado a despliegue en entornos con recursos limitados. Forma parte de una familia de seis voces (F, M, F1, F2, M1 y M2) entrenadas sobre el mismo corpus, lo que permite disponer de varias voces masculinas y femeninas bajo la misma licencia CC BY 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastSpeech2 (modelo acustico) + HiFi-GAN (vocoder) |
| Parametros totales | 51,08 M (FastSpeech2: 37,16 M; HiFi-GAN: 13,93 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Griego moderno (el) |
| Licencia | CC BY 4.0 |
| Formato de pesos | Pesos ESPnet (repositorio de 0,2 GB; sin safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo sigue un esquema en dos etapas propio de los sistemas TTS neuronales: un modelo acustico FastSpeech2 que predice espectrogramas mel a partir de fonemas, con duraciones obtenidas de un profesor Tacotron2, y un vocoder HiFi-GAN que convierte esos espectrogramas en forma de onda. La entrada son fonemas griegos con marcas de acento generados por espeak-ng, y la salida es audio mono a 22.050 Hz.

El ajuste fino se realizo sobre el checkpoint aangelakis/stoma-fastspeech2-M, que a su vez se entreno desde cero con 4.674 clips (8 h 53 min). M1 se entreno con 1.301 clips y 1 h 47 min 06 s de habla leida procedente del corpus STOMA. El vocoder HiFi-GAN se entreno con el hablante principal masculino. La frecuencia fundamental media de la voz resultante es de 128,30 Hz. No se dispone de informacion sobre el numero total de tokens de audio, la composicion exacta del dataset ni el uso de tecnicas de ajuste como RLHF o DPO (no aplicables a un modelo TTS).

## Capacidades

- Sintesis de voz en griego moderno a partir de texto en griego, con salida a 22.050 Hz mono.
- Control de duraciones mediante el modelo acustico FastSpeech2 (duraciones derivadas de un profesor Tacotron2).
- Generacion de audio con una voz masculina concreta (hablante real del corpus STOMA).
- Compatible con la libreria ESPnet (espnet2.bin.tts_inference) y con el tokenizador de fonemas espeak_ng_greek.
- No soporta tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso, al no ser un modelo de lenguaje.
- No soporta otros idiomas distintos del griego moderno.

## Casos de uso

- Lectura de noticias y articulos en griego: el modelo puede convertir texto griego en audio para portales de noticias o aplicaciones de accesibilidad, dado que esta entrenado sobre habla leida y su dominio natural es la locucion de texto escrito.
- Asistentes de voz para atencion al cliente en griego: con una voz masculina estable y una licencia permisiva, se puede integrar en sistemas de respuesta por voz (IVR) para leer menus y respuestas predefinidas.
- Accesibilidad para personas con discapacidad visual: sintesis de contenido web o documentos en griego para lectores de pantalla, aprovechando el bajo peso del modelo (204,70 MB) para despliegue local.
- Audiolibros y contenido educativo: generacion de narraciones de material didactico en griego, aunque con la limitacion de que el estilo es de habla leida y no conversacional.
- Generacion de avisos y anuncios automaticos: sintesis de mensajes de transporte publico, aeropuertos o sistemas de megafonia en griego, donde el modelo ligero puede ejecutarse en hardware modesto.
- Prototipado de interfaces conversacionales en griego: al ser parte de una familia de seis voces (F, M, F1, F2, M1, M2), permite experimentar con distintas voces masculinas y femeninas en pruebas de usabilidad antes de elegir una voz final.
- Investigacion en TTS para griego: el modelo sirve como punto de partida para fine-tuning o comparacion de arquitecturas, al estar disponible bajo CC BY 4.0 y con el corpus STOMA publicado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MOS, WER, MCD u otros) en la informacion disponible. La unica metrica objetiva proporcionada es la frecuencia fundamental media de la voz (128,30 Hz) y el tamano de los componentes (37,16 M y 13,93 M de parametros).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 51,08 M de parametros y pesos de 204,70 MB, la inferencia en CPU es viable y en GPU el consumo de memoria es inferior a 1 GB en precision completa.
- GPU recomendadas: no se especifican; cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es suficiente, y el modelo puede ejecutarse en CPU.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: ESPnet (espnet2.bin.tts_inference), con dependencias torch, espnet, espnet_model_zoo, pyworld, phonemizer, h5py, soundfile y parallel_wavegan; requiere espeak-ng instalado.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| STOMA M1 (este modelo) | 51,08 M | no disponible | no disponible | CC BY 4.0 | Hugging Face (ESPnet) |
| STOMA M2 | no disponible | no disponible | no disponible | CC BY 4.0 | Hugging Face (ESPnet) |
| STOMA M (base) | no disponible | no disponible | no disponible | CC BY 4.0 | Hugging Face (ESPnet) |
| STOMA F1 | no disponible | no disponible | no disponible | CC BY 4.0 | Hugging Face (ESPnet) |

Los modelos comparables mas directos son las otras voces de la misma familia STOMA (F, M, F1, F2, M2), todas con arquitectura FastSpeech2 + HiFi-GAN y licencia CC BY 4.0. M1 se distingue de M por estar ajustado con 1.301 clips en lugar de 4.674 y por una F0 media de 128,30 Hz frente a 118,73 Hz de M. No se dispone de datos de benchmarks que permitan comparar el rendimiento objetivo entre voces.

## Limitaciones y advertencias

- Solo griego moderno: palabras en ingles, abreviaturas y numeros poco habituales pueden pronunciarse de forma incorrecta.
- Entrenado con habla leida, por lo que no es adecuado para estilo conversacional ni para una entrega muy emocional.
- La voz pertenece a un hablante real: no debe usarse para suplantar a nadie ni para enganar, y debe indicarse que el audio es sintetico cuando se comparta.
- Riesgo de alucinacion acustica o artefactos en entradas fuera de dominio (texto no griego, simbolos, cifras complejas).
- Restricciones de licencia: CC BY 4.0 permite uso comercial con atribucion; es obligatorio citar el corpus STOMA segun la referencia BibTeX de la model card.
- Requiere espeak-ng instalado y, en Windows, configurar la variable PHONEMIZER_ESPEAK_LIBRARY con la ruta de libespeak-ng.dll.
- Dependencia de parallel_wavegan con instalacion sin aislamiento de build y de un parche de compatibilidad de scipy (scipy.signal.kaiser), lo que puede complicar el despliegue en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aangelakis/stoma-fastspeech2-M1
- Modelo base: https://huggingface.co/aangelakis/stoma-fastspeech2-M
- Corpus STOMA: https://huggingface.co/datasets/aangelakis/STOMA
- Voz F: https://huggingface.co/aangelakis/stoma-fastspeech2-F
- Voz M: https://huggingface.co/aangelakis/stoma-fastspeech2-M
- Voz F1: https://huggingface.co/aangelakis/stoma-fastspeech2-F1
- Voz F2: https://huggingface.co/aangelakis/stoma-fastspeech2-F2
- Voz M2: https://huggingface.co/aangelakis/stoma-fastspeech2-M2
- espeak-ng: https://github.com/espeak-ng/espeak-ng
- Paper del corpus STOMA: Raptakis, Moutzouri, Giannaros, Kechagia, Simantiraki, Angelakis, Stylianou, Kafentzis y Pantazis, "STOMA: A Multi-Speaker Greek Speech Corpus", Language Resources and Evaluation, Springer, 2026 (aceptado para publicacion)
