# hidpress/relay-lipread

## Resumen

Relay-lipread es una conversión no oficial de FLARE Large, un modelo de lectura de labios (reconocimiento visual del habla) desarrollado por Jing-Xuan Zhang, Genshun Wan, Jianqing Gao, Jia Pan, Yumei Zhang y Lichen Zhang. El modelo predice texto en inglés a partir de secuencias de vídeo de rostros hablando, sin necesidad de audio. Esta conversión, publicada por el usuario hidpress, prepara los pesos para su uso con Relay Runner en la función True Whisper.

El modelo se basa en la arquitectura FLARE descrita en el paper *Learning Visual Speech Representations via Cross-Modal Distillation and Joint Face-Lip Modeling*, que combina destilación entre modalidades (audio y vídeo) con un modelado conjunto de cara y labios. La conversión conserva únicamente los pesos del codificador y del decodificador en formato safetensors de 16 bits, descartando el estado de entrenamiento, y ocupa aproximadamente 0,8 GB en el repositorio.

Su relevancia radica en que permite ejecutar reconocimiento visual del habla en local dentro del ecosistema Relay Runner, un caso de uso útil para accesibilidad, transcripción en entornos ruidosos o análisis de vídeo sin pista de audio. La licencia declarada es MIT, aunque el autor advierte que parte de los datos de entrenamiento (LRS2 y AVYT-talking) tienen restricciones de uso no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FLARE (destilacion cross-modal y modelado conjunto de cara y labios); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en 16 bits) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT (con advertencia sobre datos de entrenamiento no comerciales) |
| Formato de pesos | safetensors (float16) |

## Arquitectura y entrenamiento

El modelo corresponde a la variante Large de FLARE, una arquitectura para representación visual del habla que, según el paper citado, emplea destilación cross-modal entre audio y vídeo junto con un modelado conjunto de la cara y los labios. El objetivo es aprender representaciones visuales robustas que permitan transcribir el habla a partir únicamente de la imagen del rostro. Los detalles concretos de capas, dimensiones, número de parámetros y datos de entrenamiento no están disponibles en la información proporcionada.

La conversión realizada por hidpress elimina el estado de entrenamiento y conserva solo los pesos del codificador y del decodificador, almacenados como float16 en safetensors. El script de conversión procede del repositorio Speechless (commit `4daee8985574f964437d9e2fedc8a8fbed4e52a6`, archivo `script/convert_flare.py`). Los pesos originales provienen de `Anony94/FLARE-checkpoints`, revisión `4274a85d71186eda7ac425e13e0de27596b3265a`, ruta `exp_22_2_large/finetuned/checkpoints/checkpoint_last.pt`. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Reconocimiento visual del habla (lectura de labios) en inglés a partir de vídeo de rostros.
- Transcripción de secuencias de vídeo sin pista de audio.
- Integración con Relay Runner para la función True Whisper.
- Capacidades de generación de texto, razonamiento, código o matemáticas: no disponibles (el modelo está especializado en lectura de labios).
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés.
- Capacidades especiales adicionales (modo thinking, visión general, audio): no disponibles.

## Casos de uso

- Accesibilidad para personas con discapacidad auditiva: el modelo puede transcribir el habla de un interlocutor a partir de la cámara, generando subtítulos en tiempo real sin depender de micrófono.
- Transcripción en entornos con ruido extremo: en vídeos donde el audio es ininteligible (conciertos, fábricas, grabaciones defectuosas), la lectura de labios permite recuperar el contenido hablado.
- Análisis forense de vídeo: revisión de grabaciones de vigilancia o material archivado sin audio para extraer el contenido verbal de las conversaciones.
- Subtitulado automático de vídeo mudo: generación de transcripciones para material histórico o de archivo que carece de pista de sonido.
- Investigación en reconocimiento visual del habla: uso como punto de partida para experimentos de destilación cross-modal o evaluación de representaciones visuales del habla.
- Integración en pipelines de Relay Runner: ejecución local de True Whisper para flujos de trabajo que requieren transcripción sin audio, por ejemplo en aplicaciones de escritorio o servidores sin acceso a servicios en la nube.
- Evaluación comparativa de modelos de lipreading: referencia para medir el rendimiento de otros sistemas de reconocimiento visual del habla en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,8 GB en float16, por lo que la huella en memoria sería del orden de ese tamaño más el overhead del runtime.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no confirmada, aunque el tamaño reducido de los pesos (0,8 GB) sugiere que podría ejecutarse en GPU de consumo con VRAM suficiente; no hay datos oficiales.
- Opciones de despliegue: Relay Runner (integración prevista); no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Los sistemas de lectura de labios como LipNet, AV-HuBERT o Auto-AVSR no aparecen referenciados en la información disponible, por lo que no se puede establecer una comparativa rigurosa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no cuantificado; como todo modelo de transcripción visual, puede producir texto plausible pero incorrecto cuando la imagen del rostro es ambigua.
- Limitaciones de contexto o idioma: solo inglés; no se especifica la longitud máxima de secuencia de vídeo procesable.
- Restricciones de licencia: la licencia del modelo es MIT, pero parte de los datos de entrenamiento (LRS2 y AVYT-talking) tienen licencia solo para investigación no comercial. El autor advierte explícitamente de que hay que comprobar si el uso previsto es compatible.
- Es una conversión no oficial: el rendimiento puede diferir del modelo original y no cuenta con soporte del equipo autor.
- El repositorio no incluye estado de entrenamiento ni scripts de inferencia propios; depende de Relay Runner para su uso.
- No se ha publicado pipeline ni documentación de uso detallada en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/hidpress/relay-lipread
- Paper: https://arxiv.org/abs/2610.19559
- Código original de FLARE: https://github.com/jxzhanggg/FLARE
- Pesos originales: https://huggingface.co/Anony94/FLARE-checkpoints
- Relay Runner: https://github.com/matthewthomas94/relay-runner
- Speechless (script de conversión): https://github.com/andytyler/speechless
