# Mokado/MK-Stems-models

## Resumen

MK-Stems-models es un repositorio de pesos en formato ONNX FP16, distribuido por Mokado (Mokado Audio) bajo el identificador Mokado/MK-Stems-models, que agrupa cinco modelos de separacion de fuentes musicales (music source separation) convertidos desde sus checkpoints originales sin reentrenamiento. No es un modelo unico ni un desarrollo propio de Mokado: es un empaquetado de modelos abiertos de terceros (KimberleyJSN, anvuew, jarredou, aufr33 y otros) que el plugin gratuito MK-Stems (VST3 para Windows y version Standalone con ASIO) descarga automaticamente con verificacion SHA-256.

El repositorio cubre tareas de separacion de voz, eliminacion de reverb, separacion en seis stems y separacion de piezas de bateria. Las arquitecturas subyacentes son BS-RoFormer y Mel-Band RoFormer (Lu, Wang, Kong y Hung, ByteDance, 2023) y MDX23C con bloques TFC-TDF v3. El peso total del repositorio es de 1,6 GB.

Su relevancia practica es acotada pero clara: ofrece inferencia ONNX FP16 lista para usar en produccion de audio (DAW, pipelines de mezcla, procesado offline) sin necesidad de cargar PyTorch, y sirve como referencia de conversiones reproducibles con el codigo de exportacion incluido en el propio repositorio. El proyecto se publico el 24 de diciembre de 2026 y se actualizo el 30 de diciembre de 2026, con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BS-RoFormer, Mel-Band RoFormer y MDX23C (TFC-TDF v3) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelos de audio, no de texto) |
| Tipos de cuantizacion | FP16 (ONNX en media precision) |
| Idiomas soportados | no disponible (modelos de audio, no dependientes de idioma) |
| Licencia | Mixta: ver CREDITOS_E_LICENCAS.txt (MIT, GPL-3.0 y modelos sin licencia declarada) |
| Formato de pesos | ONNX FP16 |

| Modelo en el plugin | Archivo | Autor | Licencia |
|---|---|---|---|
| Mel-Band RoFormer Vocals | vocals_mel_band_roformer_kim_fp16.* | KimberleyJSN | MIT |
| BS-RoFormer Vocals ft1 | bs_roformer_ft1_anvuew_fp16.* | anvuew | GPL-3.0 |
| Mel-Band RoFormer Dereverb | dereverb_mel_band_roformer_anvuew_fp16.* | anvuew | GPL-3.0 |
| BS-RoFormer SW 6 stems | bs_roformer_sw_6stem_fp16.* | atribuido a jarredou | no declarada |
| DrumSep MDX23C 6 stems | drumsep_mdx23c_6stem_fp16.* | aufr33 y jarredou | no declarada |

## Arquitectura y entrenamiento

Los modelos del repositorio no han sido entrenados por Mokado: son checkpoints de terceros convertidos a ONNX en FP16 mediante scripts incluidos en la carpeta `conversao/` (`exportar_modelos.py`, `roformer_onnx.py`, `kim_onnx.py`, `drumsep_onnx.py`) y un motor de carga propio, `mokado_engine.py`, que reconstruye la arquitectura original y carga los pesos siguiendo el esquema de python-audio-separator.

Las arquitecturas de origen son BS-RoFormer y Mel-Band RoFormer, variantes de RoFormer (Transformer con rotary position embeddings) aplicadas a espectrogramas de audio para separacion de fuentes, propuestas por Lu, Wang, Kong y Hung (ByteDance, 2023) e implementadas de forma abierta en lucidrains/BS-RoFormer (MIT) y python-audio-separator (MIT). El modelo de bateria emplea MDX23C con bloques TFC-TDF v3, segun el codigo de ZFTurbo/Music-Source-Separation-Training (MIT). No se dispone de datos sobre volumen de entrenamiento, composicion del dataset ni uso de tecnicas como RLHF o DPO, que no aplican a este tipo de modelos.

## Capacidades

- Separacion de voz (vocals) de una mezcla musical con Mel-Band RoFormer y BS-RoFormer.
- Eliminacion de reverb (dereverb) sobre pistas vocales.
- Separacion en seis stems con BS-RoFormer SW (vocals, drums, bass, guitar, piano y other, segun el esquema habitual de este checkpoint; la model card no detalla los stems concretos).
- Separacion de piezas individuales de bateria (kick, snare, toms, hi-hat, etc.) con DrumSep MDX23C.
- Inferencia en ONNX Runtime en FP16, sin dependencia de PyTorch en tiempo de ejecucion.
- Integracion automatizada en el plugin MK-Stems con descarga y verificacion SHA-256 de cada archivo.
- Soporte de audio como unica modalidad: no hay generacion de texto, vision, tool calling, agentes ni modo de razonamiento.

## Casos de uso

