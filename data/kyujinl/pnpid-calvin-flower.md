# KyujinL/pnpid-calvin-flower

## Resumen

PnPID FLOWER CALVIN ABC→D es una colección de checkpoints de un modelo de visión-lenguaje-acción (VLA) para robótica, publicada por el usuario KyujinL en Hugging Face. Se trata de un fine-tuning de `mbreuss/flower_vla_pret` sobre el benchmark CALVIN en su partición ABC→D (entrenamiento con las escenas A, B y C, evaluación en la escena D), un protocolo estándar para medir generalización en manipulación robótica guiada por instrucciones en lenguaje natural.

El interés del repositorio no está en un modelo nuevo de gran escala, sino en un experimento controlado sobre objetivos auxiliares de entrenamiento. Se publican seis variantes que comparten el mismo backbone y la misma receta base, diferenciándose únicamente en si añaden una pérdida auxiliar (diferencia de estados, behavior cloning o dinámica inversa) y, en el caso de la dinámica inversa, en el peso de dicha pérdida (0,15, 0,3 o 0,6). Esto permite aislar el efecto de cada objetivo auxiliar sobre el rendimiento final.

El modelo se distribuye como checkpoints de PyTorch Lightning (`.ckpt`) dentro de un repositorio de 57,3 GB, con configuración Hydra asociada, y está pensado para evaluación offline mediante el código del proyecto PnPID_flower. No se proporcionan cifras de benchmarks, licencia ni idiomas en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLA (visión-lenguaje-acción) basada en FLOWER, con backbone de flujo rectificado (rectified flow) y modelo de visión-lenguaje Florence-2-large |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (solo se publican checkpoints en precisión de entrenamiento, bf16-mixed) |
| Idiomas soportados | no disponible (las instrucciones de CALVIN están en inglés) |
| Licencia | no disponible |
| Formato de pesos | `.ckpt` (checkpoint de PyTorch Lightning, con estados de optimizador eliminados y pesos EMA) más configuración Hydra en `.hydra/` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura FLOWER para políticas VLA: un backbone de visión-lenguaje (Florence-2-large, cargado con `trust_remote_code`, revisión `21a599d` durante el entrenamiento) que procesa observaciones e instrucciones, y una cabeza de acción entrenada con flujo rectificado (L_FM). Sobre esa pérdida principal, las variantes del repositorio añaden una pérdida auxiliar ponderada: `aux_state_diff` (diferencia de estados), `aux_bc` (behavior cloning) y `ours` (dinámica inversa), esta última con tres pesos distintos (0,15, 0,3 y 0,6). La variante `vanilla` desactiva la pérdida auxiliar.

La receta de entrenamiento es idéntica en todas las variantes: 4 GPUs, batch global de 32, 40 000 pasos de optimizador (40 épocas × 1000 pasos), AdamW con learning rate 2e-5, decaimiento EMA de 0,999, precisión mixta bf16 y semilla 242. El batch por GPU y la acumulación de gradientes varían entre variantes (4×2, 2×4 u 8×1) pero mantienen el mismo batch efectivo. El punto de partida es `mbreuss/flower_vla_pret` (`360000_model_weights.pt`). No se ejecutó evaluación con rollouts durante el entrenamiento; los checkpoints están pensados para evaluación offline.

## Capacidades

