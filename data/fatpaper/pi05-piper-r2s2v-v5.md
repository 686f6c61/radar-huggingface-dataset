# Fatpaper/pi05-piper-r2s2v-v5

## Resumen

`Fatpaper/pi05-piper-r2s2v-v5` es un conjunto de cuatro checkpoints de política robótica basados en π₀.₅ (pi0.5) de Physical Intelligence, fine-tuneados por el autor (Fatpaper) sobre la base SANE/openpi para un robot Piper de doble brazo. El modelo resuelve dos tareas de manipulación: ordenar un escritorio (papeles arrugados y bolígrafos) y apilar vasos de papel. Se distribuye como pesos de inferencia JAX/Orbax (EMA) más un parche de configuración para SANE, no como un modelo de lenguaje general.

La relevancia de esta quinta versión (v5) está en las correcciones técnicas: se arregla un bug de calibración de las cámaras de muñeca en los datos de entrenamiento (la focal estaba en `fx≈434.6` cuando la calibración real es `fx≈819.8/815.7`), se alinea el contrato de la pinza (`action` a `0.0` en fase de agarre) y se sustituye el experto planificador antiguo de la tarea de apilar vasos por reubicación de trayectorias humanas reales. Todo el entrenamiento usa renderizado SAPIEN puro con Domain Randomization, sin pasar por MiniMax-H3.

El paquete ocupa 49,8 GB e incluye cuatro configuraciones: dos para ordenar escritorio (velocidad original y acelerada 2,67×) y dos para apilar vasos (original y acelerada 1,91×). El modelo base π₀.₅ es un VLA (vision-language-action) que combina un backbone visual-lenguaje con un experto de acción de flujo; el fine-tune se hace con batch 64 y 30k pasos sobre pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | π₀.₅ (VLA: backbone vision-lenguaje + experto de acción de flujo), fine-tune completo sobre SANE/openpi |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada: 3 imágenes 224×224 + estado 14-dim + prompt de tarea) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en JAX/Orbax EMA, ~12,4 GB por checkpoint) |
| Idiomas soportados | no disponible (prompts de tarea en inglés: `Tidy up the crumpled papers and pens on the desk.` y `Stack_the_paper_cups_together.`) |
| Licencia | other (ver limitaciones) |
| Formato de pesos | JAX/Orbax (EMA), directorio `params/`; no incluye `train_state/` |

## Arquitectura y entrenamiento

El modelo parte de π₀.₅, una política visión-lenguaje-acción que recibe tres cámaras (alta y dos de muñeca, 224×224 CHW uint8), un vector de estado de 14 dimensiones (6 articulaciones por brazo más apertura medida de pinza) y un prompt textual, y devuelve 50 pasos de objetivos absolutos de articulación y pinza (el servidor aplica la transformación inversa de delta). El fine-tune se realiza sobre la base SANE con un commit fijo (`c9d724acd746dc521a748577ebe97ec1aa133f66`) más un parche de RTC (real-time chunking) en tiempo de entrenamiento.

Los datos de entrenamiento son exclusivamente simulados con renderizado SAPIEN y Domain Randomization: para ordenar escritorio, 102 episodios (179.474 frames) en la variante original y 107 episodios (73.400 frames) en la acelerada; para apilar vasos, 88 episodios (59.186 frames) en original y 91 episodios (34.529 frames) en acelerada. La composición es aproximadamente 30% de estándar oscuro y 70% de DR, con perturbaciones de pose de cámara de muñeca de ±6 mm y ±2,5°. La tarea de apilar vasos usa 92 trayectorias de demostración humana no reservadas, reubicadas, con alineación de cierre en bucle. No se especifica el uso de RLHF/DPO.

## Capacidades

- Generación de acciones de manipulación de doble brazo: 50 pasos de objetivos absolutos de articulación y pinza por inferencia.
- Percepción visual multi-cámara: cámara alta más dos cámaras de muñeca a 224×224.
- Condicionamiento por prompt de tarea (dos prompts fijos, uno por tarea).
- Ejecución de dos tareas concretas: ordenar escritorio y apilar vasos de papel.
- Variantes de velocidad: original (1,0×) y acelerada con movimiento simultáneo de ambos brazos (2,67× en escritorio, 1,91× en vasos).
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, visión general, audio: no disponible.

## Casos de uso

