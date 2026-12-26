# cguldogan/ZONOS3-Small-MLX-nvfp4

## Resumen

ZONOS3-Small-MLX-nvfp4 es una conversion para Apple Silicon (framework MLX) del modelo de audio multimodal ZONOS3-Small de Zyphra. El modelo original es un mixture-of-experts (MoE) de 61.000 millones de parametros totales con 3,9B activos, disenado para cubrir simultaneamente sintesis de voz (TTS), clonacion de voz, reconocimiento automatico del habla (ASR), traduccion de voz, generacion de sonido ambiental y conversacion sobre audio. Esta variante, publicada por el usuario cguldogan, mantiene los expertos calibrados en 4 bits NVFP4 tal y como los publico Zyphra (sin recuantizar) y conserva los pesos densos en bfloat16 para ejecutarse en Macs con chip Apple.

Es relevante porque permite ejecutar localmente en hardware de consumo Apple (probado en un M4 Pro con 64 GB) un modelo de audio de gran escala que, de otro modo, requeriria GPUs de centro de datos. La ficha refleja un port muy reciente (diciembre de 2026) y con validacion limitada: el autor verifico consistencia numerica frente al codigo de referencia, transcripcion con Whisper, velocidades y uso de memoria, pero no publico benchmarks formales de WER ni de similitud de hablante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) multimodal de audio, derivada de Zyphra/ZONOS3-Small |
| Parametros totales | 61B en el modelo base (13.435.233.216 parametros en los pesos almacenados segun metadatos del Hub) |
| Parametros activos | 3,9B |
| Longitud de contexto | no disponible (la model card indica que transcribir mas de 300 s en una sola llamada no esta soportado) |
| Tipos de cuantizacion | Expertos en NVFP4 (4 bits calibrados, sin recuantizar); pesos densos en bfloat16 |
| Idiomas soportados | Multilingue (etiqueta `multilingual`; no se detalla la lista completa) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base ZONOS3-Small es un transformer con mezcla de expertos (MoE) orientado a audio, con 61B de parametros totales y 3,9B activos, lo que reduce el coste computacional por token al activar solo una fraccion de los expertos. Cubre varias tareas en un mismo modelo: TTS, clonacion de voz, ASR, traduccion de voz y generacion de audio. Esta variante conserva los valores de los expertos cuantizados que Zyphra publico con calibracion NVFP4, sin volver a cuantizarlos, y mantiene las capas densas en bfloat16; se convirtio desde la revision `80f532a0f8dbc597f04b5858cacd275b03902b6f` del modelo base. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si hubo RLHF/DPO.

La validacion del port se hizo en un M4 Pro con 64 GB. Con una unica voz de referencia y las 48 capas, al ensanchar los pesos densos a float32 los logits difieren como maximo 0,0006 respecto al codigo de referencia de Zyphra; con los pesos bfloat16 tal cual se distribuyen, la prediccion de mayor probabilidad coincide en el 95,6 % de las predicciones de audio y el 100 % de las de texto.

## Capacidades

- Generacion de voz (TTS) a partir de texto, con transcripcion correcta verificada con Whisper large-v3-turbo en seis clips (ingles, aleman, voz clonada, voz descrita y dialogo de dos hablantes).
- Clonacion de voz usando una referencia de 1 a 240 segundos, y dialogos multiparlante etiquetando `[speaker:1]` y `[speaker:2]` con una lista de clips de referencia.
- Descripcion de voz mediante `instruct="..."` y control de pausas con `[pause:1.5]` u otras etiquetas similares.
- Reconocimiento automatico del habla (`transcribe`), con limite practico de 300 s por llamada.
- Traduccion de voz (`translate`, por ejemplo de espanol a ingles).
- Chat sobre audio: preguntas sobre un archivo de audio y respuestas en texto.
- Generacion de sonido/ambientaciones (`generate_sound`), con maximo por defecto de 10 segundos.
- Capacidad multilingue (etiqueta `multilingual`, sin lista detallada).

## Casos de uso

- Clonacion de voz en local para grabaciones de doblaje: el modelo admite referencias de 1 a 240 s y etiquetas de pausa y estilo, por lo que puede usarse en Macs para generar voces consistentes sin enviar audio a un servicio externo.
- Sintesis de voz para audiolibros o podcasts en Apple silicon: con velocidades habituales de 0,75 a 0,85 s por segundo de audio una vez calentado, y 1,1-2,6 s en la primera ejecucion, el tiempo total es aceptable para lotes largos (un parrafo de 61 s se genero correctamente).
- Transcripcion de reuniones o entrevistas en local: el modelo transcribe audio a texto (239 s procesados en 77 s, con 98 % de coincidencia de palabras) y puede pasar despues a traduccion, todo en el mismo pipeline.
- Traduccion de voz a texto: `translate` permite convertir audio en espanol a texto en ingles, util para subtitulado o acceso a contenido en otros idiomas.
- Analisis conversacional de audio: `model.chat` permite hacer preguntas sobre un archivo de audio (resumen, deteccion de temas) combinando ASR y modelado de lenguaje en una sola llamada.
- Diseno de efectos de sonido: `generate_sound` con una descripcion textual (por ejemplo, lluvia sobre un techo de hojalata) para prototipos de videojuegos, audiovisual o maquetas.
- Dialogos multiparlante sinteticos: etiquetando `[speaker:1]`/`[speaker:2]` con varias referencias se pueden generar conversaciones de dos o mas voces para pruebas de UX o material formativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (WER, similitud de hablante, MOS) en la informacion disponible. La model card indica explicitamente que no se ejecuto ningun benchmark. Los datos cualitativos reportados son:

