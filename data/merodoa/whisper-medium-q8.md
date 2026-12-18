# merodoa/whisper-medium-q8

## Resumen

`merodoa/whisper-medium-q8` es un repositorio de Hugging Face que contiene una copia byte a byte del fichero `ggml-medium-q8_0.bin` publicado en el repositorio `ggerganov/whisper.cpp` (commit fijo `0b364b566045a405be7225ee1e415a073e04da77`). Se trata, por tanto, de los pesos del modelo OpenAI Whisper en su variante `medium`, convertidos a formato ggml y cuantizados a Q8_0 mediante whisper.cpp. El autor, `merodoa`, lo publica como réplica para que su aplicacion Merodoa lo descargue y lo use en transcripcion de letras de canciones.

El modelo subyacente es un sistema de reconocimiento automatico del habla (ASR) de tipo encoder-decoder transformer, entrenado por OpenAI sobre cientos de miles de horas de audio etiquetado, con capacidad multilingue y de traduccion de voz a texto. La cuantizacion Q8_0 reduce el peso del fichero hasta aproximadamente 0,8 GB, lo que permite ejecutar inferencia en CPU y en GPUs de gama media sin necesidad de infraestructura dedicada.

Su relevancia practica es limitada pero clara: no aporta innovacion tecnica nueva, sino un artefacto empaquetado y verificado por hash para un caso de uso concreto (transcripcion de audio musical en una app), con licencia MIT heredada de OpenAI Whisper y whisper.cpp. Es util como referencia de despliegue de Whisper medium cuantizado en entornos con poca memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (OpenAI Whisper medium) |
| Parametros totales | 769 M (variante medium de Whisper; no indicado en la model card, dato conocido del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; Whisper medium usa ventanas de audio de 30 segundos por segmento |
| Tipos de cuantizacion | Q8_0 (formato ggml) |
| Idiomas soportados | No disponible en la model card; Whisper medium es multilingue (99 idiomas segun OpenAI) |
| Licencia | MIT |
| Formato de pesos | ggml binario (`ggml-medium-q8_0.bin`, 823.369.779 bytes) |

## Arquitectura y entrenamiento

El modelo base es OpenAI Whisper `medium`, un transformer encoder-decoder disenado para reconocimiento automatico del habla y traduccion de voz. El encoder procesa espectrogramas log-Mel de 80 canales extraidos de ventanas de 30 segundos de audio, y el decoder genera tokens de texto de forma autorregresiva. La variante `medium` cuenta con 24 capas de encoder y 24 de decoder, con una dimension de modelo de 1024 y 16 cabezas de atencion, lo que suma aproximadamente 769 millones de parametros.

Los pesos originales de OpenAI fueron entrenados sobre una mezcla de audio supervisado y no supervisado a gran escala, con datos multilingues y tareas de transcripcion, traduccion y deteccion de idioma. En este repositorio no se ha realizado ningun entrenamiento adicional: la unica transformacion es la conversion a formato ggml y la cuantizacion Q8_0 mediante whisper.cpp, que reduce cada peso a 8 bits con una escala por bloque. No hay informacion sobre RLHF, DPO ni ajuste fino posterior.

## Capacidades

- Reconocimiento automatico del habla en audio de hasta 30 segundos por segmento, con encadenamiento de ventanas para audios mas largos.
- Transcripcion multilingue y traduccion de voz a texto (capacidades heredadas de Whisper medium).
- Deteccion automatica del idioma en el audio de entrada.
- Generacion de marcas de tiempo por segmento (timestamps) en la salida.
- Ejecucion en CPU y GPU mediante whisper.cpp, sin dependencias de frameworks de deep learning pesados.
- Uso como componente dentro de una aplicacion (Merodoa) para transcripcion de letras de canciones.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo especificamente ASR.
- No dispone de modo de vision, audio generativo ni capacidades de chat.

## Casos de uso

- Transcripcion de letras de canciones en la aplicacion Merodoa: el modelo se descarga desde este repositorio y se ejecuta localmente con whisper.cpp para convertir el audio musical en texto, aprovechando el tamano reducido del fichero Q8_0 (0,8 GB).
- Subtitulado automatico de videos en local: se procesa el audio en ventanas de 30 segundos y se generan transcripciones con timestamps, sin enviar datos a servicios en la nube.
- Actas y notas de reuniones en tiempo casi real: Whisper medium ofrece una precision razonable en espanol e ingles y puede ejecutarse en CPU, lo que lo hace adecuado para portatiles sin GPU dedicada.
- Archivado y busqueda de contenido audiovisual: transcripcion masiva de grabaciones para indexar y buscar por texto en una base de datos interna.
- Traduccion de voz a texto en entornos sin conexion: el modelo puede traducir audio en varios idiomas a ingles, util en dispositivos con conectividad limitada.
- Prototipado de asistentes de voz: integracion como capa ASR en un pipeline mayor (por ejemplo, Whisper para transcribir y un LLM para responder), ejecutandose en el mismo host.
- Analisis de llamadas o entrevistas en investigacion cualitativa: transcripcion local para preservar la privacidad de los participantes, con control total sobre los datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de WER, MMLU ni de ningun otro conjunto de evaluacion, y el repositorio es una replica sin evaluacion propia.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en Q8_0 (el fichero pesa 823 MB y whisper.cpp anade buffers de trabajo; en la practica suele requerir entre 1 y 1,5 GB de RAM/VRAM).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona bien en GTX 1650, RTX 3060, RTX 4090, A100 o H100, aunque el modelo es lo bastante pequeno para que la GPU no sea determinante.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna; tambien se ejecuta en CPU sin GPU.
- Opciones de despliegue: whisper.cpp (formato nativo ggml), y a traves de el en herramientas como whisper-cli; no es directamente compatible con vLLM, TGI ni Ollama sin conversion previa.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependen del hardware y de la duracion del audio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| merodoa/whisper-medium-q8 | 769 M (Whisper medium) | 30 s por segmento | ggml Q8_0 | MIT | Hugging Face (copia) |
| ggerganov/whisper.cpp (medium-q8_0) | 769 M | 30 s por segmento | ggml Q8_0 | MIT | Hugging Face (original) |
| openai/whisper-medium | 769 M | 30 s por segmento | PyTorch safetensors | MIT | Hugging Face |
| openai/whisper-small | 244 M | 30 s por segmento | PyTorch safetensors | MIT | Hugging Face |

La diferencia entre este repositorio y `ggerganov/whisper.cpp` es unicamente el empaquetado: el fichero es identico byte a byte (SHA-256 `42a1ffcbe4167d224232443396968db4d02d4e8e87e213d3ee2e03095dea6502`). Frente a `openai/whisper-medium`, este artefacto esta cuantizado y listo para whisper.cpp, mientras que el original requiere conversion.

## Limitaciones y advertencias

- Es una replica sin modificaciones: no aporta mejoras sobre el Whisper medium original ni sobre el fichero de `ggerganov/whisper.cpp`.
- La cuantizacion Q8_0 introduce una perdida minima pero no nula de precision frente a los pesos en punto flotante; para aplicaciones sensibles conviene validar el WER en el dominio concreto.
- Whisper medium tiene un rendimiento inferior a `large-v2`/`large-v3` en acentos marcados, audio con ruido o musica con voces superpuestas, lo que es relevante para el caso de uso declarado (letras de canciones).
- Riesgo de alucinacion en pasajes de silencio o audio ininteligible: Whisper puede generar texto inventado o repetir frases; debe aplicarse deteccion de silencio y filtros posteriores.
- La model card no documenta los idiomas soportados ni el comportamiento por idioma; hay que remitirse a la documentacion de OpenAI Whisper.
- La licencia MIT permite uso comercial, pero se recomienda conservar el fichero `LICENSE` con las atribuciones de OpenAI Whisper y whisper.cpp incluidas en el repositorio.
- El repositorio tiene 0 descargas y 0 likes y fue creado en 2026; no hay evidencia de mantenimiento ni de evaluacion por parte de la comunidad.
- El autor no ofrece garantias sobre el uso previsto fuera de su aplicacion Merodoa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/merodoa/whisper-medium-q8
- Repositorio original de whisper.cpp en Hugging Face: https://huggingface.co/ggerganov/whisper.cpp/tree/0b364b566045a405be7225ee1e415a073e04da77
- OpenAI Whisper (modelos y licencia): https://github.com/openai/whisper/blob/v20240930/README.md#license
- Licencia de OpenAI Whisper: https://github.com/openai/whisper/blob/v20240930/LICENSE
- Licencia de whisper.cpp: https://github.com/ggml-org/whisper.cpp/blob/2eeeba56e9edd762b4b38467bab96c2517163158/LICENSE
