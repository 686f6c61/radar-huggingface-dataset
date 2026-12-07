# kumargulshan/wav2vec2-base-ls100-noise-aug

## Resumen

wav2vec2-base-ls100-noise-aug es un modelo de reconocimiento automatico del habla (ASR) en ingles desarrollado por el usuario kumargulshan en el marco de un proyecto academico del DS & AI Lab (noviembre de 2026). Se trata de un fine-tuning de `facebook/wav2vec2-base` (95 M de parametros) sobre las 100,6 horas de LibriSpeech train-clean-100, con un cabezal CTC a nivel de caracter y un regimen de aumento de datos orientado a la robustez frente al ruido. El modelo forma parte de un estudio comparativo sobre ASR robusto al ruido con marcado de errores a nivel de palabra, y esta identificado como "Model B" dentro de la familia de variantes publicadas por el mismo autor.

La relevancia practica del modelo reside en su entrenamiento con aumento de ruido: el 80 % de las locuciones se mezclaron con ruido blanco, rosa, MUSAN noise y MUSAN music a relaciones senal-ruido de 0 a 20 dB, mientras que el 20 % restante se mantuvo limpio. Esto lo posiciona como una alternativa ligera (94,4 M de parametros, repo de 0,4 GB) para escenarios de transcripcion en entornos con ruido de fondo moderado, sin renunciar a un rendimiento razonable en audio limpio.

Con solo 100 horas de datos etiquetados, el modelo alcanza un WER del 6,19 % en test-clean y del 13,08 % en test-other en decodificacion greedy, que bajan al 3,70 % y 8,85 % respectivamente al aplicar un modelo de lenguaje de 4-gramas de LibriSpeech. Su licencia Apache-2.0 y su compatibilidad con la libreria transformers lo hacen facilmente desplegable en pipelines existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (transformer convolucional + encoder transformer, cabezal CTC) |
| Parametros totales | 94.396.320 (94,4 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada; entrenado con lotes de hasta 640 s) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/bf16; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura wav2vec2 original: un extractor de caracteristicas convolucional (CNN) que convierte la forma de onda de audio a 16 kHz en representaciones latentes, seguido de un encoder transformer y un cabezal de clasificacion CTC a nivel de caracter. El vocabulario de salida es el mismo de `facebook/wav2vec2-base-960h`: 32 simbolos (A-Z, apostrofo y delimitador de palabra `|`). El encoder CNN se mantuvo congelado durante el fine-tuning, y se aplico LayerDrop 0.1 junto con enmascaramiento estilo SpecAugment (tiempo p=0,4 con span 10; frecuencia p=0,1 con span 64).

El entrenamiento partio de `facebook/wav2vec2-base` y uso LibriSpeech train-clean-100 (100,6 h) durante 36.000 pasos (aproximadamente 59,5 epocas), con learning rate pico de 5e-5, calentamiento del 8 %, decaimiento lineal y semilla 42. El aumento de datos consistio en mezclar el 80 % de las locuciones con ruido (blanco, rosa, MUSAN noise y MUSAN music) a SNR de 0 a 20 dB, dejando el 20 % restante limpio. Se uso el optimizador AdamW (beta 0,9/0,98, weight decay 0,005), recorte de gradiente 1,0, precision bf16 y lotes agrupados por duracion de hasta 640 s de audio. El checkpoint seleccionado (paso 34.000) fue el de menor WER medio en dev-clean y dev-other, con un WER de desarrollo del 13,32 %. Todo el entrenamiento se ejecuto en una unica NVIDIA L40S.

## Capacidades

- Reconocimiento automatico del habla en ingles sobre audio mono a 16 kHz.
- Transcripcion a nivel de caracter con salida en mayusculas y apostrofos (sin puntuacion ni distincion de mayusculas/minusculas).
- Robustez frente a ruido de fondo: entrenado con ruido blanco, rosa, MUSAN noise y MUSAN music a SNR de 0 a 20 dB.
- Decodificacion con modelo de lenguaje externo: los logits CTC pueden decodificarse con un KenLM de 4-gramas de LibriSpeech mediante `pyctcdecode` (parametros recomendados: alpha 0,8, beta 2,0, beam 50).
- Compatibilidad con el pipeline `automatic-speech-recognition` de transformers y con `Wav2Vec2Processor`/`Wav2Vec2ForCTC`.
- No soporta tool calling, function calling, agentes, vision, audio de salida ni modo de razonamiento extendido.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Transcripcion de audiolibros y contenido narrado: el modelo esta entrenado sobre LibriSpeech (voz de audiolibro), por lo que es adecuado para convertir narraciones en texto con un WER del 3,70 % en test-clean al usar el modelo de lenguaje de 4-gramas.
- Subtitulado de grabaciones con ruido de fondo moderado: gracias al aumento de ruido durante el entrenamiento, puede transcribir entrevistas o grabaciones con ruido blanco o ambiental a SNR de 5 a 20 dB con un WER agrupado del 11,62 % en condiciones ruidosas.
- Preprocesado de pipelines de NLP: transcripcion rapida de audio para alimentar sistemas de analisis de texto, busqueda o indexacion, aprovechando su tamano reducido (0,4 GB) y su integracion nativa en transformers.
- Prototipado e investigacion en ASR: modelo de referencia ligero para experimentos de robustez al ruido, comparacion de tecnicas de aumento de datos o evaluacion de decodificadores CTC con KenLM.
- Despliegue en entornos con recursos limitados: sus 94,4 M de parametros permiten inferencia en CPU o en GPU de consumo, lo que facilita su uso en dispositivos edge o servidores sin aceleradores dedicados.
- Deteccion y marcado de errores de transcripcion: en el contexto del estudio original (marcado de errores a nivel de palabra), el modelo puede servir como base para sistemas que identifiquen segmentos de baja confianza en la transcripcion.
- Generacion de datos etiquetados para entrenamiento: transcripcion automatica de corpus de audio para crear datasets de texto alineado con habla.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo en la model card (no verificados de forma independiente):

