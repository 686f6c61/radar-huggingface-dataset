# jlonggg/p4-voiceaudit-ckpt

## Resumen

P4 VoiceAudit es un checkpoint de pesos publicado por el usuario jlonggg en Hugging Face bajo el identificador `jlonggg/p4-voiceaudit-ckpt`, orientado a la deteccion de audio sintetico o manipulado (deepfake de voz) dentro de un pipeline interno denominado VoiceAudit, en su variante o "lane" P4. El repositorio no contiene un modelo entrenado de forma independiente, sino un paquete de pesos (`p4_ghep_xoa_v1` 1.2.0 + W45, `h6i8_v1` y `verify_v1`) que se reconstruye a partir de varios modelos base descargados de Hugging Face en revisiones concretas: `facebook/w2v-bert-2.0`, `Gustking/wav2vec2-large-xlsr-deepfake-audio-classification`, `openai/whisper-small` y `zzasdf/viet_iter3_pseudo_label`.

El proposito declarado es auditar voces para detectar deepfakes, combinando representaciones de audio auto-supervisadas (w2v-BERT 2.0), un clasificador XLSR afinado para deteccion de deepfake y un modulo de transcripcion Whisper. La documentacion esta redactada en vietnamita y describe un flujo de verificacion reproducible mediante scripts (`build.py kiem`, `test_build.py`, `score.selftest()`), con manifiesto de hashes SHA-256 por fichero.

Su relevancia practica es limitada fuera de su contexto original: no hay pipeline declarado, no se especifican licencias ni idiomas, el repositorio tiene 0 descargas y 0 likes, y la model card no documenta arquitectura propia, datos de entrenamiento ni metricas. Debe tratarse como un artefacto experimental de investigacion mas que como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (checkpoint compuesto que reconstruye pesos a partir de w2v-BERT 2.0, wav2vec2-large-xlsr, Whisper small y un modelo auxiliar `viet_iter3_pseudo_label`) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se describe como MoE) |
| Longitud de contexto | No disponible (modelo de audio; la ventana depende de los modelos base, no documentada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (la documentacion y algunos modelos base apuntan a vietnamita, pero no se declara oficialmente) |
| Licencia | No disponible |
| Formato de pesos | Paquete ZIP (`p4_checkpoints_1212.zip`) con pesos PyTorch (`.pt`) y manifiesto JSON con SHA-256; no se distribuye en safetensors ni GGUF |

## Arquitectura y entrenamiento

No se documenta una arquitectura propia. El checkpoint es un ensamblaje ("ghep" en vietnamita) de tres modulos: `h6i8_v1`, `verify_v1` y el paquete `p4_ghep_xoa_v1` version 1.2.0 con W45. Segun la model card, el fichero `experts/P4/h6i8_v1/weights/xlsr12/model.pt` no se incluye y debe reconstruirse ejecutando `python experts/P4/h6i8_v1/lay_xlsr12.py` a partir del modelo base `Gustking/wav2vec2-large-xlsr-deepfake-audio-classification` en la revision `f7050b586236dc910d1157f430def2d0647b02b4`.

Los modelos base referenciados son `facebook/w2v-bert-2.0` (revision `da985ba0987f70aaeb84a80f2851cfac8c697a7b`), `openai/whisper-small` (revision `973afd24965f72e36ca33b3055d56a652f456b4d`) y `zzasdf/viet_iter3_pseudo_label` (peso `pretrained.pt`, hash en `MANIFEST_p4_ghep_xoa_v1.json`). No se aportan datos sobre volumen de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF/DPO) ni innovaciones tecnicas. La unica garantia de integridad es el SHA-256 del ZIP (`a212e482f377f9da2388e36536fc54f4df0577eaaee511bf668ba8ae6ed56872`) y el manifiesto por fichero.

## Capacidades

- Deteccion de deepfake de voz (etiqueta `deepfake-detection` en los tags del repositorio).
- Procesamiento de audio y habla (tags `audio` y `speech`).
- Transcripcion de voz potencialmente soportada por la inclusion de `openai/whisper-small` como modelo base, aunque no se documenta explicitamente como capacidad expuesta.
- Verificacion reproducible de integridad de pesos mediante scripts y manifiestos SHA-256.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision ni modo "thinking".
- Capacidades multilingues: no disponibles; los modelos base y la documentacion sugieren vietnamita, sin declaracion formal.

## Casos de uso

