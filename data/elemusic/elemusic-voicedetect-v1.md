# elemusic/elemusic-voicedetect-v1

## Resumen

elemusic-voicedetect-v1 es un detector neuronal compacto desarrollado por eleMusic Labs para clasificar ventanas de audio de 3,0 segundos en tres categorias: voz humana (voice), habla (speech) y canto (sing). El modelo aborda un problema concreto en pipelines de generacion musical: los modelos generativos instrumentales a menudo filtran vocalizaciones sin palabras, formantes corales o silabas habladas en sus salidas, y los clasificadores genericos de eventos de audio preentrenados en AudioSet confunden con frecuencia instrumentos solistas expresivos (saxofon, flauta, violin, violonchelo, metales con sordina) con voz cantada.

Con solo 1.668.659 parametros y un peso de 6,38 MiB en FP32, el modelo esta entrenado desde inicializacion aleatoria exclusivamente sobre datos auditables (CC BY 4.0, CC0 1.0 y audio sintetico), sin YouTube, sin AudioSet, sin ImageNet, sin MUSDB18 y sin destilacion de profesor. Esta restriccion de procedencia lo hace especialmente atractivo para uso comercial y para auditorias de licencia.

La arquitectura combina bloques 2D Residual Squeeze-and-Excitation con pooling temporal multi-escala atento sobre una entrada de tres canales (stem vocal separado, mezcla completa y energia relativa stem-mezcla), operando a 16 kHz con resolucion de aproximadamente 80 ms por frame.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN 2D con bloques Residual Squeeze-and-Excitation + Attentive Multi-Scale Temporal Pooling |
| Parametros totales | 1.668.659 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana fija de 3,0 s (48.000 muestras a 16 kHz) |
| Tipos de cuantizacion | no disponible (pesos publicados en FP32) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (6,38 MiB FP32) |

## Arquitectura y entrenamiento

La entrada del modelo es un tensor de forma (B, 3, 64, 300) por cada ventana de 3,0 s a 16 kHz. El canal 0 contiene el log-mel dB Slaney de 64 bins del stem vocal separado (calibrado para separacion de 4 stems tipo MIT Spleeter, normalizado RMS conjuntamente con la mezcla); el canal 1 contiene el log-mel dB de la mezcla estereo convertida a mono; y el canal 2 codifica la energia relativa por bin entre stem y mezcla (vocals_mel_db - mix_mel_db). El backbone aplica bloques 2D Residual Squeeze-and-Excitation con progresion de canales 40 -> 64 -> 112 -> 160, preservando 38 frames temporales (unos 80 ms de resolucion), un colapso de frecuencia aprendido de 8 bandas (224 canales), una convolucion de contexto temporal agrupada (ventana de unos 240 ms, adecuada para silabas y vibrato), cabezas duales de clip y frame, y pooling estadistico atento mas top-4 peak burst pooling que produce logits para [voice, speech, sing].

El entrenamiento parte de inicializacion aleatoria y usa exclusivamente VocalSet v1.1 (CC BY 4.0, particionado estrictamente por cantante), LibriSpeech ASR dev-clean-2 (CC BY 4.0, particionado estrictamente por hablante), librerias de samples instrumentales CC0 1.0 (VSCO 2 CE, VCSL, Karoryfer) y audio sintetico. La separacion de stems se realiza con Deezer Spleeter (MIT). No hay RLHF ni DPO: es un clasificador supervisado multi-etiqueta con salida sigmoide. El runtime incluye un resampler polifasico Hann-sinc y un banco de filtros mel Slaney implementados en PyTorch puro (diferencia maxima absoluta frente a librosa de 1,86e-9), sin dependencias de librosa, scipy ni torchaudio.

## Capacidades

- Deteccion de voz humana, habla y canto en ventanas de 3,0 s mediante tres logits independientes con activacion sigmoide.
- Discriminacion frente a instrumentos solistas expresivos: tasa de falsos positivos de 0,0000 en leads duros (saxofon, flauta, violin, sintetizador).
- Deteccion de habla bajo musica a -10 dB y -20 dB SNR (100% en pruebas con piano y synthwave).
- Funcionamiento robusto en rangos de SNR de -22 dB a +8 dB.
- Inferencia en CPU sin dependencias de audio pesadas (solo PyTorch).
- Verificacion SHA-256 de pesos en la descarga desde Hugging Face Hub.
- No soporta tool calling, agentes, vision, audio generativo ni razonamiento multi-paso: es un clasificador de audio puro.

## Casos de uso

- Control de calidad en generacion musical: verificar que las salidas de modelos generativos instrumentales no contienen vocalizaciones filtradas, usando el canal de stem y mezcla para puntuar cada ventana de 3 s antes de publicar el audio.
- Filtrado de datasets musicales: descartar pistas con voz cantada o hablada en corpus destinados a entrenamiento de modelos instrumentales, aprovechando la ventana corta y el bajo coste computacional (1,66 M de parametros).
- Etiquetado de bibliotecas de samples: clasificar automaticamente samples instrumentales frente a vocales en catalogos de librerias CC0, reduciendo la revision manual.
- Monitorizacion de emisiones de radio o podcast: detectar segmentos con habla o canto bajo musica de fondo para indexacion o generacion de capitulos.
- Preprocesado para separacion de fuentes: usar las puntuaciones de voz como senal auxiliar para decidir cuando aplicar separacion de stems o para validar la calidad de la separacion de Spleeter.
- Investigacion en MIR (music information retrieval): servir como baseline ligero y auditable para tareas de deteccion de voz cantada, con procedencia de datos verificable para publicaciones.
- Moderacion de contenido en plataformas UGC: identificar presencia de voz o canto en clips cortos con un modelo que cabe en cualquier CPU de servidor.

