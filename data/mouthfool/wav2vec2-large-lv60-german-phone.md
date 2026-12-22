# mouthfool/wav2vec2-large-lv60-german-phone

## Resumen

wav2vec2-large-lv60-german-phone es un modelo de reconocimiento de fonemas (phone recognition) para aleman, desarrollado por el usuario mouthfool como componente del juego de pronunciacion Mouthful. Se obtiene mediante fine-tuning de facebook/wav2vec2-lv-60-espeak-cv-ft, un modelo wav2vec2-large preentrenado con Libri-Light y ajustado con Common Voice, sobre el que se aplica un ajuste adicional con datos alemanes de FLEURS y Common Voice 17.0 (aproximadamente 80 horas en total).

El modelo emite tokens en alfabeto fonetico internacional (IPA), usando el mismo vocabulario que su modelo base, lo que permite obtener transcripciones foneticas a nivel de sonido en lugar de texto ortografico. Con 315,8 millones de parametros y licencia Apache-2.0, es relevante para tareas de evaluacion de pronunciacion, sintesis y analisis fonetico en aleman, donde los modelos de reconocimiento de habla convencionales (ASR) no ofrecen granularidad fonetica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (transformer encoder sobre representaciones convolucionales de audio) |
| Parametros totales | 315.840.520 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio; wav2vec2-large procesa segmentos de audio, sin contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | aleman (de) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura wav2vec2-large: una pila de capas convolucionales que extraen representaciones del audio seguida de un transformer encoder, con una cabeza de clasificacion que predice tokens foneticos IPA. El modelo base facebook/wav2vec2-lv-60-espeak-cv-ft fue preentrenado con Libri-Light y ajustado con Common Voice, y este checkpoint anade un fine-tuning especifico para aleman.

El ajuste se realizo con aproximadamente 80 horas de datos de licencia abierta: FLEURS aleman (CC BY 4.0, Google) y Common Voice aleman (CC0, Mozilla). El autor indica que no se uso ningun corpus privado ni de solo investigacion. El error fonetico (phone error rate) en clips de evaluacion de FLEURS es del 12,7 % frente a transcripciones de eSpeak NG. No se documentan tecnicas adicionales como RLHF, DPO o decodificacion especulativa.

## Capacidades

- Reconocimiento de fonemas en aleman con salida en tokens IPA, usando el vocabulario del modelo base.
- Transcripcion fonetica a nivel de sonido, adecuada para evaluacion de pronunciacion.
- Procesamiento de audio de entrada (waveform) mediante el pipeline de wav2vec2.
- No se documenta soporte de tool calling, function calling ni agentes.
- No se documentan capacidades multilingues: el modelo esta entrenado solo para aleman.
- No se documentan modos especiales como thinking mode, vision o audio generativo.

## Casos de uso

- Evaluacion de pronunciacion en aplicaciones de aprendizaje de idiomas: el modelo transcribe el audio del usuario a tokens IPA, que se comparan con la transcripcion de referencia para calcular errores de pronunciacion, tal como hace el juego Mouthful.
- Sistemas de correccion fonetica en tiempo real: al operar sobre segmentos cortos de audio, puede integrarse en un pipeline que detecte fonemas mal pronunciados y devuelva retroalimentacion inmediata.
- Investigacion fonetica y linguistica: permite obtener transcripciones IPA automatizadas de corpus de habla alemana para estudios de variacion fonetica.
- Generacion de datos de entrenamiento para TTS: las transcripciones foneticas pueden usarse como etiquetas para ajustar modelos de sintesis de voz en aleman.
- Analisis de acento y dialectos: al comparar la salida IPA con la pronunciacion estandar, se pueden identificar desviaciones sistematicas en hablantes no nativos o regionales.
- Indexacion y busqueda por contenido fonetico: permite buscar segmentos de audio por su realizacion fonetica en archivos de grabaciones alemanas.
- Prototipado de interfaces de voz: como componente de un pipeline de reconocimiento fonetico para comandos o palabras clave en aleman.

## Benchmarks y rendimiento

| Metrica | Valor | Referencia |
|---|---|---|
| Phone error rate (FLEURS, aleman) | 12,7 % | Transcripciones de eSpeak NG |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 1,3 GB de pesos, mas overhead de activaciones; en fp16/bf16 alrededor de 0,65 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para inferencia en fp16, como RTX 3060, RTX 4090, A100 o H100; el modelo es pequeno y no requiere GPUs de datacenter.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM.
- Opciones de despliegue: transformers (pipeline de wav2vec2), vLLM no aplica (no es un modelo de lenguaje), llama.cpp no aplica; despliegue estandar via PyTorch/Transformers o ONNX.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mouthfool/wav2vec2-large-lv60-german-phone | 315,8 M | no disponible | 12,7 % PER en FLEURS | Apache-2.0 | Hugging Face |
| facebook/wav2vec2-lv-60-espeak-cv-ft | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Modelos ASR alemanes (p. ej. wav2vec2-large-xlsr-53-german) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de benchmarks para los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta entrenado exclusivamente para aleman; no se garantiza su funcionamiento en otros idiomas.
- El error fonetico del 12,7 % implica que aproximadamente uno de cada ocho fonemas puede ser incorrecto, lo que limita su uso en evaluaciones de alta precision sin umbrales de tolerancia.
- La evaluacion se realizo frente a transcripciones de eSpeak NG, no frente a anotaciones humanas, lo que introduce sesgo respecto a la pronunciacion de referencia.
- Riesgo de alucinacion en el sentido de transcripciones foneticas incorrectas en audio con ruido, acentos marcados o habla solapada.
- La licencia Apache-2.0 permite uso comercial, pero exige mantener el aviso de licencia y los creditos del autor al redistribuir.
- No se documentan sesgos especificos ni analisis de robustez frente a ruido o diferentes condiciones de grabacion.
- El modelo tiene pocas descargas (16) y 0 likes en el momento de la consulta, por lo que su validacion por la comunidad es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/mouthfool/wav2vec2-large-lv60-german-phone
- Modelo base: https://huggingface.co/facebook/wav2vec2-lv-60-espeak-cv-ft
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset Common Voice 17.0: https://huggingface.co/datasets/mozilla-foundation/common_voice_17_0
