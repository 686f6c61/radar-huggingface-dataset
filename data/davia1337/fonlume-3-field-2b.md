# davia1337/Fonlume-3-Field-2B

## Resumen

Fonlume 3 Field 2B (etiquetado internamente como S8) es un adaptador LoRA experimental de reconocimiento automatico del habla (ASR) para portugues e ingles, construido sobre el modelo CohereLabs/cohere-transcribe-2.0. Lo desarrolla el usuario independiente davia1337 y se distribuye en formato MLX, pensado para ejecutarse en Apple Silicon. Continua el trabajo de adaptadores previos de la misma familia (S7, Fonlume-3-Robust-2B) anadiendo 1.504 grabaciones publicas de Google FLEURS y PolyAI MINDS-14.

El modelo no es un ASR completo e independiente, sino un adaptador que se aplica sobre un reconocedor base ya entrenado. Su proposito es ajustar finamente el comportamiento del modelo base en dominios concretos (lectura de voz, conversacion telefonica, acentos) sin reentrenar el modelo entero. La relevancia es limitada: el propio autor recomienda mantener el reconocedor base como opcion por defecto, ya que las mejoras medidas son marginales y estadisticamente no significativas.

La arquitectura subyacente es la del modelo base Cohere Transcribe 2.0 (no se detalla en la informacion disponible), con un tamano nominal de 2B parametros en el nombre del repositorio. El contexto de audio por clip esta limitado a unos 35 segundos en el flujo de demostracion descrito. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre CohereLabs/cohere-transcribe-2.0 (arquitectura del base no detallada) |
| Parametros totales | 2B (segun nombre del modelo; no confirmado en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | audio mono 16 kHz de hasta 35 segundos por clip en el flujo de demo; limite de 112 tokens en decodificacion MLX y 192 tokens por chunk en BF16 |
| Tipos de cuantizacion | base MLX de 6 bits (mlx-community/cohere-transcribe-2.0-6bit); BF16 para el modelo original |
| Idiomas soportados | portugues (pt) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (adaptador LoRA); el base original en BF16 safetensors |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA que se acopla al reconocedor Cohere Transcribe 2.0. La model card no describe la arquitectura interna del modelo base (transformer encoder-decoder, Conformer u otra), por lo que este dato no esta disponible. El adaptador se entrena sobre estados compartidos del encoder del base, segun se deduce de la seccion de evaluacion en BF16 ("shared encoder states").

El entrenamiento parte de 1.504 grabaciones publicas adicionales respecto a la version S7: datos de Google FLEURS y PolyAI MINDS-14, ademas de los datasets ya usados en iteraciones previas (davia1337/Fonlume-3-Readings-128h, facebook/multilingual_librispeech, openslr/librispeech_asr). No se especifica el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO. La decodificacion es greedy en modo verbatim, con idioma conocido de antemano y limite de tokens; no se menciona decodificacion especulativa ni tecnicas de attention lineal.

## Capacidades

- Transcripcion de voz a texto en portugues e ingles, con soporte de acentos y digitos.
- Reconocimiento de habla leida (audiobooks, corpus FLEURS) y de habla conversacional (llamadas telefonicas, corpus MINDS-14).
- Manejo de ruido de fondo moderado: se evalua con ruido gaussiano deterministico a 12 dB de SNR.
- Decodificacion verbatim con puntuacion opcional (en la evaluacion BF16 se usa puntuacion; la calidad de puntuacion requiere evaluacion separada).
- Deteccion de silencio digital (digital silence gate) en el runner de evaluacion.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio mas alla de la transcripcion.

## Casos de uso

- Dictado local en Apple Silicon: el adaptador se ejecuta en formato MLX sobre el base de 6 bits, lo que permite transcripcion en el dispositivo sin enviar audio a la nube. Adecuado para entornos con requisitos de privacidad.
- Transcripcion de reuniones y llamadas en portugues: el ajuste sobre MINDS-14 y FLEURS mejora ligeramente el manejo de habla conversacional brasilena, aunque las ganancias medidas son marginales.
- Subtitulado de audiolibros y contenido leido: el modelo se evaluo sobre corpus de habla leida (MLS Portuguese, LibriSpeech test-other) con WER en torno al 3 %, lo que lo hace util para generar transcripciones base que luego se revisan.
- Prototipado de pipelines ASR bilingues pt/en: permite comparar rapidamente el comportamiento del base frente al adaptado en un mismo entorno MLX.
- Investigacion sobre adaptadores LoRA en ASR: sirve como caso de estudio reproducible de ajuste fino con evaluacion pareada y bootstrap.
- Evaluacion de robustez frente a ruido: el conjunto de pruebas con ruido a 12 dB permite medir degradacion en condiciones controladas antes de desplegar en produccion.
- No se recomienda como reconocedor por defecto en produccion: el propio autor indica mantener el base como opcion predeterminada.

## Benchmarks y rendimiento

Resultados en Apple Silicon con base MLX de 6 bits (WER y CER, comparacion base frente a S8):

| Muestra | Clips | Errores de palabra (base a S8) | WER (base a S8) | CER (base a S8) |
|---|---:|---:|---:|---:|
| NURC-SP portugues | 100 | 132 a 127 | 6,893 % a 6,632 % | 4,577 % a 4,418 % |
| EdAcc ingles, participante etiquetado brasileno | 16 | 36 a 37 | 10,000 % a 10,278 % | 7,272 % a 7,396 % |
| EdAcc ingles, interlocutor | 16 | 22 a 26 | 7,885 % a 9,319 % | 6,129 % a 6,749 % |

Resultados en NVIDIA RTX 5090 con modelo BF16 original:

| Test | Clips | Errores (base a S8) | WER base | WER S8 | Cambio (pp) con IC 95 % |
|---|---:|---:|---:|---:|---:|
| FLEURS portugues brasileno | 919 | 624 a 626 | 2,906 % | 2,916 % | +0,009 [−0,014, +0,033] |
| FLEURS ingles US | 647 | 530 a 527 | 3,637 % | 3,617 % | −0,021 [−0,061, +0,007] |
| FLEURS portugues, 12 dB | 919 | 675 a 678 | 3,144 % | 3,158 % | +0,014 [−0,015, +0,049] |
| FLEURS ingles, 12 dB | 647 | 583 a 577 | 4,001 % | 3,960 % | −0,041 [−0,111, +0,020] |
| MLS portugues test | 871 | 1.073 a 1.070 | 3,375 % | 3,365 % | −0,009 [−0,028, +0,008] |
| LibriSpeech test-other | 2.939 | 1.549 a 1.550 | 2,921 % | 2,923 % | +0,002 [−0,020, +0,024] |

Los seis intervalos de confianza incluyen el cero, por lo que ninguna diferencia es estadisticamente significativa. Los scores son especificos del proyecto y no son aptos para comparaciones en leaderboards.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El base de 2B en BF16 requiere aproximadamente 4-5 GB; el adaptador LoRA anade una cantidad marginal. En MLX de 6 bits el consumo baja de forma sustancial.
- GPU recomendadas: Apple Silicon (flujo principal, formato MLX); NVIDIA RTX 5090 para la evaluacion en BF16. Otras GPU no se mencionan.
- Cabe en GPU de consumo: si, en Apple Silicon con MLX de 6 bits; en NVIDIA consumer (por ejemplo RTX 4090) el base de 2B en BF16 o cuantizado es viable, aunque no se documenta.
- Opciones de despliegue: MLX (libreria principal), demo local en Python 3.12 con uv. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Fonlume 3 Field 2B (S8) | 2B (nominal) | ~35 s de audio por clip | pt, en | Apache 2.0 | Adaptador LoRA experimental, MLX |
| CohereLabs/cohere-transcribe-2.0 | no disponible | no disponible | no disponible | no disponible | Modelo base; recomendado como opcion por defecto por el propio autor |
| Fonlume-3-Robust-2B (S7) | 2B (nominal) | ~35 s de audio por clip | pt, en | Apache 2.0 | Iteracion previa; errores en las mismas muestras: 128, 37 y 22 |

No se dispone de datos de benchmarks comparativos con otros modelos ASR de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Las mejoras frente al base son marginales y no significativas estadisticamente: todos los intervalos de confianza al 95 % incluyen el cero.
- El autor recomienda explicitamente mantener el reconocedor base como opcion por defecto.
- Riesgo de errores en nombres, numeros y negaciones: se debe verificar la transcripcion contra el audio antes de usarla.
- Las muestras de evaluacion son limitadas: una sola llamada de EdAcc no permite establecer un efecto general para ingles con acento.
- No se cubren dictado con mezcla de idiomas, uso con microfono en vivo ni silencio.
- Los tests de lectura no verifican calidad de puntuacion; requiere evaluacion separada.
- Los conjuntos de test se han usado en experimentos anteriores, lo que puede introducir sesgo de seleccion.
- Los datos de entrenamiento pueden solaparse con los de evaluacion: no se encontraron hashes PCM coincidentes ni referencias normalizadas completas en los manifiestos, pero otras codificaciones, casi duplicados y el preentrenamiento upstream no estan verificados.
- Licencia Apache 2.0 permite uso comercial, pero el caracter experimental y las limitaciones de rendimiento desaconsejan su uso en produccion sin validacion propia.
- Solo soporta portugues e ingles; no hay soporte multilingue amplio.
- Formato MLX limita el despliegue fuera del ecosistema Apple Silicon, salvo que se convierta el adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davia1337/Fonlume-3-Field-2B
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Base MLX de 6 bits: https://huggingface.co/mlx-community/cohere-transcribe-2.0-6bit/tree/5084d9c8cb806833dbd92568fb333dfb12a4c49a
- Version previa S7: https://huggingface.co/davia1337/Fonlume-3-Robust-2B
- Demo local en Python: https://github.com/davi-1337/fonlume-3-demo
- Repositorio del proyecto: https://github.com/davi-1337/nexo-model
- Codigo de evaluacion: https://github.com/davi-1337/nexo-model/blob/7616bd3d7f38a7c193a8acc705f5b4223de786c1/lab/asrbench/transfer_s8.py
- Coleccion de todos los releases Fonlume 3: https://huggingface.co/collections/davia1337/fonlume-3-6b1f40ce71bfb89b06122bc1
- Dataset Fonlume-3-Readings-128h: https://huggingface.co/datasets/davia1337/Fonlume-3-Readings-128h
- Dataset Google FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset PolyAI MINDS-14: https://huggingface.co/datasets/PolyAI/minds14
- Dataset Multilingual LibriSpeech: https://huggingface.co/datasets/facebook/multilingual_librispeech
- Dataset LibriSpeech ASR: https://huggingface.co/datasets/openslr/librispeech_asr
- Dataset Tarsila-ASR: https://huggingface.co/datasets/nilc-nlp/TARSILA-ASR
- Corpus EdAcc: https://doi.org/10.7488/ds/7914
