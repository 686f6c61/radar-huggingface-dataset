# jungwook2358/ga11-g41m-pfwarm10k-l36-50k-ftl36-final-b64-g4-bg-1222

## Resumen

`ga11-g41m-pfwarm10k-l36-50k-ftl36-final-b64-g4-bg-1222` es un checkpoint de robótica publicado por el usuario `jungwook2358` en Hugging Face, etiquetado con el pipeline `robotics`. Según la model card, se trata del resultado de un ajuste fino (fine-tuning) sobre el conjunto de 11 tareas de DexBench (GA11), partiendo de los pesos de mid-training de 50K de su base Gen4.1. El modelo está orientado a control robótico de destreza (DexBench GA11) sobre la plataforma RB-Y1 con mano Wuji.

El entrenamiento combina una fase de mid-training con una pérdida auxiliar PointFlow aplicada a los bloques 0-35 (con 10.000 pasos de warm-up hasta 50K) y una fase posterior de fine-tuning con la misma pérdida PointFlow en los bloques 0-35, receta final y fondo de job-class. Se entrenó con 4 GPUs y 16 clips por GPU (64 clips por paso) durante 60.000 pasos. El repositorio no incluye información sobre arquitectura de red, número de parámetros, longitud de contexto ni idiomas, y el tamaño del repo figura como 0,0 GB.

Es relevante porque documenta una receta reproducible de fine-tuning multi-tarea para manipulación diestra, con código asociado (RLDX-2-VWAM, línea `1120-aligned`) y configuración resuelta incluida, aunque la información pública disponible es muy escasa y no permite evaluar su rendimiento de forma independiente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de robótica; la model card menciona bloques 0-35 y una pérdida auxiliar PointFlow, sin detallar la arquitectura) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | checkpoints del trainer en formato de checkpoint distribuido (`checkpoints/iter_*/model`, pesos regulares y EMA) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura de red. Los únicos detalles técnicos disponibles son que el modelo parte de los pesos de mid-training de 50K de una base denominada Gen4.1, que se aplica una pérdida auxiliar PointFlow sobre los bloques 0-35 durante el mid-training (con 10.000 pasos de warm-up hasta 50K) y también durante el fine-tuning, y que el fine-tuning cubre las 11 tareas de DexBench (GA11) sobre RB-Y1 con mano Wuji.

La receta de entrenamiento corresponde al fichero `v2611_dexbench_11task_fromhumanpt_final.yaml`, con `detach_kv 0`, `action_repeat 4`, ruido de acción uniforme, `task balance off` y `f_max 0.4`, más la pérdida auxiliar PointFlow. El fine-tuning se ejecutó con 4 GPUs y 16 clips por GPU (64 clips por paso) durante 60.000 pasos, con fondo de job-class. El código asociado es la línea `1120-aligned` de RLDX-2-VWAM, commit `b4d9dd4d`, lanzado mediante `vwam/dexbench_ft/study_train_ga11.sh`. No se ha publicado información sobre número de tokens, composición de datos ni uso de RLHF o DPO.

## Capacidades

- Control robótico de destreza en las 11 tareas de DexBench (GA11), según la model card.
- Entrenamiento orientado a la plataforma RB-Y1 con mano Wuji.
- Uso de una pérdida auxiliar PointFlow sobre los bloques 0-35, lo que sugiere representaciones geométricas o de flujo de puntos en el modelo.
- No hay información disponible sobre generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes, capacidades multilingües ni modos especiales como thinking.

## Casos de uso

- Evaluación de manipulación diestra en DexBench: el checkpoint permite reproducir la evaluación sobre las 11 tareas de GA11 en RB-Y1 con mano Wuji, comparando los pesos regulares y EMA frente a la base Gen4.1.
- Investigación en aprendizaje por imitación multi-tarea: la receta incluida (`v2611_dexbench_11task_fromhumanpt_final.yaml`) y el código RLDX-2-VWAM permiten reproducir el pipeline de fine-tuning con PointFlow sobre bloques 0-35.
- Estudio de pérdidas auxiliares geométricas: el uso de PointFlow en bloques concretos permite analizar su efecto en tareas de destreza frente a recetas sin esa pérdida.
- Punto de partida para fine-tuning adicional: al ser un checkpoint de 60K pasos con pesos regulares y EMA, puede servir como inicialización para nuevas tareas de manipulación.
- Análisis de estabilidad de entrenamiento: los registros de `records/` (configuración resuelta y log de entrenamiento) permiten auditar la dinámica del entrenamiento y reproducir hiperparámetros.
- Integración en pipelines de simulación robótica: el formato de checkpoint distribuido del trainer facilita su carga en el entorno de entrenamiento RLDX-2-VWAM para despliegue en simulación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se conoce el número de parámetros ni la arquitectura).
- GPU recomendadas: no disponible. El entrenamiento se realizó con 4 GPUs, pero no se especifica el modelo.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el checkpoint está en el formato distribuido del trainer de RLDX-2-VWAM; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (políticas robóticas para DexBench GA11) con datos de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- La información pública es muy escasa: no se especifican arquitectura, parámetros, contexto ni idiomas, lo que impide evaluar el modelo con rigor.
- La licencia es `other`; no se detallan los términos, por lo que el uso comercial requiere consultar el repositorio o contactar con el autor.
- El repositorio figura con tamaño 0,0 GB y 0 descargas, lo que sugiere que los pesos pueden no estar subidos o no ser accesibles públicamente.
- El estado del optimizador no se ha subido, lo que limita reanudar el entrenamiento exactamente desde el checkpoint.
- El modelo está especializado en las 11 tareas de DexBench sobre RB-Y1 con mano Wuji; no hay evidencia de generalización a otras plataformas o tareas.
- No hay datos de sesgos, alucinación ni evaluación independiente; al ser un modelo de robótica, los riesgos se refieren a fallos de control en entornos físicos.

## Enlaces

- Hugging Face: https://huggingface.co/jungwook2358/ga11-g41m-pfwarm10k-l36-50k-ftl36-final-b64-g4-bg-1222
- Código: RLDX-2-VWAM, línea `1120-aligned`, commit `b4d9dd4d` (sin URL directa en la información disponible)
- Script de lanzamiento: `vwam/dexbench_ft/study_train_ga11.sh` (sin URL directa en la información disponible)
- Run de W&B: `vwam_dexbench_release_2026_11_ga11_final_gen41base_ftl36_frommtpfwarm10kl3650k_b64_60k` (sin URL directa en la información disponible)
