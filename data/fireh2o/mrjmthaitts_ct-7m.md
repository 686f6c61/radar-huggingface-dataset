# FireH2O/MrJMThaiTTS_CT-7M

## Resumen

MrJMThaiTTS_CT-7M es un modelo de sintesis de voz (text-to-speech) en tailandes desarrollado por FireH2O, un ajuste fino del modelo base kyutai/pocket-tts. Con solo 16,4 millones de parametros en el checkpoint safetensors (descrito por el autor como 6,6M de "numeros" y un archivo de 13,3 MB a 16 bits), su proposito es ofrecer TTS tailandes de calidad competitiva en dispositivos de recursos limitados. Es la version pequena de la familia MrJMThaiTTS_CT y esta pensado para ejecucion on-device.

El modelo no lee escritura tailandesa directamente: trabaja sobre fonemas en IPA con tonos, y el repositorio incluye en `frontend/` el conversor de texto tailandes a fonemas necesario para la cadena completa. Soporta clonacion de voz a partir de un clip de referencia corto, aunque la similitud de voz medida es moderada. La licencia es CC BY-SA 4.0 para los pesos, con acceso condicionado a la aceptacion de unas reglas de uso.

Su relevancia actual radica en el tamano: segun las pruebas del autor, es el modelo TTS tailandes abierto mas pequeno localizado, y en su examen sobre Common Voice Thai obtiene un error de lectura (4,0-4,4 %) comparable o inferior al de modelos 12-15 veces mayores, lo que lo hace atractivo para despliegue en movil o edge.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de kyutai/pocket-tts (TTS neuronal; detalles internos no disponibles) |
| Parametros totales | 16.388.434 (safetensors); el autor lo describe como 6,6M de numeros, 13,3 MB a 16 bits |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (las pruebas se hicieron a precision completa; el modelo principal usa int8 por defecto) |
| Idiomas soportados | Tailandes (th) |
| Licencia | CC BY-SA 4.0 (pesos); codigo de ejecucion con todos los derechos reservados |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la receta de Kyutai para modelos Pocket TTS pequenos y parte de kyutai/pocket-tts como modelo base, ajustado con un "profesor" tailandes. La entrada no es texto tailandes sino fonemas IPA con informacion tonal; el front-end que realiza esa conversion se distribuye aparte en `frontend/`, y el script `ct.py` encadena todo el proceso. El repositorio incluye tambien una variante de 15,1M en el subdirectorio `15m/`.

Los datos de entrenamiento declarados incluyen los conjuntos pythainlp/som_tts_dataset, CMKL/Porjai-Thai-voice-dataset-central y airesearch/thai-ser. No se especifican en la informacion disponible el numero de tokens, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion principal es la compresion extrema del modelo manteniendo una precision de lectura competitiva, junto con la clonacion de voz a partir de un clip de referencia corto.

## Capacidades

- Sintesis de voz en tailandes a partir de fonemas IPA con tonos.
- Clonacion de voz: reproduce la voz de un clip de referencia corto (similitud de 0,94 con un clip largo y limpio en la prueba de 64 lineas; 0,38 con clips cortos de hablantes no vistos).
- Conversion de texto tailandes a fonemas mediante el front-end incluido.
- Ejecucion on-device por su tamano reducido.
- Generacion de audio muestreada (cada ejecucion produce resultados ligeramente distintos).
- No se documentan capacidades de tool calling, agentes, vision, audio de entrada ni modo de razonamiento.

## Casos de uso

- Lectura de textos en aplicaciones moviles: el modelo cabe en un archivo de 13,3 MB y puede ejecutarse en el dispositivo, lo que permite narrar articulos o notificaciones sin conexion ni coste de servidor.
- Asistentes de voz embebidos: integrado en dispositivos con recursos limitados para dar respuestas habladas en tailandes con baja huella de memoria.
- Accesibilidad para personas con discapacidad visual: conversion de contenido textual tailandes a audio en lectores de pantalla ligeros.
- Audiolibros y contenido narrado: con un clip de referencia largo y limpio alcanza similitud de voz alta (0,94), adecuado para narracion consistente de un mismo locutor.
- Prototipado rapido de interfaces de voz: su tamano y la cadena `ct.py` permiten montar demos funcionales en portatiles sin GPU dedicada.
- Investigacion en TTS de bajos recursos: sirve como linea base ultraligera para experimentos con idiomas de recursos limitados y para comparativas de eficiencia.
- Generacion de voces sinteticas para pruebas de sistemas de reconocimiento de voz en tailandes.

## Benchmarks y rendimiento

Examen Common Voice Thai del autor: 1.000 clips del split de test de Common Voice Scripted Speech 27.0 Thai, de 1 a 15 s, DNSMOS Pro superior a 3,9, 478 hablantes. Error de lectura medido como CER de typhoon-ai/typhoon-whisper-large-v3; similitud de voz como coseno de embeddings WavLM-Large.

