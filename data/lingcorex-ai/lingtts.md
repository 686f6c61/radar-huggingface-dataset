# LingCoreX-AI/LingTTS

## Resumen

LingTTS es un modelo de síntesis de voz neuronal (text-to-speech) desarrollado por LingCoreX-AI, diseñado para ejecutarse de forma totalmente offline en microcontroladores de la clase ESP32-S3. Convierte texto en chino mandarín o inglés en audio PCM de 16 kHz mono, sin necesidad de conexión a la nube, lo que lo hace adecuado para dispositivos embebidos con recursos muy limitados.

El modelo y el motor de inferencia se distribuyen a través de un SDK comunitario alojado en GitHub, no como pesos independientes listos para Transformers. El repositorio de Hugging Face contiene únicamente la model card, no un checkpoint autónomo. El SDK 0.4.0 soporta chino mandarín e inglés completo mediante recursos de idioma separados, con control de velocidad de habla entre 0,5× y 2,0×.

Su relevancia radica en que demuestra que la síntesis de voz neuronal es viable en hardware de menos de 4 MB de flash y con unos 2,6 MB de PSRAM, un espacio históricamente reservado a motores TTS basados en concatenación o formantes. La licencia comunitaria permite uso personal, educativo y prototipado interno, pero exige autorización escrita para despliegue comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo neuronal cuantizado y empaquetado; no se publica la arquitectura interna) |
| Parametros totales | No disponible (el autor indica que no se ha publicado un recuento verificado; el tamaño de fichero no debe interpretarse como número de parámetros) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el modelo se distribuye cuantizado y empaquetado, sin detallar el esquema) |
| Idiomas soportados | Chino mandarín e inglés (recursos separados; no se soporta síntesis mixta chino-inglés) |
| Licencia | LingTTS Community License 1.0 (código de ejemplo, cabeceras públicas e integración bajo MIT; motor precompilado, modelo, diccionario y firmware bajo licencia comunitaria) |
| Formato de pesos | Paquete de modelo propietario del SDK (no es un checkpoint Transformers; no se distribuyen safetensors ni GGUF) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo, el número de parámetros, los datos de entrenamiento ni si se aplicaron técnicas de ajuste como RLHF o DPO. El autor indica explícitamente que el modelo desplegado está cuantizado y empaquetado, y que no se ha publicado un recuento verificado de parámetros.

Los únicos datos técnicos disponibles se refieren al despliegue: el modelo base ocupa aproximadamente 1,83 MB por voz (existe una segunda voz opcional del mismo tamaño), la biblioteca, el modelo y el diccionario suman unos 2,6 MB de flash, y la salida es PCM de 16 kHz, 16 bits, mono, entregada por fragmentos. El SDK se integra mediante ESP-IDF y expone una interfaz C con funciones como `lingtts_engine_set_speed()` y el campo `cfg.speed`.

## Capacidades

- Síntesis de voz offline en chino mandarín e inglés, con recursos de idioma separados que deben cargarse junto con su diccionario correspondiente.
- Control de velocidad de habla con valor por defecto 1,0× y rango recomendado de 0,5× a 2,0×.
- Generación de audio PCM de 16 kHz, 16 bits, mono, entregado en fragmentos para reproducción en streaming.
- Ejecución local en ESP32-S3 sin conexión a la nube.
- Integración mediante SDK C sobre ESP-IDF, con demo que expone un punto de acceso Wi-Fi y una interfaz web para introducir texto y reproducir audio.
- No soporta SSML ni controles de emoción.
- No soporta síntesis mixta chino-inglés.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni modo de razonamiento.

## Casos de uso

- Dispositivos de información doméstica: un altavoz o panel con ESP32-S3 puede leer en voz alta la hora, el clima o notificaciones locales sin depender de servicios en la nube, gracias a que el modelo cabe en unos 2,6 MB de flash y requiere unos 2,63 MB de PSRAM.
- Juguetes y dispositivos infantiles con cuentos: el modelo sintetiza historias y pasajes cortos en chino o inglés de forma local, lo que elimina costes recurrentes de API y funciona sin conectividad.
- Terminales de atención en comercio o industria: mensajes de estado, avisos de seguridad y confirmaciones de operación generados en el propio dispositivo, con control de velocidad para adaptarse a entornos ruidosos.
- Prototipado de interfaces de voz en I+D interno: el SDK permite integrar TTS en prototipos de empresa sin coste de licencia, siempre que no se despliegue comercialmente sin autorización escrita.
- Evaluación de viabilidad de TTS neuronal en hardware embebido: el RTF medido de 0,42 con PSRAM y 0,48 con RAM interna permite comparar con motores basados en concatenación antes de comprometer un diseño de producto.
- Demostraciones y formación: el paquete comunitario incluye un demo con punto de acceso Wi-Fi (`LingTTS-Demo`) y página web en 192.168.4.1 para introducir texto y reproducir audio, útil en talleres y presentaciones.
- Accesibilidad en dispositivos de bajo coste: lectura de textos breves para personas con discapacidad visual en equipos que no pueden asumir el coste de un SoC con acelerador de IA.

## Benchmarks y rendimiento

