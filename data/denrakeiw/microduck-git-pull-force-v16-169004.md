# DenRakEiw/microduck-git-pull-force-v16-169004

## Resumen

microduck-git-pull-force-v16-169004 es una política de control para el robot microduck (pollen-robotics), un cuadrúpedo de bajo coste orientado a robótica educativa y de investigación. El modelo lo publica el usuario DenRakEiw como fine-tuning de alinalabaz/microduck-tug-cup8, entrenado mediante aprendizaje por refuerzo con self-play y exportado a ONNX bajo la librería `microduck`. Su pipeline declarado es `robotics`, y su propósito es ejecutar una marcha (gait) perpetua que se carga en una ranura de política del demonio `robotctl`.

El modelo se presenta explícitamente como una entrada de simulación, no destinada a un robot real. Su "Cup network" juega los bouts del torneo Tug of War, y las cinco batallas de rating son cintas de acciones fijas derivadas del modelo base y de entradas previas de otros autores (alinalabaz, jrubiosainz, GinDuck). La relevancia actual es limitada: se trata de una pieza de competición comunitaria de simulación, sin documentación de licencia ni de idiomas, y el repositorio, de fecha 2026-12-25, registra 0 descargas al momento de la ficha.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo exportada a ONNX (no se detalla el tipo de red; 61-D de observación, 14 acciones, 50 Hz) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no aplica (política de control robótico, sin ventana de texto) |
| Tipos de cuantización | no disponible (solo se indica exportación a ONNX) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`); incluye `manifest.json` conforme al esquema 2 del manifiesto de políticas de microduck |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de la red. Se indica que la política consume observaciones de 61 dimensiones y emite 14 acciones a 50 Hz, que el normalizador de observaciones está integrado en `policy.onnx` (las observaciones se alimentan en bruto) y que el modelo se carga en una ranura de política mediante `robotctl`. El entrenamiento se realizó en el repositorio `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, con la advertencia de que se exportó desde un checkout con cambios sin confirmar.

El autor indica que la "Cup network" se entrenó por self-play y se promedió a partir de sus propios checkpoints, sin contribuciones de las entradas citadas. Las cinco batallas de rating se construyeron como cintas de acciones fijas: el seed 5 procede sin cambios de alinalabaz/microduck-tug-cup8; los seeds 3 y 4 parten de las cintas de esa misma entrada y se mejoraron ligeramente mediante búsqueda local propia; los seeds 1 y 2 son cintas propias anteriores, mejoradas. Todas provienen de entradas previas de rating de alinalabaz (microduck-tug-rating-v11 a -v19) y de jrubiosainz/microduck-tug-cup7-rocm-2c9884b2 y jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd. No se mencionan datos de entrenamiento, número de tokens, RLHF, DPO ni innovaciones técnicas adicionales.

## Capacidades

- Política de control locomotor perpetuo para el robot microduck, con 61-D de observación, 14 acciones y 50 Hz.
- Carga directa en el daemon de microduck mediante `sudo robotctl policy load <slot> DenRakEiw/microduck-git-pull-force-v16-169004`.
- Normalización de observaciones integrada en `policy.onnx`, por lo que admite observaciones en bruto.
- Ejecución de "Cup network" en bouts del Tug of War simulado.
- Ejecución de cinco cintas de acciones fijas (rating bouts) procedentes de modelos base y mejoradas localmente.
- No se declaran capacidades de generación de texto, código, matemáticas, visión, tool calling, agentes ni multilingüismo.

## Casos de uso

- Evaluación de políticas en simulación: ejecutar el modelo contra las cintas de rating fijas para comparar métricas de los bouts con las del modelo base alinalabaz/microduck-tug-cup8.
- Competición comunitaria de Tug of War simulado: usar la "Cup network" como oponente en emparejamientos entre entradas de la comunidad.
- Experimentación educativa con microduck: probar la carga de políticas vía `robotctl policy load` en un entorno de laboratorio sin riesgo sobre hardware real.
- Referencia para reproducción de entrenamiento: partir del repositorio `microduck_rl` (rama `denrakeiw-070`, commit `6c0b5d452`) para replicar el self-play y el promediado de checkpoints.
- Integración en pipelines de comparación de políticas: cargar `policy.onnx` y `manifest.json` (esquema 2) en un runner que consuma el formato del manifiesto para automatizar torneos.
- Análisis de estrategias de marcha: inspeccionar las 14 salidas a 50 Hz para estudiar el comportamiento de desplazamiento en simulación.