| Conjunto / condicion | WER greedy (%) | WER + 4-gram LM (%) |
|---|---|---|
| LibriSpeech test-clean | 6,19 | 3,70 |
| LibriSpeech test-other | 13,08 | 8,85 |
| Todas las condiciones ruidosas (agrupadas) | no disponible | 11,62 |
| Ruido blanco, 0-5 dB | 29,09 | 22,79 |
| Ruido rosa, 0-5 dB | 23,20 | 17,63 |
| Ruido marron, 0-5 dB (tipo no visto) | 10,02 | 6,55 |
| Sonidos ESC-50, 0-5 dB (tipo no visto) | 20,12 | 15,09 |

La evaluacion se realizo sobre LibriSpeech test-clean y test-other (5.559 locuciones) en 17 condiciones: audio limpio y ruido blanco, rosa, marron y sonidos ambientales ESC-50 a SNR de 0, 5, 10, 15 y 20 dB (94.503 pares locucion-condicion, 182,7 h). El ruido marron y ESC-50 nunca se usaron en entrenamiento. El ruido se mezclo con semillas fijas por locucion para que todos los modelos vieran el mismo audio.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los 94,4 M de parametros; en la practica, el modelo completo ocupa unos 0,4 GB en disco y puede cargarse en GPU de consumo con amplio margen.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor entreno en una NVIDIA L40S, pero para inferencia basta con una GTX 1650, RTX 3060, RTX 4090 o equivalente. Tambien es viable en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna e incluso en CPUs convencionales para audio de duracion moderada.
- Opciones de despliegue: transformers (`Wav2Vec2ForCTC` + `Wav2Vec2Processor`), pipeline `automatic-speech-recognition`, y potencialmente llama.cpp/Ollama no aplican (no es un modelo de lenguaje); para servir en produccion se puede usar un servidor Python con transformers o TGI si se adapta el pipeline de audio.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / datos | WER test-clean (greedy) | WER test-other (greedy) | Licencia |
|---|---|---|---|---|---|
| wav2vec2-base-ls100-noise-aug (este modelo) | 94,4 M | 100,6 h + ruido | 6,19 % | 13,08 % | Apache-2.0 |
| facebook/wav2vec2-base-960h | 94,4 M | 960 h limpias | no disponible en la informacion | no disponible en la informacion | Apache-2.0 |
| kumargulshan/wav2vec2-base-ls100-clean (Model A) | 94,4 M | 100,6 h limpias | no disponible en la informacion | no disponible en la informacion | Apache-2.0 |
| kumargulshan/wav2vec2-base-ls960-noise-robust (B960_rev) | 94,4 M | 960 h + ruido, reverberacion, velocidad, telefono | no disponible en la informacion | no disponible en la informacion | Apache-2.0 |

No se dispone de resultados de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparacion cuantitativa de rendimiento queda limitada a los datos del propio modelo.

## Limitaciones y advertencias

- Solo reconoce habla en ingles de audiolibros (LibriSpeech); el habla conversacional, con acento marcado o en campo lejano no ha sido evaluada.
- El ruido se anade de forma sintetica; no se evaluaron grabaciones con hablantes solapados.
- El ruido de banda ancha a SNR muy baja (0 dB o inferior) sigue siendo dificil (WER del 29,09 % en ruido blanco a 0-5 dB en greedy).
- La salida no incluye puntuacion ni distincion entre mayusculas y minusculas.
- Riesgo de alucinacion en segmentos de audio con ruido extremo o silencio, comun en modelos CTC; conviene validar la salida en produccion.
- Sesgos conocidos: no se documentan en la informacion proporcionada, pero al entrenarse solo con LibriSpeech (audiolibros en ingles) puede tener sesgo hacia ese dominio y acento.
- Licencia Apache-2.0, que permite uso comercial; los datos de entrenamiento son LibriSpeech (CC BY 4.0) y MUSAN, cuyas condiciones deben respetarse.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kumargulshan/wav2vec2-base-ls100-noise-aug
- Variante con lr 1e-4: https://huggingface.co/kumargulshan/wav2vec2-base-ls100-noise-aug-lr1e-4
- Modelo B960_rev (960 h, ruido + reverberacion): https://huggingface.co/kumargulshan/wav2vec2-base-ls960-noise-robust
- Modelo B960_rev_s2 (semilla 7): https://huggingface.co/kumargulshan/wav2vec2-base-ls960-noise-robust-seed7
- Modelo B460 (464 h + ruido): https://huggingface.co/kumargulshan/wav2vec2-base-ls460-noise-aug
- Modelo A_clean (100 h, baseline limpio): https://huggingface.co/kumargulshan/wav2vec2-base-ls100-clean
- Modelo base: https://huggingface.co/facebook/wav2vec2-base
- Paper de referencia sobre wav2vec2 robusto al ruido: https://arxiv.org/abs/2201.08930
- Espejo del modelo en Pirate Face: https://pirateface.co/kumargulshan/wav2vec2-base-ls100-noise-aug
