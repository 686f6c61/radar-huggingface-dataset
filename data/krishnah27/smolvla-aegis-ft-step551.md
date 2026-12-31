# krishnah27/smolvla-aegis-ft-step551

## Resumen

`krishnah27/smolvla-aegis-ft-step551` es un checkpoint intermedio de ajuste fino (fine-tuning) con LoRA del modelo SmolVLA, una política visión-lenguaje-acción (VLA) orientada a robótica. Lo publica el usuario krishnah27 y se entrenó sobre el dataset `lerobot/libero`, correspondiente a la suite de tareas de manipulación robótica LIBERO. El artefacto está en el paso de entrenamiento 551 y se conserva únicamente para estudiar la evolución de la política a lo largo del entrenamiento.

El repositorio no contiene pesos completos del modelo, sino un adaptador LoRA (rango 16, alpha 32) que debe aplicarse sobre la base SmolVLA. Ocupa 0,2 GB y se distribuye en formato safetensors bajo la librería PEFT. La model card indica explícitamente que para ejecutar una política se use el checkpoint completo `smolvla-aegis-ft-step10607-full`, que no requiere adaptador.

Es relevante ahora como ejemplo de trazabilidad en el entrenamiento de políticas robóticas: publica métricas de entrenamiento (batch efectivo 64, pico de memoria GPU de 14 677 MB, 1909 s acumulados) junto con la advertencia de que no existe tasa de éxito publicada. No hay datos de licencia, idiomas ni benchmarks, lo que limita su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (vision-language-action, política robótica); no se detalla la arquitectura interna |
| Parametros totales | No disponible (adaptador LoRA de rango 16 y alpha 32) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador LoRA, librería PEFT) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante LoRA de SmolVLA, una política de visión-lenguaje-acción para control robótico. El adaptador tiene rango 16 y alpha 32, un tamaño que indica una adaptación de bajo coste sobre los pesos congelados de la base. El entrenamiento usa el dataset `lerobot/libero` de LeRobot, con batch efectivo de 64 y una memoria GPU pico registrada de 14 677 MB.

El checkpoint corresponde al paso 551, con un tiempo de entrenamiento acumulado de 1909 segundos. Las últimas pérdidas registradas son 0,156, 0,542, 0,232, 0,148 y 0,143. La model card no describe innovaciones técnicas adicionales, ni el número de tokens, ni si se emplearon RLHF, DPO u otras técnicas de alineamiento.

## Capacidades

- Política de visión-lenguaje-acción para robótica: recibe observaciones visuales y texto de tarea y produce acciones de control.
- Ajuste LoRA sobre SmolVLA: debe combinarse con la base SmolVLA para ejecutarse.
- Orientado a tareas de manipulación de la suite LIBERO (dataset `lerobot/libero`).
- No se documentan capacidades de tool calling, agentes, razonamiento multietapa ni multilingüismo.
- No se documentan capacidades de visión general, audio ni modo de razonamiento tipo think.
- No hay tasa de éxito ni evaluación funcional publicada para este checkpoint.

## Casos de uso

- Estudio de la evolución de la política durante el entrenamiento: el checkpoint permite comparar el estado del adaptador en el paso 551 frente a estados posteriores para analizar convergencia y estabilidad.
- Diagnóstico de curvas de pérdida: con pérdidas registradas de 0,156 a 0,143 en los últimos pasos, sirve para auditar si el descenso de pérdida se corresponde con mejoras de comportamiento (que aquí no están validadas).
- Reproducción de experimentos de fine-tuning: ofrece los hiperparámetros de LoRA (rango 16, alpha 32) y de batch (64) necesarios para replicar el entrenamiento.
- Base para experimentos de ablación sobre adaptadores LoRA en robótica: al ser un adaptador ligero (0,2 GB), es adecuado para comparar configuraciones sin manejar pesos completos.
- Punto de partida para continuar el entrenamiento: puede reanudarse el ajuste desde el paso 551 hacia checkpoints más avanzados como el de paso 10 607.
- Investigación sobre fallos en políticas robóticas: la model card menciona marcos de fallo (failure frames) en el ajuste, útil para estudiar modos de error.
- No se recomienda como política desplegable: la propia model card remite al checkpoint completo para ejecución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no hay tasa de éxito publicada para este checkpoint y que una pérdida baja no demuestra que la política funcione.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para este adaptador por separado; el entrenamiento registró un pico de 14 677 MB de memoria GPU.
- GPU recomendadas: no disponibles; el pico de entrenamiento de ~14,7 GB es compatible con GPU de 16 GB o superiores (por ejemplo, RTX 4080/4090 o A100), aunque no se especifica el modelo usado.
- Cabe en GPU de consumo: probablemente sí en GPU de 16 GB o más para inferencia, pero no está confirmado porque no hay datos de inferencia.
- Opciones de despliegue: no documentadas; el formato es PEFT/safetensors, por lo que requiere cargar la base SmolVLA y aplicar el adaptador. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| krishnah27/smolvla-aegis-ft-step551 | Adaptador LoRA (rango 16) | No disponible | Sin tasa de éxito publicada | No disponible | Hugging Face (5 descargas) |
| krishnah27/smolvla-aegis-ft-step10607-full | No disponible | No disponible | No disponible | No disponible | Hugging Face (checkpoint completo, sin adaptador) |
| SmolVLA (base) | No disponible | No disponible | No disponible | No disponible | Referenciado como base del ajuste |

No se dispone de datos suficientes para comparar con otras políticas VLA como OpenVLA, pi0 o RT-2.

## Limitaciones y advertencias

- Este checkpoint es un artefacto de estudio, no una política lista para producción: la model card recomienda usar el checkpoint completo de paso 10 607.
- No hay tasa de éxito publicada; una pérdida baja no garantiza que la política robótica funcione.
- Entrenado con una sola semilla y nunca probado en un robot real.
- Licencia no disponible: no se puede asumir uso comercial permitido.
- Idiomas no disponibles; no se documenta comportamiento multilingüe.
- Sesgos conocidos no documentados, pero el dataset `lerobot/libero` es una simulación de manipulación, con la brecha sim-a-real que ello implica.
- Riesgo de alucinación no evaluado en el dominio de acciones robóticas.
- El adaptador no es ejecutable por sí solo: requiere la base SmolVLA y la librería PEFT.
- El repositorio tiene 5 descargas y 0 likes, sin validación de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/krishnah27/smolvla-aegis-ft-step551
- Checkpoint completo recomendado: https://huggingface.co/krishnah27/smolvla-aegis-ft-step10607-full
- Dataset de entrenamiento: https://huggingface.co/datasets/lerobot/libero
