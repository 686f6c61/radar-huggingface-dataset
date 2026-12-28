# Dexverse-CSI/test_DexJoCo-X_combined_Joint_smolvla_full_40k

## Resumen
`test_DexJoCo-X_combined_Joint_smolvla_full_40k` es un checkpoint de política robótica (policy) publicado por Dexverse-CSI dentro de la familia DexJoCo-X, orientada a manipulación diestra y *cross-embodiment* sobre entornos de simulación DexJoCo-X. El modelo sigue el pipeline `robotics` del Hub, se distribuye en formato safetensors con ~450 M parámetros y un repositorio de 0,9 GB, e incluye los artefactos de despliegue propios de LeRobot (`pretrained_model`, `settings.json`, `CONVENTION.md`).

Se trata explícitamente de un **experimento de convergencia** (*convergence-test*), no de un resultado de tabla principal: entrena la misma configuración que la política de referencia [DexJoCo-X_combined_Joint_smolvla_full](https://huggingface.co/Dexverse-CSI/DexJoCo-X_combined_Joint_smolvla_full) pero durante 40.000 iteraciones en lugar de las 30.000 fijadas por convención, con el decaimiento de *learning rate* correspondiente. El autor indica que ambos se entrenaron desde cero y que sólo cambia el número de iteraciones.

Su relevancia es metodológica: permite comprobar si el rendimiento satura o sigue escalando al alargar el entrenamiento en un único modelo conjunto (*joint*) que resuelve tareas de un brazo y bimanuales de DexJoCo-X, cubriendo las 42 celdas (tarea, mano) con una sola política.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (política VLA sobre el pipeline `robotics` del Hub; segundo plano de atención/conectividad no detallado en la información disponible) |
| Parametros totales | 450.076.896 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se publica en safetensors, sin variantes GGUF/INT8 listadas) |
| Idiomas soportados | no disponible (policy robótica, no modelo de lenguaje de propósito general) |
| Licencia | no disponible |
| Formato de pesos | safetensors (repositorio de 0,9 GB; checkpoint LeRobot `pretrained_model`, más `settings.json` y `CONVENTION.md`) |

## Arquitectura y entrenamiento
La política se apoya en SmolVLA, un modelo de visión-lenguaje-acción orientado a control robótico, aplicado en este caso a un protocolo *joint*: una única política cubre simultáneamente las tareas de un solo brazo y bimanuales de DexJoCo-X, cubriendo las 42 celdas (tarea, mano). El entrenamiento se hizo desde cero con 40.000 iteraciones y el decaimiento de *learning rate* ajustado a esa duración; el resto de hipérparámetros coincide con la política de la tabla principal (30.000 iteraciones), lo que aísla el efecto del presupuesto de entrenamiento.

La evaluación reportada usa 50 episodios por celda, una sola ronda y una única semilla de entrenamiento (42), sin resultados publicados del resto de la configuración. No se detallan en la información disponible la composición del dataset, el número de tokens o frames de entrenamiento, ni si hubo etapas de RLHF/DPO (poco habituales en políticas robóticas).

## Capacidades
- Control robótico de manipulación diestra en simulación DexJoCo-X, cubriendo tareas de un solo brazo y bimanuales con una política única (*joint baseline*).
- Generalización *cross-embodiment* a distintas configuraciones de mano dentro del mismo modelo, según las etiquetas del repositorio.
- Inferencia como checkpoint LeRobot (`pretrained_model`), con ficheros de configuración y convenciones incluidos (`settings.json`, `CONVENTION.md`).
- Soporte de evaluación reproducible por celdas mediante `eval/metrics.json` (resultados por tarea y mano).
- No disponible: generación de texto, razonamiento lingüístico, tool calling, capacidades multimodales fuera del bucle de control, o idiomas.

## Casos de uso
- Auditoría de curvas de convergencia: usar este checkpoint junto al de 30.000 iteraciones para comparar rendimiento por celda (tarea, mano) y decidir el presupuesto de entrenamiento en reproducciones propias; es exactamente el propósito declarado del releases.
- Referencia de entrenamiento desde cero: replicar la receta de SmolVLA *joint* en DexJoCo-X y medir si un presupuesto de 40.000 iteraciones mejora la cobertura de tareas de un brazo (45,0 % frente al 36,5 % del modelo de 30.000).
- Estudio del compromiso single-arm vs. bimanual: analizar cómo alargar el entrenamiento desplaza el rendimiento entre tareas de un brazo y bimanuales (en este test, las bimanuales caen del 11,2 % al 8,5 %).
- Validación de pipelines de evaluación robótica: integrar `eval/metrics.json` en un harness de evaluación propio (50 episodios por celda, una ronda) para verificar reproducibilidad con semilla 42.
- Prototipado de políticas *cross-embodiment*: emplear el checkpoint como punto de partida para experimentos con distintas morfologías de mano en DexJoCo-X, aprovechando que una única política cubre las 42 celdas.
- Análisis de estabilidad de entrenamiento: comparar métricas agregadas y por celda frente a la política de referencia para detectar sobreajuste o degradación en el subconjunto bimanual.