## Benchmarks y rendimiento

| Split / condicion | Metrica |
|---|---|
| Test reservado (n = 500 clips de 3,0 s, SNR de -22 dB a +8 dB) | 0,9467 ROC-AUC / 0,9600 PR-AUC / 97,09% precision |
| Recall en SNR >= -8 dB y vocales solistas | 93,21% |
| Recall global en todos los SNR hasta -22 dB | 80,0% |
| Tasa de falsos positivos en leads solistas duros (sax, flauta, violin, sintetizador) | 0,0000 (0/46 test, 0/52 val, 0/4 masters out-of-sample) |
| Deteccion de habla bajo musica (-10 dB y -20 dB bajo piano y synthwave) | 100% (voice_max = 0,966 - 0,994) |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 100 MB en FP32 para inferencia (6,38 MiB de pesos mas activaciones de una ventana de 3 s); no requiere GPU.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; no es necesario A100, H100 ni RTX 4090. Funciona en CPU de forma nativa.
- Cabe en cualquier GPU consumer, incluida una GTX 1050 o una iGPU moderna, y en Raspberry Pi para inferencia por lotes pequenos.
- Opciones de despliegue: PyTorch nativo mediante `from_pretrained` del paquete `voicedetect`; exportable a ONNX o TorchScript para servir con FastAPI o Triton. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplica a clasificadores de audio).
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera del orden de milisegundos por ventana en CPU, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Tarea | Licencia | Procedencia de datos |
|---|---|---|---|---|---|
| elemusic-voicedetect-v1 | 1,66 M | 3,0 s fijas | Deteccion de voz/habla/canto | Apache 2.0 | CC BY 4.0, CC0, sintetico |
| PANNs (CNN14) | ~80 M | variable | Clasificacion de eventos de audio (incluye voz) | Apache 2.0 (pesos) | AudioSet (YouTube) |
| YAMNet | ~3,7 M | variable | Clasificacion de eventos de audio | Apache 2.0 | AudioSet (YouTube) |
| AST (Audio Spectrogram Transformer) | ~87 M | variable | Clasificacion de audio | BSD-3 | AudioSet, ImageNet |

Los modelos basados en AudioSet ofrecen categorias mas amplias pero arrastran procedencia de datos ambigua y confunden con frecuencia instrumentos solistas con voz cantada, segun la model card. elemusic-voicedetect-v1 prioriza precision en la tarea vocal con datos auditables, a costa de un alcance mucho mas estrecho.

## Limitaciones y advertencias

- Diseno de dos entradas: requiere un stem vocal separado y la mezcla completa a 16 kHz. Pasar audio sin separar en ambos canales degrada la precision porque el canal 2 mide energia relativa stem-mezcla.
- Calibrado para separacion de 4 stems tipo Spleeter; otros separadores pueden alterar la distribucion de entrada.
- Recall reducido en SNR muy bajo (< -18 dB): 80,0% global frente a 93,21% en SNR >= -8 dB. Los pads vocales de fondo muy tenues se detectan peor.
- Solo idioma ingles declarado; el comportamiento en otros idiomas no esta documentado.
- Riesgo de alucinacion no aplica (es un clasificador), pero las puntuaciones sigmoide no estan calibradas como probabilidades absolutas fuera del dominio de entrenamiento.
- Sesgos conocidos: el dataset de canto (VocalSet) cubre 20 cantantes y ejercicios vocales, no repertorio comercial amplio; el de habla (LibriSpeech) es lectura de audiolibros en ingles, no conversacion espontanea.
- Licencia Apache 2.0 permite uso comercial, pero conviene conservar las atribuciones de los datasets de entrenamiento (VocalSet, LibriSpeech, Spleeter, VSCO 2 CE, VCSL, Karoryfer) segun sus propias licencias.
- No es un modelo generativo ni de razonamiento: no debe usarse para tareas fuera de la clasificacion de audio.

## Enlaces

- Hugging Face: https://huggingface.co/elemusic/elemusic-voicedetect-v1
- Repositorio GitHub: https://github.com/eleMusicLabs/elemusic-voicedetect
- CI del proyecto: https://github.com/eleMusicLabs/elemusic-voicedetect/actions/workflows/ci.yml
- VocalSet (Zenodo 1203819): https://zenodo.org/record/1203819
- LibriSpeech (OpenSLR SLR31): https://www.openslr.org/31/
- Spleeter (JOSS 2020): https://github.com/deezer/spleeter
- VSCO 2 CE: https://versilian-studios.com/vsco-community/
- VCSL: https://versilian-studios.com/vcsl/
- Karoryfer Samples: https://karoryfer.com/
