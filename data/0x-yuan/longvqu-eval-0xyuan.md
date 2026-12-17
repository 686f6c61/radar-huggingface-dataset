# 0x-YuAN/LongVQU-Eval-0xyuan

## Resumen

LongVQU-Eval (repositorio `0x-YuAN/LongVQU-Eval-0xyuan`) no es un modelo de lenguaje en sentido estricto, sino el paquete de inferencia y los checkpoints entrenados del sistema presentado por el equipo 0xyuan en el desafío VQualA 2026 LongVQU-Eval, centrado en la comprensión de calidad de vídeo de larga duración mediante preguntas de opción múltiple. El repositorio contiene código de extracción de características, detectores de eventos de distorsión, prompts y herramientas de agente, especialistas por categoría, un scorer GQU y un stacker final.

La arquitectura del sistema es un pipeline híbrido: modelos LightGBM convierten cada vídeo en un registro de eventos de distorsión a partir de estadísticas densas por fotograma; un agente construido sobre MiMo-V2.6-Flash responde preguntas consultando ese registro y solicitando fotogramas, recortes y ráfagas mediante herramientas; y un stacker LightGBM combina la salida del agente con scorers especialistas basados en eventos. Un paso solo de texto mapea cada opción a una clase canónica para aplicar comprobaciones deterministas y el consenso de modelos testigo (MiniMax-M3, Qwen3-VL-8B-Instruct y el scorer GQU).

Su relevancia radica en que documenta un enfoque reproducible para evaluación de calidad de vídeo largo con modelos open-weight, con checkpoints versionados por sha256, entornos fijados y scripts de servicio con vLLM sobre GPUs H200. El repositorio no publica pesos de un modelo base propio: los pesos entrenados son los boosters y calibradores incluidos en `checkpoints/`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline híbrido: detectores LightGBM de eventos de distorsión + agente sobre MiMo-V2.6-Flash-MOPD + stacker LightGBM (25 boosters) + especialistas por categoría y scorer GQU |
| Parametros totales | No disponible (el repositorio no incluye un modelo base propio; los checkpoints son LightGBM, modelos logísticos/lineales y calibradores) |
| Parametros activos | No disponible |
| Longitud de contexto | 131072 tokens en los modelos servidos (MiMo-V2.6-Flash-MOPD y MiniMax-M3); no aplica a los componentes LightGBM |
| Tipos de cuantizacion | FP8 para MiMo-V2.6-Flash-MOPD; BF16 para MiniMax-M3 |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | LightGBM `.txt` (boosters), `.pkl` (calibradores, clasificadores, regresores) y `.json`/`.parquet`/`.csv` de metadatos; `manifest.json` con sha256 de cada fichero |

## Arquitectura y entrenamiento

El sistema se organiza en varias etapas encadenadas. La extracción de características se ejecuta en contenedores CPU de Modal (`inference_code/src/ingest/modal_app.py`) y produce estadísticas densas por fotograma. Sobre esas estadísticas, los modelos LightGBM de `checkpoints/events_v3/` generan un registro de eventos de distorsión: scorer candidato `C.txt`, modelo de fase `D.txt`, cabezas de tipo espacial `HS.txt` y temporal `HT.txt`, regresor de severidad `S.txt`, calibrador de severidad `severity_calibration.pkl` y modelo de caída de fotogramas `frame_drop_lr.pkl`.

El agente se apoya en MiMo-V2.6-Flash-MOPD servido con vLLM (4 × H200, TP 4, pesos FP8, longitud máxima 131072 y 32000 tokens de salida máxima) y responde cada pregunta a partir del registro de eventos y de fotogramas, recortes y ráfagas que solicita mediante herramientas. El razonamiento está desactivado, la temperatura es 0, se permiten como máximo 7 pasos de herramienta y un paso final forzado de respuesta. El stacker combina la salida del agente con seis rankers de opciones por categoría (`checkpoints/specialists/`) y cuatro regresores GQU por categoría (`checkpoints/gqu_scorer/`) mediante 25 boosters LightGBM cuya predicción final es la media de las 25 semillas. Los modelos testigo son un agente con prompt más corto, un agente MiniMax-M3, Qwen3-VL-8B-Instruct y el scorer GQU.

Todos los checkpoints se entrenaron con el split de desarrollo del desafío y con distorsiones sintéticas generadas sobre vídeos de desarrollo. No se ajusta ningún modelo en tiempo de inferencia. El repositorio fija versiones concretas: Python 3.12.12, uv 0.12.19, vLLM 0.33.0, OpenCode 1.19.0, Modal client 1.6.1, torch 2.13.0 y torchvision 0.28.0 (cu130).

## Capacidades

- Evaluación de calidad de vídeo de larga duración mediante preguntas de opción múltiple (tarea LongVQU-Eval).
- Detección y caracterización de eventos de distorsión: tipo espacial, tipo temporal, fase y severidad calibrada.
- Detección de caída de fotogramas mediante un modelo logístico específico (`frame_drop_lr.pkl`).
- Razonamiento agéntico con uso de herramientas: el agente solicita fotogramas, recortes y ráfagas de fotogramas según necesita.
- Clasificación de tipo de clip (`typer_app.pkl`, `typer_len.pkl`) y uso de poblaciones de referencia de severidad.
- Ranking de opciones por categoría mediante seis especialistas y regresión de opciones GQU por categoría.
- Consenso entre modelos testigo y comprobaciones deterministas contra los registros de eventos.
- Mapeo de opciones a clases canónicas en un paso solo de texto.
- No se documentan capacidades de generación de texto libre, código, matemáticas, visión general ni audio fuera del pipeline descrito.

