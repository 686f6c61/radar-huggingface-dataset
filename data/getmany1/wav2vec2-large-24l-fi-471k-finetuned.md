# GetmanY1/wav2vec2-large-24l-fi-471k-finetuned

## Resumen

El modelo `GetmanY1/wav2vec2-large-24l-fi-471k-finetuned` es un sistema de reconocimiento automático del habla (ASR) para finlandés, desarrollado por Yaroslav Getman y el grupo de investigación de Aalto University. Se trata de un wav2vec 2.0 Large con encoder Transformer de 24 capas y 317 millones de parámetros, preentrenado de forma autosupervisada sobre 471.000 horas de audio en finlandés y posteriormente ajustado con CTC sobre 4.600 horas de habla transcrita.

El modelo forma parte del trabajo "From 2.1M Hours of Raw Broadcast Audio to Finnish Speech SSL", que explora el preentrenamiento a gran escala sobre audio de radiodifusión finlandés y compara arquitecturas (Transformer, Conformer y E-Branchformer) con recuentos de parámetros equivalentes. La relevancia actual reside en que demuestra que un modelo monolingüe de tamaño moderado, entrenado con cientos de miles de horas de audio real, puede competir con arquitecturas más modernas en tareas de ASR en finlandés, especialmente en dominios difíciles como el habla de radiodifusión real (KAVI).

La arquitectura es un transformer clásico de wav2vec 2.0, sin decodificador autorregresivo: la salida se obtiene mediante una cabeza CTC. El modelo está pensado para transcripción de audio a texto a 16 kHz, no para generación de texto ni para tareas multimodales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec 2.0 Large con encoder Transformer de 24 capas (model dim 1024, FFN 4096) y cabeza CTC |
| Parametros totales | 315.473.570 (317M según model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana dependiente de la longitud de la señal de entrada) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | finlandés (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) y checkpoint fairseq original (`fairseq/checkpoint.pt`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura wav2vec 2.0 Large: un encoder convolucional de características (CNN) que procesa audio mono a 16 kHz y un encoder Transformer de 24 capas con dimensión de modelo 1024 y dimensión feed-forward 4096. El preentrenamiento es autosupervisado, con enmascaramiento y contraste, sobre 471.000 horas de habla finlandesa procedente del archivo de radio y televisión de la Agencia Finlandesa de Arte y Cultura (KUVI/KAVI), junto con los conjuntos de entrenamiento de Finnish VoxPopuli, el corpus del Parlamento finlandés y Lahjoita puhetta. El pipeline de datos aplicó detección de actividad de voz, deduplicación basada en transcripciones y filtrado por confianza de ASR (τ = −0,10) sobre las 2,1 millones de horas de audio bruto.

El preentrenamiento se realizó durante 167.000 actualizaciones con learning rate 4e-4, procesando unos 2 minutos de audio por GPU en 512 GPUs. El ajuste fino se hizo con CTC sobre 4.600 horas de habla transcrita (Parlamento finlandés y Lahjoita puhetta) durante 25.000 actualizaciones, con el encoder convolucional congelado, sobre 128 GPUs. La entrada debe normalizarse (`do_normalize=True`) y muestrearse a 16 kHz. El repositorio incluye además el checkpoint fairseq original con su diccionario de caracteres en `fairseq/dict.ltr.txt`.

## Capacidades

- Reconocimiento automático del habla en finlandés a partir de audio mono a 16 kHz.
- Transcripción de habla espontánea y de dominio parlamentario (entrenado sobre FP y Lahjoita puhetta).
- Buen rendimiento en habla de radiodifusión real (KAVI), donde el modelo mejora a la línea base Transformer previa.
- Salida CTC con decodificación greedy mediante `argmax` sobre los logits.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No soporta generación de texto libre, matemáticas ni código.
- No dispone de capacidades de visión ni audio más allá de la transcripción.
- Modelo monolingüe: no cubre otros idiomas distintos del finlandés.

## Casos de uso

- Transcripción de archivos audiovisuales finlandeses: el modelo puede procesar audio de radio y televisión del archivo KUVI/KAVI, donde obtiene un WER de 21,02%, mejorando la línea base Transformer previa (23,60%) en el mismo dominio.
- Subtitulado automático de contenido parlamentario: dado su ajuste fino sobre el corpus del Parlamento finlandés (WER 8,41% en FP'16 y 6,77% en FP'20), es adecuado para generar actas y subtítulos de sesiones parlamentarias.
- Investigación lingüística y corpus orales: permite transcribir grandes volúmenes de habla finlandesa para análisis léxico, fonético o sociolingüístico, con la ventaja de estar entrenado sobre cientos de miles de horas.
- Sistemas de accesibilidad: transcripción en tiempo casi real de contenido hablado en finlandés para personas con discapacidad auditiva, siempre que se acepte el coste computacional del modelo de 317M de parámetros.
- Pipeline de ASR en producción para medios de comunicación: integrable con `transformers` y desplegable con frameworks de inferencia estándar, con licencia Apache 2.0 que permite uso comercial.
- Generación de datos de entrenamiento para otros modelos: las transcripciones producidas pueden servir como pseudoetiquetas para ajustar modelos ASR más pequeños o específicos de dominio.
- Análisis de llamadas o atención al cliente en finlandés: transcripción por lotes de grabaciones para minería de datos y control de calidad, dado el buen comportamiento en habla espontánea (Lahjoita puhetta, WER 16,78%).

## Benchmarks y rendimiento

Resultados de WER (%) en test de los modelos Large ajustados (Tabla III del paper). LP = Lahjoita puhetta, FP = Parlamento finlandés, CV = Common Voice 16.1, KAVI = habla de radiodifusión real.

| Modelo | Params | LP | FP'16 | FP'20 | CV | FLEURS | KAVI |
|---|---|---|---|---|---|---|---|
| Transformer, 24 capas (línea base previa, 158K horas) | 317,4M | 16,86 | 8,29 | 6,94 | 5,86 | 10,69 | 23,60 |
| Transformer, 24 capas (este modelo) | 317,4M | 16,78 | 8,41 | 6,77 | 6,20 | 10,42 | 21,02 |
| Conformer, 24 capas | 317,2M | 16,46 | 8,58 | 6,71 | 4,52 | 9,69 | 19,86 |
| Conformer, 36 capas | 317,1M | 16,36 | 8,16 | 6,81 | 4,28 | 9,43 | 21,02 |
| E-Branchformer, 24 capas | 317,1M | 16,30 | 8,22 | 6,84 | 4,33 | 9,59 | 20,01 |
| E-Branchformer, 36 capas | 317,4M | 16,11 | 8,15 | 6,88 | 5,24 | 9,30 | 20,09 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3 GB en fp32 para los 317M de parámetros, más el coste de activaciones y del audio de entrada; en la práctica, 2-4 GB son suficientes para lotes pequeños.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son válidas. El modelo es pequeño para estándares actuales.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores.
- Opciones de despliegue: `transformers` con `AutoModelForCTC` y `Wav2Vec2Processor`; también es posible exportarlo a ONNX o usar frameworks de inferencia compatibles con modelos CTC. No se documentan integraciones específicas con vLLM, llama.cpp u Ollama (estas herramientas están orientadas a modelos generativos, no a CTC).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Params | Contexto/entrada | WER KAVI | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Transformer 24L, 471K h) | 317,4M | audio 16 kHz | 21,02 | Apache 2.0 | Hugging Face |
| Conformer 24L (mismo paper) | 317,2M | audio 16 kHz | 19,86 | no disponible en la información | mismo repositorio de código |
| E-Branchformer 24L (mismo paper) | 317,1M | audio 16 kHz | 20,01 | no disponible en la información | mismo repositorio de código |
| Transformer 24L línea base (158K h) | 317,4M | audio 16 kHz | 23,60 | no disponible en la información | mismo repositorio de código |

