# AILogDev/chibi-tts-ailog

## Resumen

chibi-tts-ailog (nombre interno "あいろぐ" / ailog) es un modelo de síntesis de voz (text-to-speech) en japones de hablante unico, desarrollado por AILogDev. Se trata de un ajuste fino del modelo base simulacra-inc/chibi-tts, entrenado con voces sinteticas generadas por el modelo docente Irodori-TTS v5-Small-MF de Aratako a partir de una voz de referencia propia del autor. El paquete incluye, ademas del modelo de hablante principal, un decodificador destilado de pequeno tamano pensado para ejecucion en microcontroladores ESP32 (familia CoreP4X y CoreS3).

El modelo resuelve un caso muy concreto: sintesis de voz japonesa en dispositivo embebido con recursos muy limitados. El decodificador destilado ocupa 328.512 bytes (decodificador principal) mas 46.592 bytes (corrector de tono), con una ganancia de ruido corregida en +1,25 dB. El modelo de hablante completo tiene 4.532.683 parametros y genera audio a 24 kHz mono. Es relevante porque demuestra que es viable llevar TTS neuronal de calidad aceptable a hardware tipo ESP32 mediante destilacion, con tasas de tiempo real (RTF) de 0,097 en CoreP4X y 0,498 en CoreS3 sobre un conjunto de 14 frases japonesas.

La licencia es Apache 2.0 y el autor permite uso comercial, modificacion y redistribucion, aunque con la advertencia de que el modelo docente y las voces de referencia no se distribuyen con el paquete.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo TTS derivado de chibi-tts; el paquete incluye un decodificador destilado para embebido) |
| Parametros totales | 4.532.683 (modelo de hablante); decodificador destilado: 375.104 bytes en total (328.512 + 46.592) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el decodificador destilado se distribuye en formato binario propio) |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors + config.json) y binario propio (ailog-distill.bin) |

## Arquitectura y entrenamiento

El modelo parte de chibi-tts de simulacra-inc y se adapta a un hablante unico mediante ajuste fino supervisado con voces sinteticas. El proceso de entrenamiento descrito por el autor es el siguiente: se genera un corpus docente con Irodori-TTS v5-Small-MF a partir de una voz de referencia propia; la adaptacion final del hablante se realiza con 1.500 frases de un corpus oficial, alineando las caracteristicas acusticas del docente con las caracteristicas del hablante en prediccion propia. Para el decodificador destilado se extraen hasta 7 puntos por fonema de tono y coeficientes de filtro a partir de 5.128 muestras de la version Full embebida, y se anaden 640 muestras de saludos para el corrector de tono.

El decodificador destilado se almacena en ailog-distill.bin como dos bloques consecutivos: decodificador principal (328.512 bytes) y corrector de tono (46.592 bytes). La ganancia de ruido esta corregida en +1,25 dB. El paquete no incluye la voz de referencia, las voces docentes ni los pesos de Irodori-TTS. El archivo phase.json contiene la condicion de ruido de fase seleccionada. No se dispone de informacion sobre la arquitectura interna del transformer subyacente, el numero de capas o la composicion exacta del dataset de entrenamiento.

## Capacidades

- Sintesis de voz en japones de hablante unico ("あいろぐ", ID de configuracion ailog) a 24 kHz mono.
- Ejecucion en microcontroladores ESP32 mediante el decodificador destilado incluido en el paquete.
- Integracion con el repositorio chibi-tts-esp32: el script tools/prepare.py descarga y verifica los archivos necesarios y los guarda en models/ailog.
- Prueba de sintesis en host mediante bash tools/test-host.sh.
- No se documentan capacidades de clonacion de voz, multilingue, control de emociones, tool calling ni agentes; el modelo es estrictamente TTS de un hablante.

## Casos de uso

