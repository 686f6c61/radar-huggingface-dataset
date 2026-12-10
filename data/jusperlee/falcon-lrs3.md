# JusperLee/Falcon-LRS3

## Resumen

Falcon-LRS3 es un modelo de extraccion de hablante objetivo (target speaker extraction) que combina informacion audiovisual para aislar la voz de un hablante concreto a partir de una mezcla de audio mono. Lo desarrolla JusperLee y se publica en Hugging Face bajo licencia Apache 2.0. El modelo utiliza como pista auxiliar video sincronizado de la boca del hablante objetivo, lo que permite desambiguar su voz incluso cuando varias personas hablan simultaneamente.

Tecnicamente, el checkpoint ensambla dos componentes: una red de audio `FalconSpeakerContrastive` y un codificador visual congelado `FRCNNVideoModel` (Faster R-CNN). El modelo se ha entrenado sobre el corpus LRS3-2Mix, una variante de mezclas de dos hablantes derivada del dataset LRS3 (Lip Reading Sentences 3). La entrada de audio es mono a 16 kHz y la entrada visual consiste en recortes de la region de la boca en escala de grises a 25 fps con resolucion 96x96.

El modelo es relevante para tareas de separacion y extraccion de voz en entornos con video disponible (reuniones, videollamadas, contenido audiovisual), donde la pista visual aporta informacion que el audio por si solo no contiene. El repositorio tiene un tamano de 0.0 GB segun los metadatos y 21 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida audio-visual: red de audio `FalconSpeakerContrastive` + codificador visual congelado `FRCNNVideoModel` (Faster R-CNN) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa ventanas de audio; el ejemplo usa ventanas de 2 segundos) |
| Tipos de cuantizacion | no disponible (checkpoint en punto flotante PyTorch; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | state dictionary de PyTorch (`falcon-lrs3.pt`, cargable con `torch.load(..., weights_only=True)`) |

## Arquitectura y entrenamiento

Falcon-LRS3 es un sistema de extraccion de hablante objetivo que fusiona dos ramas. La rama de audio es la red `FalconSpeakerContrastive`, que procesa la mezcla mono a 16 kHz. La rama visual es el codificador `FRCNNVideoModel`, congelado durante el entrenamiento, que procesa recortes de la boca del hablante objetivo en escala de grises a 25 fps con forma `(frames, 96, 96)` y valores de pixel en `[0, 255]`; el runtime aplica recorte central y normalizacion. La combinacion de ambas modalidades permite condicionar la separacion sobre la identidad visual del hablante.

El entrenamiento se realizo sobre LRS3-2Mix, un conjunto de mezclas de dos hablantes construido a partir de LRS3. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens o horas de audio, la composicion exacta del dataset, ni sobre si se aplicaron etapas de RLHF/DPO u otras tecnicas de ajuste. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Extraccion de voz de un hablante objetivo a partir de una mezcla de audio mono, usando video sincronizado de su boca como pista auxiliar.
- Separacion de hablantes en escenarios de dos hablantes (entrenado sobre LRS3-2Mix).
- Procesamiento de audio a 16 kHz y video a 25 fps con recortes de boca de 96x96 en escala de grises.
- Inferencia sobre ventanas cortas (el ejemplo de la model card usa los primeros 2 segundos, es decir, 32000 muestras de audio y 50 fotogramas de boca).
- Salida de audio objetivo (pipeline `audio-to-audio`).
- Soporte de ejecucion mediante el runtime `falcon_runtime` (clase `FalconRuntime.from_pretrained`) y mediante el script `infer_file.py` del repositorio Falcon.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision general, audio general ni modo thinking.

## Casos de uso

- Limpieza de audio en videollamadas y reuniones: dado el video de cada participante, el modelo puede aislar su voz de la mezcla captada por un unico microfono, mejorando la inteligibilidad en transcripciones y actas automaticas.
- Postproduccion audiovisual: separar la voz de un actor o presentador concreto a partir del video de su boca para doblaje, resubtitulado o remezcla de audio en escenas con solapamiento de voces.
- Preprocesado para reconocimiento automatico del habla (ASR): extraer la pista del hablante objetivo antes de pasar el audio a un sistema ASR, reduciendo errores en entornos ruidosos con multiples voces.
- Analisis forense y verificacion de hablante: aislar la voz de una persona concreta en grabaciones con video disponible para su posterior analisis o comparacion.
- Generacion de datasets de voz limpia: a partir de material audiovisual con mezclas, producir pistas de voz separadas etiquetadas por hablante para entrenar otros modelos.
- Accesibilidad y subtitulado: mejorar la calidad del audio dirigido a personas con dificultades auditivas en contenido donde varias personas hablan a la vez, aislando la voz del hablante en foco.
- Investigacion en separacion audio-visual: servir como checkpoint de referencia para experimentos de target speaker extraction sobre LRS3.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se documenta el numero de parametros ni el consumo de memoria).
- GPU recomendadas: no disponibles de forma especifica. Al ser un modelo PyTorch con un codificador visual Faster R-CNN congelado y una red de audio, se recomienda una GPU con soporte CUDA; una GPU de consumo como RTX 3060/4070/4090 deberia poder ejecutar ventanas cortas, aunque no hay datos confirmados.
- Compatibilidad con GPU de consumo: probable pero no confirmada en la informacion disponible.
- Opciones de despliegue: runtime propio `falcon_runtime` y script `infer_file.py` del repositorio Falcon; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre LRS3-2Mix: su comportamiento fuera de ese dominio (otro idioma, otro tipo de mezclas, condiciones acusticas distintas) no esta garantizado.
- Solo soporta ingles segun los metadatos del modelo.
- Requiere video sincronizado de la boca del hablante objetivo; sin esa pista visual no puede operar segun lo descrito.
- Depende de un recorte de boca preciso a 25 fps y 96x96 en escala de grises; errores de alineacion o sincronizacion pueden degradar la extraccion.
- No se documentan sesgos conocidos, tasas de alucinacion ni evaluaciones de robustez.
- No se documentan limitaciones de contexto mas alla del uso de ventanas cortas en los ejemplos.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del repositorio Falcon y de los datasets subyacentes (LRS3) para produccion.
- Repositorio con 21 descargas y 0 likes: ecosistema limitado, poca validacion comunitaria.
- El tamano del repositorio figura como 0.0 GB en los metadatos, lo que puede indicar que los pesos no estan incluidos o que los metadatos no reflejan el contenido real; conviene verificarlo antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JusperLee/Falcon-LRS3
- Codigo Falcon: https://github.com/JusperLee/Falcon
- Paper: https://arxiv.org/abs/2610.32749
- Licencia Apache 2.0 (repositorio): https://github.com/JusperLee/Falcon/blob/main/LICENSE
