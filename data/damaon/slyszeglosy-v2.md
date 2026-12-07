# Damaon/slyszeglosy-v2

## Resumen

Slyszeglosy-v2 (en polaco, "sl yszę glosy V2", "oigo voces V2") es un modelo de sintesis de voz (TTS) en polaco de un solo hablante, desarrollado por el autor independiente Damaon. El modelo genera audio a 24 kHz mono a partir de texto en polaco, usando la voz real de un locutor identificado como `MC` procedente del corpus MC Speech. Con solo 4,5 millones de parametros (4 533 067 exactamente) es un modelo extremadamente compacto, pensado para inferencia en CPU y despliegue web.

El modelo resuelve el problema de la sintesis de voz polaca ligera y desplegable sin infraestructura GPU: toda la red, incluido el generador de onda, suma 4,5 M de parametros y fue entrenada desde cero sobre 20,7 horas de habla. Segun la model card, en cuatro hilos de CPU funciona unas 150 veces mas rapido que tiempo real. Se distribuye en formato PyTorch (float32) y ONNX (opset 17), lo que permite ejecutarlo tanto en servidor como en el navegador via onnxruntime-web.

Es relevante ahora por su licencia permisiva Apache-2.0 (tanto pesos como codigo) y por su enfoque de sintesis fuente-filtro sin vocoder neuronal, que reduce drasticamente el coste computacional. La version 2 introduce el parametro de "aspiracion" (`aspiration` = 0,35) que sustituye parte de la fuente armonica por ruido en la banda de 1 a 4 kHz para reducir el timbre metalico de la sintesis.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | tiny-voca: encoder transformer + predictor de duracion + dos transformers de frames + sintetizador fuente-filtro cepstral (sin vocoder neuronal) |
| Parametros totales | 4 533 067 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; por llamada hasta 512 fonemas y 32 s de audio |
| Tipos de cuantizacion | no disponible (pesos distribuidos en float32) |
| Idiomas soportados | polaco (pl) |
| Licencia | Apache-2.0 (pesos y codigo) |
| Formato de pesos | PyTorch (`.pt`, float32) y ONNX (`.onnx`, float32, opset 17) |
| Frecuencia de salida | 24 kHz mono |
| Vocabulario | 56 simbolos (39 fonemas polacos, 8 vocales con nasales, 31 consonantes, especiales y puntuacion) |
| Frame | 256 muestras (10,7 ms) |
| Canales / cabezas | 192 canales, 4 cabezas, RoPE |
| Voces | 1 (`MC`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura "tiny-voca": un encoder transformer de 4 bloques lee los fonemas con su marca de acento; un predictor de duracion asigna a cada fonema un numero de frames; dos transformers de frames (de 2 y 5 bloques respectivamente) predicen tono (F0), sonoridad y energia; finalmente un sintetizador fuente-filtro (tren de impulsos y ruido conformados por filtros cepstrales) genera la onda, sin vocoder neuronal. El frame es de 256 muestras (10,7 ms) y el modelo usa 192 canales con 4 cabezas de atencion y RoPE.

El entrenamiento se hizo desde cero durante 104 000 pasos en una unica GPU de 24 GB durante 9 horas, con control de temperatura (`--max-temp 76`). Se usaron perdidas espectrales multirresolucion y, a partir del paso 8000, una perdida adversaria con discriminadores multiperiodo y multirresolucion. Los datos combinan 20 541 grabaciones reales del locutor MC (18,2 h, corpus MC Speech, licencia CC0) mas 2373 grabaciones de "casos dificiles" (2,5 h) con numeros, fechas, horas, importes, porcentajes, unidades y numeros de telefono, para cubrir lo que el corpus original no cubria. La novedad de la V2 es el parametro `aspiration` = 0,35: por encima de 1 kHz, y de forma creciente hasta 4 kHz, el 35% de la fuente sonora se sustituye por ruido con la misma envolvente, lo que reduce el timbre "zumbante" de las armonicas en fase. Es un ajuste de sintesis, no requiere reentrenamiento.

## Capacidades

- Sintesis de voz en polaco a 24 kHz mono con una unica voz masculina real (`MC`).
- Normalizacion de texto: numeros, fechas, horas, importes, porcentajes, unidades, numeros de telefono, abreviaturas y siglas se expanden mediante `wymowa.normalize`.
- Conversion de texto a fonemas con reglas (sin diccionario externo) mediante `wymowa`.
- Control de velocidad (`--speed`), desplazamiento de tono (`--pitch-shift`, 0,058 equivale a medio semitono) y rango de tono (`--pitch-range`).
- Lectura de textos de longitud arbitraria: se procesa frase a frase y se concatenan los audios.
- Inferencia en CPU muy rapida (unas 150 veces tiempo real en 4 hilos, segun la model card).
- Exportacion ONNX ejecutable en onnxruntime y onnxruntime-web (demo en el directorio `web/` del repositorio).
- No dispone de tool calling, agentes, vision ni audio de entrada; es exclusivamente TTS.

## Casos de uso

- Lectura de noticias o articulos en polaco: el modelo convierte texto de cualquier longitud en audio frase a frase, adecuado para podcasts automatizados o servicios de lectura por voz en aplicaciones polacas.
- Asistentes de voz para dispositivos de bajos recursos: con 4,5 M de parametros y ejecucion en CPU, puede integrarse en routers, Raspberry Pi o moviles sin GPU para confirmaciones y avisos hablados.
- Accesibilidad web: sintesis en el navegador mediante onnxruntime-web (demo en `web/`) para leer contenido de paginas a personas con discapacidad visual, sin enviar texto a servidores externos.
- Sistemas de megafonia y avisos en transporte o comercio: generacion de anuncios con horas, numeros de sala o importes, que el normalizador de texto resuelve de forma explicita.
- Pruebas de calidad (QA) de sistemas de reconocimiento de voz en polaco: el modelo puede generar corpus sinteticos de audio con vocabulario controlado para evaluar ASR sin depender de grabaciones humanas.
- Prototipado de interfaces conversacionales: al ser Apache-2.0 y pesar 18,2 MB en PyTorch, permite iterar rapidamente en demos y pruebas de concepto de asistentes en polaco sin coste de licencia.
- Educacion y aprendizaje de polaco: lectura de textos con control de velocidad y tono para adaptar la locucion a distintos niveles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente indica el rendimiento de inferencia: aproximadamente 150 veces tiempo real en CPU con cuatro hilos, y coherencia de aperiocidad (WORLD D4C) con las grabaciones del locutor en todas las bandas gracias al parametro `aspiration`.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU; en GPU, el modelo es tan pequeno (4,5 M de parametros, 18,2 MB en float32) que cabe en cualquier GPU con unos pocos cientos de MB de memoria.
- GPU recomendadas: cualquier GPU moderna (RTX 4090, A100, H100) es sobredimensionada; el modelo esta disenado para CPU.
- Cabe en GPU de consumo: si, en cualquier GPU de consumo, aunque no es necesario.
- Opciones de despliegue: PyTorch via `tiny_voca.infer`, ONNX Runtime (servidor o `onnxruntime-web` en navegador), y el paquete `tiny_voca` del repositorio de GitHub.
- Latencia y throughput: segun la model card, unas 150 veces tiempo real en 4 hilos de CPU, es decir, unos 6,7 ms de computo por segundo de audio generado; una llamada admite hasta 512 fonemas y 32 s de audio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / limite | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Slyszeglosy-v2 | 4,5 M | 512 fonemas / 32 s por llamada | pl | Apache-2.0 | PyTorch, ONNX |
| Slyszeglosy (v1) | no disponible | no disponible | pl | CC-BY-NC | no disponible |
| Piper (voces pl) | no disponible | no disponible | varios (incl. pl) | MIT (segun proyecto) | ONNX |
| Coqui TTS / XTTS | cientos de millones | no disponible | multilingue | no disponible | PyTorch |

La comparativa con Piper y Coqui se ofrece como referencia de categoria; los datos concretos de esos modelos no se han verificado en la informacion disponible y deben contrastarse en sus respectivas fichas.

## Limitaciones y advertencias

- Una sola voz (`MC`), masculina; no hay voces femeninas ni variedad de hablantes.
- Solo soporta polaco; el texto en otros idiomas no se procesara correctamente.
- Limite por llamada: 512 fonemas y 32 s de audio; los textos largos deben dividirse en frases con puntuacion final.
- La calidad depende de la normalizacion de texto (`wymowa.normalize`); casos no cubiertos (siglas poco frecuentes, simbolos exoticos) pueden leerse de forma incorrecta.
- No se han publicado evaluaciones subjetivas (MOS) ni benchmarks objetivos en la informacion disponible; el rendimiento cualitativo debe validarse con las muestras publicadas.
- Riesgo de artefactos en la sintesis fuente-filtro: el parametro `aspiration` mitiga el timbre metalico, pero no se documentan limites en voces susurradas, gritos o emociones.
- Licencia Apache-2.0 permite uso comercial con atribucion y conservacion del aviso de licencia y autores (`LICENSE` y `NOTICE`).
- El repositorio ocupa 0,0 GB segun Hugging Face, aunque los ficheros declarados suman 18,2 MB (PyTorch) y 22,4 MB (ONNX); conviene verificar la integridad con los SHA256 publicados.
- No es un modelo de lenguaje: no genera texto, razonamiento ni codigo; su unica funcion es la sintesis de voz.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Damaon/slyszeglosy-v2
- Codigo en GitHub: https://github.com/damaon/slyszeglosy
- Version anterior (v1, dos voces sinteticas, CC-BY-NC): https://huggingface.co/Damaon/slyszeglosy
- Dataset MC Speech: https://huggingface.co/datasets/czyzi0/the-mc-speech-dataset
- Muestra de audio (Lokomotywa): https://huggingface.co/Damaon/slyszeglosy-v2/resolve/main/samples/lokomotywa-MC.wav
- Muestra de audio (Inwokacja): https://huggingface.co/Damaon/slyszeglosy-v2/resolve/main/samples/inwokacja-MC.wav
