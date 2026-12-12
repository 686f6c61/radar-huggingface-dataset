# mistmlm/rvc-models

## Resumen

`mistmlm/rvc-models` no es un modelo de lenguaje, sino un repositorio de artefactos para un pipeline de conversion de voz basado en RVC v2 (Retrieval-based Voice Conversion). El autor, mistmlm, publica aqui los grafos QNN compilados para la NPU del Snapdragon 8 Elite, los checkpoints de entrenamiento en PyTorch y los indices de recuperacion necesarios para ejecutar la conversion de voz en dispositivos Android. El codigo asociado vive en repositorios separados de GitHub: `rvc-android`, `beatrice-android` y `beatrice-web`.

El objetivo del proyecto es desplegar conversion de voz en tiempo real sobre hardware Qualcomm, aprovechando el backend QNN/HTP. Los grafos compilados se tratan como artefactos de build reproducibles: la fuente de verdad son los checkpoints `.pth` junto con los scripts de las etapas del pipeline, y los binarios se regeneran con el SDK de QNN. El repositorio ocupa 0,9 GB y no registra descargas ni likes en el momento de la consulta.

La relevancia de este repositorio es acotada y muy especifica: sirve a desarrolladores que quieran portar RVC v2 a Android con aceleracion NPU, no a quienes busquen un modelo generativo de proposito general. No hay model card con especificaciones de arquitectura neuronal, contexto, idiomas o benchmarks, por lo que buena parte de los campos tecnicos de esta ficha quedan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RVC v2 (pipeline de conversion de voz con HuBERT, RMVPE y sintetizador NSF); grafos QNN compilados para NPU Qualcomm |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | GPL-3.0 (scripts y documentacion); los pesos y datos de voz conservan sus terminos upstream segun `NOTICE` |
| Formato de pesos | `.pth` (PyTorch), `.pt`, `.bin` (grafos QNN compilados), `.onnx` (exportaciones), `.index` (indices de recuperacion), `.npz` |

## Arquitectura y entrenamiento

El pipeline se organiza en cinco etapas reproducibles. La etapa 1 exporta a ONNX los componentes HuBERT, RMVPE y el sintetizador; la etapa 2 precalcula la senal seno/puerta del modulo NSF; las etapas 3, 4 y 5 compilan HuBERT, RMVPE y el sintetizador a grafos QNN, con una variante 5b para el decodificador NSF externo. Los grafos se compilan para el SoC con `socModel` 43 y HTP v73, verificado con `qnn-context-binary-utility` (QAIRT 2.51.40).

Los context binaries son especificos del SoC. Un pack v73 cubre Snapdragon 8 Gen 2 y 8 Gen 3, y se ejecuta en 8 Elite por compatibilidad hacia delante (el hardware v79 ejecuta grafos v73, pero no al reves). El APK actual solo incluye el runtime V79 (`libQnnHtpV79Skel/Stub`); para 8 Gen 2/3 hace falta el Skel/Stub V73/V75 correspondiente de QAIRT, y para 8 Gen 1 (v69) se requiere recompilacion completa. Un pack originalmente enlazado para v79 se puede reenlazar a v73 con `hub.submit_link_job` sin reexportar, y ambas builds producen audio identico bit a bit para la misma entrada.

El repositorio no documenta el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO, porque no es un modelo de lenguaje. Los checkpoints de entrenamiento se distribuyen como fuente de verdad junto a los scripts de build; los binarios compilados, exportaciones ONNX y renders de prueba no se guardan localmente y se regeneran con el SDK de QNN. `hubert_base.pt` se vuelve a descargar con `scripts/setup/download_pretrained.py`.

## Capacidades

- Conversion de voz (voice conversion) mediante RVC v2, con recuperacion por indice (`retrieval.index`) para preservar el timbre objetivo.
- Extraccion de caracteristicas de voz con HuBERT y estimacion de pitch con RMVPE.
- Sintesis con modulo NSF (sine/gate precalculado) y decodificador asociado.
- Ejecucion acelerada en NPU Qualcomm mediante grafos QNN/HTP compilados.
- Despliegue en Android a traves de las apps `rvc-android` y `beatrice-android`.
- Ruta ONNX prevista en `beatrice-web` para ejecucion en navegador (planificada, no confirmada como operativa).
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni agentes; no es un modelo de lenguaje.

## Casos de uso