- Produccion musical en DAW: el plugin VST3 carga los modelos ONNX directamente y permite separar stems dentro de la sesion para remezclar, sustituir o procesar una fuente concreta sin salir del proyecto.
- Karaoke y pistas de acompanamiento: los modelos de vocals extraen la voz principal con calidad de separacion alta (RoFormer), lo que permite generar versiones instrumentales de forma automatizada.
- Limpieza de grabaciones vocales: el modelo dereverb reduce la cola de reverb de tomas grabadas en salas reverberantes antes de mezclar o masterizar.
- Edicion de bateria en postproduccion: DrumSep MDX23C aisla piezas de la bateria, lo que permite reemplazar un bombo o un charles sin volver a grabar la bateria completa.
- Remasterizacion y archivo: la separacion en seis stems permite equilibrar niveles o aplicar procesado dinamico por fuente en grabaciones historicas.
- Pipelines batch offline: al estar en ONNX FP16, los modelos pueden ejecutarse en un servidor sin GPU y sin instalar PyTorch, lo que simplifica su integracion en scripts de procesado masivo de catalogos musicales.
- Aplicaciones de practica musical: al separar la pista de bajo o de bateria, el usuario puede tocar sobre la mezcla sin la fuente aislada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la documentacion proporcionada. El repositorio completo ocupa 1,6 GB, por lo que una GPU de 4 GB o la memoria unificada de un Apple Silicon puede ser suficiente para cargar un modelo individual a la vez, pero no se ha publicado una estimacion de VRAM por modelo.
- GPU recomendadas: no disponibles. Los modelos RoFormer de separacion son computacionalmente mas exigentes que MDX23C; se recomienda RTX 3060 o superior para uso interactivo en DAW, y A100/H100 solo en escenarios batch de alto volumen. Este dato es orientativo y no proviene del autor.
- Consumer GPU: no se confirma por parte del autor. Por el tamano de los checkpoints (subconjuntos de 1,6 GB totales en FP16), es previsible que cualquier GPU con 4 GB o mas pueda ejecutarlos, aunque no hay verificacion oficial.
- Opciones de despliegue: ONNX Runtime (formato nativo del repositorio), plugin VST3 y Standalone MK-Stems para Windows con ASIO. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|
| MK-Stems-models (este repo) | BS-RoFormer, Mel-Band RoFormer, MDX23C | ONNX FP16 | Mixta (MIT, GPL-3.0 y sin declarar) | Hugging Face (Mokado/MK-Stems-models) |
| KimberleyJSN/melbandroformer | Mel-Band RoFormer | PyTorch original | MIT | Hugging Face |
| anvuew/BS-RoFormer | BS-RoFormer | PyTorch original | GPL-3.0 | Hugging Face |
| anvuew/dereverb_mel_band_roformer | Mel-Band RoFormer | PyTorch original | GPL-3.0 | Hugging Face |
| ZFTurbo/Music-Source-Separation-Training (MDX23C) | MDX23C TFC-TDF v3 | PyTorch | MIT (codigo) | GitHub |

La ventaja diferencial de este repositorio respecto a los originales es el formato ONNX FP16 y la verificacion SHA-256, que simplifican el despliegue fuera de entornos Python. Las desventajas son la licencia mixta y la existencia de dos modelos sin licencia declarada.

## Limitaciones y advertencias

- Dos de los cinco modelos (SW 6 stems y DrumSep MDX23C) no tienen licencia declarada por sus autores; su redistribucion queda en un estado legal incierto y el propio repositorio indica que los autores pueden solicitar cambios de credito o retirada.
- Los modelos de anvuew estan bajo GPL-3.0 como obras derivadas de la conversion; el uso comercial de esos pesos obliga a respetar las condiciones de dicha licencia.
- No se han publicado datos de calidad objetiva (benchmarks, SDR) en la informacion disponible; la idoneidad para un uso concreto debe validarse con pruebas propias.
- Los modelos operan sobre audio y no tienen capacidad de texto, razonamiento, codigo ni vision; se limitan estrictamente a separacion de fuentes.
- No hay informacion sobre sesgos por genero, instrumento o estilo musical, ni sobre el comportamiento con mezclas poco habituales.
- El proyecto esta orientado a Windows: el plugin VST3 y la version Standalone con ASIO son para esa plataforma; no se documenta soporte para macOS o Linux.
- El repositorio tiene 0 descargas y 0 likes y se publico hace menos de una semana; no existe aun validacion de la comunidad.
- La model card esta redactada en portugues e ingles, no en castellano.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Mokado/MK-Stems-models
- Creditos y licencias: https://huggingface.co/Mokado/MK-Stems-models/blob/main/CREDITOS_E_LICENCAS.txt
- Modelo original de KimberleyJSN: https://huggingface.co/KimberleyJSN/melbandroformer
- Modelo original de anvuew (BS-RoFormer): https://huggingface.co/anvuew/BS-RoFormer
- Modelo original de anvuew (dereverb): https://huggingface.co/anvuew/dereverb_mel_band_roformer
- Espejo BS-RoFormer SW 6 stems: https://huggingface.co/koidn/BS-RoFormer-SW-6stem
- Espejo DrumSep MDX23C: https://huggingface.co/Eddycrack864/audio-separator-models
- Paper BS-RoFormer (ByteDance, 2023): no disponible en la informacion proporcionada
- Repositorio lucidrains/BS-RoFormer: no disponible en la informacion proporcionada
- Repositorio ZFTurbo/Music-Source-Separation-Training: no disponible en la informacion proporcionada
