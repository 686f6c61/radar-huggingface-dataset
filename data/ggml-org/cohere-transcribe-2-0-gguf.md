# ggml-org/cohere-transcribe-2.0-GGUF

## Resumen

Cohere Transcribe 2.0 es un modelo de reconocimiento automatico del habla (ASR) desarrollado por Cohere Labs y distribuido en formato GGUF por ggml-org para su uso con llama.cpp. Se trata de un modelo encoder-decoder de aproximadamente 2.000 millones de parametros (el checkpoint convertido en safetensors declara 151.024.640 parametros en el artefacto publicado, aunque la model card indica 2B) orientado a transcripcion de audio en 14 idiomas, con dos modos de salida: transcripcion literal (verbatim) y transcripcion limpia (clean).

La relevancia de esta ficha radica en que es una conversion comunitaria a GGUF del modelo original de Cohere Labs, pensada para ejecucion local en CPU y GPU de consumo mediante llama.cpp, sin necesidad de infraestructura dedicada. El repositorio ocupa 6,6 GB e incluye cuantizaciones del encoder y del proyector multimodal (mmproj), lo que permite desplegar ASR en entornos con recursos limitados.

El modelo se sirve a traves del endpoint `/v1/audio/transcriptions` de `llama-server`, con deteccion automatica de idioma o seleccion explicita mediante el campo `language`. Requiere una build de llama.cpp que incluya el PR 34034, lo que implica que la integracion es reciente y puede no estar disponible en versiones estables antiguas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder (transformer) para speech-to-text |
| Parametros totales | 151.024.640 en el artefacto safetensors publicado; la model card indica 2B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF cuantizado (el repo incluye el modelo principal y el archivo mmproj; no se detallan los niveles Q4, Q5, Q8 en la informacion disponible) |
| Idiomas soportados | 14 idiomas (no se enumeran en la informacion disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo base en safetensors en CohereLabs/cohere-transcribe-2.0) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura encoder-decoder clasica para ASR: un encoder procesa la representacion acustica de la entrada y un decoder autorregresivo genera la transcripcion. La model card especifica que se ejecuta junto con un archivo mmproj de este mismo repositorio, lo que confirma que la conversion GGUF separa el proyector multimodal del cuerpo del modelo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Un detalle tecnico relevante es que las cabezas de alineacion forzada y CTC no se han convertido al formato GGUF, por lo que no se soportan timestamps a nivel de palabra ni alineacion forzada. Ademas, el modelo requiere una build de llama.cpp que incluya el PR 34034, lo que sugiere cambios especificos en el soporte de esta arquitectura dentro del ecosistema ggml.

## Capacidades

- Transcripcion de audio a texto en 14 idiomas, con deteccion automatica de idioma o seleccion explicita.
- Dos modos de transcripcion: literal (verbatim) y limpia (clean), utiles para distintos tipos de postprocesado.
- Procesamiento de audio mediante el endpoint compatible con la API de OpenAI `/v1/audio/transcriptions` en `llama-server`.
- Ejecucion local en CPU y GPU a traves de llama.cpp, sin dependencias de servicios en la nube.
- No soporta timestamps a nivel de palabra ni alineacion forzada (cabezas no convertidas).
- No se documentan capacidades de tool calling, agentes, vision, audio de entrada distinto de voz ni modo thinking.

## Casos de uso

- Transcripcion de reuniones y notas de voz en local: el modelo puede procesar audio de conversaciones multi-turno y generar transcripciones limpias o literales, sin enviar datos a servicios externos, lo que resulta adecuado para entornos con requisitos de privacidad.
- Subtitulado de contenido audiovisual: con 14 idiomas y dos modos de salida, se puede generar texto para subtitulos en pipelines de postproduccion, aunque sin timestamps por palabra habra que alinear manualmente o con herramientas externas.
- Asistentes de voz en aplicaciones de escritorio: al ejecutarse con llama.cpp y exponer una API compatible con OpenAI, se integra en aplicaciones que ya consumen `/v1/audio/transcriptions` sin cambiar el codigo cliente.
- Dictado y accesibilidad: transcripcion en tiempo casi real en equipos de consumo para usuarios con dificultades motoras o en entornos donde no se permite la nube.
- Analisis de llamadas de atencion al cliente: transcripcion por lotes de grabaciones para extraer texto y alimentar sistemas de analitica, con la ventaja de la licencia Apache 2.0 para uso comercial.
- Investigacion en ASR multilingue: al ser un modelo abierto y cuantizado, sirve como linea base reproducible para experimentos de reconocimiento de voz en 14 idiomas sin coste de infraestructura.
- Prototipado rapido con `llama serve -hf ggml-org/cohere-transcribe-2.0-GGUF`: permite levantar un servidor de transcripcion en un solo comando para pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo GGUF ocupa 6,6 GB, por lo que una cuantizacion de 4 bits del modelo principal mas el mmproj deberia caber en GPUs con 8 GB o mas, aunque este dato no se confirma en la model card.
- GPU recomendadas: no disponible. Por tamano, cabe en RTX 3060/4060 de 8-12 GB y superiores; para A100 o H100 no hay datos de rendimiento publicados.
- Cabe en GPU de consumo: probablemente si, en funcion del nivel de cuantizacion elegido, aunque no se especifican los niveles incluidos en el repo.
- Opciones de despliegue: llama.cpp (obligatorio, con el PR 34034), `llama-server` con endpoint `/v1/audio/transcriptions`, y la aplicacion Llama (llama.app). No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 (GGUF) | 2B (segun model card) | No disponible | 14 | Apache 2.0 | GGUF |
| Whisper large-v3 | 1,55B | 30 s de audio por ventana | ~99 | MIT | Safetensors, GGUF, etc. |
| Whisper medium | 769M | 30 s de audio por ventana | ~99 | MIT | Safetensors, GGUF, etc. |

La comparacion con Whisper es la mas directa por categoria (ASR abierto y ejecutable en local). Cohere Transcribe 2.0 declara menos idiomas (14 frente a ~99) pero ofrece modos verbatim y clean, que Whisper no expone de forma nativa. No hay datos de benchmarks que permitan comparar calidad de transcripcion entre ambos.

## Limitaciones y advertencias

- No soporta timestamps a nivel de palabra ni alineacion forzada, lo que limita su uso en subtitulado preciso sin herramientas adicionales.
- Requiere una build especifica de llama.cpp (PR 34034), por lo que puede fallar en versiones estables o distribuciones empaquetadas.
- Solo se distribuye en formato GGUF a traves de ggml-org; para otros formatos hay que acudir al modelo base CohereLabs/cohere-transcribe-2.0.
- No se detallan los 14 idiomas soportados ni los sesgos conocidos del modelo; la evaluacion multilingue queda pendiente.
- Riesgo de alucinacion en audio con ruido, silencios largos o habla solapada, comun en modelos ASR, aunque no se cuantifica en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base original.
- El numero de parametros declarado en la model card (2B) no coincide con el recuento del artefacto safetensors (151M), lo que puede deberse a que el checkpoint publicado solo incluye parte de los pesos o a un error de documentacion; conviene validarlo antes de dimensionar infraestructura.

## Enlaces

- Modelo GGUF: https://huggingface.co/ggml-org/cohere-transcribe-2.0-GGUF
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Aplicacion Llama: https://llama.app
- PR de llama.cpp requerido: https://github.com/ggml-org/llama.cpp/pull/34034
- Herramienta de conversion: https://github.com/ggml-org/convert
