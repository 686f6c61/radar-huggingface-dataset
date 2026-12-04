# Ferdinand-Gabe/whisper_small_finetuned_Kelompok05_iwak

## Resumen

Whisper small finetuned Kelompok05 iwak es un ajuste fino del modelo Whisper small de OpenAI, publicado por el usuario Ferdinand-Gabe en Hugging Face. Whisper es un sistema de reconocimiento automatico del habla (ASR) basado en una arquitectura transformer encoder-decoder entrenado originalmente con 680.000 horas de audio supervisado multilingue y multitarea. La variante "small" de la familia cuenta con 241.734.912 parametros, tal y como confirman los pesos en formato safetensors del repositorio.

El modelo se presenta como un fine-tuning sobre ese checkpoint base, presumiblemente orientado a un corpus o dominio especifico (el identificador "iwak" y el nombre del grupo sugieren un trabajo academico o de curso). La model card publicada es practicamente vacia: solo declara la licencia apache-2.0 y no incluye informacion sobre el dataset de entrenamiento, los idiomas cubiertos, las metricas obtenidas ni los hiperparametros utilizados.

Su relevancia actual es limitada: se trata de un modelo con 25 descargas y sin likes, sin documentacion tecnica que permita validar su calidad. Resulta util unicamente como referencia de fine-tuning de Whisper small o para tareas de transcripcion muy acotadas al dominio de entrenamiento original, que no se especifica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper small de OpenAI) |
| Parametros totales | 241.734.912 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper small base: ventana de audio de 30 s por segmento) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; compatible con cuantizacion a int8/fp16 via herramientas externas) |
| Idiomas soportados | no disponible (el modelo base Whisper small soporta multilingue, pero el fine-tuning no documenta idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper small: un transformer encoder-decoder con atencion estandar (no lineal, no SSM), que procesa espectrogramas mel de audio de 30 segundos y genera tokens de transcripcion de forma autoregresiva. El modelo base fue entrenado por OpenAI con 680.000 horas de audio debilmente supervisado, incluyendo tareas de transcripcion, traduccion al ingles y deteccion de idioma, con tokens especiales de control de tarea e idioma.

Sobre el fine-tuning concreto de esta publicacion no hay informacion disponible: la model card no detalla el numero de pasos, el dataset, la tasa de aprendizaje, si se congelaron capas ni si se aplicaron tecnicas de aumento de datos. No consta que se haya empleado RLHF ni DPO, algo poco habitual en modelos ASR. Tampoco se documentan innovaciones tecnicas adicionales mas alla de las propias del checkpoint base.

## Capacidades

- Transcripcion de voz a texto (ASR) en el dominio cubierto por el fine-tuning, que no se especifica.
- Traduccion de audio a texto en ingles, heredada del modelo base Whisper small (si el fine-tuning no la ha degradado).
- Deteccion de idioma mediante tokens especiales del tokenizer de Whisper (si se conserva la cabeza correspondiente).
- Procesamiento de segmentos de audio de hasta 30 segundos por inferencia; audios mas largos requieren chunking o uso de pipelines tipo `pipeline("automatic-speech-recognition")` con `chunk_length_s`.
- No dispone de tool calling ni function calling: es un modelo puramente ASR, no un LLM conversacional.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles para este fine-tuning concreto.

## Casos de uso

- Transcripcion de reuniones o clases: usando el pipeline de ASR de Transformers con chunking de audio, el modelo puede convertir grabaciones largas en texto, siempre que el audio se parezca al dominio de entrenamiento del fine-tuning.
- Generacion de subtitulos para video: integrado en un pipeline que segmenta el audio en ventanas de 30 segundos y aplica el modelo por fragmentos, con marcas de tiempo estimadas mediante herramientas externas.
- Prototipado academico de ASR: sirve como ejemplo reproducible de fine-tuning de Whisper small para estudiantes o investigadores que quieran replicar el proceso.
- Transcripcion de notas de voz en aplicaciones moviles: al ser un modelo de 241 M de parametros, puede ejecutarse en CPU o GPU de gama baja con cuantizacion, lo que permite despliegues en dispositivos con recursos limitados.
- Preprocesado de audio para pipelines de NLP: convertir entrevistas o podcasts a texto antes de aplicar analisis de sentimiento, resumen o busqueda semantica.
- Evaluacion comparativa de fine-tunings de Whisper: util como baseline adicional en estudios sobre adaptacion de dominio en ASR de tamano small.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye WER, CER ni comparaciones con el checkpoint base de Whisper small.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 0,5 GB para los pesos (241 M de parametros), mas memoria para activaciones y espectrogramas; en la practica, menos de 2 GB en la mayoria de configuraciones.
- En fp32: alrededor de 1 GB solo para pesos.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM, como GTX 1650, RTX 3050, RTX 4090, A100 o H100. El modelo es lo suficientemente pequeno como para no requerir hardware de datacenter.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en CPU con latencia aceptable para audios cortos.
- Opciones de despliegue: `transformers` con `pipeline("automatic-speech-recognition")`, `faster-whisper` (si se convierte el checkpoint), `whisper.cpp` (previa conversion a GGML/GGUF) y servidores tipo TGI o vLLM con soporte de audio (no garantizado para este checkpoint concreto).
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Whisper small finetuned) | 241,7 M | 30 s por segmento (heredado) | no disponible | apache-2.0 | Hugging Face, 25 descargas |
| openai/whisper-small | 241,7 M | 30 s por segmento | multilingue (99 idiomas declarados) | apache-2.0 | Hugging Face, ampliamente usado |
| openai/whisper-base | 74,4 M | 30 s por segmento | multilingue | apache-2.0 | Hugging Face |
| openai/whisper-medium | 769 M | 30 s por segmento | multilingue | apache-2.0 | Hugging Face |

La comparacion con el checkpoint base es la mas relevante: este fine-tuning parte de `openai/whisper-small` y solo seria preferible si el dominio de uso coincide con el dataset de ajuste, dato que no se ha publicado.

## Limitaciones y advertencias

- Model card practicamente vacia: no se documenta dataset, idiomas, metricas ni proceso de entrenamiento, lo que impide evaluar su calidad de forma objetiva.
- Riesgo de alucinacion en ASR: como todos los modelos Whisper, puede generar texto plausible en segmentos con silencio, ruido o audio fuera de dominio.
- Sesgos desconocidos: al no documentarse el corpus de fine-tuning, no se pueden identificar sesgos de acento, genero, edad o dialecto.
- Cobertura idiomatica incierta: el fine-tuning puede haber degradado el multilingüismo del modelo base si se entreno solo con un idioma.
- Restricciones de licencia: apache-2.0 permite uso comercial y modificacion, pero el autor no ofrece garantias ni soporte; conviene verificar la licencia del checkpoint base de OpenAI (tambien apache-2.0 para Whisper small).
- Sin mantenimiento aparente: creado y actualizado el mismo dia (29 de noviembre de 2026), sin issues ni discusiones documentadas.
- No apto para produccion sin evaluacion previa: falta de benchmarks y de validacion externa desaconseja su uso directo en sistemas criticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ferdinand-Gabe/whisper_small_finetuned_Kelompok05_iwak
- Checkpoint base Whisper small: https://huggingface.co/openai/whisper-small
- Paper de Whisper (Radford et al., 2022): https://arxiv.org/abs/2212.04356
- Repositorio oficial de Whisper en OpenAI: https://github.com/openai/whisper
- Documentacion de ASR en Transformers: https://huggingface.co/docs/transformers/tasks/asr
