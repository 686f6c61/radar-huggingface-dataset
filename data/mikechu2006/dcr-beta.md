# mikechu2006/DCR-beta

## Resumen

DCR-beta es un paquete de checkpoints para la predicción de dificultad relativa de mapas (charts) de osu!mania 4K, publicado por el usuario mikechu2006. No es un modelo de lenguaje: se trata de un sistema de aprendizaje autosupervisado basado en data2vec que estima la dificultad de un chart a partir de datos de notas y tiempos, entrenando un readout conductual sobre comparaciones dentro de un mismo jugador.

El repositorio agrupa las cinco ramas (branches) empleadas en el informe del autor: dos encoders afinados (`ft16` y `ft60-selected`), un encoder afinado de 60 s de extremo a extremo (`ft60`) y dos encoders preentrenados congelados (`ssl16` y `ssl60`). Cada rama incluye un `encoder.pt` y cinco readouts `head_s*/head_p2.pt`, con un `manifest.json` que lista tamaños y hashes SHA-256. El sistema principal combina dos escalas temporales (16 s y 60 s) junto con metadatos del chart.

Su relevancia es acotada: es un artefacto de investigación muy específico del dominio de osu!mania 4K, con 0 descargas y 0 likes en el momento de la consulta, y requiere el código fuente del autor para cargar los pesos. La licencia MIT facilita su reutilización, pero no hay información sobre idiomas, pipeline ni benchmarks estándar de IA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | data2vec (encoder autosupervisado) con readouts conductuales; cinco ramas: `ft16`, `ft60-selected`, `ft60`, `ssl16`, `ssl60` |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventanas de 16 s y 60 s de chart en el sistema dual) |
| Tipos de cuantizacion | no disponible (checkpoints nativos PyTorch `.pt`) |
| Idiomas soportados | no disponible (dominio: osu!mania 4K) |
| Licencia | MIT |
| Formato de pesos | PyTorch nativo (`.pt`: `encoder.pt` y `head_s*/head_p2.pt`) |

## Arquitectura y entrenamiento

Cada rama entrena un encoder data2vec sobre charts sin etiquetar (preentrenamiento autosupervisado) y, a continuación, ajusta un readout conductual que estima la dificultad a partir de comparaciones dentro de un mismo jugador. El sistema principal (`ft16` + `ft60-selected`) combina dos ventanas temporales de 16 s y 60 s, normaliza cada rama por su media de validación y agrega metadatos del chart mediante un stack de metadatos y calibración de probabilidad ajustados en validación por `scripts/reproduce_report.py` (no son ficheros de pesos).

El repositorio incluye ablaciones emparejadas por presupuesto (`ft60`), de fine-tuning (`ssl16`, `ssl60`) y controles emparejados (`ft16`). El scoring por rama calcula, para cada ventana del chart, la media cuadrática ponderada por onsets de nota por cabeza y promedia las cinco puntuaciones del chart; el resultado es la puntuación de rama antes del stack de metadatos y la calibración. No se dispone de datos sobre número de tokens, composición del dataset ni uso de RLHF/DPO.

## Capacidades

- Predicción de dificultad relativa de charts de osu!mania 4K a partir de datos de notas y tiempos.
- Scoring por ventana temporal (16 s y 60 s) con agregación ponderada por onsets de nota.
- Sistema dual-scale que combina dos ramas (`ft16` y `ft60-selected`) escaladas por su media de validación.
- Integración de metadatos del chart mediante stack de metadatos y calibración de probabilidad ajustados en validación.
- Verificación de integridad mediante `manifest.json` con tamaños y hashes SHA-256.
- No soporta generación de texto, código, visión, tool calling ni agentes: es un modelo de regresión específico de dominio.

## Casos de uso

- Evaluación automática de dificultad de mapas: puntuar charts nuevos de osu!mania 4K con `scripts/score_hf_branch.py` para obtener una estimación relativa de dificultad antes de publicarlos.
- Sistemas de recomendación de mapas: usar la puntuación de dificultad como señal para emparejar charts con el nivel del jugador.
- Filtrado y curación de beatmaps: descartar o priorizar charts según su dificultad estimada en pipelines de gestión de contenido.
- Investigación en ritmo y comportamiento: reproducir el protocolo de comparación entre jugadores del informe para estudios sobre percepción de dificultad.
- Ablaciones y experimentos de representación: reutilizar las ramas `ssl16`/`ssl60` congeladas y `ft60` como líneas base en experimentos de fine-tuning.
- Verificación de reproducibilidad: comprobar con el script de scoring que los pesos reproducen las columnas del informe (diferencias máximas de 1,9e-6 a 4,3e-6).
- Despliegue en CPU para scoring offline: el ejemplo de la model card ejecuta el scoring en `--device cpu`, adecuado para procesamiento por lotes sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí incluye una verificación de reproducibilidad de los pesos frente a las columnas del informe:

| Rama | Columna del informe | Diferencia absoluta máxima |
|---|---|---:|
| `ft16` | `dcr_16` | 4,3e-6 (spot check CPU de 2 charts) |
| `ft60` | `dcr_60_endpoint` | 2,2e-6 (1.357 charts) |
| `ft60-selected` | `dcr_60_selected` | 2,1e-6 (1.357 charts) |
| `ssl16` | `frozen_16` | 1,9e-6 (1.357 charts) |
| `ssl60` | `frozen_60` | 1,9e-6 (1.357 charts) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 2,5 GB en disco y el scoring de ejemplo se ejecuta en CPU (`--device cpu`).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; el ejemplo de la model card usa CPU.
- Opciones de despliegue: carga nativa con PyTorch mediante el código fuente del autor (`scripts/score_hf_branch.py`, `scripts/reproduce_report.py`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables en la categoría de predicción de dificultad de charts de osu!mania con data2vec.

## Limitaciones y advertencias

- Dominio muy restringido: solo osu!mania 4K a velocidad normal; no es aplicable a otros modos de osu! ni a otros juegos de ritmo.
- La predicción es una puntuación única de dificultad relativa bajo el protocolo de comparación entre jugadores del informe; no es una medida absoluta de dificultad.
- El stack de metadatos y la calibración de probabilidad no están en los ficheros de pesos: deben ajustarse con `scripts/reproduce_report.py` sobre validación.
- Requiere el código fuente del autor y las cachés de ventanas incluidas para reproducir las puntuaciones del informe.
- Sin información sobre sesgos, alucinación (no aplica a un modelo de regresión) ni cobertura multilingüe.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías ni soporte; el repositorio tiene 0 descargas y 0 likes.
- La verificación de `ft16` es un spot check de 2 charts en CPU, no una validación completa.

## Enlaces

- Hugging Face: https://huggingface.co/mikechu2006/DCR-beta
- Código fuente y guía de reproducción: https://github.com/mikechu-2006/DCR
