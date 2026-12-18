# LuckyXBlader/cvs-s3-ranker

## Resumen

CVS S3 ranker es un modelo de clasificación de texto especializado en la detección de vulnerabilidades en funciones de C y C++, desarrollado por LuckyXBlader. Se trata de un fine-tune completo de Qwen/Qwen2.5-Coder-0.5B con una cabeza de clasificación añadida, diseñado para puntuar el riesgo de cada función de un repositorio en su contexto real (la función junto con el código al que llama y que la llama). Forma parte de la herramienta Codebase Vulnerability Scanner (`cvs scan`), que resalta el 10% superior por riesgo para revisión manual.

El modelo no pretende demostrar la existencia de un bug, sino priorizar dónde mirar primero: el escáner mantiene separadas la puntuación de la IA, los hallazgos de herramientas de reglas (Flawfinder, Cppcheck, Joern) y el razonamiento de un modelo explicador local etiquetado como no verificado. Con 0,5B de parámetros y licencia Apache-2.0, su relevancia radica en ofrecer una señal de triaje ligera y desplegable en GPU de consumo dentro de pipelines de análisis de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder-0.5B) con cabeza de clasificación añadida |
| Parametros totales | ~0,5B (modelo base Qwen2.5-Coder-0.5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (heredada del modelo base) |
| Tipos de cuantizacion | no disponible (checkpoint en `best.pt`; no se listan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | code (C y C++ exclusivamente) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`best.pt`), con `config.yaml`, `risk.json` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-Coder-0.5B, un transformer decoder-only de 0,5B parámetros, y se somete a un full fine-tune con una cabeza de clasificación para producir un logit de riesgo por función. Incluye además una cabeza de línea ("line head"), aunque sus sugerencias de línea están desactivadas por defecto. La entrada es la función C/C++ junto con el contexto del repositorio (código llamado y llamador), de modo que la puntuación incorpora información interprocedural que los analizadores estáticos por función aislada no capturan.

El entrenamiento se realizó sobre datasets públicos de fixes de vulnerabilidades: PrimeVul, fixes enlazados a OSV y CyberGym, con cada función situada dentro de su repositorio en el commit vulnerable. La calibración final del riesgo se aplica mediante la fórmula `risk = sigmoid(intercept + log_length·log1p(chars) + logit·model_logit)` definida en `risk.json`, que combina el logit del modelo con la longitud de la función; según la model card, la puntuación combinada supera al modelo por sí solo en validación. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Clasificación y ranking de riesgo de funciones C y C++ dentro del contexto de su repositorio.
- Puntuación de funciones vulnerables con señal interprocedural (función más código llamado y llamador).
- Salida de un logit de riesgo calibrado mediante `risk.json` (combinación con longitud de función).
- Cabeza de línea incluida (line head), aunque desactivada por defecto.
- Integración en la herramienta `cvs scan` para resaltar el 10% superior por riesgo de un codebase.
- Verificación de integridad del checkpoint mediante sha256 (`cvs doctor`).
- No soporta tool calling, agentes, visión, audio ni generación de texto libre: es un clasificador.
- Solo C y C++; no hay capacidades multilingües más allá del código fuente.

## Casos de uso

- Triaje de seguridad en revisiones de código: el modelo puntúa todas las funciones de un repositorio y el escáner resalta el 10% superior por riesgo, de modo que el revisor humano concentra su esfuerzo en las funciones más sospechosas en lugar de revisar el codebase completo.
- Priorización en pipelines de CI/CD: integrado en `cvs scan`, puede ejecutarse sobre cada pull request para ordenar las funciones modificadas por riesgo y bloquear o etiquetar cambios en las de mayor puntuación.
- Auditoría de proyectos heredados en C/C++: al puntuar funciones en su contexto de repositorio, ayuda a localizar zonas de riesgo en bases de código grandes donde las herramientas de reglas generan demasiado ruido.
- Complemento a analizadores estáticos: los hallazgos de Flawfinder, Cppcheck y Joern se mantienen separados de la puntuación de la IA en los informes, permitiendo cruzar ambas señales y reducir falsos positivos.
- Investigación en detección de vulnerabilidades: el modelo y su calibración (`risk.json`) sirven como línea base reproducible para comparar enfoques de ranking de funciones vulnerables con métricas project-aware.
- Validación de fixes en commits: al entrenarse con funciones en el commit vulnerable, puede usarse para comprobar si un parche reduce la puntuación de riesgo de la función afectada.
- Despliegue en entornos con recursos limitados: con 0,5B de parámetros cabe en GPU de consumo, lo que permite ejecutar el escáner localmente sin depender de servicios en la nube.

## Benchmarks y rendimiento

Porcentaje de funciones vulnerables conocidas que caen en el 10% resaltado de su codebase (el azar es el 10%). Los proyectos se dividieron de forma project-aware y deduplicados antes de la partición; el conjunto de test se puntuó una sola vez con reglas fijadas antes de la evaluación.

| Conjunto | Split | Codebases | Funciones vulnerables | En el top 10% |
|---|---|---|---|---|
| Proyectos held-out | test (una vez) | 40 | 101 | 42% (IC 95%: 30–55%) |
| CyberGym (bugs verificados por crash) | test (una vez) | 13 | 14 | 50% |
| Proyectos held-out | validation | 40 | 184 | 42% |
| CyberGym | validation | 14 | 16 | 50% |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 0,5B parámetros en precisión completa el checkpoint ocupa aproximadamente 1 GB (tamaño del repo: 1,0 GB), por lo que la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: la model card indica que `cvs scan` requiere una GPU CUDA para el modelo; no se especifican modelos concretos.
- Cabe en GPU de consumo: sí, por el tamaño de 0,5B parámetros; no se detallan modelos concretos (RTX 4090, etc.) en la información disponible.
- Opciones de despliegue: la herramienta `cvs scan` (vía `uv run cvs scan <path> --out report.json`) y la aplicación web `cvs serve`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. El modelo base Qwen/Qwen2.5-Coder-0.5B es el punto de partida del fine-tune, pero no se ofrecen métricas comparativas frente a otros clasificadores de vulnerabilidades.

## Limitaciones y advertencias

- El modelo ordena dentro de un codebase únicamente: las puntuaciones no son comparables entre codebases distintos ni representan probabilidades de que exista un bug.
- La longitud de la función es una señal fuerte; la fórmula de riesgo combina longitud y logit del modelo, por lo que funciones largas tienden a puntuar alto.
- Los bugs que requieren razonamiento de programa completo (comprobaciones ausentes lejos del sitio del crash, bugs lógicos) se rankean peor.
- Solo soporta C y C++.
- El modelo rankea, no prueba: una función resaltada es un lugar donde mirar primero, no un hallazgo confirmado.
- Requiere GPU CUDA para ejecutar el escáner.
- Licencia Apache-2.0, igual que el modelo base, sin restricciones adicionales conocidas para uso comercial.
- Riesgo de sesgo derivado de los datasets de entrenamiento (PrimeVul, OSV, CyberGym): la cobertura de patrones de vulnerabilidad depende de la composición de esas fuentes, no detallada en la información disponible.
- Riesgo de alucinación no aplicable en el mismo sentido que en modelos generativos, pero la puntuación puede producir falsos positivos y falsos negativos; el escáner separa explícitamente la puntuación de la IA de los hallazgos de herramientas de reglas.

## Enlaces

- Hugging Face: https://huggingface.co/LuckyXBlader/cvs-s3-ranker
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B