- Auditoria de llamadas y locuciones sospechosas: el modulo `verify_v1` y el clasificador XLSR afinado permiten puntuar un clip de audio y obtener una senal de probabilidad de manipulacion, util en flujos internos de control de fraude telefonico.
- Analisis forense de medios en investigacion: investigadores pueden reconstruir el pipeline con los scripts `build.py kiem` y `score.selftest()` para reproducir puntuaciones sobre un corpus propio de audios sinteticos.
- Deteccion de voces clonadas en contenido publicado: integrado en un preprocesado de audio, el checkpoint puede marcar clips antes de su publicacion en plataformas o medios.
- Verificacion de autenticidad en entrevistas o grabaciones: combinando la transcripcion de Whisper small con la puntuacion del detector, se puede revisar un audio y su texto asociado en un mismo flujo.
- Benchmark interno de generadores de voz: usar el score del modelo como metrica auxiliar para comparar la naturalidad o detectabilidad de distintos TTS o clonadores de voz.
- Reproducibilidad de artefactos de investigacion: gracias al manifiesto SHA-256 y a las revisiones fijadas de los modelos base, el checkpoint sirve para replicar experimentos previos en entornos controlados.
- Filtrado de datasets de audio: aplicar el detector para descartar muestras sinteticas antes de construir corpus de entrenamiento de ASR o de modelos de voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamano del repositorio: 2.4 GB, lo que da una cota inferior del espacio en disco necesario para pesos y dependencias.
- VRAM estimada para inferencia: no disponible; al combinar w2v-BERT 2.0 (modelo grande), wav2vec2-large-xlsr y Whisper small, es previsible que requiera al menos una GPU con 8-16 GB en precision mixta, aunque el dato no esta documentado.
- GPU recomendadas: no disponible; por tamano de los modelos base, una RTX 3090/4090 o una A10/A100 serian opciones razonables, sin confirmacion del autor.
- Cabe en GPU de consumo: probablemente si en GPUs con 12 GB o mas, no confirmado.
- Opciones de despliegue: no se documentan; los scripts del repositorio (`build.py`, `test_build.py`, `score.selftest()`) apuntan a ejecucion en Python con PyTorch. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jlonggg/p4-voiceaudit-ckpt` | Deteccion de deepfake de voz (pipeline compuesto) | No disponible | No disponible | No disponible | Publico en HF, 0 descargas |
| `Gustking/wav2vec2-large-xlsr-deepfake-audio-classification` | Clasificador de audio deepfake | No disponible | No disponible | No disponible | Publico en HF (modelo base usado) |
| `facebook/w2v-bert-2.0` | Representacion auto-supervisada de habla | No disponible | No disponible | No disponible | Publico en HF (modelo base usado) |
| `openai/whisper-small` | ASR multilingue | 244 M (aprox., dato no confirmado en la informacion) | No disponible | No disponible | Publico en HF (modelo base usado) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La model card esta en vietnamita y no documenta arquitectura, entrenamiento, licencia ni idiomas de forma oficial; cualquier uso en produccion requiere auditoria previa del codigo y los pesos.
- Licencia no disponible: no se puede asumir uso comercial permitido. Ademas, los modelos base tienen sus propias licencias que deben respetarse al reconstruir el checkpoint.
- Riesgo de alucinacion y falsos positivos/negativos: no hay metricas publicadas (EER, AUC, precision/recall) para el detector, por lo que su fiabilidad en dominios distintos al de entrenamiento es desconocida.
- Dependencia de reconstruccion manual: `experts/P4/h6i8_v1/weights/xlsr12/model.pt` no esta incluido y debe generarse con `lay_xlsr12.py`; un fallo en este paso invalida el pipeline.
- Repositorio con 0 descargas y 0 likes, creado y actualizado el mismo dia (2026-12-20): no hay evidencia de uso comunitario ni mantenimiento.
- Sesgos conocidos: no disponibles; los modelos base de habla suelen estar sesgados hacia los idiomas y acentos dominantes en sus datos de entrenamiento.
- No se documenta soporte para cuantizacion, lo que limita el despliegue en entornos con poca VRAM.
- El pipeline no declara compatibilidad con frameworks de servido estandar (vLLM, TGI, Ollama), lo que complica su integracion en infraestructura de produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jlonggg/p4-voiceaudit-ckpt
- Modelo base w2v-BERT 2.0: https://huggingface.co/facebook/w2v-bert-2.0
- Modelo base XLSR deepfake: https://huggingface.co/Gustking/wav2vec2-large-xlsr-deepfake-audio-classification
- Modelo base Whisper small: https://huggingface.co/openai/whisper-small
- Modelo base auxiliar: https://huggingface.co/zzasdf/viet_iter3_pseudo_label
