# avanevis/nemotron-3-diarization-coreml

## Resumen

`avanevis/nemotron-3-diarization-coreml` es una copia sin modificaciones de los ficheros Core ML que la aplicacion AvaNevis para iPhone y iPad utiliza para distinguir hablantes en una conversacion (diarizacion de hablantes). El modelo original es Nemotron 3 Diarization, desarrollado por NVIDIA, y la conversion a Core ML fue realizada por Fluid Inference, ambos bajo la OpenMDW License Agreement version 1.1.

El modelo resuelve el problema de segmentar y etiquetar quien habla en cada momento de un audio, apoyandose en el enfoque Streaming Sortformer descrito en el paper arXiv 2507.18446. Es relevante porque permite ejecutar diarizacion en dispositivo (on-device) sobre hardware Apple mediante Core ML, sin depender de servicios en la nube, con un peso total de aproximadamente 0,1 GB para los seis ficheros que componen esta copia.

AvaNevis aloja esta copia para garantizar que la configuracion de su aplicacion siga funcionando si los ficheros originales se mueven. El modelo pertenece a sus autores, que no respaldan a AvaNevis, y para nuevas versiones o usos distintos debe acudirse al repositorio original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (enfoque de referencia: Streaming Sortformer, segun el paper arXiv 2507.18446) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos cuantizados a 8 bits (w8a8, segun el nombre del artefacto `Nemotron3Diarizer_s32_split_w8a8`) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW License Agreement 1.1 (openmdw-1.1) |
| Formato de pesos | Core ML (`.mlmodelc` con `weight.bin`, `model.mil`, `coremldata.bin`), mas ficheros binarios auxiliares `learnable_sil_emb.bin` y `pre_encode_proj_t.bin` |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna ni el proceso de entrenamiento del modelo original Nemotron 3 Diarization. El unico dato tecnico relevante es que la conversion a Core ML se apoya en el enfoque Streaming Sortformer, referenciado en el paper arXiv 2507.18446, que aborda la diarizacion de hablantes en flujo continuo. El artefacto Core ML contiene un modelo empaquetado denominado `Nemotron3Diarizer_s32_split_w8a8`, con pesos cuantizados a 8 bits, acompanado de un fichero de proyeccion de pre-codificacion (`pre_encode_proj_t.bin`, 2 097 152 bytes) y un embedding de silencio aprendible (`learnable_sil_emb.bin`, 2 048 bytes).

No se dispone en la informacion proporcionada de datos sobre numero de tokens, composicion del dataset, uso de RLHF o DPO, ni innovaciones tecnicas adicionales mas alla de la mencionada referencia a Streaming Sortformer. Tampoco se ha publicado informacion sobre el proceso de conversion de PyTorch a Core ML ni sobre tecnicas de decodificacion especulativa o atencion lineal.

## Capacidades

- Diarizacion de hablantes: identifica y separa las intervenciones de distintos hablantes en un audio.
- Deteccion de actividad de voz (VAD): el pipeline declarado en Hugging Face es `voice-activity-detection`.
- Procesamiento en flujo (streaming): el enfoque de referencia Streaming Sortformer indica soporte para diarizacion continua.
- Ejecucion en dispositivo (on-device) sobre hardware Apple mediante Core ML.
- Cuantizacion a 8 bits (w8a8), orientada a reducir el consumo de memoria y computo en dispositivos moviles.
- No hay informacion disponible sobre soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingues o modos especiales como thinking, vision o audio generativo.

## Casos de uso

