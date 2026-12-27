# brevitech/neutts-mini-1-web

## Resumen

NeuTTS Mini 1 Web es una copia no oficial del modelo de sintesis de voz NeuTTS Mini 1 de Neuphonic Limited, redistribuida por brevitech en formato GGUF y preparada para ejecutarse directamente en el navegador mediante una build WebAssembly del motor NeuTTS. El objetivo es ofrecer text-to-speech con clonacion de voz sin servidor: los datos nunca salen del dispositivo del usuario, ya que tanto los pesos como la inferencia se ejecutan en cliente.

El modelo base cuenta con 37.043.409 parametros de pesos completos repartidos en dos GGUF: un backbone (`neutts-backbone-q8_0.gguf`) y un decoder (`neutts-decoder-q8_0.gguf`), ambos cuantizados en q8_0. La salida de audio es PCM Float32 mono a 24 kHz. El repositorio ocupa 0,1 GB e incluye voces integradas en formato `.mtv` y datos de pronunciacion de chino (`zh_g2p.bin.gz`).

Es relevante porque demuestra una via practica de TTS privado y sin backend: la primera ejecucion descarga unos 80 MB desde Hugging Face y a partir de ahi toda la sintesis ocurre en cliente, con soporte para ocho idiomas o variantes (en, en-GB, de, es, fr, it, pt, ko y zh). La licencia NeuTTS Open License 1.1 permite uso gratuito, pero restringe el uso comercial a organizaciones con ingresos anuales inferiores a 1 millon de dolares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (motor NeuTTS con backbone y decoder separados; no se detalla la arquitectura interna) |
| Parametros totales | 37.043.409 (metadatos del Hub, pesos completos) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | q8_0 (GGUF) |
| Idiomas soportados | en, en-GB, de, es, fr, it, pt, ko, zh |
| Licencia | neutts-open-license-1.1 (Otro: uso comercial solo si ingresos anuales < 1M USD) |
| Formato de pesos | GGUF (backbone y decoder); voces en `.mtv`; datos G2P `zh_g2p.bin.gz` |

## Arquitectura y entrenamiento

No se ha publicado en la informacion disponible la arquitectura interna del modelo NeuTTS Mini 1 (tipo de red, capas, atencion, etc.). Lo que si se conoce es su descomposicion en dos componentes GGUF: un backbone y un decoder, ambos cuantizados en q8_0, y un generador de audio cuya salida es PCM Float32 mono a 24 kHz. El engine se distribuye como build WebAssembly (`neutts-web.mjs` y `neutts-web.wasm`).

Tampoco hay datos sobre el corpus de entrenamiento, numero de tokens, composicion del dataset, ni si se aplico RLHF o DPO. La model card de esta copia solo documenta los ficheros incluidos (GGUF sin modificar respecto al original, voces integradas del repositorio `neuphonic/neutts`, y `zh_g2p.bin.gz` recomprimido con gzip) y remite a los avisos de terceros en `THIRD_PARTY_NOTICES.txt`. La voz se elige con un fichero `.mtv` junto con la frase exacta que contiene y el idioma; para chino se requiere ademas el fichero `zh_g2p.bin`. Los textos largos deben dividirse en fragmentos de unos 220 caracteres (90 para coreano y 50 para chino) y sintetizarse por separado.

## Capacidades

- Sintesis de voz (text-to-speech) en cliente, sin servidor ni subida de datos.
- Clonacion de voz mediante ficheros `.mtv` y su transcripcion exacta asociada.
- Multilingue: en, en-GB, de, es, fr, it, pt, ko y zh.
- Salida de audio PCM Float32 mono a 24 kHz.
- Ejecucion en navegador con WebAssembly, sin dependencias de backend.
- Funcionamiento offline tras la primera carga (descarga inicial de unos 80 MB).
- Procesado por fragmentos para textos largos (220 caracteres en general, 90 en coreano, 50 en chino).
- No disponible: soporte de tool calling, function calling, agentes, vision, audio de entrada o modo de razonamiento.

## Casos de uso

