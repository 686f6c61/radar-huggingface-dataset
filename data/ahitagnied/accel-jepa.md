# ahitagnied/accel-jepa

## Resumen

`accel-jepa` es un repositorio de puntos de control (checkpoints) de modelos de aprendizaje auto-supervisado del mundo (world models) basados en representaciones latentes, desarrollado por el usuario `ahitagnied`. Reúne experimentos sobre dos familias: LeWM, como línea base, y H-JEPA (Hierarchical Joint Embedding Predictive Architecture), con variantes que cambian el codificador temporal (ventanas de 1 o 3 fotogramas), el número de niveles jerárquicos (1, 2 o 3) y la función de pérdida (rollout de 5 pasos sin teacher forcing y pérdida de diferencias al estilo de MotionJEPA).

El problema que aborda es la predicción de estado y velocidad a partir de observaciones visuales en tareas de control simple: un entorno de "square" (variables x, z, sin4θ, vx, vz, ω) y otro de "approach ball" (x, y, z, vx, vy, vz). Todos los entrenamientos se realizaron durante 20 épocas con semilla 42. La relevancia del repositorio es metodológica: compara de forma sistemática cómo el diseño del tokenizador temporal y la jerarquía afectan a la capacidad de "probar" variables dinámicas (velocidades y velocidad angular) en las representaciones latentes mediante sondas MLP sobre un único token.

