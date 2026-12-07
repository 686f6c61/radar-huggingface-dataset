# hamsaai/hamsa-distil-18enc-2dec_S4_decoderd

## Resumen

Hamsa-distil-18enc-2dec_S4_decoderd es un modelo de la familia Whisper, la arquitectura de reconocimiento automatico del habla (ASR) desarrollada originalmente por OpenAI, publicado por el usuario hamsaai en Hugging Face. El nombre indica una variante "distil" con 18 capas de encoder y 2 de decoder, y el sufijo "S4_decoderd" sugiere una etapa o configuracion especifica dentro de un proceso de destilacion o entrenamiento por fases. El modelo cuenta con 480.939.520 parametros (aproximadamente 481 millones) segun los pesos en safetensors.

La relevancia de esta ficha es limitada: se trata de un checkpoint con muy poca traccion publica (5 descargas, 0 likes en el momento de la consulta), sin model card descriptiva, sin licencia declarada y sin idiomas especificados en los metadatos. La informacion disponible se reduce a los tags del repositorio (tensorboard, safetensors, whisper), el tamano del repo (13,1 GB) y el recuento de parametros. Todo lo que no conste en esos metadatos se marca como "no disponible" a lo largo de la ficha.

Dado que el pipeline no esta declarado, la asignacion mas plausible por los tags es automatic-speech-recognition, pero no debe asumirse como confirmada. El modelo parece formar parte de una serie de experimentos de destilacion sobre Whisper (posiblemente derivados de distil-whisper), y su interes practico reside en un encoder reducido que abarata la inferencia ASR frente a Whisper large-v3, aunque sin documentacion que lo respalde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder tipo Whisper (18 capas de encoder, 2 de decoder, segun el nombre del checkpoint) |
| Parametros totales | 480.939.520 (~481 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper trabaja sobre ventanas de audio de 30 s; no confirmado para este checkpoint) |
| Tipos de cuantizacion | no disponible (solo se confirman pesos safetensors; no hay GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 13,1 GB |
| Pipeline declarado | no disponible (tags sugieren ASR) |
| Fecha de publicacion | 2026-12-07 |

## Arquitectura y entrenamiento

La arquitectura declarada por el nombre y los tags corresponde a Whisper, un transformer encoder-decoder con atencion completa que procesa espectrogramas Mel de audio y genera tokens de texto. El checkpoint indica 18 capas de encoder y 2 de decoder, una configuracion asimetrica tipica de los procesos de destilacion de Whisper, donde se reduce el encoder y se comprime el decoder. No se dispone de informacion sobre el numero de tokens de audio de entrenamiento, la composicion del dataset, el profesor utilizado en la destilacion ni si hubo etapas de RLHF o ajuste fino supervisado.

El tag "tensorboard" sugiere que el autor conserva registros de entrenamiento en el repositorio, pero no se ha publicado una descripcion legible de los mismos. Tampoco hay informacion sobre innovaciones tecnicas como decodificacion especulativa, atencion lineal o tecnicas de compresion adicionales. El sufijo "S4_decoderd" no esta documentado y podria referirse a una etapa (stage 4) de un pipeline de destilacion o a una variante del decoder; no es posible confirmarlo con los datos disponibles.

## Capacidades

- Reconocimiento automatico del habla (ASR): la arquitectura Whisper esta disenada para transcribir audio a texto, aunque no se ha verificado el rendimiento de este checkpoint concreto.
- Traduccion de voz a texto: Whisper soporta traduccion al ingles desde otros idiomas en su version original; no confirmado para este checkpoint.
- Capacidades multilingues: no disponibles; los metadatos no declaran idiomas.
- Tool calling / function calling: no disponible; no es una capacidad esperable en un modelo ASR.
- Razonamiento multi-paso y agentes: no disponible.
- Modo thinking, vision o audio generativo: no disponible.
- Deteccion de actividad de voz y marcas de tiempo: propias de la familia Whisper, pero no verificadas en este checkpoint.

## Casos de uso

- Transcripcion de reuniones y notas de voz: si el checkpoint funciona como un Whisper destilado, su encoder reducido permitiria transcribir audio en CPUs o GPUs modestas con menor coste que Whisper large-v3, aunque requiere validacion previa.
- Subtitulado automatico de video: la generacion de marcas de tiempo de Whisper facilitaria la creacion de subtitulos, pero la ausencia de benchmarks impide garantizar la calidad.
- Prototipado de pipelines ASR en investigacion: util como checkpoint intermedio para estudiar el efecto de la destilacion asimetrica (18 capas de encoder, 2 de decoder) en la calidad de transcripcion.
- Preprocesado de audio para sistemas de analitica: transcripcion de llamadas o grabaciones para alimentar motores de busqueda o resumen, siempre que se valide el idioma y la calidad.
- Evaluacion comparativa de destilaciones de Whisper: el modelo puede servir como punto de comparacion frente a distil-whisper y otras variantes publicadas.
- Despliegue en entornos con recursos limitados: con 481 M de parametros, cabria en GPUs de consumo si se confirma la compatibilidad con frameworks ASR estandar, aunque no hay cuantizaciones publicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; con 481 M de parametros en fp32 se situaria en torno a 2 GB de pesos, y en fp16 alrededor de 1 GB, mas el overhead de activaciones y buffers de audio.
- GPU recomendadas: no disponibles; por tamano, una RTX 3060 o superior seria suficiente en teoria, pero no hay validacion publicada.
- Cabe en GPU de consumo: probablemente si, en funcion del framework y la precision, aunque no confirmado.
- Opciones de despliegue: no disponibles; no hay confirmacion de compatibilidad con vLLM, llama.cpp, Ollama o TGI, y al ser un modelo ASR el ecosistema relevante seria transformers, faster-whisper o whisper.cpp, sin garantia de soporte.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Licencia | Disponibilidad |
|---|---|---|---|---|
| hamsa-distil-18enc-2dec_S4_decoderd | ~481 M | no disponible | no disponible | Hugging Face, 5 descargas |
| Whisper large-v3 (OpenAI) | ~1.550 M | ventanas de 30 s | MIT | ampliamente disponible |
| Distil-Whisper large-v3 (distil-whisper) | ~756 M | ventanas de 30 s | MIT | ampliamente disponible |
| Whisper small (OpenAI) | ~244 M | ventanas de 30 s | MIT | ampliamente disponible |

La comparativa es orientativa: los datos de Whisper y Distil-Whisper son publicos y verificables, mientras que para el modelo de hamsaai no hay benchmarks ni licencia declarada, lo que impide una comparacion de rendimiento rigurosa.

## Limitaciones y advertencias

- Ausencia total de model card: no hay descripcion de entrenamiento, datos, idiomas ni metricas, lo que impide evaluar su calidad antes de usarlo.
- Licencia no declarada: no se puede asumir uso comercial; la ausencia de licencia es un riesgo legal en produccion.
- Idiomas no declarados: no se puede garantizar el soporte multilingue ni la calidad en castellano.
- Riesgo de alucinacion: los modelos Whisper son propensos a inventar texto en silencios o audio ruidoso; sin evaluacion especifica no se puede descartar.
- Sesgos desconocidos: al no documentarse el dataset de entrenamiento, no es posible identificar sesgos de acento, genero o dialecto.
- Sin cuantizaciones ni formatos alternativos: solo safetensors, lo que limita el despliegue en entornos con restricciones de memoria.
- Traccion minima: 5 descargas y 0 likes sugieren que el checkpoint no ha sido validado por la comunidad.
- El sufijo "S4_decoderd" no esta documentado y podria indicar un checkpoint intermedio no destinado a uso final.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hamsaai/hamsa-distil-18enc-2dec_S4_decoderd
- Repositorio de Whisper (OpenAI): https://github.com/openai/whisper
- Paper de Whisper: https://arxiv.org/abs/2212.04356
- Repositorio de Distil-Whisper: https://github.com/huggingface/distil-whisper
- Paper de Distil-Whisper: https://arxiv.org/abs/2311.00430