- Conversion de voz en tiempo real en Android: integracion de los packs `models/packs/voices/<name>/` en la app `rvc-android` para transformar la voz del usuario en el dispositivo, aprovechando la NPU del Snapdragon 8 Elite.
- Prototipado de voces personalizadas: uso de los checkpoints `.pth` en `source/` para reentrenar o ajustar una voz y regenerar los grafos con las etapas 1 a 5.
- Verificacion de reproducibilidad de builds: comparacion de los checksums de `SHA256SUMS` y regeneracion de binarios desde los `.pth` para auditar que el artefacto desplegado corresponde al checkpoint publicado.
- Portabilidad entre generaciones de Snapdragon: reenlace de packs v79 a v73 con `hub.submit_link_job` para dar soporte a 8 Gen 2/3 sin reexportar, y evaluacion de la recompilacion necesaria para 8 Gen 1 (v69).
- A/B testing en host: ejecucion de `scripts/pipeline/run_rvc_npu.py` para comparar la salida del pipeline NPU con la referencia antes de empaquetar el APK.
- Investigacion en conversion de voz: uso de los indices de recuperacion y los manifests JSON (formas de entrada/salida y nombres de tensores) para analizar el comportamiento del pipeline HuBERT + RMVPE + NSF.
- Empaquetado de la app unificada Beatrice: integracion de los packs RVC v2 en `beatrice-android` para combinar conversion de voz con el resto de funcionalidades del proyecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona que dos builds (v79 y v73) producen audio identico bit a bit para la misma entrada, lo que es una garantia de equivalencia, no una metrica de calidad o velocidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el destino es NPU movil, no GPU de escritorio.
- GPU recomendadas: no aplica para el despliegue objetivo; la compilacion de grafos QNN se realiza en host con el SDK de QNN (QAIRT 2.51.40).
- SoC objetivo: Snapdragon 8 Elite (v79) con el runtime incluido en el APK actual; 8 Gen 2/3 (v73/v75) requieren el Skel/Stub correspondiente de QAIRT; 8 Gen 1 (v69) requiere recompilacion completa.
- Cabe en consumer GPU: no aplica; el artefacto desplegable es un grafo QNN para NPU Qualcomm.
- Opciones de despliegue: apps Android `rvc-android` y `beatrice-android`; ruta ONNX planificada en `beatrice-web`; ejecucion en host con `run_rvc_npu.py` para comprobaciones A/B.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mistmlm/rvc-models | Artefactos RVC v2 para NPU Qualcomm | no disponible | no aplica | GPL-3.0 (scripts) | Hugging Face, 0 descargas |
| RVC v2 upstream (Retrieval-based Voice Conversion) | Modelo de conversion de voz | no disponible en la informacion | no aplica | no disponible en la informacion | Repositorio upstream referenciado por el pipeline |
| Beatrice (rc.0) | Proyecto de app Android unificada | no disponible | no aplica | no disponible en la informacion | GitHub `maoist2009/beatrice-android` |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni razonamiento; cualquier evaluacion con benchmarks tipo MMLU o HumanEval carece de sentido.
- La licencia GPL-3.0 afecta a scripts y documentacion; los pesos y datos de voz conservan sus terminos upstream, que deben revisarse en `NOTICE` antes de uso comercial.
- Los context binaries son especificos del SoC: un pack compilado para v73 no se ejecuta en hardware v69, y el APK actual solo incluye el runtime V79.
- El repositorio no registra descargas ni likes, lo que sugiere ausencia de validacion externa y de soporte comunitario.
- Riesgo de alucinacion: no aplica en el sentido de modelos generativos de texto, pero la conversion de voz puede producir artefactos o perdida de identidad vocal segun la calidad del checkpoint y del indice de recuperacion.
- Sesgos conocidos: no documentados; al depender de datos de voz de origen, puede heredar sesgos de los hablantes usados en el entrenamiento.
- Limitaciones de idioma: no disponibles; RVC es agnostico al idioma en teoria, pero no se documenta cobertura.
- Los binarios `.bin`, `.onnx` e `.index` no se versionan en git y se regeneran con el SDK de QNN, lo que anade una dependencia fuerte de la cadena de herramientas de Qualcomm.
- La fecha de creacion del repositorio (2026-11-15) es posterior a la fecha actual de referencia habitual; conviene verificar la vigencia de los artefactos antes de integrarlos en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/mistmlm/rvc-models
- Repositorio `rvc-android`: https://github.com/maoist2009/rvc-android
- Repositorio `beatrice-android`: https://github.com/maoist2009/beatrice-android
- Repositorio `beatrice-web`: https://github.com/maoist2009/beatrice-web