## Benchmarks y rendimiento
Los únicos resultados publicados por el autor son de evaluación en simulación DexJoCo-X (50 episodios por celda, una ronda, semilla 42):

| Iteraciones | Single-arm | Bimanual | Total |
|---|---|---|---|
| 30.000 (tabla principal, modelo de referencia) | 383/1050 (36,5 %) | 118/1050 (11,2 %) | 501/2100 (23,9 %) |
| 40.000 (este test) | 472/1050 (45,0 %) | 89/1050 (8,5 %) | 561/2100 (26,7 %) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, por no ser un modelo de lenguaje generalista.

## Requisitos de hardware
- El repositorio ocupa 0,9 GB con 450 M parámetros en safetensors: la inferencia en precisión nativa (16 bits, estimación) requiere del orden de 1 GB de VRAM para pesos, más activaciones y búferes del entorno de simulación.
- Por tamaño, cabe en GPU de consumo (RTX 3090/4090, 24 GB o incluso gamas medias de 8–12 GB), aunque la evaluación con DexJoCo-X añade la carga del simulador, no cuantificada en la información disponible.
- GPU recomendadas: no disponibles explícitamente; por tamaño, cualquier GPU con ≥4–8 GB debería ser suficiente para inferencia de la política, dejando margen para la simulación.
- Opciones de despliegue: formato LeRobot (`pretrained_model`); vLLM, llama.cpp, Ollama o TGI no son aplicables tal cual (pipeline `robotics`), aunque no hay confirmación explícita en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Iteraciones | Single-arm | Bimanual | Total | Licencia | Estado |
|---|---|---|---|---|---|---|---|
| `test_DexJoCo-X_combined_Joint_smolvla_full_40k` (este) | 450.076.896 | 40.000 | 45,0 % | 8,5 % | 26,7 % | no disponible | Test de convergencia |
| `DexJoCo-X_combined_Joint_smolvla_full` | no disponible | 30.000 | 36,5 % | 11,2 % | 23,9 % | no disponible | Política de tabla principal |
| Otras políticas SmolVLA / DexJoCo-X | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- **No es un resultado publicable**: el propio autor marca el repositorio como "TEST ONLY: convergence check, not a main-table result"; no debe usarse para comparar en igualdad de condiciones con la política de 30.000 iteraciones.
- **Presupuesto de entrenamiento distinto**: 40.000 iteraciones frente a las 30.000 de convención de la tabla principal, con decaimiento de *learning rate* distinto; la comparación directa no es homogénea.
- **Degradación en bimanual**: el alargar el entrenamiento mejora single-arm (36,5 % → 45,0 %) pero empeora bimanual (11,2 % → 8,5 %), lo que sugiere un compromiso entre ambos subconjuntos y un posible desequilibrio de tareas.
- **Evaluación limitada**: 50 episodios por celda, una sola ronda y una única semilla de entrenamiento (42); no hay desviaciones ni intervalos de confianza publicados.
- **Licencia no disponible**: no puede confirmarse el uso comercial; conviene contactar con el autor antes de reutilizar el checkpoint en producción.
- **Dependencia del simulador**: los resultados son de DexJoCo-X en simulación; no hay datos de transferencia a hardware real ni de robustez a perturbaciones.
- **Riesgo de alucinación**: no aplica en el sentido lingüístico; el riesgo es de fallo de la política en celdas (tarea, mano) no cubiertas o con baja tasa de éxito (bimanual, 8,5 %).
- **Cuantizaciones**: no se ofrecen variantes quantizadas ni ficheros GGUF; no hay datos de latencia ni de throughput para dimensionar despliegues en tiempo real.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Dexverse-CSI/test_DexJoCo-X_combined_Joint_smolvla_full_40k
- Política de referencia (tabla principal): https://huggingface.co/Dexverse-CSI/DexJoCo-X_combined_Joint_smolvla_full
- Perfil del autor: https://huggingface.co/Dexverse-CSI
- No se han encontrado papers, blogs, repositorios de código o demos adicionales en la información disponible.