El repositorio ocupa 2,0 GB y contiene pesos en formato `.pt` (LeWM) y `.ckpt` serializados con pickle (H-JEPA), acompañados de `config.json`, `config.yaml` y `normalizer.pt`. No hay información sobre licencia, idiomas ni parámetros totales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; modelos de world model con representaciones latentes. En las variantes H-JEPA con ventana de 3 fotogramas se indica un codificador de secuencia; en `hjepa_l3_diff` se añade un segundo ViT para diferencias de píxel. Los nombres sugieren componentes tipo ViT/MLP |
| Parametros totales | no disponible |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible en tokens; ventanas temporales efectivas de 1, 3 o 9 fotogramas según la variante (por ejemplo, nivel 3 con ventana = stride = 3 implica pasos de 9 fotogramas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `.pt` (LeWM, con `config.json`) y `.ckpt` serializado con pickle (H-JEPA, con `config.yaml` y `normalizer.pt`) |

## Arquitectura y entrenamiento

Las variantes descritas parten de una arquitectura JEPA (Joint Embedding Predictive Architecture) de predicción en espacio latente. La línea base LeWM emplea un codificador de un único fotograma. Las variantes H-JEPA introducen jerarquía: `hjepa_l2_stock` usa un MLP de un fotograma con stride 2 en el nivel 2; `hjepa_l2` (window3) sustituye ese MLP por un codificador de secuencia de ventana 3 con stride 3; `hjepa_l2_rollout5` añade una pérdida de rollout de 5 pasos en ambos niveles y elimina el teacher forcing; `hjepa_l3` añade un tercer nivel con codificador de secuencia de 3 tokens (ventana = stride = 3), de modo que un paso de nivel 3 abarca 9 fotogramas; `hjepa_l3_noseq` mantiene tres niveles pero con un MLP de un token y stride 3 en los niveles 2 y 3; y `hjepa_l3_diff` incorpora la pérdida de diferencias de MotionJEPA en todos los niveles, añadiendo un segundo ViT sobre diferencias de píxel en el nivel 1.

Todos los entrenamientos constan de 20 épocas con semilla 42. Los tamaños de lote documentados son 96 para la variante rollout5 en la tarea "square" y 64 en "approach ball"; la variante `hjepa_l3_diff` usó lote 128 en "square" y lote 64 en "approach ball" por falta de memoria de GPU a 128. No se especifican el número de tokens o fotogramas de entrenamiento, la composición del dataset, ni si se usaron técnicas de ajuste como RLHF o DPO (no disponibles).

## Capacidades

- Predicción de estado y dinámica a partir de observaciones visuales en entornos físicos simples (tareas "square" y "approach ball").
- Extracción de representaciones latentes parcialmente informativas sobre variables dinámicas (velocidades lineales y velocidad angular), evaluadas mediante sondas MLP sobre un único token.
- Predicción multi-paso mediante pérdidas de rollout sin teacher forcing (variante `rollout5`).
- Representación jerárquica multiescala con pasos temporales que abarcan 1, 2, 3, 9 fotogramas según la configuración.
- Modelado de dinámica a nivel de píxel mediante pérdida de diferencias (variante `l3_diff`).
- Soporte de tool calling / function calling: no disponible.
- Capacidades multilingües: no aplicable / no disponible.
- Generación de texto, razonamiento, código o matemáticas: no disponible; no es un modelo de lenguaje.

## Casos de uso

- Investigación en world models auto-supervisados: servir como banco de experimentos reproducible (semilla 42, 20 épocas) para comparar diseños de tokenizador temporal y jerarquía bajo evaluaciones de sonda MLP idénticas.
- Estudio de la representación de velocidad y velocidad angular en tokens latentes: la tabla de R² permite analizar en qué configuración (L1 frente a L2, stock frente a window3) las variables dinámicas son linealmente accesibles desde un único token.
- Experimento sobre estrategias de predicción multi-paso: comparar el entrenamiento con teacher forcing frente a la pérdida de rollout de 5 pasos (`rollout5`) en tareas de control de baja dimensión.
- Estudio de jerarquías multinivel: evaluar cómo un nivel 3 con pasos de 9 fotogramas afecta a la recuperación de estado frente a un nivel 3 con MLP de un token (`l3_noseq`).
- Comparación de funciones de pérdida basadas en diferencias de píxel: reproducir `hjepa_l3_diff` para medir el efecto de la pérdida de MotionJEPA en la calidad de la representación.
- Reutilización de normalizadores y configuraciones: los ficheros `normalizer.pt`, `config.yaml` y `config.json` permiten reproducir el preprocesado y la arquitectura en nuevos experimentos.

## Benchmarks y rendimiento

Resultados en R² sobre datos retenidos, con sonda MLP sobre un único token. Las velocidades objetivo se calculan como la media entre un hueco de token (1 fotograma en L1, 2 en stock L2 y 3 en window3 L2).

Tarea square:

| Modelo | x | z | sin4θ | vx | vz | ω |
|---|---|---|---|---|---|---|
| LeWM | 1.00 | 1.00 | 0.97 | −0.01 | 0.07 | −0.01 |
| H-JEPA stock L1 | 1.00 | 1.00 | 0.97 | −0.01 | 0.08 | −0.01 |
| H-JEPA window3 L1 | 1.00 | 1.00 | 1.00 | −0.01 | 0.08 | 0.00 |
| H-JEPA stock L2 | 1.00 | 1.00 | 0.90 | −0.01 | 0.11 | −0.01 |
| H-JEPA window3 L2 | 1.00 | 1.00 | 0.96 | 0.53 | 0.93 | 0.63 |

Tarea approach ball:

| Modelo | x | y | z | vx | vy | vz |
|---|---|---|---|---|---|---|
| LeWM | 1.00 | 1.00 | 0.72 | 0.35 | 0.03 | 0.08 |
| H-JEPA stock L1 | 1.00 | 1.00 | 0.97 | 0.35 | 0.04 | 0.13 |
| H-JEPA window3 L1 | 1.00 | 1.00 | 0.99 | 0.35 | 0.04 | 0.16 |
| H-JEPA stock L2 | 1.00 | 1.00 | 0.34 | 0.34 | 0.04 | 0.10 |
| H-JEPA window3 L2 | 1.00 | 1.00 | 0.39 | 0.81 | 0.80 | 0.13 |

Observaciones destacadas de los datos publicados: en square, la variante window3 L2 mejora notablemente la accesibilidad de vx (0.53 frente a −0.01 en stock L2), vz (0.93 frente a 0.11) y ω (0.63 frente a −0.01). En approach ball, window3 L2 mejora vx (0.81 frente a 0.34) y vy (0.80 frente a 0.04), mientras que stock L2 degrada fuertemente z (0.34 frente a 0.97 en stock L1). No se publican resultados de las variantes `rollout5`, `l3`, `l3_noseq` ni `l3_diff`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio pesa 2,0 GB en total, lo que da una cota superior aproximada de 2 GB para el conjunto completo de checkpoints, pero no se indica la memoria necesaria por modelo ni por variante.
- GPU recomendadas: no disponibles de forma explícita. El único indicio es que `hjepa_l3_diff` usó lote 64 en "approach ball" porque el lote 128 agotó la memoria de GPU, lo que sugiere GPUs con VRAM limitada para ese experimento; no se especifica el modelo de GPU.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: no se mencionan vLLM, llama.cpp, Ollama ni TGI. La carga indicada es mediante `torch.load(..., weights_only=False)` para los `.ckpt` de H-JEPA, con el directorio `h_jepa/` en `sys.path`, y mediante ficheros `_e20.pt` más `config.json` para los checkpoints LeWM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto temporal | Rendimiento (R², square) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LeWM (línea base en este repo) | no disponible | 1 fotograma | vx −0.01, vz 0.07, ω −0.01 | no disponible | incluido en el repo |
| H-JEPA stock L2 | no disponible | stride 2, MLP de 1 fotograma | vx −0.01, vz 0.11, ω −0.01 | no disponible | incluido en el repo |
| H-JEPA window3 L2 | no disponible | ventana 3, stride 3 | vx 0.53, vz 0.93, ω 0.63 | no disponible | incluido en el repo |
| Modelos externos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos externos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no aplica de forma directa (no es un modelo de lenguaje), pero las predicciones de dinámica pueden degradarse en variables concretas (por ejemplo, stock L2 reduce z a 0.34 en approach ball).
- Limitaciones de contexto: cada variante opera sobre ventanas temporales cortas (1, 2, 3 o 9 fotogramas); la evaluación se limita a dos tareas sintéticas de baja dimensión ("square" y "approach ball").
- Licencia: no disponible en la información proporcionada, por lo que no se puede confirmar el uso comercial.
- Formato de carga: los `.ckpt` de H-JEPA requieren `torch.load(..., weights_only=False)`, es decir, deserialización con confianza plena en el origen del fichero; debe verificarse la procedencia antes de cargarlos.
- Los resultados de las variantes `rollout5`, `l3`, `l3_noseq` y `l3_diff` no aparecen en la model card; solo se publican tablas para LeWM, stock L1/L2 y window3 L1/L2.
- Todos los experimentos usan una única semilla (42), por lo que no hay estimación de varianza entre ejecuciones.
- El tipo de normalización y el preprocesado dependen de `normalizer.pt`; reutilizar los pesos sin ese fichero producirá resultados incorrectos.
- El repositorio tiene 0 descargas y 0 likes y no declara pipeline, por lo que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ahitagnied/accel-jepa
- No se han encontrado otros enlaces (paper, blog, repositorio de código, demo) en la información proporcionada.