- Transcripcion de reuniones en iPhone o iPad: la aplicacion AvaNevis integra el modelo para etiquetar que hablante interviene en cada segmento, permitiendo generar actas o transcripciones con atribucion de hablantes sin salir del dispositivo.
- Grabacion y analisis de entrevistas: separacion de entrevistador y entrevistado en audio grabado, util para periodistas o investigadores que trabajan en movilidad y no quieren subir audio a la nube.
- Diarizacion de llamadas y reuniones en aplicaciones de productividad: el modelo Core ML puede integrarse en apps nativas para anadir etiquetas de hablante a transcripciones ya existentes, ayudando a distinguir participantes en notas de voz.
- Asistentes de accesibilidad: identificar quien habla en conversaciones captadas por el microfono del dispositivo, aportando contexto visual o textual a usuarios con discapacidad auditiva.
- Preparacion de subtitulos multihablante: combinado con un sistema de reconocimiento del habla, el modelo aporta las etiquetas de cambio de hablante necesarias para formatear subtitulos en video grabado con un telefono.
- Analisis forense o de archivos de audio en dispositivo: procesar grabaciones sensibles localmente para identificar cambios de hablante sin enviar el audio a servidores externos, reduciendo riesgos de privacidad.
- Prototipado de aplicaciones Apple: gracias al formato Core ML y a la cuantizacion w8a8, el modelo sirve para validar funcionalidades de diarizacion en desarrollo antes de pasar a produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El fichero de pesos principal (`weight.bin`) ocupa 99 237 504 bytes (aproximadamente 95 MB), lo que sugiere un modelo compacto apto para dispositivos moviles.
- GPU recomendadas: hardware Apple con soporte Core ML (iPhone y iPad, segun la aplicacion AvaNevis). No hay informacion sobre GPU NVIDIA u otras.
- Cabe en consumer GPU: si, en principio cualquier hardware compatible con Core ML; no hay datos concretos para GPUs de sobremesa.
- Opciones de despliegue: Core ML (biblioteca nativa en plataformas Apple). No hay informacion sobre despliegue con vLLM, llama.cpp, Ollama o TGI, que no son aplicables a este formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| `avanevis/nemotron-3-diarization-coreml` | no disponible | no disponible | Diarizacion y VAD | OpenMDW 1.1 | Core ML |
| `nvida/Nemotron-3-Diarization` (original, referencia) | no disponible | no disponible | Diarizacion | OpenMDW 1.1 | no disponible en la informacion |
| `FluidInference/nemotron-3-diarization-coreml` (fuente de la conversión) | no disponible | no disponible | Diarizacion y VAD | OpenMDW 1.1 | Core ML |

La informacion disponible solo permite comparar con el modelo original y la conversion de origen; no se dispone de alternativas externas evaluadas.

## Limitaciones y advertencias

- Es una copia byte a byte de los seis ficheros usados por la aplicacion AvaNevis, no el repositorio completo de Fluid Inference; faltan artefactos que podrian ser necesarios para otros usos.
- El modelo pertenece a NVIDIA y Fluid Inference; AvaNevis no respalda el modelo y los autores originales no respaldan a AvaNevis.
- No hay informacion sobre sesgos, riesgos de alucinacion, limitaciones de contexto o de idioma del modelo original en la documentacion proporcionada.
- No se proporciona documentacion sobre la precision de la diarizacion ni sobre el rendimiento en condiciones reales de ruido, solapamiento de hablantes o canales multiples.
- La licencia OpenMDW 1.1 debe consultarse en el fichero `LICENSE` y en https://openmdw.ai/license/1-1/ antes de uso comercial; no se detallan restricciones especificas en la informacion disponible.
- Sin datos de benchmarks publicados, no es posible validar el rendimiento frente a alternativas de diarizacion.
- El modelo esta pensado para ejecucion en dispositivos Apple; para otras plataformas puede ser necesario convertir o acudir al modelo original.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/avanevis/nemotron-3-diarization-coreml
- Modelo original: https://huggingface.co/nvidia/Nemotron-3-Diarization
- Conversion Core ML de origen: https://huggingface.co/FluidInference/nemotron-3-diarization-coreml
- Commit de origen: https://huggingface.co/FluidInference/nemotron-3-diarization-coreml/tree/25a90f97f254428d4b30374b76af9c74fdee8327
- Paper de referencia (Streaming Sortformer): https://arxiv.org/abs/2507.18446
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Sitio de AvaNevis: https://avanevis.com
