# ArifiLabs/Kale-TTS-1-Nano-GGUF

## Resumen

Kale-TTS-1-Nano-GGUF es la cuantizacion en formato GGUF del modelo de sintesis de voz neuronal Kale-TTS-1-Nano, desarrollado originalmente por Kale Computer y empaquetado por Arifi Labs para su uso con el runtime nativo `llama-voice.cpp`. El modelo original se distribuye como un grafo ONNX acompanado de scripts G2P en Node.js (`to_ids.mjs`) y tensores de voz; esta version consolida todos los pesos, diez voces de ingles estadounidense y britanico, los lexicos CMUdict y un modulo KG2P basado en BiGRU en un unico fichero GGUF de 22,6 MiB.

El problema que resuelve es la sintesis de voz en entornos sin GPU y sin dependencias de Python o Node.js: el modelo alcanza 118,5 veces tiempo real sobre CPU pura y 90,9 veces tiempo real verificado en `llama-voice.cpp v0.7.3` (35,0 ms para 3,18 s de audio), con una paridad de forma de onda de coseno 0,9996 respecto al modelo original. Su relevancia radica en la combinacion de tamano minimo (22,6 MiB), licencia Apache-2.0 y ejecucion completamente local en CPU, lo que lo hace adecuado para dispositivos embebidos, aplicaciones de escritorio y despliegues sin conectividad.

El modelo cuenta con 16.259.571 parametros completos segun los metadatos del Hub, genera audio a 24 kHz y esta orientado exclusivamente al idioma ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS neuronal con modulo KG2P basado en BiGRU y decodificador neuronal; empaquetado en GGUF para `llama-voice.cpp` |
| Parametros totales | 16.259.571 (según metadatos del Hub) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (fichero unico `kale-nano.gguf`, 22,6 MiB); no se detallan esquemas de cuantizacion adicionales |
| Idiomas soportados | Ingles (10 voces de ingles estadounidense y britanico) |
| Licencia | Apache-2.0 (pesos); scripts de conversion y runtime de Arifi Labs bajo MITNC-1.0 |
| Formato de pesos | GGUF (unico fichero autocontenido) |

## Arquitectura y entrenamiento

La version original de Kale-TTS-1-Nano es un sistema de sintesis de voz neuronal compacto que combina un modulo G2P (grafema a fonema) neuronal denominado KG2P, implementado como una red BiGRU, con lexicos CMUdict y tablas lexicas embebidas. El modelo original se distribuia como un grafo ONNX junto a scripts de conversion en Node.js y tensores de voz separados; la version GGUF integra todos esos componentes en un unico fichero compatible con `llama-voice.cpp`.

Arifi Labs ha realizado la conversion a GGUF y el empaquetado de los diez perfiles de voz, los lexicos y el modulo KG2P en un solo artefacto de 22,6 MiB. La paridad de forma de onda frente al modelo original se situa en un coseno de 0,9996. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, la presencia de RLHF/DPO ni innovaciones adicionales de entrenamiento en la informacion proporcionada.

## Capacidades

- Sintesis de voz (text-to-speech) en ingles a 24 kHz.
- Diez voces predefinidas que cubren acentos de ingles estadounidense y britanico (la documentacion menciona la voz `kenzie` como ejemplo).
- Conversion grafema-fonema neuronal (KG2P con BiGRU) integrada en el propio fichero GGUF, sin dependencias externas de Node.js.
- Lexicos CMUdict embebidos para pronunciacion.
- Ejecucion en CPU pura sin uso de GPU (0 MiB de VRAM).
- CLI de linea de comandos (`llama-voice-cli`) para descarga y sintesis.
- Renderizado de audio a fichero WAV de 24 kHz.
- No dispone de soporte de tool calling, agentes, vision, audio de entrada ni modo de razonamiento.

## Casos de uso

- Sintesis de voz en dispositivos embebidos: con 22,6 MiB y ejecucion en CPU pura a 118,5 veces tiempo real, el modelo cabe en Raspberry Pi y microcontroladores con Linux, permitiendo avisos por voz locales sin GPU ni conectividad.
- Aplicaciones de escritorio con lectura de texto: integrable mediante `llama-voice-cli` para convertir articulos, notificaciones o correos en audio WAV de forma local, sin depender de servicios en la nube ni de Python.
- Sistemas de accesibilidad: generacion de respuestas habladas para lectores de pantalla o interfaces de voz en aplicaciones de escritorio, con diez voces que permiten seleccionar acento estadounidense o britanico.
- Kioscos y terminales de atencion sin GPU: el modelo puede emitir mensajes pregrabados o dinamicos en CPU sobre hardware de bajo coste, reduciendo el coste de infraestructura frente a soluciones basadas en GPU.
- Prototipado e investigacion en TTS: al ser un GGUF unico con paridad de onda de coseno 0,9996 frente al modelo ONNX original, sirve como referencia reproducible para comparar runtimes y cuantizaciones sin instalar Node.js.
- Integracion en pipelines de CI/CD de audio: la CLI y el fichero autocontenido permiten generar audios de prueba (mensajes de estado, avisos de compilacion) en entornos de integracion sin GPU y con tiempos de ejecucion de decenas de milisegundos.
- Aplicaciones offline de traduccion asistida por voz: combinado con un traductor local, puede leer en voz alta texto en ingles en entornos sin red, manteniendo todo el procesamiento en el dispositivo.

