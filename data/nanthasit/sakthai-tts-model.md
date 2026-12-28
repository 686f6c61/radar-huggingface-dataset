# Nanthasit/sakthai-tts-model

## Resumen

SakThai TTS (Kokoro-82M) es un empaquetado en formato GGUF del modelo de síntesis de voz Kokoro-82M desarrollado por hexgrad, redistribuido por Nanthasit como parte de su familia de modelos SakThai. El archivo principal, `kokoro-82m-q8_0.gguf`, ocupa 141.322.336 bytes (aproximadamente 141 MB) y está cuantizado en Q8_0 para inferencia en CPU, sin necesidad de GPU ni de API en la nube.

El modelo resuelve la síntesis de voz local y privada con 81.731.256 parámetros, 54 voces originales de Kokoro y soporte para 8 idiomas (inglés, japonés, chino mandarín, español, francés, hindi, italiano y portugués brasileño). Por su tamaño reducido puede ejecutarse en dispositivos con recursos limitados como una Raspberry Pi, con un consumo mínimo de 180 MB de RAM libre y 150 MB de disco.

Es relevante ahora porque ofrece una alternativa de TTS completamente offline y de código abierto bajo licencia Apache 2.0, adecuada para aplicaciones de accesibilidad, interfaces sin pantalla y despliegues en el borde (edge computing). Conviene señalar que Nanthasit no entrenó el modelo: se trata de una redistribución de Kokoro-82M, y el autor corrigió en diciembre de 2026 que tailandés y coreano aparecían listados por error, ya que Kokoro no dispone de voces para esos idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en Kokoro-82M (arquitectura tensor core de Kokoro; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 81.731.256 (aprox. 82M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q8_0 |
| Idiomas soportados | Ingles, japones, chino mandarin, espanol, frances, hindi, italiano y portugues brasileno (8 idiomas con voces originales de Kokoro); el campo `language` del Hub lista ademas coreano, aleman, polaco, ruso, arabe, bengali y tailandes, pero el autor aclara que tailandes y coreano se listaron por error |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF Q8_0 (archivo `kokoro-82m-q8_0.gguf`, 141.322.336 bytes); el modelo base Kokoro-82M usa los formatos propios de la libreria `kokoro` |

## Arquitectura y entrenamiento

SakThai TTS es un paquete cuantizado del modelo Kokoro-82M de hexgrad, con 81.731.256 parametros. La informacion disponible no detalla la arquitectura interna ni los datos de entrenamiento de Kokoro-82M: el autor indica explicitamente que SakThai no entreno el modelo, sino que lo reempaqueto como archivo GGUF. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion principal de este empaquetado es practica: cuantizar el modelo a Q8_0 en GGUF reduce el peso a 141 MB y permite inferencia solo en CPU con requisitos minimos de 1 nucleo a 1,5 GHz y 180 MB de RAM libre. Las etiquetas del repositorio mencionan despliegue en Raspberry Pi y escenarios de accesibilidad y pantalla ausente. El repositorio dispone de un Space de demostracion, pero el autor advierte que ese Space usa la voz del propio navegador y no ejecuta el archivo GGUF.

## Capacidades

- Sintesis de voz (text-to-speech) con 54 voces en el Kokoro original.
- Generacion de audio a 24 kHz con la voz `af_bella` en el ejemplo del widget.
- Soporte multilingue para 8 idiomas: ingles, japones, chino mandarin, espanol, frances, hindi, italiano y portugues brasileno.
- Inferencia 100% local y offline, sin API en la nube ni envio de datos a terceros.
- Ejecucion en CPU y en hardware de bajo consumo (Raspberry Pi, portatiles, servidores sin GPU).
- Integracion mediante la libreria Python `kokoro` (version >= 0.9.2) con `KPipeline`, que ofrece control completo de voces.
- Redistribucion en GGUF Q8_0 compatible con flujos de inferencia local.
- Capacidades de generacion de texto, razonamiento, codigo o vision no disponibles: el modelo es exclusivamente de sintesis de voz.

## Casos de uso

- Accesibilidad auditiva: el modelo puede narrar contenido de texto a voz en aplicaciones para personas con discapacidad visual, con ejecucion offline en el propio dispositivo mediante 141 MB de pesos y 8 idiomas.
- Interfaces sin pantalla: asistente doméstico o altavoz local que sintetiza respuestas en ingles, espanol o frances sin depender de conectividad, gracias a que todo el modelo cabe en 180 MB de RAM.
- Privacidad en lectura de documentos: aplicaciones medicas, legales o personales que leen en voz alta documentos sensibles sin salir de la maquina, ya que no hay llamadas a servicios externos.
- Prototipos en Raspberry Pi: proyectos de domotica o IoT con Raspberry Pi OS Bookworm que integran la etapa de voz mediante el archivo GGUF Q8_0, con requisitos de un solo nucleo a 1,5 GHz.
- Generacion de audio para contenidos multilingues: produccion de narraciones en 8 idiomas en pipelines locales mediante `KPipeline` de la libreria `kokoro` y control de voces.
- Educacion y e-learning offline: lectura de lecciones o ejercicios en dispositivos sin conexion, aprovechando el amplio catalogo de 54 voces y la licencia Apache 2.0 sin restricciones de uso comercial.
- Pruebas de integracion en CI sin GPU: validacion de flujos de voz en runners de CPU con 300 MB de RAM recomendados y disco de 300 MB.

## Benchmarks y rendimiento

Los unicos datos disponibles son los declarados por el autor en el `model-index`, referidos a la calidad del modelo original Kokoro-82M en ingles. No consta que la velocidad ni la calidad del archivo GGUF Q8_0 esten medidas.

| Metrica | Valor | Modelo evaluado | Verificado |
|---|---|---|---|
| MOS (ingles, upstream Kokoro-82M) | 3,87 | Kokoro-82M original (no este archivo GGUF) | No |

El autor indica que la velocidad y la calidad de este archivo no se han medido y que el valor MOS de 3,87 corresponde al informe del paper de Kokoro-82M.

## Requisitos de hardware

- VRAM: no se requiere GPU; el modelo esta pensado para CPU con un archivo de 141 MB.
- CPU minima: 1 nucleo a 1,5 GHz; recomendado 2 o mas nucleos a 2,0 GHz o superior.
- RAM: 180 MB libres como minimo; 300 MB recomendados.
- Disco: 150 MB minimos; 300 MB recomendados.
- Sistemas operativos: Linux, macOS y Windows; se recomienda Linux (Raspberry Pi OS Bookworm) para el despliegue en Raspberry Pi.
- Despliegue: inferencia local mediante la libreria `kokoro` >= 0.9.2 y el archivo GGUF; el autor indica que no hay inferencia serverless y que el Space de demostracion usa la voz del navegador, no este archivo.
- Latencia y throughput: no disponibles; el autor no ha medido el rendimiento de este archivo.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Inferencia en CPU | Disponibilidad |
|---|---|---|---|---|---|---|
| SakThai TTS (este modelo) | 81,7M | 8 (con voces) | GGUF Q8_0, 141 MB | Apache 2.0 | Si, desde 180 MB de RAM | Hugging Face |
| Kokoro-82M (hexgrad) | 82M | 8 (con voces) | Formatos de la libreria `kokoro` | Apache 2.0 | Si, con la libreria original | Hugging Face |
| Otros modelos TTS open source | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

En la informacion disponible no constan otros modelos de TTS comparables con datos verificables; los tres modelos de la familia SakThai recomendados por el autor (contexto 3B, 1,5B y 0,5B) son modelos de lenguaje con tool calling, no de sintesis de voz, y no son comparables en esta categoria.

## Limitaciones y advertencias

- Este repositorio no entrena el modelo: es un reempaquetado en GGUF de Kokoro-82M de hexgrad; no hay mejoras de calidad respecto al original.
- Tailandes y coreano aparecen en el campo `language` del Hub por error; Kokoro no tiene voces para esos idiomas. El aleman, polaco, ruso, arabe y bengali tambien aparecen en las etiquetas, pero el autor solo confirma 8 idiomas con voces: ingles, japones, chino mandarin, espanol, frances, hindi, italiano y portugues brasileno.
- No hay mediciones de velocidad ni de calidad para el archivo GGUF; el unico dato, MOS 3,87, pertenece al Kokoro-82M original en ingles y esta marcado como no verificado.
- El Space de demostracion no ejecuta este modelo: usa la voz del navegador.
- No hay inferencia serverless: cualquier uso requiere ejecucion local.
- No hay informacion sobre sesgos del modelo ni sobre riesgos de alucinacion o errores de pronunciacion en idiomas concretos; no disponibles en la fuente.
- El maximo de contexto y la longitud de texto admitida por unidad de sintesis no estan documentados.
- La licencia Apache 2.0 permite uso comercial y redistribucion, pero conviene conservar la atribucion al modelo base Kokoro-82M de hexgrad y verificar el aviso de licencia en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-tts-model
- Modelo base Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- Space de demostracion (usa la voz del navegador): https://huggingface.co/spaces/Nanthasit/sakthai-tts
- Coleccion SakThai Model Family: https://huggingface.co/collections/Nanthasit/sakthai-model-family-6a64745450b12d421c1f9f02
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Perfil del autor en Hugging Face: https://huggingface.co/Nanthasit
- GitHub del autor: https://github.com/beer-sakthai
- Descarga directa del archivo GGUF: https://huggingface.co/Nanthasit/sakthai-tts-model/resolve/main/kokoro-82m-q8_0.gguf
- Paper de Kokoro-82M referenciado por el autor: no disponible como enlace en la informacion proporcionada
