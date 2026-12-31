# AndriiTretiakov/tinyasr

## Resumen

tinyasr es una familia de modelos de reconocimiento automático del habla (ASR) publicada por AndriiTretiakov como espejo no oficial de los modelos de TelegramMessenger/TinyASR. El repositorio distribuye copias sin modificar de ocho paquetes de idiomas en formato `tzf.gz`, que cubren árabe, inglés, español, italiano, portugués, ruso, ucraniano, francés, alemán, hindi, maratí, urdu, japonés, coreano y chino.

El modelo resuelve transcripción de voz a texto multilingüe en un tamaño reducido (el repositorio completo ocupa aproximadamente 0,3 GB), lo que permite ejecución en recursos limitados. Su relevancia radica en la combinación de una licencia permisiva Apache 2.0 y un conjunto amplio de 15 idiomas a partir de una arquitectura compacta orientada a ASR.

La ficha describe el espejo `AndriiTretiakov/tinyasr`; la documentación técnica y el código de entrenamiento se encuentran en el repositorio original `TelegramMessenger/TinyASR` y en el proyecto `dkaraush/tinyasr`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de ASR, derivado de TelegramMessenger/TinyASR) |
| Parametros totales | No disponible |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | ar, de, en, es, fr, hi, it, ja, ko, mr, pt, ru, uk, ur, zh (15 idiomas en 8 paquetes) |
| Licencia | Apache-2.0 |
| Formato de pesos | `tzf.gz` (formato propio del proyecto tinyasr) |

## Arquitectura y entrenamiento

No se detalla la arquitectura en la información disponible más allá de que se trata de un modelo de reconocimiento automático del habla. El repositorio base es `TelegramMessenger/TinyASR` y los ocho paquetes incluidos son copias sin modificar de la revisión `0b8ad96c026b90e3d47e20fa2b3d7b0c87a68239`.

Según la model card, los autores indican que los modelos se entrenaron principalmente con YODAS v3 (ESPnet, licencia CC BY 3.0). No hay datos disponibles sobre número de tokens, composición detallada del dataset ni técnicas de ajuste (RLHF, DPO, etc.).

## Capacidades

- Reconocimiento automático del habla (speech-to-text) en 15 idiomas.
- Paquetes multilingües agrupados por familias: `ar`; `en-es-it-pt`; `en-ru-uk`; `fr-de`; `hi-mr-ur`; `ja`; `ko`; `zh`.
- Ejecución en formato compacto `tzf.gz` orientada a recursos reducidos.
- No se dispone de información sobre tool calling, agentes, capacidades multimodales, audio más allá de ASR ni modos de razonamiento.

## Casos de uso

- Transcripción de reuniones y notas de voz en entornos de bajo consumo: el tamaño reducido del paquete y la licencia Apache 2.0 permiten desplegar transcripción en servidores modestos o dispositivos locales.
- Subtitulado automático de vídeo: los paquetes `en-es-it-pt`, `fr-de` y `en-ru-uk` cubren los principales mercados europeos para generar subtítulos por lotes.
- Atención al cliente por voz: integración como paso ASR previo a un LLM o sistema de enrutado, con soporte para los idiomas del paquete seleccionado.
- Procesado de archivos de audio en pipelines de investigación: al ser un modelo pequeño y de licencia permisiva, es adecuado para experimentos reproducibles sobre datasets multilingües.
- Aplicaciones de accesibilidad: dictado y lectura de contenido hablado en dispositivos con recursos limitados.
- Análisis de medios en múltiples idiomas: transcripción de contenido en árabe, hindi, urdu, japonés, coreano o chino con los paquetes específicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el tamaño reducido del repositorio (0,3 GB) sugiere que podría ejecutarse en hardware modesto, pero no se confirma en la documentación.
- Opciones de despliegue: el formato `tzf.gz` es propio del proyecto tinyasr; no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI. El código de la librería se encuentra en `dkaraush/tinyasr`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| tinyasr (este paquete) | No disponible | No disponible | Apache-2.0 | Hugging Face (espejo) |
| Modelos comparables | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Este repositorio es un espejo no oficial; no incluye documentación, código de entrenamiento ni los idiomas no listados en los ocho paquetes.
- No hay información sobre sesgos, tasas de alucinación ni precisión por idioma.
- La calidad del reconocimiento puede variar entre idiomas y paquetes; no se aportan métricas (WER/CER).
- Uso comercial: la licencia Apache-2.0 lo permite, pero el dataset de entrenamiento citado (YODAS v3) tiene licencia CC BY 3.0 y conviene revisar sus condiciones de atribución.
- No se especifican requisitos de hardware ni procedimientos de despliegue en la información disponible.

## Enlaces

- Hugging Face (este espejo): https://huggingface.co/AndriiTretiakov/tinyasr
- Repositorio original: https://huggingface.co/TelegramMessenger/TinyASR
- Librería tinyasr: https://github.com/dkaraush/tinyasr
- Dataset YODAS v3: https://huggingface.co/datasets/espnet/yodas3