- Dispositivos embebidos con ESP32: el decodificador destilado permite sintetizar frases japonesas en CoreP4X (RTF 0,097) y CoreS3 (RTF 0,498), lo que posibilita interfaces de voz locales sin conexion a la nube.
- Juguetes o gadgets conversacionales: el modelo de hablante unico encaja en productos de voz fija con personalidad definida, sin necesidad de gestionar multiples voces.
- Sistemas de aviso y notificaciones en japones: sintesis de mensajes cortos en dispositivos de bajo consumo, con la ventaja de que el modelo cabe en memoria de microcontrolador.
- Prototipado de asistentes de voz en japones: el flujo con tools/prepare.py y tools/test-host.sh permite evaluar la voz en PC antes de desplegar en hardware.
- Investigacion en destilacion de modelos TTS: el paquete documenta el proceso de extraccion de puntos de tono y filtros por fonema, util como referencia para replicar la tecnica en otros idiomas.
- Demostraciones de TTS local en entornos sin GPU: al no requerir aceleracion, el modelo puede ejecutarse en placas de bajo coste para pruebas de concepto.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| CAM++ similitud coseno media (modelo base) | 0,8929 | 19 frases, comparado con voz docente sintetica |
| CAM++ similitud coseno media (modelo base) | 0,8910 | 30 frases, comparado con voz docente sintetica |
| CAM++ similitud coseno media (modelo base) | 0,7924 | 19 frases, comparado con voz de referencia original |
| CAM++ similitud coseno media (modelo base) | 0,7883 | 30 frases, comparado con voz de referencia original |
| RTF en CoreP4X | 0,097 | 14 frases japonesas, incluye estimacion de lectura y sintesis |
| RTF en CoreS3 | 0,498 | 14 frases japonesas, incluye estimacion de lectura y sintesis |

Las metricas CAM++ corresponden al modelo base con fonemas fijos y no evaluan la version destilada ni la salida real del altavoz. El autor advierte que se trata de caracteristicas usadas tambien en el entrenamiento y que no equivalen a una valoracion humana de naturalidad. Se observan diferencias en la lectura de nombres propios, preguntas y reproduccion de agudos.

## Requisitos de hardware

- Inferencia del modelo de hablante: no se especifica VRAM; con 4,5 millones de parametros es viable en CPU.
- Decodificador destilado: 328.512 bytes + 46.592 bytes, disenado para ESP32 (CoreP4X y CoreS3).
- GPU recomendadas: no aplica; el modelo no requiere GPU.
- Cabe en GPU consumer: si, aunque no es su objetivo; el despliegue previsto es en microcontrolador o CPU.
- Opciones de despliegue: repositorio chibi-tts-esp32 (tools/prepare.py, tools/test-host.sh); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF 0,097 en CoreP4X y 0,498 en CoreS3 sobre 14 frases japonesas.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chibi-tts-ailog | 4.532.683 (hablante) + decodificador destilado | Japones | No disponible | Apache 2.0 | Hugging Face |
| simulacra-inc/chibi-tts (base) | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| Irodori-TTS v5-Small-MF (docente) | No disponible | Japones | No disponible | No disponible (restricciones eticas en su model card) | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta japones y un unico hablante; no hay clonacion ni cambio de voz.
- Las metricas CAM++ se calcularon con caracteristicas usadas en entrenamiento y no miden naturalidad percibida por personas.
- Diferencias conocidas en lectura de nombres propios, entonacion de preguntas y reproduccion de agudos.
- El decodificador destilado no admite combinarse con otro hablante ni escribirse directamente en el dispositivo sin el flujo de preparacion.
- La licencia Apache 2.0 cubre el modelo y la configuracion, pero no los pesos de Irodori-TTS, la voz de referencia ni las imagenes de personaje; el audio generado no tiene una licencia uniforme especificada.
- La model card de Irodori-TTS incluye restricciones eticas sobre imitacion de voz sin consentimiento y usos enganosos que deben respetarse.
- No hay informacion sobre sesgos, riesgo de alucinacion (no aplica a TTS en el sentido habitual) ni latencia fuera de los RTF indicados.

## Enlaces

- Hugging Face: https://huggingface.co/AILogDev/chibi-tts-ailog
- Modelo base: https://huggingface.co/simulacra-inc/chibi-tts
- Modelo docente: https://huggingface.co/Aratako/Irodori-TTS-v5-Small-MF
- Repositorio ESP32: https://github.com/Corvelis/chibi-tts-esp32
- Guia de preparacion en PC: https://github.com/Corvelis/chibi-tts-esp32/blob/main/docs/setup.md
- Licencia del modelo docente y restricciones eticas: https://huggingface.co/Aratako/Irodori-TTS-v5-Small-MF#-license--ethical-restrictions
