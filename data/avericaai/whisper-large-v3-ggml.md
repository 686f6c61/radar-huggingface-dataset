# avericaai/whisper-large-v3-ggml

## Resumen

Whisper large-v3 (ggml, q5_0) for Averica es una copia sin modificar del fichero `ggml-large-v3-q5_0.bin` publicado por el proyecto whisper.cpp, redistribuida por el usuario avericaai para su uso en la aplicación de dictado Averica. No se trata de un modelo entrenado ni ajustado por el autor: es el modelo Whisper large-v3 de OpenAI convertido al formato ggml y cuantizado a q5_0 por el equipo de whisper.cpp, empaquetado tal cual para consumo en local mediante la librería whisper.cpp.

El modelo resuelve el problema de reconocimiento automático de voz (ASR) en dispositivo, sin dependencia de servicios en la nube, con un tamaño de repositorio de 1,1 GB y un fichero de pesos de 1.081.140.203 bytes. La model card declara soporte para polaco (pl) e inglés (en), aunque el modelo base Whisper large-v3 es multilingüe por diseño.

Su relevancia es limitada fuera del contexto de la aplicación Averica: se trata de una redistribución con cero descargas y cero likes en el momento de la consulta, pensada para garantizar la disponibilidad del binario concreto (revisión `5359861c739e955e79d9a303bcbc70fb988958b1`) que consume dicha aplicación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3) |
| Parametros totales | 1550 millones (aprox., segun Whisper large-v3) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (ventana de audio de 30 segundos por segmento en Whisper) |
| Tipos de cuantizacion | q5_0 (unica incluida en el repo) |
| Idiomas soportados | pl, en (declarados en la model card); el modelo base es multilingue |
| Licencia | MIT |
| Formato de pesos | ggml (binario whisper.cpp) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper large-v3 de OpenAI: un transformer encoder-decoder entrenado para transcripcion y traduccion de voz, que procesa audio en ventanas de 30 segundos y genera texto de forma autoregresiva. El modelo base fue entrenado por OpenAI sobre un corpus multilingue a gran escala; los detalles exactos de composicion del dataset y del proceso de entrenamiento no se recogen en la informacion proporcionada.

Esta publicacion concreta no introduce ningun entrenamiento ni ajuste fino adicional. El autor declara explicitamente que es una copia sin modificar del binario generado por el proyecto whisper.cpp, que se encarga de la conversion a ggml y de la cuantizacion q5_0. No se documentan innovaciones tecnicas propias ni procesos de RLHF/DPO en esta ficha.

## Capacidades

- Reconocimiento automatico de voz (transcripcion de audio a texto) en dispositivo mediante whisper.cpp.
- Soporte declarado de polaco e ingles; el modelo base Whisper large-v3 incorpora capacidades multilingues mas amplias.
- Traduccion de voz a texto en ingles (capacidad heredada del modelo base Whisper).
- Ejecucion local sin conexion a servicios externos, adecuada para aplicaciones de dictado.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades de vision ni audio mas alla del propio ASR.
- No se documenta modo de razonamiento (thinking mode) ni etiquetas think.

## Casos de uso

- Dictado por voz en aplicaciones de escritorio: el modelo se integra como motor ASR local en la app Averica, transcribiendo el habla del usuario sin enviar audio a la nube, lo que reduce latencia y preserva la privacidad.
- Transcripcion de reuniones y notas de voz en local: al ejecutarse con whisper.cpp sobre CPU o GPU de consumo, permite procesar grabaciones sin coste por API.
- Subtitulado de contenido audiovisual en polaco e ingles: el modelo puede generar transcripciones base que luego se sincronizan con el video.
- Herramientas de accesibilidad: conversion de voz a texto para usuarios con dificultades motoras o auditivas en entornos sin conectividad.
- Prototipado rapido de pipelines ASR: al ser un binario ggml autocontenido, sirve para validar flujos de reconocimiento de voz antes de escalar a infraestructura mayor.
- Procesamiento por lotes de archivos de audio en servidores sin GPU dedicada: la cuantizacion q5_0 reduce el peso del modelo a aproximadamente 1 GB, lo que facilita su despliegue en maquinas modestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 1 GB para los pesos en q5_0, mas overhead de runtime de whisper.cpp (del orden de varios cientos de MB adicionales, no confirmado en la informacion disponible).
- GPU recomendadas: no disponibles en la informacion proporcionada; whisper.cpp soporta aceleracion por CUDA, Metal y Vulkan, pero no se detallan modelos concretos.
- Cabe en GPU de consumo: si, dado el tamano del fichero (1,1 GB); no se especifican modelos concretos.
- Opciones de despliegue: whisper.cpp (libreria declarada); no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI para este formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| avericaai/whisper-large-v3-ggml (q5_0) | ~1550 M | no disponible | pl, en (declarados) | MIT | ggml |
| openai/whisper-large-v3 | ~1550 M | no disponible | multilingue | MIT | safetensors |
| ggerganov/whisper.cpp (ggml-large-v3-q5_0.bin) | ~1550 M | no disponible | multilingue | MIT | ggml |

La comparativa se limita al modelo base y a la fuente original del binario, ya que no se dispone de datos de rendimiento ni de otros modelos ASR en la informacion proporcionada.

## Limitaciones y advertencias

- Es una redistribucion sin modificaciones: no aporta mejoras sobre el binario original de whisper.cpp ni sobre Whisper large-v3.
- La model card solo declara polaco e ingles; el rendimiento en otros idiomas del modelo base no esta verificado en esta publicacion.
- Riesgo de alucinacion inherente a los modelos Whisper, especialmente en audio con ruido o silencios largos; no se documenta mitigacion especifica.
- Sesgos conocidos del modelo base Whisper large-v3 no documentados en esta ficha.
- Licencia MIT: permite uso comercial, pero se debe conservar la atribucion a OpenAI y al proyecto whisper.cpp indicada en la model card.
- El repositorio tiene cero descargas y cero likes, por lo que no hay evidencia de uso ni validacion por parte de la comunidad.
- No se proporcionan datos de rendimiento, latencia ni calidad de transcripcion; para produccion conviene validar contra el binario oficial de whisper.cpp.
- El SHA-256 declarado (`d75795ecff3f83b5faa89d1900604ad8c780abd5739fae406de19f23ecd98ad1`) permite verificar la integridad del fichero descargado.

## Enlaces

- Hugging Face: https://huggingface.co/avericaai/whisper-large-v3-ggml
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Fuente original del binario: https://huggingface.co/ggerganov/whisper.cpp
- Repositorio whisper.cpp: https://github.com/ggml-org/whisper.cpp
