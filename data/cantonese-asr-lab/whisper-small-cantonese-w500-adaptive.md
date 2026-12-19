# cantonese-asr-lab/whisper-small-cantonese-w500-adaptive

## Resumen

Whisper-small-cantonese-w500-adaptive es un modelo de reconocimiento automático del habla (ASR) especializado en cantonés (yue) y chino (zh), obtenido mediante ajuste fino del modelo openai/whisper-small de OpenAI. Lo publica la organizacion cantonese-asr-lab en Hugging Face y su nombre sugiere un entrenamiento adaptativo sobre un subconjunto de 500 horas de audio en cantonés, aunque la model card no detalla la composicion exacta del corpus. Con 241.734.912 parametros, se posiciona como una alternativa ligera para transcripcion de voz en una de las lenguas chinas con menor cobertura en los sistemas ASR comerciales.

El modelo hereda la arquitectura encoder-decoder transformer de Whisper-small y se distribuye en formato safetensors, con licencia Apache 2.0 y acceso restringido (gated) en el Hub. Su relevancia actual reside en cubrir el hueco de ASR especifico para cantonés, idioma con recursos limitados y gran variacion dialectal, en entornos donde el despliegue en hardware modesto es un requisito.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper small) |
| Parametros totales | 241.734.912 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Whisper small usa ventanas de 30 s de audio) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | yue (cantonés), zh (chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de openai/whisper-small, un transformer encoder-decoder disenado para ASR multitarea que procesa espectrogramas Mel de 80 canales en ventanas de 30 segundos y genera tokens de texto con un vocabulario multilingue. El ajuste fino se ha realizado sobre el modelo base de OpenAI, segun indican los metadatos del Hub (base_model:finetune:openai/whisper-small), y el sufijo "w500-adaptive" sugiere un esquema de adaptacion progresiva sobre aproximadamente 500 horas de audio cantonés.

No se dispone de informacion publicada sobre el numero total de tokens de entrenamiento, la composicion del dataset, el uso de tecnicas de RLHF/DPO ni innovaciones tecnicas adicionales como decodificacion especulativa o attention linear. Tampoco se documenta si se aplico congelacion de capas, LoRA u otra estrategia de adaptacion.

## Capacidades

- Reconocimiento automatico del habla en cantonés (yue) y chino (zh).
- Transcripcion de audio en ventanas de hasta 30 segundos, con encadenamiento para audios mas largos.
- Tareas multitarea heredadas de Whisper: transcripcion, traduccion y deteccion de idioma, aunque no se confirma su calidad tras el ajuste fino.
- Compatible con la libreria transformers y con endpoints de Hugging Face (tag endpoints_compatible).
- No se documenta soporte de tool calling, agentes, modo thinking, vision ni audio generativo.

## Casos de uso

- Transcripcion de llamadas de atencion al cliente en cantonés: el modelo puede procesar conversaciones grabadas y generar transcripciones para analisis de calidad, aprovechando su especializacion en yue frente a Whisper generico.
- Subtitulado de contenido audiovisual en cantonés: integrable en pipelines de postproduccion para generar subtitulos automaticos en videos de YouTube, television regional o material educativo.
- Archivado y busqueda de audio historico: transcripcion de grabaciones de radio o entrevistas en cantonés para indexacion y recuperacion textual.
- Sistemas de dictado y notas de voz: despliegue en aplicaciones moviles o de escritorio con hardware modesto gracias a los 241 M de parametros.
- Analisis de reuniones multilingues zh/yue: deteccion y transcripcion de intervenciones en chino mandarin y cantonés dentro de la misma sesion.
- Investigacion en ASR de bajos recursos: punto de partida para experimentos de adaptacion, comparacion de tecnicas de fine-tuning o generacion de datos etiquetados en cantonés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1 GB para los pesos, mas overhead de activaciones (del orden de 1,5-2 GB en total).
- VRAM estimada en FP16: aproximadamente 0,5 GB de pesos, con un total practico de 1-1,5 GB.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (RTX 3050, RTX 4060, RTX 4090); tambien funciona en CPU.
- Cabe en GPU consumer sin problemas por su tamano reducido.
- Opciones de despliegue: transformers (pipeline automatic-speech-recognition), endpoints de Hugging Face; compatibilidad con llama.cpp, vLLM, Ollama o TGI no disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-small-cantonese-w500-adaptive | 241,7 M | 30 s por ventana | yue, zh | Apache 2.0 | Gated en HF |
| openai/whisper-small | 244 M | 30 s por ventana | 99 idiomas | MIT | Abierto en HF |
| openai/whisper-medium | 769 M | 30 s por ventana | 99 idiomas | MIT | Abierto en HF |
| whisper-large-v3 | 1.550 M | 30 s por ventana | 99 idiomas | MIT | Abierto en HF |

La ventaja diferencial frente a Whisper-small generico es la especializacion en cantonés; la contrapartida es la perdida potencial de cobertura multilingue y el acceso restringido del repositorio.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos, lo que complica la automatizacion en CI/CD.
- No hay benchmarks publicados que validen la mejora frente a Whisper-small original en cantonés.
- Riesgo de alucinacion y de transcripciones incorrectas en audio con ruido, acentos marcados o mezcla de codigos zh/yue.
- Ventana de audio limitada a 30 segundos por inferencia; audios largos requieren segmentacion y pueden acumular errores.
- El ajuste fino sobre un dominio concreto puede degradar el rendimiento en otros idiomas o tareas multitarea de Whisper.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene verificar las condiciones del modelo base y del acceso gated.
- Repositorio con muy pocas descargas (3) y sin likes: no hay evidencia comunitaria de robustez en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/cantonese-asr-lab/whisper-small-cantonese-w500-adaptive
- Modelo base: https://huggingface.co/openai/whisper-small
- Wikipedia sobre el cantonés: https://en.wikipedia.org/wiki/Cantonese
- Wikipedia sobre el pueblo cantonés: https://en.wikipedia.org/wiki/Cantonese_people
- Recursos para aprender cantonés: https://cantonese.ca/
- Guia wikiHow sobre aprendizaje de cantonés: https://www.wikihow.com/Learn-Cantonese
