# Dexverse-CSI/DexJoCo-X_combined_Joint_smolvla_full

## Resumen

DexJoCo-X_combined_Joint_smolvla_full es una política robótica de manipulación diestra y *cross-embodiment* publicada por Dexverse-CSI sobre la base de SmolVLA (una arquitectura de visión-lenguaje-acción compacta). El modelo se entrena en un único checkpoint para las 42 celdas (tarea, mano) del benchmark DexJoCo-X, cubriendo escenarios de brazo único y bimanual en espacio articular.

La política resuelve el problema de consolidar en un solo modelo tareas dispares de manipulación diestra en lugar de mantener una política separada por tarea y morfología de mano. Con 450 millones de parámetros (~0,9 GB en el repositorio), está pensada para despliegue en robótica real o simulada con requisitos de cómputo moderados.

Su relevancia es metodológica: documenta resultados agregados de éxito bajos (36,5 % en brazo único y 11,2 % en bimanual) que sirven como referencia para evaluar enfoques de entrenamiento conjunto en manipulación diestra. El modelo se publica con 0 descargas y 0 likes en el momento de la consulta y no ofrece licencia declarada.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en SmolVLA (vision-language-action); metadatos Hugging Face indican safetensors |
| Parametros totales | 450.076.896 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors; sin GGUF publicado) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoint LeRobot `pretrained_model`) |

## Arquitectura y entrenamiento

El modelo es un checkpoint de política robótica en formato LeRobot (`pretrained_model`) construido sobre SmolVLA, con 450.076.896 parámetros en los pesos completos. Se entrenó de forma conjunta ("Joint") sobre las 42 celdas del benchmark DexJoCo-X (21 de brazo único y 21 bimanuales), en espacio articular ("hand space: none (joint space)"), durante 30.000 pasos.

No se detalla en la información disponible la composición del dataset, el número de tokens, ni el uso de RLHF/DPO. Sí se documenta la convención de evaluación: 50 episodios por celda, cuyos resultados individuales se adjuntan en `eval/metrics.json`, junto con un fichero `settings.json` y un `CONVENTION.md` en la raíz del repositorio.

## Capacidades

- Manipulación robótica en espacio articular para tareas DexJoCo-X en un solo checkpoint.
- Soporte de escenarios de brazo único y bimanuales (21 celdas cada uno).
- Generalización *cross-embodiment* sobre distintas configuraciones de mano en el benchmark.
- Condicionamiento por visión y lenguaje según la arquitectura VLA SmolVLA.
- No se documentan capacidades de tool calling, agentes, generación de texto general, matemáticas ni multilingüismo, dado que es una política de control robótico.

## Casos de uso

- Investigación en manipulación diestra en simulación: evaluar políticas conjuntas frente a políticas por tarea sobre las 42 celdas de DexJoCo-X con la misma métrica (50 episodios/celda).
- Benchmarking de *cross-embodiment*: comparar el enfoque Joint con checkpoints específicos por mano o por tarea para medir la transferencia.
- Control robótico bimanual en laboratorio: usar el checkpoint para tareas coordinadas de dos brazos, sabiendo que la tasa de éxito reportada es del 11,2 %.
- Política base para *fine-tuning*: partir del checkpoint fusionado de 450 M de parámetros y especializar con datos propios en espacio articular.
- Integración en pipelines LeRobot: cargar el `pretrained_model` y el `settings.json` en el stack de LeRobot para despliegue experimental.
- Reproducción de resultados: regenerar las métricas a partir de `eval/metrics.json` y `CONVENTION.md` para validar protocolos de evaluación robótica (50 episodios por celda).

## Benchmarks y rendimiento

| Evaluación | Resultado |
|---|---|
| DexJoCo-X brazo único (21 celdas, 50 episodios/celda) | 383/1050 (36,5 %) |
| DexJoCo-X bimanual (21 celdas, 50 episodios/celda) | 118/1050 (11,2 %) |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible, al tratarse de un modelo de robótica.

## Requisitos de hardware

- Con 450 M de parámetros y ~0,9 GB en safetensors (probablemente FP32/BF16), la inferencia requiere del orden de 2-6 GB de VRAM incluyendo activaciones y buffers, aunque no se proporcionan mediciones oficiales.
- Cabe holgadamente en GPUs de consumo como una RTX 3060/4070/4090; no requiere A100 ni H100 para inferencia.
- Opciones de despliegue: cargador de políticas de LeRobot (formato `pretrained_model`); no se documentan soporte vLLM, llama.cpp, Ollama ni TGI (habitual en VLA, pero no confirmado).
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DexJoCo-X_combined_Joint_smolvla_full | 450.076.896 | no disponible | 36,5 % brazo único / 11,2 % bimanual (DexJoCo-X) | no disponible | Hugging Face, 0 descargas |
| SmolVLA base | no disponible | no disponible | no disponible | no disponible | no disponible |
| Otros algoritmos de la tabla cross-Dex | no disponible | no disponible | no disponible | no disponible | no disponible |

El autor solo documenta este checkpoint ("Cross-Dex main table: Joint on SmolVLA"); no se incluyen comparativas cuantitativas con otros modelos en la información disponible.

## Limitaciones y advertencias

- Tasas de éxito bajas, especialmente en bimanual (11,2 %), lo que limitan su uso directo en producción.
- Licencia no declarada: no puede asumirse uso comercial sin autorización explícita del autor.
- Sin información sobre sesgos, idiomas o dominio idiomático.
- Ausencia de cuantizaciones publicadas (GGUF/AWQ/GPTQ) y de datos de latencia.
- El repo no incluye aviso de mantenimiento ni resultados adicionales; 0 descargas/0 likes reflejan una publicación reciente y sin validación comunitaria.
- Posible dependencia del espacio articular ("joint space") y de la convención documentada en `CONVENTION.md`; cualquier uso fuera de ella podría degradar resultados.

## Enlaces

- Hugging Face: https://huggingface.co/Dexverse-CSI/DexJoCo-X_combined_Joint_smolvla_full
- No se han encontrado enlaces adicionales (paper, blog, repo, demo) en la información disponible.
