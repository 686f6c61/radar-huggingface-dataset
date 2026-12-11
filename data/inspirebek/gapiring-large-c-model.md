# inspirebek/gapiring-large-c-model

## Resumen

Gapiring Large C Model es un reempaquetado del modelo de síntesis de voz Gapiring Large v2 (desarrollado por Gapi, a su vez una adaptación de Kyutai Pocket TTS) en formato binario propietario para un motor de inferencia en C. Lo publica el usuario inspirebek en Hugging Face y su objetivo no es entrenar un modelo nuevo, sino reducir el coste computacional y de almacenamiento de un TTS de calidad completa para que pueda ejecutarse en CPUs débiles, portátiles e incluso teléfonos de gama baja.

El paquete contiene los pesos del modelo original cuantizados a int4 (grupo 128) para el modelo de lenguaje principal, el condicionador de texto y el Flow-LM, más un decodificador Mimi en int8. El total de archivos de pesos asciende a 217,4 MB, frente a los 345,9 MB del bundle ONNX int8 original, con un pico de memoria de 358 MB frente a 787 MB. El autor reporta paridad de calidad (CER medio de ASR de 0,2522 frente a 0,2565 del original) y una velocidad de 21,8× tiempo real en un Apple M5 con un solo hilo.

Es relevante porque demuestra una vía práctica para desplegar TTS de calidad completa en hardware restringido sin depender de ONNX Runtime, aunque a costa de un formato de pesos no estándar que exige el motor C específico del autor. El modelo está verificado y optimizado para uzbeko; el inglés no fue medido por el autor.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS basada en LM + Flow-LM + decodificador Mimi (arquitectura upstream derivada de Kyutai Pocket TTS); pesos empaquetados en formato binario propietario para motor C |
| Parametros totales | no disponible (el autor no publica el recuento; el tamaño de pesos int4 es de 217,4 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 group-128 (LM principal, text-conditioner, Flow-LM); int8 (decodificador Mimi, pack GAPM8v2) |
| Idiomas soportados | uzbeko (verificado y optimizado); inglés (incluido en ejemplos upstream, no medido) |
| Licencia | CC BY 4.0 (pesos); código del motor MIT |
| Formato de pesos | binario propietario (.bin: weights_main.bin, weights_textcond.bin, weights_flow.bin, weights_mimi8.bin); no compatible con ONNX Runtime |
| Frecuencia de frame | no disponible explícitamente (el benchmark cita frames de 80 ms de audio) |
| Voces incluidas | f1 y m1 (embeddings de hablante en .raw) |
| Tamaño del repo | 0,2 GB |

## Arquitectura y entrenamiento

El modelo no introduce entrenamiento nuevo: es un reempaquetado de los pesos de Gapiring Large v2, que a su vez adapta Kyutai Pocket TTS. La arquitectura upstream combina un modelo de lenguaje principal, un condicionador de texto y un Flow-LM que genera representaciones acústicas, decodificadas por Mimi (el codec neuronal de Kyutai) para producir audio. El autor no documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la cadena upstream.

La innovación técnica está en el empaquetado: los pesos se reorganizan en packs binarios con un layout propio (GAPW3 Layout B para int4 grupo 128 y GAPM8v2 para el decodificador int8), pensados para ser leídos directamente por un motor C sin dependencias de ONNX Runtime. El motor usa AVX2 como base en x86_64 y activa AVX-VNNI automáticamente si está disponible; en Apple Silicon aprovecha las unidades matriciales SME cuando existen, y también compila para Android arm64. El autor reporta 53,7 ms de cómputo por frame de audio de 80 ms en un Snapdragon 675 con 4 hilos (ruta síncrona).

## Capacidades

- Síntesis de voz (text-to-speech) en uzbeko con calidad equivalente al modelo Large original.
- Dos voces incluidas: femenina (f1) y masculina (m1).
- Inferencia en CPU sin GPU ni ONNX Runtime, mediante motor C standalone.
- Ejecución multiplataforma: macOS (Apple Silicon), Linux y Windows x86_64, y Android arm64.
- Generación rápida: 21,8× tiempo real en Apple M5 con un solo hilo.
- Uso de memoria reducido: pico de 358 MB en el benchmark del autor.
- No se documentan tool calling, agentes, visión, audio de entrada ni modo thinking; es exclusivamente TTS.

## Casos de uso

- Asistentes de voz en uzbeko para aplicaciones móviles: el modelo cabe en 217 MB y consume un pico de 358 MB, por lo que puede integrarse en apps Android arm64 sin depender de servicios en la nube.
- Lectura de textos en dispositivos de gama baja: con 53,7 ms por frame en un Snapdragon 675, permite narrar contenido en tiempo real en teléfonos económicos.
- Servidores pequeños y edge computing: el motor C no requiere ONNX Runtime ni GPU, lo que simplifica el despliegue en contenedores ligeros y entornos con recursos limitados.
- Accesibilidad para personas con discapacidad visual: lectura de pantalla en uzbeko en portátiles y equipos de escritorio con CPU convencional.
- Kioscos y sistemas embebidos: síntesis local sin conexión para terminales de información pública, con licencia CC BY 4.0 que permite uso comercial con atribución.
- Prototipado e investigación en TTS de bajos recursos: el paquete y el motor MIT permiten estudiar el efecto de la cuantización int4 en la calidad de un TTS sin infraestructura pesada.
- Generación de audiolibros o contenido pregrabado en uzbeko: la velocidad de 21,8× tiempo real permite procesar lotes de texto en una CPU modesta.

## Benchmarks y rendimiento

| Metrica | Original (ONNX int8) | Gapiring Large C Model |
|---|---|---|
| CER medio de ASR (menor es mejor) | 0,2565 | 0,2522 |
| Tiempo de síntesis, 6 utterances (Apple M5) | 7581,2 ms (2 hilos) | 2509,2 ms (1 hilo) |
| Factor de tiempo real | 7,65× | 21,8× |
| Tamaño total de pesos | 345,9 MB | 217,4 MB |
| Pico de RAM en benchmark | 786,8 MB | 358,1 MB |
| Bucle por frame en Snapdragon 675 | no medido | 53,7 ms a 4 hilos (síncrono) |

El CER por utterance del modelo empaquetado oscila entre 0,149 y 0,396 en las 6 muestras medidas; el original solo publica la media. El juez de ASR fue faster-whisper large-v3-turbo en el mismo entorno. El autor advierte que las cifras de velocidad provienen de dos ejecuciones en el mismo Mac con Apple M5 y la misma carga de 6 utterances, con distinto número de hilos.

## Requisitos de hardware

- VRAM: no aplica; la inferencia es en CPU. Pico de RAM medido de 358 MB.
- Almacenamiento: 217,4 MB de pesos más tokenizer y metadatos (repo de 0,2 GB).
- CPU recomendadas: Apple Silicon (M5 medido; se aprovechan unidades SME si existen), x86_64 con AVX2 (AVX-VNNI se usa automáticamente si está disponible), Android arm64.
- Cabe en teléfonos de gama baja: verificado en Snapdragon 675 a 4 hilos.
- Despliegue: motor C standalone compilado con `cc -O3 -ffast-math -march=native -std=gnu11`; también hay un wrapper Python (`pocket_c.py`) en el repo de código, que requiere además los archivos ONNX originales para su comprobación de metadatos de inicialización.
- No compatible con vLLM, llama.cpp, Ollama ni TGI: el formato de pesos es propietario y solo lo carga el motor del autor.
- Throughput: 21,8× tiempo real en Apple M5 a 1 hilo; 53,7 ms de cómputo por frame de 80 ms en Snapdragon 675 a 4 hilos.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño de pesos | Idiomas | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| Gapiring Large C Model (este) | TTS LM + Flow-LM + Mimi, int4/int8 | 217,4 MB | uz (en no medido) | CC BY 4.0 | Binario propietario, motor C |
| Gapiring Large v2 (islomov/gapi-uz-gapiring-v2) | TTS LM + Flow-LM + Mimi, int8 | 345,9 MB | uz | CC BY 4.0 | ONNX, ONNX Runtime |
| Kyutai Pocket TTS | TTS (upstream) | no disponible | no disponible | no disponible | no disponible |

La comparación directa con otros TTS de uzbeko no está disponible en la información proporcionada. Frente a su modelo base, la diferencia medible es de tamaño (37 % menos), memoria (54 % menos de pico) y velocidad (2,85× más rápido en el benchmark del autor), con CER prácticamente idéntico.

## Limitaciones y advertencias

- Los pesos están en un formato binario propietario: no se pueden cargar con ONNX Runtime, vLLM, llama.cpp ni otras herramientas estándar; requieren el motor C del autor.
- El wrapper Python `pocket_c.py` exige que los archivos ONNX originales estén presentes para la comprobación de metadatos, lo que añade una dependencia no evidente.
- Solo el uzbeko está verificado y optimizado; el inglés no fue medido por el autor y no se reclama calidad en ese idioma.
- El CER medio de 0,2522 es relativamente alto en términos absolutos y el rango por utterance llega a 0,396, lo que indica variabilidad notable en la calidad de síntesis.
- Las cifras de velocidad y calidad provienen de benchmarks del propio autor, con 6 utterances y condiciones no replicadas de forma independiente; no hay evaluación externa.
- No hay información sobre sesgos de género, acento o prosodia más allá de las dos voces incluidas (f1 y m1).
- Licencia CC BY 4.0: permite uso comercial, pero exige atribución explícita a "Gapiring by Gapi (https://gapi.uz), an adaptation of Kyutai Pocket TTS (https://huggingface.co/kyutai/pocket-tts), CC BY 4.0".
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validación por parte de la comunidad.
- No se documentan el recuento de parámetros, la longitud de contexto ni los datos de entrenamiento, lo que dificulta evaluar su comportamiento fuera de los benchmarks publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/inspirebek/gapiring-large-c-model
- Repositorio del motor C (MIT): https://huggingface.co/inspirebek/gapiring-large-c
- Modelo base upstream: https://huggingface.co/islomov/gapi-uz-gapiring-v2
- Kyutai Pocket TTS: https://huggingface.co/kyutai/pocket-tts
- Gapi: https://gapi.uz