| Modelo | Tamano | Error de lectura | Limitado | Similitud de voz |
|---|---|---|---|---|
| Grabaciones humanas | - | 2,8 % | - | 0,64 |
| MrJMThaiTTS_CT-7M (2 ejecuciones) | 6,6M | 4,0 % / 4,4 % | 3,9 % / 4,4 % | 0,38 / 0,38 |
| MrJMThaiTTS_CT-7M, `15m/` | 15,1M | 6,7 % | 5,3 % | 0,39 |
| MrJMThaiTTS_CT (modelo principal) | ~100M | 4,9 % | 4,9 % | 0,37 |
| Wayu-Paxa-TTS-Edge | 82M | 4,9 % | 4,7 % | voces fijas |
| ThonburianTTS (32 pasos, GPU) | basado en F5-TTS | 6,1 % | 6,0 % | 0,53 |
| MrJMThaiTTS | ~82M | 12,1 % | 5,5 % | voz fija |
| Meta MMS-TTS Thai | 36,3M | 12,5 % | 12,2 % | voz fija |

En la prueba de 64 lineas de chat en tailandes con una sola voz, el autor reporta similitud de voz de 0,94 con un clip de referencia largo y limpio. El error de lectura de esa prueba se mide a nivel de fonemas con un modelo Whisper tailandes (biodatlab/whisper-th-small), pero el dato numerico no aparece completo en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: minima; el archivo de pesos ocupa 13,3 MB a 16 bits, por lo que la inferencia cabe en cualquier GPU consumer y probablemente en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU y en cualquier GPU consumer (por ejemplo, RTX 3060 o superior) sin problemas de memoria.
- Cabe en GPU consumer: si, en todas, dado su tamano.
- Opciones de despliegue: libreria pocket-tts (declarada en el repo), script `ct.py` para la cadena completa; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Error de lectura (CV Thai) | Licencia | Clonacion de voz |
|---|---|---|---|---|---|
| MrJMThaiTTS_CT-7M | 16,4M (6,6M segun autor) | No disponible | 4,0-4,4 % | CC BY-SA 4.0 | Si |
| Meta MMS-TTS Thai | 36,3M | No disponible | 12,5 % | No disponible en la informacion | No (voz fija) |
| Wayu-Paxa-TTS-Edge | 82M | No disponible | 4,9 % | No disponible en la informacion | No (voces fijas) |
| MrJMThaiTTS_CT | ~100M | No disponible | 4,9 % | No disponible en la informacion | Si |

Frente a MMS-TTS Thai la ventaja en precision es amplia (mas de 8 puntos) con menos de la mitad de parametros. Frente a Wayu-Paxa-TTS-Edge y al modelo principal la diferencia es inferior a un punto, por lo que la ventaja real es de eficiencia (12-15 veces menos parametros) mas que de calidad absoluta.

## Limitaciones y advertencias

- Similitud de voz baja con clips cortos (0,38) y hablantes no vistos; solo alcanza 0,94 con clips largos y limpios.
- Solo soporta tailandes; no hay capacidades multilingues.
- Requiere un front-end externo para convertir texto tailandes a fonemas IPA; no procesa escritura tailandesa de forma nativa.
- Riesgo de alucinacion en la salida: en clips muy cortos el juez de evaluacion genera frases inventadas largas, lo que sugiere inestabilidad en entradas breves.
- El modelo muestrea, por lo que los resultados varian entre ejecuciones (0,4 puntos de diferencia entre las dos ejecuciones del 7M).
- Licencia CC BY-SA 4.0: obliga a compartir bajo la misma licencia las obras derivadas, lo que puede condicionar el uso comercial.
- El codigo de ejecucion tiene todos los derechos reservados, a diferencia de los pesos.
- Acceso condicionado a aceptar reglas de uso que prohiben clonar voces sin consentimiento explicito, enganar con el audio generado y usos ilegales o abusivos.
- No se han publicado datos sobre sesgos, latencia ni cuantizaciones soportadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FireH2O/MrJMThaiTTS_CT-7M
- Modelo principal de la familia: https://huggingface.co/FireH2O/MrJMThaiTTS_CT
- Version anterior MrJMThaiTTS: https://huggingface.co/FireH2O/MrJMThaiTTS
- Modelo base: https://huggingface.co/kyutai/pocket-tts
- Wayu-Paxa-TTS-Edge: https://huggingface.co/wayu-ai/wayu-paxa-tts-edge
- Meta MMS-TTS Thai: https://huggingface.co/facebook/mms-tts-tha
- Paper JaiTTS: https://arxiv.org/abs/2604.27607
- Dataset Som TTS: https://huggingface.co/datasets/pythainlp/som_tts_dataset
- Dataset Porjai Thai voice: https://huggingface.co/datasets/CMKL/Porjai-Thai-voice-dataset-central
- Dataset Thai SER: https://huggingface.co/datasets/airesearch/thai-ser
