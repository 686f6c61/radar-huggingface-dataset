# mohamed12121255555/kemetone-onnx

## Resumen

KemeTone ONNX int8 es una compilacion cuantizada a int8 en formato ONNX del modelo de sintesis de voz (text-to-speech) KemeTone, orientado al arabe egipcio. Lo publica el usuario mohamed12121255555 en Hugging Face el 25 de diciembre de 2026 y deriva del checkpoint original Rabe3/kemetone (licencia Apache-2.0, revision 9d65fab8cd71bc31a248e53bd18fe94941753aa6). El repositorio ocupa aproximadamente 0,1 GB e incluye tres grafos ONNX, un fichero de estilos de voz y el codigo auxiliar de normalizacion grafica-fonetica.

El modelo resuelve el problema de desplegar TTS en arabe egipcio en entornos con recursos muy limitados: segun las mediciones del autor, consume 0,13-0,14 segundos de computo por segundo de audio en un solo hilo de CPU, con un pico de memoria residente de 443-456 MB y un arranque en frio de 1,5-2 segundos. La arquitectura esta etiquetada como kokoro en los tags del repositorio, con un encoder y un decodificador dividido en dos etapas (prediccion de rasgos acusticos y generacion de audio a 24 kHz).

Es relevante ahora porque permite ejecutar sintesis de voz en arabe egipcio sin GPU, dentro de un contenedor Docker con una API HTTP sencilla (endpoints `/healthz` y `/tts`), lo que reduce la barrera para integrar TTS en servicios autoalojados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kokoro (encoder + decodificador en dos etapas, exportado a ONNX) |
| Parametros totales | No disponible (repo de 0,1 GB dividido en tres grafos ONNX int8) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS; no aplica ventana de contexto textual) |
| Tipos de cuantizacion | int8 (grafos con sufijo `_q` / `_qdq`) |
| Idiomas soportados | Arabe egipcio (arabic, egyptian-arabic segun tags; field de idiomas no disponible) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (encoder_qdq.onnx, dec_head_q.onnx, dec_gen_q.onnx) + voice.npy |

Detalle de artefactos del repositorio:

| Fichero | Funcion | Tamano |
|---|---|---|
| encoder_qdq.onnx | IDs de texto + estilo -> asr, F0, N, duraciones | 62 MB |
| dec_head_q.onnx | asr/F0/N/estilo -> caracteristicas | 34 MB |
| dec_gen_q.onnx | caracteristicas/estilo/F0 -> audio 24 kHz | 29 MB |
| voice.npy | 510 filas de estilo (extraidas de voices/kemetone.pt) | 0,5 MB |
| config.json, kemetone/ | vocabulario + G2P para arabe egipcio | pequeno |

## Arquitectura y entrenamiento

El modelo sigue la familia arquitectonica Kokoro, con un encoder que transforma los identificadores de texto y el vector de estilo en atributos acusticos intermedios (asr, F0, N y duraciones) y un decodificador partido en dos grafos: `dec_head_q.onnx` produce caracteristicas y `dec_gen_q.onnx` las convierte en audio a 24 kHz. La cuantizacion a int8 se aplica mediante nodos QDQ (`encoder_qdq.onnx`) y grafos cuantizados (`dec_head_q.onnx`, `dec_gen_q.onnx`), lo que explica el reducido tamano total del repositorio (0,1 GB).

No se disponen datos sobre el numero de tokens de entrenamiento, composicion del dataset, ni si hubo etapas de RLHF o DPO. La model card documenta una adaptacion tecnica concreta: el `weight_norm` original se reasigno (`parametrizations.weight.original0/1` -> `weight_g/weight_v`) antes de la exportacion, y se indica que el checkpoint es anterior al `LayerNorm` interno de kokoro 0.9.4, cuyos valores por defecto (peso 1, sesgo 0) equivalen al `layer_norm` sin parametros con el que fue entrenado. El fichero `voice.npy` contiene 510 filas de estilo derivadas de `voices/kemetone.pt`.

## Capacidades

- Sintesis de voz (text-to-speech) en arabe egipcio, con salida de audio a 24 kHz.
- Control de timbre y prosodia mediante filas de estilo (510 vectores disponibles en `voice.npy`).
- Conversion grafica-fonetica (G2P) especifica para arabe egipcio incluida en el repositorio (`kemetone/`).
- Ejecucion en CPU con un solo hilo a 0,13-0,14 s de computo por segundo de audio.
- Servicio HTTP listo para contenedor Docker con endpoints `/healthz` y `/tts` y autenticacion mediante cabecera `X-Token`.
- No se documentan capacidades de razonamiento, generacion de codigo, vision, tool calling ni agentes (no aplica a un modelo TTS).
- No se documenta modo thinking ni etiquetas think.