Las arquitecturas Conformer y E-Branchformer del mismo paper obtienen mejores resultados en KAVI y en Common Voice, pero este modelo Transformer destaca por su simplicidad y por ser la variante publicada en Hugging Face con licencia Apache 2.0.

## Limitaciones y advertencias

- Modelo monolingüe: solo transcribe finlandés; el rendimiento en otros idiomas será deficiente.
- Riesgo de alucinación en ASR: como todo modelo CTC, puede producir transcripciones plausibles pero incorrectas en audio ruidoso, con solapamiento de hablantes o con acentos no representados.
- Sesgos de dominio: el entrenamiento se apoya en audio de radiodifusión, parlamentario y corpus ciudadano; puede degradarse en dominios muy distintos (habla telefónica, jerga técnica, dialectos poco representados).
- WER en Common Voice (6,20%) es peor que el de las variantes Conformer (4,28-4,52%), por lo que no es la mejor opción si el dominio objetivo es habla leída de voluntarios.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los corpus de origen (KUVI/KAVI, VoxPopuli, Lahjoita puhetta) si se redistribuyen datos derivados.
- El checkpoint fairseq requiere configuración adicional (ruta a `dict.ltr.txt`) y no es directamente compatible con `transformers`.
- No dispone de puntuación ni de formato de salida enriquecido; la salida CTC es texto plano en minúsculas según el diccionario de caracteres.
- No se documentan cuantizaciones oficiales ni métricas de latencia, lo que dificulta planificar despliegues de baja latencia sin pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GetmanY1/wav2vec2-large-24l-fi-471k-finetuned
- Modelo base: https://huggingface.co/GetmanY1/wav2vec2-large-24l-fi-471k
- Paper: https://arxiv.org/abs/2610.13102
- Código y configuraciones: https://github.com/aalto-speech/large-scale-monolingual-speech-foundation-models
- Perfil del autor: https://huggingface.co/GetmanY1
- LinkedIn de Yaroslav Getman: https://www.linkedin.com/in/yaroslav-getman/
- LinkedIn de Tamas Grosz: https://www.linkedin.com/in/tam%C3%A1s-gr%C3%B3sz-950a049a/
