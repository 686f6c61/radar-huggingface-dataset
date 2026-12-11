# elemusic/elemusic-voicedetect-v1

## Resumen

elemusic-voicedetect-v1 es un clasificador de audio compacto desarrollado por eleMusic Labs, orientado a la deteccion de voz humana, habla y canto en ventanas de audio de 3,0 segundos. El modelo puntua tres clases simultaneas (voice, speech, sing) y esta disenado especificamente para evitar falsos positivos en instrumentos solistas expresivos como saxofon, flauta, violin, violonchelo, metales con sordina y sintetizadores con modulacion de formantes.

El problema que resuelve es concreto: los modelos generativos de musica instrumental a menudo filtran vocalizaciones sin palabras, formantes corales o silabas habladas en sus salidas. Los clasificadores de eventos de audio preentrenados con AudioSet (YouTube) arrastran procedencia de datos ambigua o no comercial y confunden con frecuencia instrumentos de lengueta o cuerda con voz cantada. Este modelo se entrena desde inicializacion aleatoria exclusivamente con datos auditables (CC BY 4.0, CC0 1.0 y audio sintetico), sin YouTube, sin AudioSet, sin MUSDB18 y sin destilacion de profesor.

Con 1.668.659 parametros y un peso de 6,38 MiB en FP32 safetensors, es un modelo extremadamente ligero que puede ejecutarse en CPU. Su arquitectura combina bloques residuales 2D con Squeeze-and-Excitation y pooling temporal multiescala atencional, operando sobre una representacion de tres canales que requiere tanto el stem vocal separado como la mezcla completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN 2D residual con Squeeze-and-Excitation + pooling temporal multiescala atencional |
| Parametros totales | 1.668.659 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventanas de 3,0 s a 16 kHz (48.000 muestras) |
| Tipos de cuantizacion | no disponible (pesos FP32; el modelo es lo bastante pequeno para no requerir cuantizacion) |
| Idiomas soportados | en (ingles; el modelo detecta voz/habla/canto, no transcribe idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (6,38 MiB FP32) |

## Arquitectura y entrenamiento

La entrada del modelo es un tensor `(B, 3, 64, 300)` por cada ventana de 3,0 s a 16 kHz. El canal 0 contiene el log-mel Slaney de 64 bins en dB del stem vocal separado (calibrado para separacion de 4 stems tipo Spleeter, normalizado RMS conjuntamente con la mezcla). El canal 1 contiene el log-mel de la mezcla completa convertida a mono. El canal 2 codifica la energia relativa stem-a-mezcla por bin (`vocals_mel_db - mix_mel_db`).

El backbone aplica bloques residuales 2D con Squeeze-and-Excitation sobre canales `40 -> 64 -> 112 -> 160`, preservando 38 frames temporales (resolucion de ~80 ms). Incluye un colapso de frecuencia aprendido de 8 bandas (224 canales), una convolucion de contexto temporal agrupada (~240 ms, ventana de silaba/vibrato), cabezas duales de clip y frame, y pooling de estadisticas atencionales combinado con top-4 peak burst pooling que produce los logits `[voice, speech, sing]`.

El entrenamiento parte de inicializacion aleatoria y usa exclusivamente VocalSet v1.1 (CC BY 4.0, particionado por ID de cantante), LibriSpeech ASR dev-clean-2 (CC BY 4.0, particionado por ID de hablante), datos sinteticos y librerias de samples instrumentales CC0 (VSCO 2 CE, VCSL, Karoryfer). No se empleo RLHF ni DPO, al no ser un modelo generativo. El runtime incluye un resampler polifasico Hann-sinc en PyTorch puro y un banco de filtros mel Slaney propio (diferencia maxima frente a librosa de 1,86e-9), sin dependencias de librosa, scipy ni torchaudio en inferencia.

## Capacidades

- Deteccion de voz humana (clase voice) en ventanas de 3,0 s.
- Deteccion de habla (clase speech) incluso bajo musica a -10 dB y -20 dB.
- Deteccion de canto (clase sing) con recall del 93,21% en SNR >= -8 dB.
- Discriminacion frente a instrumentos solistas duros (saxofon, flauta, violin, sintetizador) con tasa de falsos positivos del 0,0000 en el conjunto de prueba.
- Salida de tres logits independientes convertibles a probabilidad mediante sigmoide.
- Inferencia en CPU sin dependencias de audio pesadas.
- No soporta tool calling, agentes, vision, audio generativo ni razonamiento multi-paso: es un clasificador de audio, no un LLM.

## Casos de uso

- Control de calidad en generacion musical: verificar que las salidas de modelos generativos instrumentales no contienen vocalizaciones o silabas filtradas, usando las tres probabilidades como filtro de rechazo antes de publicar el audio.
- Filtrado de datasets musicales: clasificar grandes catalogos para separar pistas puramente instrumentales de aquellas con voz o canto, aprovechando la baja tasa de falsos positivos en instrumentos solistas.
- Deteccion de habla bajo musica: localizar segmentos hablados en podcasts musicales, radios o contenido mixto a SNR de -10 dB y -20 dB, donde el modelo alcanza el 100% de deteccion.
- Segmentacion de stems vocales en pipelines MIR: validar la calidad de la separacion de fuentes comprobando la coherencia entre el stem vocal y la mezcla mediante el canal 2.
- Moderacion de contenido y catalogacion: etiquetar automaticamente pistas con canto para sistemas de recomendacion o gestion de derechos, con inferencia en CPU a bajo coste.
- Monitorizacion en produccion musical: integrar el detector en cadenas de renderizado para alertar cuando una pista etiquetada como instrumental contiene voz, con verificacion SHA-256 de los pesos en la carga.
- Investigacion en MIR: usar el modelo como baseline reproducible y auditable (sin AudioSet) para experimentos de deteccion de voz cantada.

## Benchmarks y rendimiento

| Split / condicion | Metrica |
|---|---|
| Test held-out (n = 500 clips de 3,0 s, SNR entre -22 dB y +8 dB) | ROC-AUC 0,9467 / PR-AUC 0,9600 / Precision 97,09% |
| Recall en SNR >= -8 dB y voces solistas | 93,21% |
| Recall global (hasta -22 dB) | 80,0% |
| Tasa de falsos positivos en leads solistas duros (sax, flauta, violin, sintetizador) | 0,0000 (0/46 test, 0/52 val, 0/4 masters out-of-sample) |
| Deteccion de habla bajo musica (piano y synthwave a -10 dB y -20 dB) | 100% (voice_max = 0,966 - 0,994) |

No se han publicado resultados comparativos frente a otros modelos de deteccion de voz en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 100 MB en FP32; el modelo cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU; cualquier RTX 4090, A100 o H100 lo ejecuta con latencia despreciable. En CPU es viable para lotes grandes.
- Cabe en cualquier GPU consumer (e incluso en entornos sin GPU).
- Opciones de despliegue: PyTorch nativo mediante el paquete `voicedetect` (`from_pretrained`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada; el tamano de 1,66M parametros sugiere inferencia en milisegundos por ventana en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| elemusic-voicedetect-v1 | 1,66M | 3,0 s a 16 kHz | CNN 2D SE + pooling atencional, sin AudioSet | Apache 2.0 | Hugging Face |
| Clasificadores de eventos de audio tipo AudioSet (p. ej. PANNs, AST) | decenas de millones | variable | CNN/transformer preentrenado en YouTube AudioSet | variable, a menudo no comercial | Hugging Face |
| Detectores de voz cantada especializados (p. ej. basados en VocalSet) | variable | variable | CNN sobre mel-espectrogramas | variable | variable |

No se dispone de datos de rendimiento comparativos directos en la informacion proporcionada.

## Limitaciones y advertencias

- Diseno de dos entradas: requiere un stem vocal separado y la mezcla completa a 16 kHz. Pasar audio sin separar en ambos canales degrada la precision porque el canal 2 mide energia relativa stem-a-mezcla.
- SNR muy bajo (< -18 dB): los pads vocales de fondo muy tenues tienen menor recall (80,0% global frente a 93,21% en SNR >= -8 dB).
- Calibrado para separacion de 4 stems tipo Spleeter; otros separadores pueden alterar la calibracion del canal 2.
- Solo declarado para ingles en la model card; la deteccion de habla en otros idiomas no esta validada.
- Riesgo de alucinacion no aplicable (no es generativo), pero si de falsos negativos en mezclas con voces extremadamente procesadas o coros densos.
- Licencia Apache 2.0 permite uso comercial, pero las atribuciones de datos de entrenamiento (VocalSet, LibriSpeech) deben respetarse segun sus propias licencias CC BY 4.0.
- Modelo con 0 likes y 142 descargas en el momento de la ficha: ecosistema y validacion externa limitados.

## Enlaces

- Hugging Face: https://huggingface.co/elemusic/elemusic-voicedetect-v1
- Repositorio GitHub: https://github.com/eleMusicLabs/elemusic-voicedetect
- Perfil de la organizacion: https://github.com/eleMusicLabs
- Dataset VocalSet (Zenodo 1203819): https://zenodo.org/record/1203819
- Dataset LibriSpeech (OpenSLR SLR31): https://www.openslr.org/31/
- Paper Spleeter (JOSS 2020): https://doi.org/10.21105/joss.02154
- Paper VocalSet (ISMIR 2018): https://archives.ismir.net/ismir2018/paper/000167.pdf
- Paper LibriSpeech (ICASSP 2015): https://doi.org/10.1109/ICASSP.2015.7178964