## Casos de uso

- Atencion al cliente en arabe egipcio autoalojada: el servicio Docker expone `/tts` y permite generar respuestas de voz en tiempo real sin GPU; encaja en centralitas o bots de mensajeria que necesitan pronunciacion dialectal egipcia.
- Lectura de notificaciones y alertas en aplicaciones moviles o sistemas embebidos: con 443-456 MB de RSS y arranque en frio de 1,5-2 s, puede ejecutarse en dispositivos de gama baja o en el propio servidor de la aplicacion.
- Accesibilidad para personas con discapacidad visual: conversion de texto a voz en arabe egipcio para lectores de pantalla o interfaces de kiosco, con la G2P incluida para manejar el dialecto correctamente.
- Generacion de audiolibros o contenido hablado por lotes: el bajo coste de computo (0,13-0,14 s por segundo de audio en un hilo) permite procesar grandes volumenes de texto en CPU y seleccionar entre 510 estilos de voz.
- Voice assistants y asistentes telefonicos en entornos sin GPU: el modelo puede integrarse en pipelines de IVR o en centralitas VoIP que corren en contenedores con recursos limitados.
- Prototipado de productos de voz para el mercado egipcio: el despliegue con `docker build` y `docker run` permite tener un servicio TTS funcional en minutos, util para pruebas de concepto y evaluacion de calidad con hablantes nativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Unicas metricas de rendimiento documentadas por el autor (un hilo de CPU):

| Metrica | Valor |
|---|---|
| Computo por segundo de audio | 0,13-0,14 s |
| Pico de RSS con el servicio en marcha | 443-456 MB |
| Arranque en frio | 1,5-2 s |
| Frecuencia de muestreo de salida | 24 kHz |

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB en CPU; los tres grafos ONNX int8 suman 125 MB en disco y el pico de RSS medido es de 443-456 MB.
- GPU recomendadas: no se documentan; el despliegue de referencia es solo CPU.
- Cabe en consumer GPU: si, al ser un modelo orientado a CPU, podria ejecutarse en cualquier GPU consumer, aunque no hay datos de rendimiento con GPU.
- Opciones de despliegue: contenedor Docker incluido en el repositorio (`docker build -t kemetone-tts .`), servidor HTTP con `/healthz` y `/tts`, y carga directa de los grafos ONNX mediante ONNX Runtime.
- Latencia y throughput estimados: 0,13-0,14 s de computo por segundo de audio en un hilo de CPU; arranque en frio de 1,5-2 s. No hay datos de latencia con GPU ni de concurrencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| KemeTone ONNX int8 (este) | TTS arabe egipcio, ONNX int8 | no disponible | no aplica | 0,13-0,14 s por s de audio en CPU | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| Rabe3/kemetone | TTS arabe egipcio, checkpoint original | no disponible | no aplica | no disponible | Apache-2.0 | Hugging Face |
| Otros modelos TTS en arabe | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo especializado unicamente en arabe egipcio; no hay informacion sobre soporte de otros dialectos o del arabe estandar moderno.
- Al ser un modelo TTS, puede presentar errores de pronunciacion o prosodia en textos fuera de dominio, nombres propios o codigo mixto; no hay evaluaciones publicadas de calidad (MOS u otras).
- El repositorio no tiene descargas ni likes ni evaluaciones de la comunidad, por lo que la calidad y la estabilidad en produccion no estan contrastadas.
- La model card indica que el checkpoint es anterior a kokoro 0.9.4 y que la exportacion requirio remapear `weight_norm`; posibles diferencias de version en ONNX Runtime o en la libreria kokoro pueden afectar a la inferencia.
- La licencia Apache-2.0 permite uso comercial, pero conviene conservar los avisos de atribucion del modelo original Rabe3/kemetone.
- El servicio HTTP de referencia usa autenticacion por token en cabecera (`X-Token`); no se documentan medidas adicionales de seguridad, cifrado ni limites de tasa.
- No se dispone de informacion sobre sesgos del dataset de entrenamiento ni sobre el tratamiento de contenido sensible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mohamed12121255555/kemetone-onnx
- Modelo original: https://huggingface.co/Rabe3/kemetone
- Revision del checkpoint original: 9d65fab8cd71bc31a248e53bd18fe94941753aa6
- No se proporcionan otros enlaces (papers, blogs, demos o repositorios) en la informacion disponible.
