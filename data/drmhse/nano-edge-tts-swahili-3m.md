# drmhse/nano-edge-tts-swahili-3M

## Resumen

nano-edge-tts-swahili-3M es un modelo de síntesis de voz (text-to-speech) para suajili desarrollado por el usuario drmhse. Con solo 3,25 millones de parámetros, está diseñado para ejecutarse en una única hebra de CPU sin necesidad de GPU, y funciona aproximadamente entre 165 y 175 veces más rápido que el tiempo real. Se distribuye como grafos ONNX (sin dependencia de PyTorch) y también como pesos PyTorch, con un tamaño de descarga de unos 20 MB en ONNX y 15 MB en PyTorch.

La versión 2.0 del modelo incorpora dos voces diseñadas a partir de grabaciones de estudio de lectores suajilis: Zawadi (femenina) y Baraka (masculina). Incluye un frontend de normalización de texto (`sw_frontend.py`) que convierte números, monedas, porcentajes, unidades, horas (en formato de hora suajili), títulos, abreviaturas y acrónimos a texto pronunciable antes de la síntesis. La salida es audio mono a 24 kHz.

El modelo es relevante porque ofrece una alternativa ligera, comercialmente utilizable (CC-BY-SA-4.0) y de bajo coste computacional frente a modelos TTS multilingües más pesados, con métricas de inteligibilidad (WER/CER) y naturalidad (UTMOS) superiores a las del modelo de referencia facebook/mms-tts-swh en los conjuntos de evaluación FLEURS y Common Voice.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS neuronal; grafos ONNX y pesos PyTorch) |
| Parámetros totales | 3,25 M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica a un modelo TTS) |
| Tipos de cuantización | no disponible (se distribuye en ONNX y pesos PyTorch; no se detallan cuantizaciones) |
| Idiomas soportados | suajili (sw) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX y safetensors (PyTorch) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo (tipo de red, capas, mecanismo de atención, etc.). Se sabe que es un modelo TTS neuronal con 3,25 millones de parámetros, distribuido como grafos ONNX y como pesos PyTorch. Los grafos ONNX no contienen muestreo aleatorio; el script `onnx_tts.py` aporta el ruido y muestra la secuencia completa de llamadas, lo que permite portar el modelo a cualquier runtime ONNX (móvil, web, C++).

La versión 2.0 aprendió a partir de grabaciones de estudio de lectores suajilis del conjunto de datos google/WaxalNLP. Las voces Zawadi y Baraka son voces diseñadas a partir de esas grabaciones y no corresponden a la voz de ningún lector concreto. La versión 1.1 anterior se destiló de Kokoro-82M, tenía 2,67 millones de parámetros y voces Rafiki y Furaha bajo licencia Apache-2.0. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Síntesis de voz en suajili con salida de audio mono a 24 kHz.
- Dos voces: Zawadi (femenina) y Baraka (masculina).
- Normalización de texto en suajili: números, dinero, porcentajes, unidades, horas en formato suajili, títulos, abreviaturas y acrónimos.
- Lectura de palabras en inglés con el conjunto de sonidos del suajili.
- Ejecución en una única hebra de CPU sin GPU.
- Portabilidad a cualquier runtime ONNX (móvil, web, C++).
- No dispone de control de emoción ni de estilo de habla.
- No soporta tool calling, agentes ni razonamiento multi-paso (no aplica a un modelo TTS).

## Casos de uso

- Atención al cliente automatizada en suajili: el modelo puede generar respuestas de voz para sistemas de atención telefónica o chatbots con salida de audio, ejecutándose en CPU sin GPU y con baja latencia (32 ms para una frase de 6 segundos), lo que permite desplegarlo en servidores modestos o dispositivos embebidos.
- Lectura de noticias y contenidos en suajili: la normalización de texto convierte cifras, horas y acrónimos (por ejemplo, IEBC, KEMRI, M-Pesa) a formas pronunciables, lo que facilita la generación automática de boletines de audio a partir de texto escrito.
- Accesibilidad para personas con discapacidad visual: integración en lectores de pantalla o aplicaciones de lectura de documentos en suajili, aprovechando el reducido tamaño (20 MB en ONNX) y la capacidad de ejecutarse en dispositivos móviles.
- Sistemas de megafonía y anuncios públicos: generación de avisos de voz en estaciones, aeropuertos o servicios públicos en suajili, con la posibilidad de elegir entre voz femenina y masculina según el contexto.
- Educación y aprendizaje de idiomas: creación de materiales de audio en suajili para cursos, con pronunciación normalizada de números, horas y abreviaturas, y con la ventaja de que el modelo es ligero y fácil de integrar en aplicaciones educativas.
- Generación de audiolibros y contenido bajo demanda: síntesis de texto largo en suajili para audiolibros o pódcast, con la ventaja de que el modelo funciona entre 165 y 175 veces más rápido que el tiempo real en una sola hebra de CPU, lo que reduce el coste de producción.
- Integración en aplicaciones web y móviles mediante ONNX Runtime: al no requerir PyTorch y portarse a cualquier runtime ONNX, puede embeberse en aplicaciones nativas o web para lectura de texto en voz alta en suajili.

## Benchmarks y rendimiento

Los datos publicados comparan el modelo con facebook/mms-tts-swh:

