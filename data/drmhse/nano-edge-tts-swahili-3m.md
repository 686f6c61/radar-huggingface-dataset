# drmhse/nano-edge-tts-swahili-3M

## Resumen

nano-edge-tts-swahili-3M es un modelo de síntesis de voz (text-to-speech) para suajili keniano, desarrollado por el autor independiente drmhse y publicado bajo licencia Apache-2.0. Con solo 2,67 millones de parámetros, está diseñado para ejecutarse en una única hebra de CPU a aproximadamente 190 veces la velocidad de tiempo real, sin necesidad de GPU. Se distribuye como grafos ONNX (sin dependencia de PyTorch) y también como pesos PyTorch, con un tamaño de descarga de 18 MB en ONNX y 13 MB en PyTorch.

El modelo resuelve un problema concreto: la mayoría de sistemas TTS abiertos para lenguas africanas son grandes, lentos o están restringidos a uso no comercial. Este modelo ofrece dos voces (Rafiki, masculina, y Furaha, femenina), salida mono a 24 kHz y una capa de normalización de texto específica para suajili que convierte números, monedas, horas (incluido el sistema horario suajili), unidades, abreviaturas y palabras inglesas a texto pronunciable.

Es relevante ahora porque demuestra que es posible destilar un modelo TTS de mayor tamaño (Kokoro-82M) en una arquitectura minúscula que cabe en dispositivos de borde, con una inteligibilidad medida (WER del 8,9 % en FLEURS para la voz Rafiki) que supera a la del modelo abierto de referencia facebook/mms-tts-swh, y con licencia permisiva para uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Codificador de texto pequeño más vocoder armónico-más-ruido (harmonic-plus-noise), destilado de Kokoro-82M; grafos ONNX y pesos PyTorch |
| Parámetros totales | 2,67 M (2,7 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (se distribuyen grafos ONNX y safetensors sin cuantización declarada) |
| Idiomas soportados | suajili (sw), acento keniano |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (18 MB) y safetensors PyTorch (13 MB); ficheros auxiliares config.json, voices.safetensors, sw_frontend.py, onnx_tts.py, nano_tts.py y carpeta frontend/ |
| Frecuencia de muestreo | 24 kHz mono |
| Voces | Rafiki (masculina), Furaha (femenina) |
| Entrada | texto suajili con normalización previa mediante sw_frontend.py |

## Arquitectura y entrenamiento

El modelo es una destilación de Kokoro-82M en dos componentes: un codificador de texto pequeño y un vocoder armónico-más-ruido que opera a la tasa de tramas (frame rate) en lugar de a la tasa de audio, lo que explica su bajo coste computacional. Los grafos ONNX no contienen muestreo aleatorio; el script onnx_tts.py aporta el ruido y documenta la secuencia completa de llamadas, de modo que el modelo es portable a cualquier runtime ONNX (móvil, web, C++). La variante PyTorch añade batching, streaming e inferencia en GPU.

El codificador de texto aprendió suajili de Kokoro sobre texto de FLEURS y Common Voice. El vocoder aprendió la voz keniana a partir de grabaciones del dataset KenSpeech (rlox/KenSpeech), y después se refinaron la pronunciación y la prosodia de final de frase contra habla nativa keniana. Las voces Rafiki y Furaha son voces diseñadas, distintas de cualquier hablante grabado. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Síntesis de voz a partir de texto en suajili keniano, con salida mono a 24 kHz.
- Dos voces seleccionables: Rafiki (masculina) y Furaha (femenina).
- Inferencia en CPU: aproximadamente 190 veces tiempo real en una sola hebra.
- Ejecución en ONNX Runtime sin PyTorch, lo que permite despliegue en móvil, web y C++.
- Variante PyTorch con batching, streaming (primer audio en 15 ms) e inferencia en GPU.
- Normalización de texto específica para suajili: números, dinero, porcentajes, unidades, horas en sistema horario suajili, títulos, abreviaturas, acrónimos y palabras inglesas.
- No soporta tool calling, agentes, visión, audio de entrada ni modo de razonamiento; es exclusivamente TTS.

## Casos de uso

- Lectura de noticias y boletines en suajili: el modelo convierte titulares y párrafos con cifras, horas y nombres propios a audio inteligible; la normalización de texto resuelve casos como "Sh. 500/=" o "14:00" sin preprocesado adicional.
- Asistentes de voz para atención al ciudadano en Kenia: al ejecutarse en CPU a 190 veces tiempo real, puede integrarse en servidores modestos o en dispositivos de borde para responder consultas en suajili con latencia de decenas de milisegundos.
- Accesibilidad para personas con discapacidad visual: lectura de textos, documentos y contenidos web en suajili con dos voces disponibles, desplegable en ONNX Runtime sobre dispositivos de bajo consumo.
- Audiolibros y contenido educativo: la variante PyTorch permite batching y streaming, adecuada para generar capítulos largos por bloques y reproducirlos a medida que se sintetizan.
- Sistemas de megafonía y avisos automatizados: anuncios de transporte, salud pública o emergencias en suajili, con pronunciación controlada de acrónimos (IEBC, KEMRI) y palabras inglesas de uso común.
- Integración en aplicaciones móviles sin conexión: los 18 MB del grafo ONNX y la ausencia de dependencia de PyTorch permiten empaquetar el modelo en apps Android o iOS para síntesis local.
- Prototipado de interfaces conversacionales en suajili: el bajo coste de carga (0,3 s) y de memoria (0,40 GB) facilita iterar en pipelines de investigación sin infraestructura GPU.

## Benchmarks y rendimiento

Datos publicados en la model card, comparados con facebook/mms-tts-swh:

| Métrica | nano-edge-tts-swahili-3M | facebook/mms-tts-swh |
|---|---|---|
| Licencia | Apache-2.0 (uso comercial) | CC-BY-NC-4.0 (no comercial) |
| Descarga | 18 MB | 145 MB |
| Memoria pico | 0,40 GB | 2,24 GB |
| Tiempo de carga | 0,3 s | 5,7 s |
| Latencia, frase de 6 s | 27 ms (ONNX); primer audio en 15 ms en streaming (PyTorch) | 627 ms |
| Velocidad, 1 hebra de CPU | 190× tiempo real | 8× tiempo real |
| Voces | 2 (masculina, femenina) | 1 |
| Inteligibilidad FLEURS (WER / CER) | Rafiki 8,9 % / 1,6 %; Furaha 11,9 % / 2,2 % | 15,7 % / 3,3 % |
| Inteligibilidad Common Voice (WER / CER) | Rafiki 15,3 % / 2,8 %; Furaha 25,3 % / 5,0 % | 17,8 % / 3,5 % |
| Naturalidad UTMOS | Rafiki 3,73; Furaha 4,22 | 2,59 |
| Normalización de texto | números, dinero, horas, unidades, acrónimos, palabras inglesas | ninguna |

Las grabaciones humanas de referencia obtienen 13,5 % / 3,1 % (FLEURS) y 22,6 % / 7,0 % (Common Voice) en la misma medida. La evaluación de inteligibilidad se realizó con 406 frases de test de FLEURS sin dígitos y 500 frases aleatorias de Common Voice 17 sin dígitos, transcritas por MMS-1b-all. Las medidas de velocidad, latencia y memoria se tomaron en una hebra de CPU de un portátil Apple Silicon, con ONNX Runtime para este modelo y transformers para MMS-TTS.

## Requisitos de hardware

- VRAM estimada: no aplica para inferencia en CPU; en GPU, el modelo es tan pequeño que la memoria necesaria es marginal (no se publica cifra concreta).
- Memoria pico en CPU: 0,40 GB según la model card.
- GPU recomendadas: no se especifican; cualquier GPU con soporte PyTorch puede ejecutar la variante nano_tts.py con device="cuda".
- Cabe en cualquier GPU de consumo e incluso en dispositivos de borde sin GPU; el caso de uso principal es CPU de una sola hebra.
- Opciones de despliegue: ONNX Runtime (principal), PyTorch, y cualquier runtime ONNX (móvil, web, C++). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS de este tipo.
- Latencia y throughput: 27 ms para una frase de 6 s en ONNX; primer audio en 15 ms en streaming con PyTorch; 190 veces tiempo real en una hebra de CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Licencia | Tamaño | Voces | WER FLEURS | Despliegue |
|---|---|---|---|---|---|---|
| nano-edge-tts-swahili-3M | 2,67 M | Apache-2.0 | 18 MB ONNX | 2 | 8,9 % (Rafiki), 11,9 % (Furaha) | ONNX Runtime, PyTorch, CPU |
| facebook/mms-tts-swh | no disponible | CC-BY-NC-4.0 | 145 MB | 1 | 15,7 % | transformers |
| Kokoro-82M (modelo base de la destilación) | 82 M | no disponible en la información | no disponible | múltiples (no suajili específico) | no disponible | PyTorch |

La comparativa directa disponible en la model card se limita a facebook/mms-tts-swh. Kokoro-82M se menciona como modelo de origen de la destilación, pero no se aportan sus métricas para suajili.

## Limitaciones y advertencias

- La model card indica una limitación sobre frases muy cortas, pero el texto está truncado en la información disponible; no se puede detallar su alcance.
- El modelo solo cubre suajili con acento keniano; no soporta otros idiomas ni variantes regionales del suajili.
- Las voces son diseñadas, no grabaciones de hablantes reales; pueden no reflejar toda la variabilidad prosódica del habla natural.
- Riesgo de alucinación o pronunciación incorrecta en palabras fuera del dominio de entrenamiento (nombres propios poco comunes, términos técnicos no cubiertos por la normalización).
- La inteligibilidad cae en Common Voice respecto a FLEURS (WER del 25,3 % para Furaha en Common Voice frente al 11,9 % en FLEURS), lo que sugiere menor robustez ante audio de referencia diverso.
- No se documentan sesgos específicos de género, edad o registro más allá de las dos voces disponibles.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las licencias de los datasets de entrenamiento (FLEURS, Common Voice, KenSpeech) para usos derivados.
- No hay datos publicados sobre cuantización ni sobre comportamiento en GPUs concretas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/drmhse/nano-edge-tts-swahili-3M
- Modelo base de la destilación (Kokoro-82M): https://huggingface.co/hexgrad/Kokoro-82M
- Modelo de referencia para comparación (facebook/mms-tts-swh): https://huggingface.co/facebook/mms-tts-swh
- Dataset KenSpeech: https://huggingface.co/datasets/rlox/KenSpeech
- Dataset FLEURS (google/fleurs): no disponible como enlace directo en la información proporcionada
- Ejemplos de audio: https://huggingface.co/drmhse/nano-edge-tts-swahili-3M/resolve/main/samples/rafiki_habari.wav y https://huggingface.co/drmhse/nano-edge-tts-swahili-3M/resolve/main/samples/furaha_habari.wav