Los datos disponibles son mediciones históricas de rendimiento en placa para chino mandarín con el SDK 0.2.0-rc1, no benchmarks del SDK 0.4.0 ni de inglés. Se midieron en una ESP32-S3 N16R8 a 240 MHz con ESP-IDF 5.5.6.

| Metrica | Resultado medido |
|---|---|
| Salida de audio | PCM de 16 kHz, 16 bits, mono, entregado por fragmentos |
| RTF | 0,42 con PSRAM / 0,48 con RAM interna (ejemplo hello, incluye front end de texto); 0,53–0,54 en el demo Wi-Fi |
| Primer PCM | 0,27–0,32 s desde la invocación (no incluye latencia de reproducción del altavoz) |
| Memoria | 2,63 MB de PSRAM más aproximadamente 1 KB de RAM interna, o 151 KB de RAM interna sin PSRAM; pila de tarea, DMA y memoria de aplicación son adicionales |
| Flash | Aproximadamente 2,6 MB para biblioteca, modelo y diccionario; cabe en 4 MB de flash según la aplicación y las particiones |
| Fichero de modelo | Aproximadamente 1,83 MB por voz base; la segunda voz opcional también ocupa unos 1,83 MB |

No se han publicado resultados de benchmarks de calidad de síntesis (MOS, WER, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo se ejecuta en microcontrolador, no en GPU. Requiere aproximadamente 2,63 MB de PSRAM más unos 1 KB de RAM interna, o 151 KB de RAM interna si se prescinde de PSRAM (más pila de tarea, DMA y memoria de aplicación).
- GPU recomendadas: no aplica. El hardware objetivo es una ESP32-S3 N16R8 a 240 MHz.
- Cabe en GPU de consumo: no aplica. El demo online ejecuta el mismo código C y modelo compilados para servidor PC, pero no se documentan requisitos de GPU para esa variante.
- Opciones de despliegue: SDK comunitario sobre ESP-IDF (interfaz C), paquete de demo con flasheo mediante `esptool` 4.12.0, y demo web servido desde el propio dispositivo. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF de 0,42 con PSRAM y 0,48 con RAM interna en el ejemplo hello; 0,53–0,54 en el demo Wi-Fi. Primer PCM entre 0,27 y 0,32 s desde la invocación.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Los motores TTS neuronales para ESP32-S3 no son una categoría con benchmarks públicos homogéneos, y la model card no incluye comparaciones con alternativas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LingTTS | No disponible | No disponible | RTF 0,42–0,54 en ESP32-S3 (medición histórica, chino) | LingTTS Community License 1.0 | SDK en GitHub, model card en Hugging Face |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Chino e inglés requieren su propio modelo y diccionario emparejados; la síntesis mixta chino-inglés no está soportada actualmente.
- No se soportan SSML ni controles de emoción.
- Los caracteres polifónicos, nombres propios y números de modelo pueden requerir adaptación del texto antes de la síntesis.
- Solo se ha adaptado el chip ESP32-S3; otros chips no están soportados.
- La licencia comunitaria permite gratis proyectos personales, educación e I+D, pruebas y prototipos internos de empresa, pero el despliegue comercial exige autorización escrita (contacto: service@lingcorex.cn). El motor y el modelo no son software de código abierto.
- El repositorio de Hugging Face no contiene pesos autónomos ni un checkpoint listo para Transformers; la distribución real es mediante el SDK de GitHub.
- No se ha publicado el recuento de parámetros ni la arquitectura interna, lo que dificulta estimar calidad, sesgos o comportamiento fuera de los casos medidos.
- El riesgo de alucinación en sentido estricto no aplica a un TTS, pero sí el riesgo de pronunciación incorrecta en textos no adaptados.
- Las mediciones de rendimiento corresponden al SDK 0.2.0-rc1 y a chino mandarín; no hay datos publicados para el SDK 0.4.0 ni para inglés.
- No se documentan sesgos lingüísticos ni de hablante; las voces disponibles son limitadas (una voz base y una segunda voz opcional).

## Enlaces

- Model card en Hugging Face: https://huggingface.co/LingCoreX-AI/LingTTS
- Repositorio GitHub: https://github.com/LingCoreX-AI/LingTTS
- Release SDK 0.4.0: https://github.com/LingCoreX-AI/LingTTS/releases/tag/v0.4.0
- Demo online: https://edge.lingcorex.cn
- Muestra de audio en inglés en ESP32-S3: https://github.com/LingCoreX-AI/LingTTS/blob/main/samples/english-short.wav
- Licencia comunitaria: https://github.com/LingCoreX-AI/LingTTS/blob/main/licenses/LingTTS-Community-License-1.0.md
- Licencia MIT de ejemplos e integración: https://github.com/LingCoreX-AI/LingTTS/blob/main/licenses/MIT.txt
- Documentación de recursos y rendimiento: https://github.com/LingCoreX-AI/LingTTS/blob/main/docs/资源与性能.md
- Guía de integración: https://github.com/LingCoreX-AI/LingTTS/blob/main/docs/集成指南.md
- Guía de cambio de recursos de inglés: https://github.com/LingCoreX-AI/LingTTS/blob/main/docs/英语资源切换.md
- Issues: https://github.com/LingCoreX-AI/LingTTS/issues