| Prueba | Resultado |
|---|---|
| Diferencia maxima de logits frente a Zyphra (pesos densos en float32) | 0,0006 |
| Coincidencia de prediccion top-1 en bfloat16 | 95,6 % en audio, 100 % en texto |
| Velocidad en M4 Pro (64 GB), en caliente | 0,75-0,85 s por segundo de audio |
| Velocidad en primera ejecucion / voz nueva / dialogo | 1,1-2,6 s |
| Audio largo | parrafo de 61 s hablado correctamente |
| Transcripcion de 239 s | 77 s, 98 % de coincidencia de palabras |
| Lectura de referencia de voz de 239 s | 54 s |
| Memoria pico | ~41 GB (44 GB con entradas de 239 s) |

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~41 GB en pico para uso normal y 44 GB con entradas de 239 s, segun pruebas en un M4 Pro de 64 GB. El repo pesa 40,4 GB.
- Hardware objetivo: Apple Silicon con al menos 64 GB de memoria unificada; en Maquinas de 32 GB o meno no cabria en la practica.
- No se indica compatibilidad con GPUs NVIDIA/AMD: los pesos estan en formato MLX, por lo que su uso en GPUs CUDA exigiria reconvertir el modelo.
- Despliegue: mlx-audio instalado desde la rama `zonos3-small` del fork de cguldogan (`pip install "mlx-audio @ git+https://github.com/cguldogan/mlx-audio@zonos3-small"`); el port no esta todavia en una release oficial de mlx-audio, por lo que no puede usarse mediante Ollama, vLLM, TGI o llama.cpp sin conversion previa.
- Latencia: 0,75-0,85 s por segundo de audio en regimen caliente; 1,1-2,6 s para la primera ejecucion, una nueva voz clonada o un dialogo.
- En Macs de 64 GB hay que cerrar otras aplicaciones grandes para liberar memoria.

## Comparativa con modelos similares

No se dispone de datos cuantitativos de los modelos ZONOS3-Small original (Zyphra/ZONOS3-Small) publicados en esta informacion, salvo actualizaciones de estado (mismo modelo base, 61B/3,9B, licencia Apache 2.0, disponible en Hugging Face).

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| cguldogan/ZONOS3-Small-MLX-nvfp4 (este) | 61B totales / 3,9B activos | no disponible | NVFP4 + bfloat16 | Apache 2.0 | Apple Silicon (MLX) |
| Zyphra/ZONOS3-Small | 61B totales / 3,9B activos | no disponible | pesos de referencia | Apache 2.0 | no disponible |
| Alternativas de audio/TTS de codigo abierto | no disponible (no se aportan datos) | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Port muy reciente: se instala desde una rama de git, no desde una release de mlx-audio, y solo se ha probado en un M4 Pro con 64 GB.
- Validacion limitada: traduccion, chat, generacion de sonido y streaming solo se probaron superficialmente; no hay benchmarks de WER ni de similitud de hablante.
- No incluye el normalizador de texto de Zyphra, por lo que los numeros y abreviaturas pueden pronunciarse de forma incorrecta salvo que se escriban como palabras.
- No soporta texto en streaming hacia una locucion en curso, ni continuar audio existente, ni transcribir mas de 300 s en una sola llamada.
- Consumo alto: ~41-44 GB de memoria en pico, lo que descarta Macs de 32 GB o menos y obliga a cerrar otras aplicaciones en equipos de 64 GB.
- Solo ejecutable en Apple Silicon (MLX); no es utilizable directamente en GPUs CUDA/ROCm.
- Riesgo de alucinacion en transcripcion y traduccion no evaluado; conviene validar con Whisper u otro ASR en uso real.
- Sesgos idiomaticos no documentados; la lista exacta de idiomas soportados no se detalla.
- Licencia Apache 2.0 permite uso comercial, pero la clonacion de voces debe limitarse a voces con permiso explicito (la propia model card lo advierte).
- No admite continuar audio existente, lo que limita la edicion incremental de locuciones largas.

## Enlaces

- Hugging Face: https://huggingface.co/cguldogan/ZONOS3-Small-MLX-nvfp4
- Modelo base Zyphra/ZONOS3-Small: https://huggingface.co/Zyphra/ZONOS3-Small
- Fork de mlx-audio con el port (rama `zonos3-small`): https://github.com/cguldogan/mlx-audio/tree/zonos3-small
- mlx-audio: https://github.com/Blaizzy/mlx-audio
- Revision base del modelo: `80f532a0f8dbc597f04b5858cacd275b03902b6f`