- Ordenar escritorio en robot Piper real: usar `tidy_desk/original` para recoger papeles arrugados y bolígrafos con velocidad conservadora (mediana 54,2 s), adecuado para validación inicial en banco.
- Ordenar escritorio con ciclo rápido: usar `tidy_desk/acc` para reducir el tiempo de ciclo a mediana 20,3 s (2,67×) en entornos donde el throughput importa, con supervisión humana por el movimiento simultáneo de brazos.
- Apilar vasos de papel en demostraciones: `stack_cups/original` para apilado fiable (mediana 21,2 s) con trayectorias derivadas de demostración humana.
- Apilar vasos en línea de producción: `stack_cups/acc` para ciclos de 11,8 s (1,91×) con predicción de cierre de pinza al 100% (latencia 2 pasos) y cero colisiones entre brazos.
- Evaluación comparativa de políticas VLA: los cuatro checkpoints permiten comparar velocidad original frente a acelerada sobre el mismo hardware y mismas tareas.
- Investigación en sim-to-real: el uso de SAPIEN puro con DR permite estudiar la brecha sim-real con datos de evaluación real reservados (5 y 10 episodios).
- Integración en pipelines openpi/SANE: el parche de configuración y los `norm_stats.json` permiten arrancar servicios de política en puertos 8000–8003 para pruebas de bucle cerrado.

## Benchmarks y rendimiento

Datos de evaluación offline sobre episodios reales reservados (no son benchmarks estándar de la comunidad, sino métricas del autor):

| Configuración | Error 50 pasos | Error 10 pasos | Error 3D efector | Tasa de pinza |
|---|---|---|---|---|
| `tidy_desk/original` | 0,0370 | 0,0114 | 41,4 mm | cierre 99,2% / 99,8% |
| `tidy_desk/acc` | 0,1415 | 0,0343 | no disponible | cierre 99,0% / 96,2% |
| `stack_cups/original` | 0,0482 | no disponible | no disponible | cierre 96,5% |
| `stack_cups/acc` | no disponible | no disponible | no disponible | cierre 100,0% (latencia 2 pasos) |

Referencias del autor: en `tidy_desk/original`, v4 daba 0,0721 y el límite de 45 episodios reales es 0,0287; en `stack_cups/original`, la versión v3 con H3 daba 0,1016. En `tidy_desk/acc`, v4 `acc_aug` daba 0,1545. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; cada checkpoint pesa ~12,4 GB en JAX/Orbax, por lo que se requiere al menos esa cantidad más overhead de runtime.
- GPU recomendadas: no disponible; el stack es JAX, por lo que se esperan GPUs NVIDIA con soporte CUDA (A100, H100, RTX 4090) sin confirmación del autor.
- ¿Cabe en GPU de consumo? No confirmado; 12,4 GB de pesos podrían caber en GPUs de 16–24 GB, pero no hay datos oficiales.
- Opciones de despliegue: `scripts/serve_policy.py` de SANE (servidor de política en puertos 8000–8003); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un VLA).
- Latencia y throughput: no disponibles; solo se reportan tiempos de tarea (medianas de 54,2 s, 20,3 s, 21,2 s y 11,8 s).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05-piper-r2s2v-v5 | no disponible | no disponible | Manipulación doble brazo Piper | other | Hugging Face (público) |
| pi05-piper-r2s2v-v4 | no disponible | no disponible | Ordenar escritorio | other | Hugging Face |
| pi05-piper-r2s2v-v3 | no disponible | no disponible | Apilar vasos | other | Hugging Face |
| π₀.₅ base (Physical Intelligence) | no disponible | no disponible | VLA general | no disponible | no disponible |

La comparativa se limita a las versiones previas del mismo autor y al modelo base; no se dispone de datos de parámetros, contexto ni benchmarks estándar para una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Licencia "other": no se especifican términos de uso comercial; es necesario contactar con el autor o revisar la licencia de π₀.₅/SANE antes de producción.
- Solo incluye pesos de inferencia y parche de configuración; no incluye `train_state/`, por lo que no se puede reentrenar directamente desde el repo.
- Requiere el commit fijo de SANE y el parche RTC; mezclar nombres de configuración antiguos provoca fallos al no encontrar `norm_stats.json`.
- Las variantes `acc` mueven ambos brazos simultáneamente: riesgo de colisión con el entorno; el autor exige supervisión humana, parada de emergencia y límites de velocidad/aceleración en el cliente.
- `tidy_desk/acc` muestra una ligera subestimación en la fase de descenso rápido según predicción abierta a 25 pasos; se recomienda límite suave de altura de mesa.
- Evaluación limitada a pocos episodios reales reservados (5 y 10), no a un benchmark amplio; riesgo de sobreajuste a las condiciones de recogida.
- Sin datos de sesgos, alucinación o cobertura idiomática: no es un modelo de lenguaje y no aplican esas métricas, pero tampoco hay evaluación de robustez fuera de las dos tareas.
- Idiomas no disponibles: los prompts están fijados en inglés y no se documenta generalización a otros idiomas.

## Enlaces

- Hugging Face: https://huggingface.co/Fatpaper/pi05-piper-r2s2v-v5
- Versión previa v4: https://huggingface.co/Fatpaper/pi05-piper-r2s2v-v4
- Versión previa v3: https://huggingface.co/Fatpaper/pi05-piper-r2s2v-v3
- Repo SANE: https://github.com/Linux-2023/SANE
- Parche RTC / motionforcing: https://huggingface.co/Fatpaper/motionforcing-piper-rtc