## Casos de uso

- Evaluación automática de calidad en plataformas de vídeo: el pipeline convierte cada vídeo en un registro de eventos de distorsión y responde preguntas de opción múltiple sobre su calidad, lo que permite puntuar catálogos largos sin revisión manual.
- Control de calidad en pipelines de transcodificación: los detectores LightGBM identifican tipo y severidad de distorsiones (espaciales, temporales, caída de fotogramas) tras cada recodificación, y el calibrador de severidad traduce la señal a una escala de precisión.
- Investigación en comprensión de vídeo largo: el repositorio sirve como referencia reproducible para comparar agentes VLM con ventanas de 131072 tokens frente a enfoques basados en eventos y stackers.
- Auditoría de modelos VLM como testigos: el sistema incorpora MiniMax-M3 y Qwen3-VL-8B-Instruct como modelos de consenso, útil para medir el acuerdo entre agentes en tareas de evaluación perceptual.
- Construcción de benchmarks propios de calidad de vídeo: los scripts de ingesta, extracción de características y decisión (`decision/decide.py`) permiten replicar la metodología sobre datos propios con distorsiones sintéticas.
- Sistemas de alerta temprana en ingesta de vídeo: la combinación de caída de fotogramas, eventos temporales y severidad calibrada puede integrarse en un pipeline de validación previo a publicación.
- Despliegue de agentes con herramientas sobre vLLM: los scripts de Slurm (`serving/serve_mimo.sbatch`, `serving/serve_minimax.sbatch`) y las configuraciones de OpenCode sirven de plantilla para servir modelos open-weight con tool calling y temperatura 0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Modelos servidos: MiMo-V2.6-Flash-MOPD requiere 4 × H200 con tensor parallelism 4 y pesos FP8; MiniMax-M3 requiere 8 × H200 con tensor parallelism 8 y pesos BF16. Ambos con longitud máxima 131072 y 32000 tokens de salida máxima.
- Componentes LightGBM, calibradores y especialistas: se ejecutan en CPU; la extracción de características se documenta sobre contenedores CPU de Modal.
- Entorno Qwen3-VL-8B-Instruct (modelo testigo): el repositorio fija su entorno en `inference_code/experiments/052_local_vlm_witness/pyproject.toml` y `uv.lock`, pero no detalla la GPU necesaria.
- Cabe en GPU de consumo: no disponible para los modelos servidos; los componentes LightGBM no requieren GPU.
- Opciones de despliegue: vLLM 0.33.0 con scripts Slurm incluidos; OpenCode 1.19.0 como harness del agente; Modal para extracción de características; no se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Se fija temperatura 0, como máximo 7 pasos de herramienta y 1 paso forzado de respuesta por pregunta.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo base comparable con LLM o VLM de propósito general, sino un sistema de evaluación de calidad de vídeo; no se han encontrado en la información proporcionada alternativas equivalentes con datos comparables.

## Limitaciones y advertencias

- El repositorio no publica licencia; no se puede asumir uso comercial sin consultar al autor.
- Los checkpoints se entrenaron exclusivamente con el split de desarrollo del desafío y con distorsiones sintéticas generadas sobre esos vídeos, por lo que el rendimiento fuera de esa distribución no está caracterizado.
- El pipeline depende de servicios externos: Modal para extracción de características, un token de Hugging Face con acceso a `Aarna004/LongVQU-Eval` y endpoints vLLM para MiMo-V2.6-Flash-MOPD y MiniMax-M3.
- Se requieren revisiones concretas de los modelos servidos (`5220c3f513065a0426be5e094571cbed0983386e` para MiMo y `d95e30cb912fe3021bb9c2ba66a8ce60b6c937a9` para MiniMax); cambios de revisión pueden invalidar los resultados.
- El razonamiento está desactivado y la temperatura es 0, lo que limita la diversidad de respuestas y puede afectar a preguntas ambiguas.
- No hay información sobre sesgos, idiomas soportados ni robustez multilingüe.
- El coste de hardware es elevado: 4 × H200 para un modelo y 8 × H200 para el otro, lo que dificulta la reproducción fuera de infraestructura de clúster.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y un tamaño de 0.0 GB, lo que sugiere que los pesos pueden no estar completamente alojados o que el paquete es principalmente código y checkpoints ligeros.
- Riesgo de alucinación del agente no cuantificado; el sistema mitiga parcialmente con comprobaciones deterministas y consenso de testigos, pero no se publican métricas de error.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/0x-YuAN/LongVQU-Eval-0xyuan
- Dataset referenciado en el pipeline: https://huggingface.co/Aarna004/LongVQU-Eval
- Modelo servido MiMo-V2.6-Flash-MOPD: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Flash-MOPD
- Modelo servido MiniMax-M3: https://huggingface.co/MiniMaxAI/MiniMax-M3
- Modelo testigo Qwen3-VL-8B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
