# anatolicvs/pi05-r2s-tidybot-phone-table-lora

## Resumen

`anatolicvs/pi05-r2s-tidybot-phone-table-lora` es un conjunto de pesos LoRA de ajuste fino del modelo vision-language-action pi0.5 (familia openpi de Physical Intelligence), alojado en Hugging Face por el usuario anatolicvs. El modelo resuelve una única tarea robótica en simulación: colocar una botella morada en una zona objetivo. El entorno es una mesa real reconstruida a partir de un vídeo grabado con móvil, sobre la que opera un robot TidyBot en MuJoCo.

El interés del proyecto es experimental: evalúa si pi0.5 necesita mejores cámaras ("mejores ojos") o más datos de entrenamiento ("más lecciones"). Para ello compara cámaras de escena normales, con zoom y con vista similar a la de un ojo, usando cuatro semillas de entrenamiento por configuración. El repositorio agrupa 20 checkpoints completos de openpi (alrededor de 6,3 GB cada uno) más ficheros JSON de resultados de evaluación.

La relevancia para desarrolladores radica en que es un caso reproducible de real2sim2real con un pipeline openpi documentado, no en las métricas absolutas: el mejor estudiante apenas alcanza un 63 de 400 intentos exitosos, muy por debajo del experto scripted (159 de 200 y 790 de 1.000).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action basada en pi0.5 (openpi); LoRA sobre Gemma 2B y sobre el action expert |
| Parametros totales | No disponible (tamaño total de 20 checkpoints de 6,3 GB cada uno; 126,7 GB en el repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | gemma (Gemma Terms of Use para los pesos base de openpi) |
| Formato de pesos | Checkpoints openpi: pesos en `params/` y estadísticas de normalización en `assets/` (formato exacto de ficheros no disponible) |

## Arquitectura y entrenamiento

El modelo parte de `pi05_base`, checkpoint de la familia openpi, y se ajusta mediante LoRA de rango 16 sobre Gemma 2B y de rango 32 sobre el action expert. El entrenamiento usa un batch de 32 muestras, learning rate máximo de 5e-5 con decaimiento coseno y chunks de acción de 10 pasos. Los datos provienen del dataset `anatolicvs/r2s-tidybot-phone-table-demos`, generado por un experto scripted propio en una escena MuJoCo construida a partir de la grabación de un móvil (vídeo WildRGB-D banana_073, según los créditos de licencias de la model card).

Se entrenaron cinco configuraciones, cada una con cuatro semillas: cámara normal a 60 grados (159 lecciones, 5.000 pasos), cámara tipo ojo (159 lecciones, 5.000 pasos), cámara con zoom a 35 grados (159 lecciones, 5.000 pasos), cámara con zoom (790 lecciones, 10.000 pasos) y cámara normal (790 lecciones, 10.000 pasos). El dataset está formado por ejecuciones exitosas del experto. Tres entrenamientos se detuvieron antes del último checkpoint por falta de disco, por lo que `phone_bottle_200_seed3` guarda el paso 4000 y `phone_bottle_1000_seed1` y `seed3` guardan el paso 9000. No se menciona RLHF ni DPO.

## Capacidades

- Manipulación robótica de una sola tarea: colocar una botella morada en la zona objetivo dentro de MuJoCo con un robot TidyBot.
- Generación de acciones en chunks de 10 pasos a partir de observaciones visuales y proprioceptivas, según la configuración `pi05_r2s_tidybot_lora`.
- Percepción visual dependiente de la cámara de escena: en vista normal la botella mide unos 8 píxeles de 224, lo que motiva las variantes de zoom y tipo ojo.
- Inferencia mediante el servidor de políticas de openpi (`real2sim2real.policy.openpi_r2s serve`).
- No se reportan capacidades de texto general, tool calling, agentes ni multilingüismo.

## Casos de uso

- Replicación de experimentos real2sim2real: usar los checkpoints y los JSON de `results/` para reproducir las tasas de éxito por semilla y cámara, y estudiar la varianza introducida por semilla.
- Investigación sobre percepción en VLA: comparar las variantes de cámara normal, zoom y tipo ojo para aislar el efecto de la resolución del objeto objetivo, con rangos de confianza del 95 % documentados (2,9–7,0 %, 2,3–6,1 %, 5,3–10,5 %).
- Estudio del escalado de datos: contrastar las variantes de 159 lecciones y 5.000 pasos frente a las de 790 lecciones y 10.000 pasos para planificar presupuestos de recogida de demostraciones.
- Línea base para nuevos ajustes LoRA: cargar uno de los checkpoints `phone_near_1000_seed*` como punto de partida para tareas de manipulación similares en el mismo entorno.
- Desarrollo de infraestructura de simulación: validar el pipeline openpi sobre MuJoCo y TidyBot antes de trasladar políticas a hardware.
- Análisis de fallos: inspeccionar `student_sight.json` y los ficheros de resultados para caracterizar en qué condiciones la política falla al colocar la botella.
- Evaluación de requisitos de recursos: usar el tamaño de cada checkpoint (6,3 GB) para dimensionar el despliegue en servidores con el formato de openpi.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible ajenos a las propias evaluaciones de la tarea. Los datos reportados en la model card son:

| Configuracion | Camara | Lecciones | Pasos | Botellas en objetivo | Rango 95 % |
|---|---|---|---|---|---|
| `phone_bottle_200` (4 semillas) | normal, 60 grados | 159 | 5.000 | 18 de 400 | 2,9–7,0 % |
| `phone_eye_200` (4 semillas) | tipo ojo | 159 | 5.000 | 15 de 400 | 2,3–6,1 % |
| `phone_near_200` (4 semillas) | zoom, 35 grados | 159 | 5.000 | 30 de 400 | 5,3–10,5 % |
| `phone_near_1000` (4 semillas) | zoom, 35 grados | 790 | 10.000 | 63 de 400 | 12,5–19,6 % |
| `phone_bottle_1000` (4 semillas) | normal, 60 grados | 790 | 10.000 | no probado | — |
| Experto scripted | — | 159 / 790 | — | 159 de 200 / 790 de 1.000 | — |

Cada semilla se evalúa con 100 disposiciones nuevas. Los tres primeros rangos se solapan, por lo que no hay ganador claro entre cámaras con 159 lecciones. La cuarta fila mejora, pero mezcla más lecciones y más pasos y no permite atribuir la mejora a uno de los dos factores.

## Requisitos de hardware

- Tamaño de cada checkpoint: 6,3 GB en disco (17 a 21 ficheros por carpeta) y 126,7 GB en total el repositorio (397 ficheros), según la model card.
- VRAM estimada para inferencia: no disponible en la información proporcionada; con pesos de 6,3 GB por checkpoint, el pico de memoria superará esa cifra al cargar el modelo, pero no hay medición publicada.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo?: no disponible.
- Opciones de despliegue: servidor de políticas openpi, mediante `python -m real2sim2real.policy.openpi_r2s serve --config pi05_r2s_tidybot_lora --checkpoint <carpeta> --port 8000`; el entorno de simulación es MuJoCo. No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.
- Descarga selectiva: la model card recomienda descargar una sola semilla con `--include "phone_near_1000_seed3/*"` en lugar del repositorio completo.

## Comparativa con modelos similares

| Modelo | Base | Metodo | Tarea | Exito reportado | Licencia |
|---|---|---|---|---|---|
| `pi05-r2s-tidybot-phone-table-lora` | openpi pi05_base | LoRA (rango 16 / 32) | Colocar botella en objetivo, MuJoCo + TidyBot | 63 de 400 (mejor, 12,5–19,6 %) | gemma |
| `pi05_base` (Physical Intelligence) | — | sin ajuste | VLA generalista | No evaluado en esta tarea | Gemma Terms of Use |
| Experto scripted del dataset | — | expert scripted | Misma tarea en MuJoCo | 159 de 200 / 790 de 1.000 | Apache-2.0 |

No se dispone de datos publicados de otros modelos VLA ajustados sobre esta misma escena para una comparación cuantitativa.

## Limitaciones y advertencias

- Rendimiento muy bajo en términos absolutos: el mejor estudiante logra un 12,5–19,6 % de éxito frente al 79,5 % del experto con 200 intentos y el 79,0 % con 1.000.
- La model card advierte explícitamente de que "all students stay far below" al experto scripted.
- Diseño experimental confundido: la mejora de `phone_near_1000` mezcla más lecciones y más pasos, y los autores reconocen que no pueden separar el efecto de cada factor.
- Tres entrenamientos incompletos por falta de disco: `phone_bottle_200_seed3` acaba en el paso 4000 y `phone_bottle_1000_seed1` y `seed3` en el 9000, por lo que no todas las semillas son homogéneas.
- `phone_bottle_1000` no fue evaluado ("not tested").
- Ejecuciones inexistentes o rotas: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta y la información de idiomas no está disponible.
- Licencia gemma: los pesos derivan de openpi pi05_base bajo Gemma Terms of Use, por lo que el uso comercial está sujeto a esas condiciones, no a una licencia permisiva de tipo apache.
- Nada indica que la política generalice fuera de la escena MuJoCo reconstruida del vídeo ni fuera de la tarea de una sola botella y un solo objetivo.
- Visión de escena en condiciones de muy baja resolución: en vista normal la botella ocupa unos 8 píxeles de 224, lo que puede hacer fallar la política en hardware real con cámaras equivalentes.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/anatolicvs/pi05-r2s-tidybot-phone-table-lora
- Dataset de demostraciones: https://huggingface.co/datasets/anatolicvs/r2s-tidybot-phone-table-demos
- Código `real2sim2real`: https://github.com/anatolicvs/intelligentmachinevision/tree/main/real2sim2real
- Repositorio openpi: https://github.com/Physical-Intelligence/openpi
- Licencia Gemma: https://ai.google.dev/gemma/terms (Gemma Terms of Use)
- Contenido adicional de resultados: `results/pi05_tidybot_phone_*_seed*.json` y `results/student_sight.json` dentro del repositorio del modelo.
