# ggufvault/cohere-transcribe-2.0-GGUF

## Resumen

`ggufvault/cohere-transcribe-2.0-GGUF` es una version cuantizada en formato GGUF del modelo de reconocimiento automatico del habla (ASR) `CohereLabs/cohere-transcribe-2.0`, desarrollado originalmente por Cohere Labs y convertido a GGUF por el usuario ggufvault mediante llama.cpp. El modelo resuelve tareas de transcripcion de audio a texto, con soporte para marcas de tiempo a nivel de palabra y alineamiento forzado, y esta disenado para ejecutarse localmente en entornos como Ollama, llama.cpp, LM Studio, Jan o Open WebUI.

La arquitectura es `CohereAsrV2ForConditionalGeneration` (`cohere_asr_v2`), con aproximadamente 2.150 millones de parametros segun la model card (el metadato del Hub indica 151.024.640 parametros de pesos completos, discrepancia que conviene verificar). El repositorio ofrece cuantizaciones estaticas K-Quant en Q8_0, Q6_K, Q5_K_M y Q4_K_M, con tamanos de archivo desde 0,10 GB (Q4_K_M) hasta 0,16 GB (Q8_0), lo que permite desplegarlo en hardware muy modesto.

Su relevancia actual radica en que ofrece una alternativa local, ligera y con licencia Apache 2.0 para transcripcion multilingue en ocho idiomas (arabe, aleman, griego, ingles, espanol, frances, italiano y japones), con soporte de plantilla de chat Jinja2 embebida y modos de transcripcion `verbatim` y `clean`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CohereAsrV2ForConditionalGeneration (`cohere_asr_v2`) |
| Parametros totales | 2,15 B (segun model card); 151.024.640 segun metadatos del Hub |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant); IQ4_NL, IQ4_XS, IQ3_M en repositorio separado `-i1-GGUF` |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja (la plantilla de chat tambien lista ko, nl, pl, pt, vi, zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (generado con llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es `CohereLabs/cohere-transcribe-2.0`, con arquitectura `cohere_asr_v2` orientada a generacion condicional para transcripcion de audio. La model card de esta cuantizacion no detalla la composicion del dataset de entrenamiento original, el numero de tokens ni si se aplicaron tecnicas de RLHF o DPO; esos datos corresponden al modelo base y no estan disponibles en la informacion proporcionada.

La cuantizacion se realizo con llama.cpp mediante conversion estatica K-Quant. El corpus de calibracion empleado es `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con `--chunks 40` y `--chunk 512` (aproximadamente 20.480 tokens de calibracion). La plantilla de chat Jinja2 se copia literalmente del tokenizador del modelo base y se embebe en cada archivo GGUF, lista para `--jinja`. El token EOS es `<|endoftext|>`.

## Capacidades

- Transcripcion de audio a texto en ocho idiomas: arabe, aleman, griego, ingles, espanol, frances, italiano y japones.
- Deteccion automatica del idioma cuando no se especifica (`<|unklang|>`).
- Marcas de tiempo a nivel de palabra (`word-timestamps`).
- Alineamiento forzado (`forced-alignment`).
- Dos modos de transcripcion: `verbatim` (literal) y `clean` (limpio).
- Plantilla de chat Jinja2 embebida, compatible con `--jinja` en llama.cpp.
- Compatible con endpoints y con el pipeline `text-generation` de transformers.
- Soporte de ejecucion local via llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- No se documentan capacidades de tool calling, agentes, vision ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Transcripcion local de reuniones y entrevistas: el modelo convierte audio a texto en espanol, ingles y otros seis idiomas sin depender de servicios en la nube, con marcas de tiempo por palabra para facilitar la revision posterior.
- Generacion de subtitulos con sincronizacion: las marcas de tiempo a nivel de palabra y el alineamiento forzado permiten construir archivos SRT o VTT alineados con el audio.
- Analisis de llamadas de atencion al cliente: transcribir grabaciones en lote para extraer texto indexable y posterior analisis de calidad o deteccion de temas.
- Accesibilidad y documentacion: convertir notas de voz o grabaciones de clase en transcripciones legibles en modo `clean`, eliminando muletillas y repeticiones.
- Pipelines de investigacion en linguistica o ciencias sociales: procesar corpus de audio multilingue (arabe, griego, japones, etc.) localmente con licencia Apache 2.0, sin restricciones de uso comercial.
- Integracion en aplicaciones de escritorio: al estar en formato GGUF y pesar entre 0,10 y 0,16 GB, puede embeberse en herramientas locales con Ollama o LM Studio para dictado o transcripcion en tiempo casi real.
- Preprocesado para sistemas RAG sobre audio: transcribir grabaciones y alimentar un indice vectorial para busqueda semantica sobre contenido hablado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 0,8 GB minimo para Q8_0 segun la model card; el resto de cuantizaciones (Q4_K_M de 0,10 GB, Q6_K y Q5_K_M) requieren menos memoria, aunque no se detallan cifras exactas.
- GPU recomendadas: no disponible. Por el tamano del modelo, cualquier GPU consumer con 1-2 GB de VRAM libre deberia ser suficiente; tambien es viable en CPU.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna (RTX 3060, RTX 4090, etc.) e incluso en equipos sin GPU dedicada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y transformers (pipeline `text-generation`).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| cohere-transcribe-2.0-GGUF (este) | 2,15 B | no disponible | 8 | Apache 2.0 | GGUF |
| Whisper large-v3 (referencia) | 1,55 B | 30 s por ventana | ~99 | MIT | safetensors, GGUF |
| Whisper medium | 769 M | 30 s por ventana | ~99 | MIT | safetensors, GGUF |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada. La comparativa se limita a parametros, licencia y formato; las cifras de Whisper se incluyen como referencia general de categoria y no provienen de la model card.

## Limitaciones y advertencias

- Discrepancia en el numero de parametros: la model card indica 2,15 B, mientras que los metadatos del Hub reflejan 151.024.640; conviene verificar antes de dimensionar despliegues.
- La model card de esta cuantizacion no documenta sesgos conocidos, riesgo de alucinacion ni limitaciones especificas del modelo base.
- El pipeline declarado es `text-generation`, aunque la tarea real es ASR; algunas herramientas pueden clasificarlo de forma incorrecta.
- La plantilla de chat exige exactamente un bloque de texto de usuario con los campos `language` y `transcript_mode`; si no se cumple, lanza una excepcion.
- Los idiomas oficialmente soportados son ocho; la plantilla lista mas idiomas (ko, nl, pl, pt, vi, zh) pero no estan declarados en el campo `language` del modelo, por lo que su calidad no esta garantizada.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero las cuantizaciones derivadas deben respetar las condiciones del modelo base.
- Al ser una cuantizacion K-Quant, puede haber una ligera perdida de precision frente al modelo en BF16, especialmente en Q4_K_M.
- El repositorio tiene 737 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria limitada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/cohere-transcribe-2.0-GGUF
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Cuantizaciones iMatrix: https://huggingface.co/ggufvault/cohere-transcribe-2.0-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Archivo Q4_K_M recomendado: https://huggingface.co/ggufvault/cohere-transcribe-2.0-GGUF/resolve/main/cohere-transcribe-2.0-Q4_K_M.gguf
