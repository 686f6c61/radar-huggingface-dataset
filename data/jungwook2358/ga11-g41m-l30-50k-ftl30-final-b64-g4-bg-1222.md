# jungwook2358/ga11-g41m-l30-50k-ftl30-final-b64-g4-bg-1222

## Resumen

ga11-g41m-l30-50k-ftl30-final-b64-g4-bg-1222 es un checkpoint de ajuste fino (fine-tuning) publicado por el usuario jungwook2358 en Hugging Face, etiquetado con el pipeline `robotics`. Se trata de un modelo orientado al control de robots manipuladores, concretamente a las 11 tareas de GA del benchmark DexBench sobre la plataforma RB-Y1 con mano Wuji, según indica la model card.

El checkpoint parte de los pesos Gen4.1 base de mid-training a 50K (`l30`) y se afinó con la receta final aplicando PointFlow sobre los bloques 0-29, con acción repetida 4 veces, ruido uniforme en las acciones, `detach_kv 0`, `f_max 0.4` y pérdida auxiliar PointFlow. El entrenamiento se ejecutó en 4 GPUs con 64 clips por paso durante 60K pasos, ya finalizado.

La relevancia de este modelo es limitada: se publica como release experimental de un pipeline de investigación, sin datos de licencia claros, sin benchmarks publicados, sin información de idiomas y con el repositorio vacío (0.0 GB), lo que sugiere que los pesos no están realmente disponibles en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de política robótica con módulos PointFlow en bloques 0-29; arquitectura base no especificada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (sin detalles adicionales) |
| Formato de pesos | checkpoints en formato distribuido del trainer (`checkpoints/iter_*/model`, pesos regulares + EMA); no quedan claramente expuestos los safetensors ní GGUF |
| Pipeline | robotics |
| Tamaño del repositorio | 0.0 GB |
| Descargas | 0 |
| Likes | 0 |
| Creado | 2026-12-26 |

## Arquitectura y entrenamiento

La model card describe un modelo de política para manipulación robótica entrenado sobre el benchmark DexBench (11 tareas GA) con la plataforma RB-Y1 y mano Wuji. La arquitectura exacta no se detalla, pero se menciona explícitamente la aplicación de un módulo PointFlow sobre los bloques 0-29, tanto en la fase de mid-training base (`l30`, Gen4.1 base a 50K) como en el ajuste fino. El entrenamiento usa acción repetida 4 veces, ruido uniforme en las acciones, desactivación del balanceo de tareas, `detach_kv 0` y fuerza máxima `f_max 0.4`, junto con una pérdida auxiliar PointFlow.

El proceso de ajuste fino se ejecutó con 4 GPUs, 16 clips por GPU y 64 clips por paso, durante 60K pasos (finalizado). La receta corresponde al fichero `v2611_dexbench_11task_fromhumanpt_final.yaml`. El código de referencia es la línea `RLDX-2-VWAM` `1120-aligned`, commit `b4d9dd4d`, lanzado con el script `vwam/dexbench_ft/study_train_ga11.sh`. No se informa sobre composición del dataset, número de tokens, RLHF/DPO ni innovaciones adicionales.

## Capacidades

- Control robótico de manipulación sobre la plataforma RB-Y1 con mano Wuji.
- Ejecución de las 11 tareas GA del benchmark DexBench en las que fue afinado.
- Política de acción con acción repetida (action_repeat 4).
- Uso de representaciones geométricas auxiliares vía PointFlow sobre bloques 0-29.
- Entrenamiento multi-GPU con checkpoint distribuido y pesos EMA.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes, multilingüismo ni modo de pensamiento.

## Casos de uso

- Evaluación reproducible en DexBench GA11: el modelo sirve para reproducir los resultados del ajuste fino sobre las 11 tareas GA usando los checkpoints y la receta publicada en `records/`.
- Investigación en políticas con pérdida auxiliar PointFlow: permite comparar configuraciones con y sin PointFlow en bloques 0-29, dado que el checkpoint incluye la receta concreta y el log de entrenamiento.
- Punto de partida para fine-tuning posterior: al partir del Gen4.1 base mid-training 50K afinado, puede utilizarse como inicialización para nuevas tareas de manipulación robótica en la misma plataforma.
- Estudio de acción repetida 4 y ruido uniforme: útil para analizar el efecto de esas decisiones de receta en robustez de políticas robóticas.
- Replicación de experimentos con pesos EMA: el checkpoint incluye pesos regulares y EMA, lo que permite estudiar el efecto de la media exponencial de pesos en el rendimiento.
- Integración en pipelines de evaluación robótica: puede cargarse en el framework RLDX-2-VWAM (línea 1120-aligned, commit b4d9dd4d) para lanzar evaluaciones sobre el simulador o el entorno correspondiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se informa del tamaño de los pesos ni del número de parámetros).
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: el checkpoint está en formato distribuido del trainer; la model card no menciona soporte para vLLM, llama.cpp, Ollama ni TGI. El codebase de referencia es RLDX-2-VWAM.
- Latencia y throughput: no disponible.
- Entrenamiento documentado: 4 GPUs con 16 clips por GPU, 64 clips por paso, 60K pasos.

## Comparativa con modelos similares

No disponible. No se proporcionan datos de modelos comparables de la misma categoría (políticas robóticas para DexBench GA11 sobre RB-Y1 con mano Wuji) ni métricas que permitan una comparación objetiva.

## Limitaciones y advertencias

- Licencia "other" sin texto de licencia adjunto en la información disponible: las condiciones de uso comercial no están claras y deben consultarse antes de cualquier uso productivo.
- Repositorio de 0.0 GB: los checkpoints anunciados en la model card no parecen estar realmente subidos, lo que impide su descarga inmediata.
- Modelo altamente especializado: afinado exclusivamente para las 11 tareas GA de DexBench sobre RB-Y1 + Wuji hand; no se documenta generalización a otras plataformas o tareas.
- Sin datos de benchmarks publicados: no es posible estimar su rendimiento frente a alternativas.
- Sin información de idiomas, sesgos, alucinación ni restricciones adicionales (fuera de la licencia).
- Al estar publicado como release experimental con 0 descargas y 0 likes, no hay validación comunitaria de su funcionamiento.
- La optimización del checkpoint no incluye el estado del optimizador, según la model card, aunque no afecta a la inferencia.
- Versión muy reciente (creado y actualizado el 2026-12-26): no se ha contrastado su reproducibilidad de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/jungwook2358/ga11-g41m-l30-50k-ftl30-final-b64-g4-bg-1222
- Código de referencia: RLDX-2-VWAM, línea `1120-aligned`, commit `b4d9dd4d` (no se proporciona URL en la información disponible)
- Script de entrenamiento: `vwam/dexbench_ft/study_train_ga11.sh` (no se proporciona URL)
- Run de W&B: `vwam_dexbench_release_2026_11_ga11_final_gen41base_ftl30_frommtl3050k_b64_60k` (no se proporciona URL)
- Receta: `v2611_dexbench_11task_fromhumanpt_final.yaml` (no se proporciona URL)
