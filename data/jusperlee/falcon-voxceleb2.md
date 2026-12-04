# JusperLee/Falcon-VoxCeleb2

## Resumen

Falcon (VoxCeleb2) es un modelo de extraccion de hablante objetivo (target speaker extraction) audiovisual y causal, desarrollado por JusperLee y presentado en el articulo "Efficient Streaming Audio-Visual Target Speaker Extraction for Real-World Acoustic Scenes" (NeurIPS 2026). El modelo resuelve el problema de aislar la voz de un hablante concreto en una mezcla de audio, utilizando como pista auxiliar los recortes de boca (mouth crops) del hablante objetivo capturados por camara. A diferencia de los modelos de separacion de fuentes clasicos, que separan todas las fuentes presentes, este modelo se centra en una sola identidad indicada visualmente.

La variante publicada en este repositorio esta entrenada sobre VoxCeleb2-2Mix y comparte arquitectura con el modelo base `JusperLee/Falcon`. El modelo completo pesa 11,72 M de parametros, de los cuales 11,2 M corresponden al codificador de lectura de labios FRCNN, que permanece congelado durante el entrenamiento. La red de audio es `FalconSpeakerContrastive`.

Su relevancia radica en el diseno causal orientado a streaming: puede procesar audio en tiempo real con una latencia acotada, lo que lo hace adecuado para videoconferencia, asistentes de voz y sistemas de captura de audio en escenarios reales con ruido y multiples hablantes. La licencia Apache 2.0 facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Audio-visual causal (red de audio `FalconSpeakerContrastive` + codificador de lectura de labios FRCNN congelado) |
| Parametros totales | 11,72 M (incluye 11,2 M del codificador FRCNN congelado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa ventanas de audio de 2 s a 16 kHz en el ejemplo de uso) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (PyTorch) |

## Arquitectura y entrenamiento

Falcon combina una red de audio causal con un codificador visual de lectura de labios basado en FRCNN. El codificador visual, de 11,2 M de parametros, esta congelado y procesa recortes de boca en escala de grises a 25 fps con resolucion 96x96. La red de audio `FalconSpeakerContrastive` aprende a extraer la voz del hablante objetivo condicionada por la representacion visual, utilizando un enfoque contrastivo. El caracter causal de la arquitectura permite inferencia en streaming sin acceso al futuro de la senal.

El modelo se entrena sobre VoxCeleb2-2Mix, un conjunto derivado de VoxCeleb2 que mezcla dos hablantes por escena. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de audio, la composicion exacta del dataset ni el uso de RLHF o DPO (tecnicas no aplicables habitualmente a tareas de separacion de audio). La innovacion principal es la eficiencia computacional para escenarios acusticos reales con procesamiento en tiempo real.

## Capacidades

- Extraccion de hablante objetivo: aisla la voz de un hablante concreto a partir de una mezcla de audio y sus recortes de boca.
- Separacion de habla audiovisual: utiliza informacion visual (movimiento labial) como pista de condicionamiento.
- Procesamiento causal y streaming: disenado para inferencia en tiempo real con latencia acotada.
- Entrada de audio mono a 16 kHz con ventanas de 2 s en el ejemplo de uso.
- Entrada visual: recortes de boca en escala de grises a 25 fps, 96x96 pixeles.
- Salida: audio de voz del hablante objetivo a la misma frecuencia de muestreo.
- No se documentan capacidades de tool calling, agentes, generacion de texto ni vision general.

## Casos de uso

- Videoconferencia con multiples participantes: el modelo puede aislar la voz del interlocutor activo usando la senal de camara, mejorando la inteligencia artificial de cancelacion de ruido y la diarizacion en tiempo real gracias a su naturaleza causal.
- Asistentes de voz en entornos ruidosos: en un salon o cocina con television de fondo, el modelo extrae la voz del usuario senalado por la camara antes de pasarla al reconocedor de voz, reduciendo errores de transcripcion.
- Captura de audio para podcast y grabacion: cuando varios locutores comparten microfono, el modelo permite separar la pista de cada uno a posteriori usando el video de la sesion como referencia.
- Sistemas de audicion asistida: en gafas o dispositivos con microfono y camara, el modelo aislaria la voz de la persona a la que el usuario mira, mejorando la comprension en ambientes concurridos.
- Transcripcion de reuniones: integrado en un pipeline previo al ASR, permite generar actas por hablante sin necesidad de microfonos individuales.
- Robótica social y kioscos interactivos: el modelo permite que un robot con camara y microfono atienda al usuario que le habla directamente, ignorando conversaciones de fondo, con procesamiento en streaming compatible con hardware embebido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; con 11,72 M de parametros totales el modelo es muy ligero y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU moderna (RTX 3060 o superior) es suficiente; tambien es viable en GPU integradas y en CPU para inferencia en tiempo real.
- Cabe en GPU consumer: si, con amplio margen; el cuello de botella probable sera el codificador visual y el preprocesado de video, no la red de audio.
- Opciones de despliegue: el repositorio oficial proporciona `falcon_runtime` (PyTorch) a traves de `FalconRuntime.from_pretrained`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el diseno causal sugiere latencia compatible con streaming en tiempo real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Falcon (VoxCeleb2) | 11,72 M | no disponible | Target speaker extraction audiovisual causal | Apache 2.0 | Hugging Face + GitHub |
| JusperLee/Falcon | no disponible | no disponible | Target speaker extraction audiovisual causal | Apache 2.0 | Hugging Face |
| Modelos de separacion audio-only (p. ej. familia SepFormer, ConvTasNet) | no disponible | no disponible | Separacion de fuentes sin pista visual | variable | variable |

La comparacion con modelos audio-only es cualitativa: Falcon anade condicionamiento visual, lo que permite seleccionar un hablante concreto en lugar de separar todas las fuentes. No se dispone de datos numericos comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere video del hablante objetivo: sin recortes de boca alineados temporalmente, el modelo no puede operar segun su diseno.
- Dependencia de la calidad visual: oclusiones, mala iluminacion o desalineacion de los recortes de boca pueden degradar la extraccion.
- Entrenado sobre VoxCeleb2-2Mix: el rendimiento puede no generalizar a mezclas con mas de dos hablantes o a dominios acusticos muy distintos.
- Riesgo de confusion entre hablantes con apariencia o movimiento labial similar.
- No se documentan sesgos demograficos ni de idioma; los idiomas soportados figuran como no disponibles.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los datos de entrenamiento (VoxCeleb2) para despliegues en produccion.
- El repositorio tiene un tamano de 0.0 GB en Hugging Face y solo 26 descargas, lo que sugiere poca validacion por parte de la comunidad.
- No se documentan resultados de benchmarks, por lo que la evaluacion cuantitativa previa a produccion es responsabilidad del integrador.

## Enlaces

- Hugging Face: https://huggingface.co/JusperLee/Falcon-VoxCeleb2
- Modelo base: https://huggingface.co/JusperLee/Falcon
- Codigo: https://github.com/JusperLee/Falcon
- Paper: https://arxiv.org/abs/2610.32749