| Métrica | nano-edge-tts-swahili-3M | facebook/mms-tts-swh |
|---|---|---|
| Licencia | CC-BY-SA-4.0 (uso comercial con atribución) | CC-BY-NC-4.0 (no comercial) |
| Descarga | 20 MB (ONNX) | 145 MB |
| Memoria pico | 0,34 GB | 2,24 GB |
| Tiempo de carga | 0,2 s | 5,7 s |
| Latencia, frase de 6 s | 32 ms | 627 ms |
| Velocidad, 1 hebra de CPU | 165–175× tiempo real | 8× tiempo real |
| Voces | 2 (femenina, masculina) | 1 |
| Inteligibilidad, FLEURS (WER / CER) | Zawadi 6,1 % / 1,2 % · Baraka 7,9 % / 1,6 % | 15,7 % / 3,3 % |
| Inteligibilidad, Common Voice (WER / CER) | Zawadi 8,8 % / 1,7 % · Baraka 9,8 % / 1,8 % | 17,8 % / 3,5 % |
| Naturalidad, UTMOS (FLEURS) | Zawadi 3,61 · Baraka 3,54 | 2,59 |
| Normalización de texto | números, dinero, horas, unidades, acrónimos, palabras en inglés | ninguna |

Las métricas de inteligibilidad se obtuvieron haciendo que cada sistema leyera las 406 frases de test de FLEURS en suajili sin dígitos y 500 frases aleatorias de Common Voice 17 sin dígitos; MMS-1b-all transcribió el audio. Las grabaciones humanas obtienen 13,5 % / 3,1 % (FLEURS) y 22,6 % / 7,0 % (Common Voice) en la misma medida. UTMOS está entrenado con voz en inglés y es solo una medida relativa. Las mediciones de velocidad, latencia y memoria se realizaron en una hebra de CPU de un portátil con Apple Silicon, con ONNX Runtime para este modelo y transformers para MMS-TTS.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica (funciona en CPU; memoria pico de 0,34 GB).
- GPU recomendadas: no requiere GPU; puede ejecutarse en cualquier CPU.
- Cabe en GPU consumer: sí, aunque no es necesario; el modelo está pensado para CPU.
- Opciones de despliegue: ONNX Runtime (recomendado, 20 MB), PyTorch (15 MB); portable a cualquier runtime ONNX (móvil, web, C++).
- Latencia y throughput estimados: 32 ms para una frase de 6 segundos; 165–175× tiempo real en una hebra de CPU de un portátil Apple Silicon; tiempo de carga de 0,2 s.

## Comparativa con modelos similares

| Modelo | Parámetros | Licencia | Descarga | Voces | WER FLEURS | UTMOS FLEURS |
|---|---|---|---|---|---|---|
| nano-edge-tts-swahili-3M | 3,25 M | CC-BY-SA-4.0 | 20 MB (ONNX) | 2 | 6,1 % / 7,9 % | 3,61 / 3,54 |
| facebook/mms-tts-swh | no disponible | CC-BY-NC-4.0 | 145 MB | 1 | 15,7 % | 2,59 |
| Kokoro-82M (referencia de destilación de v1.1) | 82 M | Apache-2.0 (según v1.1) | no disponible | no disponible | no disponible | no disponible |

La comparativa principal es con facebook/mms-tts-swh, el modelo TTS abierto de suajili más utilizado. nano-edge-tts-swahili-3M ofrece menor tamaño, menor memoria, menor latencia, dos voces, normalización de texto y licencia comercial (CC-BY-SA-4.0 frente a CC-BY-NC-4.0), además de mejores métricas de inteligibilidad y naturalidad en los conjuntos evaluados. Kokoro-82M se menciona únicamente como origen de la destilación de la versión 1.1; no se dispone de datos comparativos directos.

## Limitaciones y advertencias

- Solo dispone de dos voces adultas de lectura; no hay control de emoción ni de estilo de habla.
- Las pausas provienen únicamente de la puntuación: una frase larga sin comas se lee de un solo aliento.
- Las palabras en inglés que no estén en el diccionario incluido se leen con las reglas de pronunciación del suajili.
- El modelo está limitado al idioma suajili; no soporta otros idiomas.
- La licencia CC-BY-SA-4.0 permite uso comercial con atribución y obliga a compartir las obras derivadas bajo la misma licencia.
- Las voces Zawadi y Baraka son voces diseñadas a partir de grabaciones de WaxalNLP y no están respaldadas por los hablantes ni por los proveedores del dataset.
- UTMOS está entrenado con voz en inglés y es solo una medida relativa de naturalidad.
- No se dispone de información sobre sesgos, riesgo de alucinación (no aplica directamente a TTS) ni sobre el comportamiento en textos fuera de dominio.

## Enlaces

- Hugging Face: https://huggingface.co/drmhse/nano-edge-tts-swahili-3M
- Dataset google/WaxalNLP: https://huggingface.co/datasets/google/WaxalNLP
- Modelo de comparación facebook/mms-tts-swh: https://huggingface.co/facebook/mms-tts-swh
- Muestras de audio: https://huggingface.co/drmhse/nano-edge-tts-swahili-3M/resolve/main/samples/zawadi_habari.wav y https://huggingface.co/drmhse/nano-edge-tts-swahili-3M/resolve/main/samples/baraka_habari.wav (entre otras muestras en la model card)