## Benchmarks y rendimiento

La model card no publica tablas de benchmarks estándar (MMLU, HumanEval, GSM8K ni similares). Como métrica propia de la competición de simulación, se citan las distancias (en centímetros) de las cinco batallas de rating:

| Seed | Distancia (cm) | Origen |
|---|---|---|
| Seed 5 | 168.55677 | Copia sin cambios de alinalabaz/microduck-tug-cup8 |
| Seed 3 | 168.82313 | Cinta del modelo base, mejorada con búsqueda local propia |
| Seed 4 | 169.46390 | Cinta del modelo base, mejorada con búsqueda local propia |
| Seed 1 | 169.05143 | Cinta propia anterior, mejorada |
| Seed 2 | 169.12581 | Cinta propia anterior, mejorada |

La entrada se denomina "169.00421 cm" en la cabecera de la model card. No se han publicado resultados de benchmarks comparativos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible (no se indican parámetros ni tamaño de la red; el repositorio declara 0.0 GB de tamaño, lo que sugiere pesos ligeros, pero no es una medida fiable de memoria de inferencia).
- GPU recomendadas: no disponible. Los modelos relacionados de la misma familia (jrubiosainz/microduck-tug-cup7-rocm-*) mencionan ROCm en su nombre, lo que sugiere ejecución sobre GPUs AMD en esos entornos, pero no se confirma para esta entrada.
- ¿Cabe en GPU de consumo? No disponible de forma explícita; el formato ONNX y los 61-D/14 acciones permiten inferencia ligera, pero la model card no da datos de memoria.
- Opciones de despliegue: exportación ONNX (`policy.onnx`) con `manifest.json` esquema 2; carga mediante `robotctl policy load` en el daemon de microduck. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponible; únicamente se especifica la frecuencia de control de 50 Hz.

## Comparativa con modelos similares

| Modelo | Relación | Acciones/Obs | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DenRakEiw/microduck-git-pull-force-v16-169004 | Política finetune (simulación) | 61-D obs / 14 acciones, 50 Hz | ONNX + manifest schema 2 | no disponible | Hugging Face, 1 like, 0 descargas |
| alinalabaz/microduck-tug-cup8 | Modelo base | no disponible | no disponible | no disponible | Hugging Face |
| alinalabaz/microduck-tug-rating-v11 a -v19 | Entradas previas de rating (cintas de acciones) | no disponible | no disponible | no disponible | Hugging Face |
| jrubiosainz/microduck-tug-cup7-rocm-2c9884b2 y -5a2c67fd | Entradas relacionadas (ROCm) | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- El autor indica explícitamente que es una entrada de simulación y que no está destinada a un robot real.
- Licencia no disponible: no se aclaran los términos de uso comercial ni de redistribución. La model card remite a abrir una discusión si algún autor objeta, lo que refleja un conflicto potencial de atribución con las entradas de las que deriva.
- La exportación se realizó desde un checkout con cambios sin confirmar (commit `6c0b5d452`, rama `denrakeiw-070`), lo que introduce riesgo de reproducibilidad.
- Las cinco cintas de rating no son generadas por la red entrenada, sino cintas fijas derivadas de otros autores y mejoradas localmente: la métrica de 169.00421 cm no mide el rendimiento de la política en general.
- No hay información sobre sesgos, alucinación, cobertura de idiomas ni validación en hardware real.
- El repositorio registra 0 descargas y 1 like, sin señales de adopción ni mantenimiento continuado.
- No se publican parámetros, tipos de cuantización ni arquitectura de red, lo que impide dimensionar correctamente el despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v16-169004
- Modelo base: https://huggingface.co/alinalabaz/microduck-tug-cup8
- Entradas relacionadas: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2 y https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd
- Proyecto microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento (RL): `pollen-robotics/microduck_rl` (rama `denrakeiw-070`, commit `6c0b5d452`)
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon
