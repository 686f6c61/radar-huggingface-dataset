# FrozenWolf/xenon-wake

## Resumen

xenon-wake es un conjunto de modelos de deteccion de palabra de activacion (wake-word) disenado para reconocer la frase "Hey xenon" en telefonos y ordenadores, ejecutandose localmente sobre ONNX Runtime con un unico hilo. Lo publica el usuario FrozenWolf dentro del proyecto xenon, una aplicacion de asistente por voz, y esta orientado a inferencia en el dispositivo (on-device) con requisitos de computo minimos.

El sistema emplea una arquitectura en cascada de dos etapas: un frontend que extrae 40 bandas log-mel cada 10 ms, una primera etapa basada en una red de convolucion temporal causal (TCN) que puntua cada 20 ms de forma permanente, y una segunda etapa basada en un conformer que solo se activa cuando la primera etapa dispara y analiza los ultimos 2 s de audio. El repositorio incluye variantes de la primera etapa para dispositivos de gama alta (`tcn-l.onnx`) y de gama baja (`tcn-m.onnx`), con un total de pesos muy reducido (el conformer, el mayor, ocupa 6,3 MB).

Es relevante porque muestra un patron de diseno realista para wake-word de bajo consumo: cascada de modelos pequenos con umbrales calibrados para limitar falsos positivos, mas una verificacion de locutor (owner check) que no se distribuye en este repositorio. El modelo solo soporta ingles y su licencia CC BY-SA 4.0 impone obligaciones de atribucion y share-alike.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cascada: frontend log-mel + TCN causal (etapa 1) + conformer (etapa 2) |
| Parametros totales | No disponible (tcn-m: ~42 000 pesos; tcn-l y conformer: no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (ventana de audio: 2 s en etapa 2, 198 frames) |
| Tipos de cuantizacion | No disponible (pesos ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX (`frontend.onnx`, `tcn-l.onnx`, `tcn-m.onnx`, `conformer.onnx`) |

## Arquitectura y entrenamiento

El pipeline procesa audio mono a 16 kHz. El frontend convierte cada 20 ms de audio (320 muestras, mas las 352 anteriores) en dos frames de 40 bandas log-mel, compartidos por ambas etapas para garantizar caracteristicas identicas entre dispositivos. La etapa 1 es una red de convolucion temporal causal que mantiene memoria entre pasos (entradas extra y salidas `new_`) y emite una puntuacion cada 20 ms de forma continua. La etapa 2 es un conformer que examina los ultimos 198 frames (aproximadamente 2 s) y solo se ejecuta cuando la etapa 1 dispara, evaluando ventanas con offsets -10, -2, 6, 14, 22 y 30 frames y tomando la mejor puntuacion.

Los umbrales publicados en `thresholds.json` son logits: en dispositivos convencionales, `tcn-l` dispara a -1.375 y el conformer a 2.25, con 0.63 falsos despertares al dia sobre 345 h de voz de prueba antes de la verificacion de locutor; en gama baja, `tcn-m` dispara a -0.375 y el conformer a 2.125, con 0.7 falsos despertares al dia. La etapa 1 permanece en silencio 1,5 s tras abrir el microfono y 2 s tras cada disparo. Subir el umbral de la etapa 2 a 3.25 reduce los falsos despertares a 0.28 al dia a costa de mas omisiones. En clips que dicen claramente "Hey xenon", el par de etapas omite aproximadamente el 0,2 % en silencio. Los datos de entrenamiento citados son The People's Speech (MLCommons), Multilingual Spoken Words (MLCommons), LibriSpeech y MUSAN; no se detallan el numero de tokens, el procedimiento de entrenamiento ni si hubo ajuste fino con RLHF o DPO, que no aplican a este tipo de tarea.

## Capacidades

- Deteccion de palabra de activacion para la frase "Hey xenon" en audio de 16 kHz mono.
- Puntuacion continua cada 20 ms en la etapa 1 y verificacion de ventana de 2 s en la etapa 2.
- Ejecucion en el dispositivo con ONNX Runtime y un solo hilo, sin dependencia de red tras la descarga inicial.
- Dos variantes de etapa 1 segun presupuesto de computo (`tcn-l` y `tcn-m`).
- Verificacion de locutor (owner check) prevista en la aplicacion cliente mediante un modelo de speaker embedding externo, no incluido en el repositorio.
- No soporta generacion de texto, codigo, matematicas, vision, tool calling ni razonamiento multi-paso.

## Casos de uso

- Asistente por voz en movil: integrar el pipeline en una aplicacion Android o iOS que escuche en segundo plano con bajo consumo, usando `tcn-m` en dispositivos de gama baja y `tcn-l` en gama alta.
- Asistente de escritorio en Windows, macOS o Linux: ejecutar los modelos ONNX con ONNX Runtime en un hilo para activar el asistente sin enviar audio a la nube.
- Dispositivos empotrados con CPU limitada: el tamano total de pesos (menos de 8 MB sumando todo) permite incluirlos en firmware o paquetes de aplicacion con muy poco impacto en almacenamiento.
- Control por voz en entornos sin conectividad: la inferencia local evita la dependencia de servicios externos y reduce la exposicion de audio del usuario.
- Filtrado previo en pipelines de reconocimiento de voz: usar la cascada como primer filtro para no ejecutar un modelo ASR completo hasta que se detecte la frase de activacion.
- Verificacion de identidad del hablante en el asistente: combinar la deteccion con un modelo de speaker embedding y las tres grabaciones de referencia del usuario para reducir activaciones no autorizadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas operativas de falsos despertares y omisiones:

| Metrica | Valor |
|---|---|
| Falsos despertares, gama alta (`tcn-l` + conformer, umbral 2.25) | 0.63 al dia sobre 345 h de voz de prueba, antes del owner check |
| Falsos despertares, gama baja (`tcn-m` + conformer, umbral 2.125) | 0.7 al dia |
| Falsos despertares con umbral 3.25 en etapa 2 | 0.28 al dia, con mas omisiones |
| Omisiones en clips claros de "Hey xenon" en silencio | ~0.2 % |

## Requisitos de hardware

- VRAM: no aplica; los modelos estan pensados para CPU y ejecucion on-device. El conjunto completo de pesos ronda los 8 MB (`frontend` 1,1 MB, `tcn-l` 317 KB, `tcn-m` 167 KB, `conformer` 6,3 MB).
- GPU: no se requieren ni se documentan GPU recomendadas.
- Cabe en cualquier dispositivo con CPU moderna, incluidos telefonos de gama baja y ordenadores de un solo nucleo asignado al hilo de inferencia.
- Despliegue: ONNX Runtime (libreria declarada en el repositorio). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponibles. La cadencia de puntuacion es de una cada 20 ms en etapa 1 y una ventana de 2 s en etapa 2, pero no se publican tiempos de ejecucion medidos.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye referencias a otros modelos de wake-word comparables (por ejemplo, variantes de Porcupine, Snowboy o modelos de KWS de otros autores) con datos que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Solo soporta ingles; no se documenta funcionamiento en otros idiomas.
- La verificacion de locutor (owner check) no esta incluida en el repositorio, por lo que los falsos despertares reportados corresponden al sistema sin esa capa.
- El rendimiento se ha medido sobre 345 h de voz de prueba; no se detalla la composicion de ese conjunto ni su dominio (ruido, acentos, distancia al microfono).
- Riesgo de omisiones en clips ambiguos o con ruido de fondo: el 0,2 % reportado corresponde a clips claros en silencio.
- La licencia CC BY-SA 4.0 exige atribucion y compartir bajo la misma licencia las obras derivadas, lo que puede condicionar el uso comercial en productos propietarios.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano de repo reportado es 0.0 GB, lo que sugiere una publicacion muy reciente o sin validacion de la comunidad.
- No se documentan variantes cuantizadas ni pruebas de robustez frente a ruido, reverberacion o cambios de microfono.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FrozenWolf/xenon-wake
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- ONNX Runtime: https://onnxruntime.ai/
- The People's Speech (MLCommons): https://mlcommons.org/
- Multilingual Spoken Words (MLCommons): https://mlcommons.org/
- LibriSpeech: https://www.openslr.org/12
- MUSAN: https://www.openslr.org/17/