- Asistentes web sin backend: integracion del engine WASM en una pagina para leer respuestas al usuario sin enviar el texto a ningun servidor, gracias a que la inferencia y los datos permanecen en cliente.
- Lectura de articulos o documentacion: division del texto en bloques de 220 caracteres y sintesis secuencial, con descarga inicial unica de 80 MB y funcionamiento posterior offline.
- Privacidad en aplicaciones sanitarias o legales: la ausencia de subida de datos permite sintetizar texto sensible en el propio dispositivo, siempre que los ingresos anuales del emisor no superen 1M USD.
- Prototipos de voz para E-learning o audiolibros: generacion de narraciones en varios idiomas con voces predefinidas, usando `.mtv` y la frase de referencia correspondiente.
- Accesibilidad en paginas estaticas: boton "Speak" que convierte contenido seleccionado en audio en navegador sin infraestructura, replicando el ejemplo oficial `index.html`.
- Internacionalizacion de mensajes: lectura de avisos o mensajes en en, de, es, fr, it, pt, ko o zh con una sola build y cambio de idioma por parametro.
- Demos offline en entornos sin red o con conectividad limitada, una vez cacheados los pesos GGUF y el motor en el navegador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en navegador con WebAssembly: no requiere GPU dedicada, se ejecuta en CPU del cliente.
- Descarga inicial: aproximadamente 80 MB (pesos GGUF q8_0 y motor WASM).
- Repositorio y ficheros asociados: 0,1 GB de tamano total del repo.
- Almacenamiento en cliente: los ficheros se escriben en el sistema de ficheros virtual del engine (`FS.writeFile`).
- Opciones de despliegue: WebAssembly en navegador (motor `neutts-web.mjs` y `neutts-web.wasm` autoalojados); el ejemplo oficial usa `npx serve`.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- VRAM: no aplica al modo navegador; no disponible para despliegue con GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| brevitech/neutts-mini-1-web | 37.043.409 (pesos completos) | No disponible | No disponible | neutts-open-license-1.1 | Hugging Face (copia no oficial, GGUF) |
| neuphonic/neutts-mini-1 | No disponible en esta informacion | No disponible | No disponible | neutts-open-license-1.1 | Hugging Face (original) |
| Otras alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Es una copia no oficial: el autor de esta ficha no es Neuphonic Limited; para usos no cubiertos se recomienda el modelo original `neuphonic/neutts-mini-1`.
- Licencia: el uso comercial solo se permite con ingresos anuales inferiores a 1 millon de dolares; por encima, hay que negociar con el titular.
- La clonacion de voz requiere permiso explicito del hablante del fichero `.mtv`.
- Los ficheros `neutts-web.mjs` y `neutts-web.wasm` del demo pueden cambiar de direccion; en produccion hay que autoalojarlos.
- Riesgo de alucinacion no aplica como en modelos de texto, pero la sintesis puede no reproducir fielmente el texto en entrada mal formada; no hay evidencia publicada de calidad.
- El chino requiere un paso adicional de descompresion de `zh_g2p.bin.gz` a `/data/zh_g2p.bin`.
- Los textos largos deben fragmentarse (220 caracteres general, 90 en coreano y 50 en chino) para limitar errores de sintesis.
- No disponible: datos sobre sesgos, evaluacion, rendimiento o robustez del modelo base en la informacion proporcionada.
- Los avisos de terceros de los voces y datos G2P estan en `THIRD_PARTY_NOTICES.txt`; hay que revisarlos antes de redistribuir.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/brevitech/neutts-mini-1-web
- Modelo base: https://huggingface.co/neuphonic/neutts-mini-1
- Demo en vivo: https://brevitech-tools.static.hf.space/voice-cloning
- Repositorio del motor: https://github.com/neuphonic/neutts
- Motor WASM: https://brevitech-tools.static.hf.space/vendor/neutts/neutts-web.mjs
- Licencia: https://huggingface.co/brevitech/neutts-mini-1-web/blob/main/LICENSE
- Avisos de terceros: https://huggingface.co/brevitech/neutts-mini-1-web/blob/main/THIRD_PARTY_NOTICES.txt