- Generación de acciones robóticas condicionadas por instrucciones en lenguaje natural e imágenes de observación (manipulación de objetos en un entorno de simulación).
- Control multi-paso: la evaluación usa `multistep=10` y `num_sampling_steps=4`, lo que indica ejecución de cadenas de acciones con replanificación.
- Percepción visual a través del backbone Florence-2-large.
- Entrenamiento con objetivos auxiliares comparables: diferencia de estados, behavior cloning y dinámica inversa.
- No se documentan capacidades de tool calling, agentes, matemáticas, código ni audio.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación en aprendizaje por imitación robótico: comparar el efecto de distintos objetivos auxiliares (state diff, BC, dinámica inversa) sobre la generalización ABC→D en CALVIN, usando las seis variantes como ablación controlada.
- Reproducción de experimentos: el repositorio incluye configuración Hydra y comandos de evaluación, lo que permite reproducir los resultados del autor con el código PnPID_flower y el dataset CALVIN.
- Estudio de dinámica inversa como señal auxiliar: las variantes `ours_ratio0.15`, `ours_ratio0.3` y `ours_ratio0.6` permiten analizar la sensibilidad al peso de la pérdida auxiliar en políticas VLA.
- Base para fine-tuning posterior: al partir de `flower_vla_pret` y publicar pesos EMA, los checkpoints pueden servir como inicialización para nuevas tareas de manipulación.
- Evaluación de políticas en simulación: integración en pipelines de evaluación offline con CALVIN para medir tasas de éxito por tarea y por longitud de cadena.
- Docencia y divulgación: ejemplo reproducible de cómo se estructura un experimento de ablación en robótica con VLA, incluyendo gestión de checkpoints y configuración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se ejecutó evaluación con rollouts durante el entrenamiento y que los checkpoints deben evaluarse offline.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del tamaño del backbone Florence-2-large y de la cabeza de acción, no especificado en la información.
- GPU recomendadas: el entrenamiento se realizó con 4 GPUs (modelo no especificado); para inferencia se requiere al menos una GPU con memoria suficiente para Florence-2-large y el modelo de flujo.
- Cabe en GPU de consumo: no confirmado; el repositorio ocupa 57,3 GB por las seis variantes, pero el tamaño de un checkpoint individual no se detalla.
- Opciones de despliegue: el código de referencia es PnPID_flower con `flower/evaluation/flower_evaluate.py`, PyTorch 2.2.2, PyTorch Lightning 2.0.8, Transformers 4.49.0 y Hydra 1.1.1. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI (el modelo no es un LLM de texto).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PnPID FLOWER CALVIN ABC→D (este) | no disponible | no disponible | Fine-tuning de FLOWER sobre CALVIN ABC→D con objetivos auxiliares | no disponible | Hugging Face (KyujinL) |
| FLOWER VLA (`mbreuss/flower_vla_pret`) | no disponible | no disponible | Preentrenamiento VLA | no disponible | Hugging Face |
| Modelos VLA para CALVIN (p. ej. variantes basadas en RT-1, Diffusion Policy) | no disponible | no disponible | Entrenamiento supervisado sobre CALVIN | variable | variable |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- No se publican resultados de benchmarks ni tasas de éxito en CALVIN; el rendimiento real es desconocido hasta que se evalúe offline.
- La licencia no está especificada, lo que impide determinar si el uso comercial está permitido.
- El modelo está entrenado exclusivamente en el entorno de simulación CALVIN; no hay evidencia de transferencia a robots reales.
- Las instrucciones de CALVIN están en inglés; no se documenta soporte multilingüe.
- Los checkpoints incluyen pesos EMA, pero no estados de optimizador, por lo que no son reanudables para entrenamiento tal cual.
- La variante `vanilla` se entrenó con cambios sin commitear en el código, lo que reduce la reproducibilidad exacta de esa variante.
- La variante `ours` se entrenó en otro servidor y su configuración precede a la opción `aux_objective`, lo que introduce heterogeneidad en la comparación.
- El repositorio requiere dependencias específicas (Florence-2-large con `trust_remote_code`, `calvin_env`, dataset CALVIN) y rutas configuradas manualmente; la evaluación no es plug-and-play.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KyujinL/pnpid-calvin-flower
- Modelo base FLOWER VLA: https://huggingface.co/mbreuss/flower_vla_pret
- Backbone de visión-lenguaje: https://huggingface.co/microsoft/Florence-2-large
- Código PnPID_flower: no disponible en la información proporcionada
- Dataset CALVIN: no disponible en la información proporcionada