## Benchmarks y rendimiento

Los datos de rendimiento proporcionados por el autor son los siguientes:

| Metrica | Valor | Entorno |
|---|---|---|
| Velocidad de sintesis | 118,5x tiempo real | CPU pura |
| Velocidad verificada | 90,9x tiempo real (35,0 ms para 3,18 s de audio) | `llama-voice.cpp v0.7.3` sobre CPU |
| Uso de VRAM | 0 MiB | CPU pura |
| Tamano del fichero GGUF | 22,6 MiB | `kale-nano.gguf` |
| Paridad de forma de onda | coseno = 0,9996 | Frente al modelo original ONNX |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que se trata de un modelo de sintesis de voz y no de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: 0 MiB. El modelo funciona integramente en CPU.
- GPU recomendadas: no requiere GPU; se puede ejecutar en cualquier CPU x86 o ARM con soporte para el runtime `llama-voice.cpp`.
- Cabe en GPU consumer: si, aunque no es necesario; el uso de GPU no aporta ventaja en este caso.
- Opciones de despliegue: `llama-voice.cpp v0.7.3` mediante el binario `llama-voice-cli`, con descarga integrada (`--download kale-nano`) y sintesis directa a WAV. No se mencionan otros runtimes compatibles.
- Latencia y throughput: 35,0 ms para generar 3,18 s de audio en CPU (90,9x tiempo real en el entorno verificado); hasta 118,5x tiempo real segun el autor.
- Huella en disco: 22,6 MiB para el fichero GGUF y checksum SHA-256 publicado en `SHA256SUMS.txt`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento TTS | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kale-TTS-1-Nano-GGUF | 16,26 M (metadatos) | no disponible | 118,5x RT en CPU; 90,9x RT verificado en `llama-voice.cpp` | Apache-2.0 | Hugging Face, GGUF unico de 22,6 MiB |
| Kokoro-82M-GGUF | no disponible | no disponible | no disponible | no disponible | Mencionado por el autor como alternativa con mayor riqueza vocal y 9 idiomas |
| Kale-TTS-1-Nano (original ONNX) | 16,26 M (metadatos del base model) | no disponible | no disponible | Apache-2.0 | Requiere ONNX Runtime y scripts Node.js |

El autor recomienda Kale-TTS-1-Nano-GGUF para el caso de sintesis en CPU mas ligera y rapida, y Kokoro-82M-GGUF cuando se prioriza la calidad vocal y el multilingue (9 idiomas). No se dispone de datos de benchmarks comparativos publicados en la informacion proporcionada.

## Limitaciones y advertencias

- Idioma limitado: solo ingles; no soporta castellano ni otros idiomas.
- Calidad vocal inferior a modelos mas grandes segun el propio autor, que recomienda Kokoro-82M-GGUF para mayor riqueza vocal.
- Tamano de parametros: la ficha del Hub indica 16.259.571 parametros para los pesos completos, mientras que el autor describe el GGUF como una version "nano" de 22,6 MiB; conviene verificar la correspondencia exacta entre pesos originales y cuantizados.
- Dependencia de un runtime especifico: solo se documenta compatibilidad con `llama-voice.cpp v0.7.3`; no se mencionan otros runtimes GGUF como llama.cpp, Ollama, vLLM o TGI.
- Riesgo de alucinacion y errores de pronunciacion en palabras fuera de los lexicos CMUdict: el modulo KG2P debe generalizar a terminos desconocidos; no hay datos publicados sobre su tasa de error.
- Sin datos sobre sesgos: no se proporciona informacion sobre sesgos de las voces ni sobre el dataset de entrenamiento.
- Restricciones de licencia: los pesos son Apache-2.0, pero los scripts de conversion y el runtime de Arifi Labs estan bajo MITNC-1.0, una licencia propia que debe revisarse antes de uso comercial.
- No se dispone de informacion sobre el contexto maximo de texto de entrada, la latencia en distintos tipos de CPU ni el soporte de streaming de audio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ArifiLabs/Kale-TTS-1-Nano-GGUF
- Modelo original: https://huggingface.co/KaleComputer/kale-tts-1-nano
- Runtime `llama-voice.cpp` v0.7.3: https://github.com/ArifiLabs/llama-voice.cpp/releases/tag/v0.7.3
- Comparador de audio en vivo: https://arifilabs.com/llama-voice-cpp/benchmarks.html
- Space interactivo: https://huggingface.co/spaces/ArifiLabs/llama-voice-showcase
- Coleccion de modelos de voz GGUF: https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4723
- Product hub: https://arifilabs.com/llama-voice-cpp/
