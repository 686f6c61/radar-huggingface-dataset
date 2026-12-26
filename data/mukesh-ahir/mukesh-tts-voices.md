# mukesh-ahir/mukesh-tts-voices

## Resumen

Mukesh TTS Voices es un repositorio de ficheros de voz en formato ONNX que alimentan la aplicacion Android Mukesh TTS, una app de sintesis de voz gratuita disenada para usuarios ciegos o con discapacidad visual. Lo publica el usuario mukesh-ahir en Hugging Face y contiene tres voces: una masculina en ingles, una femenina en gujarati y una masculina en gujarati.

El modelo tiene un proposito muy acotado: ofrecer lectura en voz alta de textos en ingles, hindi y gujarati dentro de una app movil accesible, sin infraestructura de servidor. El repositorio ocupa 0,3 GB y no ofrece informacion sobre arquitectura interna, numero de parametros ni datos de entrenamiento.

Su relevancia ahora es limitada como pieza de investigacion (0 descargas y 0 likes en el momento de la consulta, creado el 26 de diciembre de 2026), pero es un ejemplo de publicacion de pesos TTS bajo licencia MIT con enfasis en accesibilidad. No sirve como modelo de proposito general ni de chat: es exclusivamente un motor de text-to-speech en ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (ficheros de voz ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica (sintesis texto-a-voz) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX) |
| Idiomas soportados | ingles (en), hindi (hi), gujarati (gu) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Tamano del repositorio | 0,3 GB |
| Pipeline declarado | text-to-speech |
| Voces incluidas | 3 (ingles masculina, gujarati femenina, gujarati masculina) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo en la model card: no se indica si emplea un modelo acustico neuronal de tipo seq2seq, difusion, VITS/Kokoro o un vocoder neuronal, ni se detallan capas, dimensiones o tokens de entrenamiento. El unico dato tecnico relevante es el formato de artefacto: ficheros ONNX, lo que apunta a inferencia en dispositivo, potencialmente con ONNX Runtime en Android.

Tampoco hay informacion sobre la composicion del dataset, el proceso de entrenamiento, tecnicas de super-resolucion o destilacion, ni sobre si se aplico alguna forma de RLHF o control prosodico. La model card indica unicamente que las tres voces forman parte de una aplicacion para usuarios ciegos, dado que las voces se "destinan a personas ciegas".

## Capacidades

- Sintesis de voz (text-to-speech) para lectura en voz alta de texto en tres voces distintas.
- Soporte de los idiomas ingles, hindi y gujarati en la generacion de voz (según los tags de idioma).
- Ejecucion en formato ONNX, orientada a inferencia local en dispositivo sin servidor.
- Integracion como motor TTS de una aplicacion Android (Mukesh TTS).
- No ofrece capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes.
- No se documenta soporte de control de emociones, estilos ni clonacion de voz.

## Casos de uso

- Lectura en voz alta de mensajes y notificaciones en Android: el modelo puede sustituir al motor TTS del sistema en la app Mukesh TTS para que usuarios ciegos escuchen la informacion en pantalla en ingles o gujarati.
- Navegacion de pantallas por un lector de pantalla: la app puede invocar las voces para leer etiquetas, botones y contenido de interfaz, por lo que el modelo debe correr en dispositivo con el minimo consumo de bateria (ONNX).
- Acceso a documentos en hindi y gujarati: una vez integrado en la app, el motor permite convertir articulos o notas en audio para usuarios con discapacidad visual que hablan estos idiomas.
- Almacenamiento offline: al ser pesos ONNX de 0,3 GB, el usuario puede disponer de lectura de voz sin conexion, adecuado para entornos con conectividad limitada.
- Dispositivos con recursos limitados: el modelo es ONNX y la app migraria a inferencia en CPU, lo que permite usarlo en telefonos de gama baja.
- Generacion de avisos y alertas habladas en aplicaciones de accesibilidad: el motor puede locutar avisos breves en ingles, hindi y gujarati dentro de interfaz accesible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (los ficheros ONNX son de 0,3 GB en total para tres voces; la huella por voz es significativamente menor, aunque no se detalla).
- GPU recomendadas: no se especifican; el formato ONNX y el contexto (app Android) indican inferencia en CPU en dispositivo.
- Cabe en GPU de consumo: si, en principio cualquier GPU que ejecute ONNX Runtime, aunque no hay requisitos medidos publicados.
- Opciones de despliegue: ONNX Runtime (integrado en la app Android Mukesh TTS); no hay documentacion de compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que son motores de LLM y no aplican a este formato y tarea.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Formato | Licencia | Contexto/notas |
|---|---|---|---|---|---|
| Mukesh TTS Voices | TTS ONNX (3 voces) | en, hi, gu | ONNX | MIT | No dispone de datos de arquitectura ni benchmarks |
| Kokoro (TTS) | TTS (82M params) | Multilingue | ONNX | Apache 2.0 | Modelo TTS neuronal ampliamente usado en apps |
| Piper TTS | TTS | Multilingue | ONNX | MIT | Ligero, orientado a CPU/Raspberry Pi |
| Coqui XTTS v2 | TTS con clonacion | Multilingue | PyTorch | Coqui CPML | Clonacion de voz, mayor huella de recursos |

Los modelos comparables anteriores son opciones de referencia del ecosistema TTS; los datos concretos de Mukesh TTS Voices para una comparativa cuantitativa (WER, MOS, tamano por voz) no estan publicados.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no hay informacion sobre sesgos en las voces.
- Riesgo de alucinacion: en TTS se traduce en errores de pronunciacion o prosodia; no hay evaluaciones que los cuantifiquen.
- Limitaciones de contexto o idioma: solo se declaran tres idiomas (en, hi, gu); no se documenta cobertura de otros idiomas.
- Restricciones de licencia: MIT, con reconocimiento de autoria; sin restricciones de uso comercial explicitas.
- Caveat de produccion: el repositorio no incluye especificaciones tecnicas (tamano de cada voz, requisitos, calidad); la ausencia de benchmarks y de datos de entrenamiento impide evaluar su rendimiento frente a alternativas.
- La model card no proporciona instrucciones de uso, codigo de inferencia ni API, solo los ficheros de voz.
- El autor indica que las voces estan orientadas a personas ciegas y forman parte de una app Android; no hay garantia de soporte para otros usos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mukesh-ahir/mukesh-tts-voices
