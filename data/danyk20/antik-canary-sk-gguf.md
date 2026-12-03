# danyk20/antik-canary-sk-gguf

## Resumen

Antik Canary SK GGUF es una conversión al formato GGUF del modelo de reconocimiento automático del habla (ASR) NVIDIA Canary 1B v2, ajustado específicamente para eslovaco por el centro de investigación KInIT y empaquetado por el desarrollador danyk20 para su uso con el motor transcribe.cpp. El modelo resuelve la transcripción de voz a texto en eslovaco, un idioma con recursos limitados en el ecosistema ASR, y constituye el motor que carga el servicio de voz ANTIK Remote para comandos en eslovaco.

Técnicamente se trata de un modelo de aproximadamente 980 millones de parámetros (etiquetado como "1B" por NVIDIA) distribuido en un único fichero de pesos en precisión completa F32 de unos 3,9 GB. La arquitectura subyacente es la de Canary 1B v2 de NVIDIA, un modelo de tipo encoder-decoder basado en transformer con capacidades multilingües y de traducción, del que este repositorio conserva únicamente la variante ajustada para eslovaco.

Su relevancia actual radica en que ofrece una vía práctica de despliegue local de ASR en eslovaco mediante un formato (GGUF) y un runtime (transcribe.cpp) orientados a inferencia eficiente fuera de la nube, con licencia permisiva CC-BY-4.0 que permite uso comercial con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (heredada de NVIDIA Canary 1B v2) |
| Parametros totales | 980.046.848 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32 (precision completa); no se listan otras cuantizaciones en el repo |
| Idiomas soportados | eslovaco (sk) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGUF (fichero canary-1b-v2-sk-F32.gguf, ~3,9 GB) |

## Arquitectura y entrenamiento

El modelo deriva de NVIDIA Canary 1B v2, un sistema ASR de tipo encoder-decoder basado en transformer. La model card del repositorio no detalla la composición del dataset de entrenamiento original ni el proceso de ajuste fino para eslovaco; únicamente indica que el fine-tune eslovaco fue realizado por KInIT y que el modelo resultante se convirtió a GGUF en precisión F32 para su uso con transcribe.cpp. No se dispone de información sobre número de tokens de entrenamiento, técnicas de alineación (RLHF/DPO) ni innovaciones específicas de decodificación en la información proporcionada.

El empaquetado consiste en una conversión y reempaquetado de los modelos públicos de NVIDIA y KInIT, sin que el autor del repositorio reclame autoría sobre el modelo subyacente. El runtime objetivo, transcribe.cpp, es un motor de inferencia en C++ para modelos de transcripción en formato GGUF.

## Capacidades

- Reconocimiento automático del habla (speech-to-text) en eslovaco.
- Transcripción de audio con selección de idioma mediante la opción `-l sk` en transcribe-cli.
- Ejecución local mediante el motor transcribe.cpp, sin dependencia de servicios en la nube.
- Integración como motor de un servicio de voz para comandos en eslovaco (caso de uso declarado: ANTIK Remote).
- No se documentan capacidades de traducción, diarización, timestamps, tool calling ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Comandos de voz en eslovaco para asistentes locales: el modelo está diseñado explícitamente como motor del servicio de voz ANTIK Remote, de modo que puede transcribir órdenes cortas emitidas por el usuario y alimentar la lógica de control del asistente.
- Transcripción de reuniones y notas de voz en eslovaco: al ejecutarse localmente con transcribe.cpp, permite procesar audio confidencial sin enviarlo a servicios externos.
- Subtitulado de contenido audiovisual en eslovaco: puede generar transcripciones base para posterior revisión humana en flujos de subtitulado.
- Accesibilidad: conversión de voz a texto para personas con dificultades auditivas en entornos de habla eslovaca, desplegable en hardware modesto.
- Investigación lingüística en eslovaco: generación de corpus transcritos para estudios fonéticos o de análisis del discurso, con control total sobre los datos.
- Despliegue en dispositivos de borde o entornos sin conectividad: el formato GGUF y el runtime en C++ facilitan la ejecución en máquinas sin GPU dedicada o en redes aisladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: al tratarse de un fichero F32 de ~3,9 GB, la inferencia requiere aproximadamente 4 GB de memoria para los pesos, más el overhead del runtime y del audio de entrada.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, cualquier GPU con 6-8 GB de VRAM o más debería poder alojar el modelo en F32.
- GPU de consumo: cabe en tarjetas consumer con 8 GB o más (por ejemplo, RTX 3060 8 GB, RTX 4060, RTX 4070); en GPUs con menos VRAM sería necesario recurrir a cuantizaciones no incluidas en este repositorio.
- Opciones de despliegue: transcribe.cpp (transcribe-cli) es el runtime objetivo declarado. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI, que además no están orientados a modelos ASR de este tipo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Antik Canary SK GGUF | ~980 M | eslovaco | GGUF (F32) | CC-BY-4.0 | Fine-tune eslovaco de Canary 1B v2, runtime transcribe.cpp |
| NVIDIA Canary 1B v2 | ~1 B | multilingüe (incluye eslovaco) | NeMo / safetensors | CC-BY-4.0 | Modelo base original; mayor cobertura de idiomas y tareas |
| Whisper (variantes small/medium) | 244 M / 769 M | multilingüe | safetensors, GGUF (whisper.cpp) | MIT | Alternativa ASR ampliamente soportada; no específica de eslovaco |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo está ajustado y evaluado para eslovaco; no debe esperarse un rendimiento correcto en otros idiomas.
- No se han publicado métricas de precisión (WER/CER) en la información disponible, por lo que el rendimiento real en producción es desconocido.
- Riesgo de alucinación y errores de transcripción inherente a los modelos ASR, especialmente con audio ruidoso, acentos marcados o vocabulario técnico.
- El repositorio solo ofrece pesos en F32 (~3,9 GB); no hay cuantizaciones más ligeras publicadas, lo que limita el despliegue en hardware con poca memoria.
- La licencia CC-BY-4.0 permite uso comercial, pero exige atribución a NVIDIA (Canary 1B v2) y a KInIT (fine-tune eslovaco) y enlace a la licencia al redistribuir o usar el modelo.
- El modelo base Canary 1B v2 puede arrastrar sesgos presentes en sus datos de entrenamiento originales; no se documentan análisis de sesgo específicos para el fine-tune eslovaco.
- Dependencia de un runtime específico (transcribe.cpp); la compatibilidad con otros motores no está garantizada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/danyk20/antik-canary-sk-gguf
- Modelo base: https://huggingface.co/nvidia/canary-1b-v2
- Runtime transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Repositorio del proyecto ANTIK Remote: https://github.com/danyk20/AntikRemote
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
