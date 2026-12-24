# MIHMahmudEli/davidnet-experiments

## Resumen

DAVID-Net es un sistema multimodal de deteccion de deepfakes de audio y video desarrollado por MIHMahmudEli. El repositorio `MIHMahmudEli/davidnet-experiments` no es un unico modelo, sino el archivo completo de experimentos del paper de DAVID-Net: 175 ejecuciones de entrenamiento (cinco semillas cada una) con sus configuraciones, entornos, registros, metricas, predicciones por clip y checkpoints, ademas de auditorias posteriores de GPU (`audit_runs/`).

El problema que resuelve es la deteccion forense de manipulaciones audiovisuales en clips de video, distinguiendo entre video falso, audio falso, ambos o ninguno (clasificacion en cuadrantes). El modelo propuesto, `davidnet`, alcanza un AUC de clip de 0.976 ± 0.006 y un macro-F1 de cuadrante de 0.918 ± 0.017 sobre el split de test identidad-disjunto de FakeAVCeleb.

Es relevante ahora porque publica de forma reproducible no solo los resultados in-domain, sino tambien auditorias de robustez (H.264, reescalado, desenfoque, ruido, banda telefonica), controles de atajos (silencio, sonoridad, codec), evaluacion de generalizacion out-of-domain, few-shot, data fraction, missing modality y perfiles de coste. El repositorio ocupa 810.2 GB, con unos 3.4 GB de checkpoints repartidos en 7,525 ficheros. El manuscrito esta en revision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red multimodal audio-visual para clasificacion de deepfakes; componentes `avff`, `cross-attn`, `late-fusion` y modulos de fusion temprana (`davidnet`) y composicion de cuadrantes (`compose_quad`, `e2e`); no disponible el detalle de capas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de clasificacion de clips, no de texto) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos en safetensors) |
| Idiomas soportados | no disponible (modalidad video/audio, no texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (`best_model/model.safetensors` por experimento) |

## Arquitectura y entrenamiento

La familia DAVID-Net combina extractores de caracteristicas de video y audio con distintas estrategias de fusion: `avff`, `avoid-df`, `cross-attn`, `late-fusion` y las variantes propias `davidnet`, `davidnet-compose_quad` y `davidnet-e2e`. Se evaluan tambien modelos de una sola modalidad: `video-probe`, `audio-probe`, `effnet-b4` (video) y `aasist` (audio, con dos tamanos de batch: 24 y 32). El paper reporta 175 ejecuciones con semillas fijas 7, 42, 123, 456 y 2024.

El pipeline de entrenamiento incluye una fase de preentrenamiento Stage-0 denominada QACP (`qacp`, `qacp-v2`, `qacp-scaled`, y variantes sin `copysynth`, `mismatch`, `selfblend` o `sync`), que no produce metricas de test. Sobre FakeAVCeleb, el split de test es identidad-disjunto; tambien existen manifiestos legacy y leave-one-generator-out. Las abla ciones desactivan la perdida de sincronia (`no_sync`), el disentangle (`no_disentangle`), la localizacion (`no_loc`), el mod-drop (`no_moddrop`) y QACP (`no_qacp`), entre otros. El repositorio incluye auditorias post-hoc de revaluacion de checkpoints, robustez ante degradaciones, ataques de atajo y evaluacion out-of-domain. No se detalla en la informacion disponible la composicion del dataset de entrenamiento, el numero de tokens o muestras, ni si se uso RLHF/DPO (no aplicable a este tipo de modelo).

## Capacidades

- Clasificacion binaria y por modalidad de clips de video: video falso, audio falso, ambos o ninguno.
- Deteccion de deepfakes de cara y voz con fusion audio-visual (`davidnet`).
- Clasificacion por cuadrantes con cabecera de macro-F1 (`quadrant macro-F1`).
- Modelos especializados por modalidad: `effnet-b4` para video, `aasist` para audio.
- Evaluacion de robustez ante codecs H.264, redimensionado, desenfoque, ruido y filtro de banda telefonica.
- Controles de atajos: silencio, sonoridad y codec, para detectar dependencias espurias.
- Analisis de generalizacion: out-of-domain, LAV-DF, few-shot y data-fraction.
- Analisis de eficiencia: perfilado de latencia, ejecucion en CPU y coste.
- No es un generador de texto ni soporta tool calling ni agentes; no tiene modo pensamiento ni capacidades linguisticas.

## Casos de uso

- Moderacion de contenido en plataformas de video: clasificar clips sospechosos de manipulacion audiovisual usando la salida de cuadrante (`davidnet`, macro-F1 de cuadrante 0.918 ± 0.017) antes de una revision humana.
- Verificacion forense en redaccion: procesar clips virales con el checkpoint `EXP_011` (el usado en la demo) para obtener puntuaciones de audio y video y priorizar investigaciones.
- Monitorizacion de campanas de desinformacion: evaluar clips de un dominio nuevo mediante los scripts de evaluacion out-of-domain y few-shot del repositorio.
- Auditoria de pipelines de deteccion: comprobar que un detector no depende de atajos como silencio, sonoridad o codec usando los conjuntos de control incluidos.
- Investigacion reproducible en deteccion de deepfakes: reutilizar los manifiestos, hashes SHA-256 y registros de entorno para reproducir cada experimento del paper.
- Evaluacion de robustez en produccion: simular degradaciones (H.264, bajo bitrate, reescalado, ruido) para estimar caida de rendimiento antes del despliegue.
- Analisis de eficiencia y despliegue en CPU: usar los registros de latencia y ejecucion en CPU para dimensionar hardware en escenarios sin GPU.

## Benchmarks y rendimiento

Resultados in-domain sobre el split de test identidad-disjunto de FakeAVCeleb, media ± desviacion tipica sobre cinco semillas (leidos de `metrics/summary.json`):

| Configuracion | Ejecuciones | AUC video | AUC audio | AUC clip | Macro-F1 cuadrante |
|---|---|---|---|---|---|
| `aasist` | 5 | – | 0.999 ± 0.000 | 0.747 ± 0.007 | – |
| `aasist-b32` | 5 | – | 1.000 ± 0.000 | 0.748 ± 0.004 | – |
| `audio-probe` | 5 | – | 0.999 ± 0.001 | 0.732 ± 0.001 | – |
| `avff` | 5 | 0.978 ± 0.003 | 1.000 ± 0.000 | 0.981 ± 0.003 | – |
| `avoid-df` | 5 | 0.922 ± 0.003 | 1.000 ± 0.000 | 0.938 ± 0.004 | – |
| `cross-attn` | 5 | 0.938 ± 0.007 | 0.999 ± 0.001 | 0.939 ± 0.008 | – |
| `davidnet` | 5 | 0.979 ± 0.003 | 0.999 ± 0.002 | 0.976 ± 0.006 | 0.918 ± 0.017 |
| `davidnet-compose_quad` | 5 | 0.979 ± 0.004 | 1.000 ± 0.000 | 0.978 ± 0.003 | 0.915 ± 0.005 |
| `davidnet-e2e` | 5 | 0.976 ± 0.005 | 1.000 ± 0.000 | 0.978 ± 0.005 | 0.913 ± 0.011 |
| `davidnet-legacy` | 5 | 0.985 ± 0.004 | 1.000 ± 0.000 | 0.985 ± 0.002 | 0.885 ± 0.018 |
| `davidnet-logo_faceswap` | 5 | 0.912 ± 0.006 | 1.000 ± 0.000 | 0.903 ± 0.003 | 0.625 ± 0.007 |
| `davidnet-logo_fsgan` | 5 | 0.934 ± 0.004 | 1.000 ± 0.000 | 0.932 ± 0.007 | 0.664 ± 0.012 |
| `davidnet-logo_wav2lip` | 5 | 0.425 ± 0.018 | 0.994 ± 0.010 | 0.919 ± 0.014 | 0.300 ± 0.031 |
| `davidnet-no_disentangle` | 5 | 0.979 ± 0.002 | 1.000 ± 0.000 | 0.979 ± 0.001 | 0.916 ± 0.016 |
| `davidnet-no_loc` | 5 | 0.980 ± 0.004 | 1.000 ± 0.000 | 0.981 ± 0.004 | 0.918 ± 0.011 |
| `davidnet-no_moddrop` | 5 | 0.980 ± 0.003 | 1.000 ± 0.000 | 0.981 ± 0.004 | 0.916 ± 0.013 |
| `davidnet-no_qacp` | 5 | 0.981 ± 0.002 | 1.000 ± 0.000 | 0.983 ± 0.003 | 0.921 ± 0.010 |
| `davidnet-no_sync` | 5 | 0.973 ± 0.005 | 1.000 ± 0.000 | 0.975 ± 0.011 | 0.910 ± 0.014 |
| `davidnet-qacp_no_copysynth` | 5 | 0.980 ± 0.003 | 0.999 ± 0.001 | 0.979 ± 0.006 | 0.913 ± 0.014 |
| `davidnet-qacp_no_mismatch` | 5 | 0.976 ± 0.003 | 1.000 ± 0.000 | 0.977 ± 0.003 | 0.909 ± 0.010 |
| `davidnet-qacp_no_selfblend` | 5 | 0.977 ± 0.006 | 1.000 ± 0.001 | 0.978 ± 0.006 | 0.918 ± 0.007 |
| `davidnet-qacp_scaled` | 5 | 0.979 ± 0.002 | 1.000 ± 0.000 | 0.978 ± 0.006 | 0.903 ± 0.010 |
| `davidnet-qacp_v2` | 5 | 0.976 ± 0.005 | 1.000 ± 0.000 | 0.978 ± 0.006 | 0.914 ± 0.016 |
| `davidnet-single_task` | 5 | 0.978 ± 0.003 | 1.000 ± 0.000 | 0.978 ± 0.005 | 0.092 ± 0.099 (1) |
| `effnet-b4` | 5 | 0.996 ± 0.001 | – | 0.926 ± 0.002 | – |
| `late-fusion` | 5 | 0.914 ± 0.020 | 1.000 ± 0.000 | 0.918 ± 0.015 | 0.797 ± 0.032 |
| `video-probe` | 5 | 0.896 ± 0.008 | – | 0.830 ± 0.007 | – |

(1) Solo se entrenan las perdidas de video y audio; la cabecera de cuadrantes nunca se optimiza, por lo que este valor no es un resultado valido. Las configuraciones `qacp*` no tienen metricas de test (fase de preentrenamiento Stage-0). No se detallan en la informacion disponible resultados de auditorias de robustez o out-of-domain numericos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano de los checkpoints es de aproximadamente 3.4 GB en total (7,525 ficheros) y no se indica por experimento.
- GPU recomendadas: no disponible; el repositorio registra en cada experimento la GPU usada y versiones de librerias (`configs/environment`), pero no se detallan en la informacion disponible.
- Despliegue en GPU de consumo: no disponible.
- Opciones de despliegue: no se especifican; se proporciona un checkpoint de demo (`EXP_011`) y una demo web en Vercel (`https://david-net-av.vercel.app/`), ademas de ejecucion en CPU auditada (`audit_runs/cpu/`).
- Latencia y throughput: no disponibles; existen auditorias de latencia (`audit_runs/latency/`) y perfilado de coste (`peer_review_audit/`) pero los valores no se incluyen en la informacion disponible.

## Comparativa con modelos similares

| Modelo (configuracion) | AUC video | AUC audio | AUC clip | Macro-F1 cuadrante |
|---|---|---|---|---|
| `davidnet` | 0.979 ± 0.003 | 0.999 ± 0.002 | 0.976 ± 0.006 | 0.918 ± 0.017 |
| `avff` | 0.978 ± 0.003 | 1.000 ± 0.000 | 0.981 ± 0.003 | – |
| `effnet-b4` (solo video) | 0.996 ± 0.001 | – | 0.926 ± 0.002 | – |
| `aasist` (solo audio) | – | 0.999 ± 0.000 | 0.747 ± 0.007 | – |
| `late-fusion` | 0.914 ± 0.020 | 1.000 ± 0.000 | 0.918 ± 0.015 | 0.797 ± 0.032 |

Todas las variantes comparten licencia MIT y estan en el mismo repositorio. No se dispone de comparativas con modelos externos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- Repositorio de 810.2 GB: la clonacion completa es inviable en muchos entornos; la descarga de resultados excluye checkpoints (unos 3.4 GB, 7,525 ficheros).
- El manuscrito esta en revision: los resultados pueden no ser definitivos.
- El rendimiento cae drasticamente cuando el generador de deepfake queda fuera del reparto de entrenamiento: `davidnet-logo_wav2lip` obtiene AUC de video 0.425 y macro-F1 de cuadrante 0.300.
- La cabecera de cuadrantes requiere optimizacion especifica: en `davidnet-single_task` el macro-F1 es 0.092 porque nunca se entrena.
- Riesgo de dependencia de atajos (silencio, sonoridad, codec), por lo que el propio repositorio incluye controles; no se publican aqui los resultados de dichos controles.
- La evaluacion de generalizacion out-of-domain, few-shot y missing modality queda registrada en `audit_runs/`, pero no se detallan sus cifras en la informacion disponible.
- Licencia MIT: permite uso comercial, pero no se especifican consideraciones eticas o restricciones adicionales para uso forense.
- No es un modelo de lenguaje: no admite prompts de texto, ni tool calling, ni razonamiento multi-paso.
- Sesgos conocidos: no disponibles en la informacion proporcionada; la evaluacion incluye tablas de justicia (`fairness tables`) por generador, pero no se presentan valores.

## Enlaces

- Repositorio de experimentos en Hugging Face: https://huggingface.co/MIHMahmudEli/davidnet-experiments
- Checkpoint usado por la demo (EXP_011): https://huggingface.co/MIHMahmudEli/david-net-av
- Features y caches de clips (dataset): https://huggingface.co/datasets/MIHMahmudEli/david-net-av
- Codigo y scripts de reconstruccion de tablas y figuras: https://github.com/MIHMahmudEli/david-net-av
- Demo: https://david-net-av.vercel.app/
