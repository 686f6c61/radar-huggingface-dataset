# ahitagnied/accel-jepa

## Resumen

`accel-jepa` es un repositorio de checkpoints experimentales de investigación publicado por el usuario `ahitagnied` en Hugging Face, orientado a modelos de world models jerárquicos basados en JEPA (Joint Embedding Predictive Architecture). El repositorio agrupa entrenamientos de dos familias: una línea base denominada LeWM y variantes de H-JEPA (Hierarchical JEPA) de dos y tres niveles, entrenadas sobre dos tareas sintéticas de control ("square" y "approach_ball") durante 20 épocas con semilla fija 42.

El interés del release no reside en un modelo generativo listo para producción, sino en la comparación sistemática de variantes arquitectónicas: codificadores de un solo fotograma (MLP con stride 2), ventanas de 3 fotogramas con stride 3, entrenamiento con pérdida de rollout de 5 pasos sin teacher forcing, y configuración de tres niveles donde un paso de nivel 3 abarca 9 fotogramas. El objetivo experimental es medir hasta qué punto la jerarquía temporal y las ventanas multisemilla permiten predecir magnitudes de aceleración y velocidad (vx, vy, vz, ω) que las variantes con MLP de un solo fotograma no capturan.

El repositorio ocupa 1,6 GB y contiene pesos en formato PyTorch (`.pt` y `.ckpt` serializados con pickle), configuraciones YAML/JSON y normalizadores. No se ha publicado información sobre arquitectura de red concreta, número de parámetros, licencia ni idiomas; la model card se limita a la descripción de variantes y a resultados de sondas lineales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | JEPA jerárquico (H-JEPA) y línea base LeWM; codificadores de ventana temporal (MLP de 1 token o encoder de secuencia de 3 tokens) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (las ventanas de nivel 2 y nivel 3 abarcan 3 y 9 fotogramas respectivamente) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de control continuo, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | PyTorch `.pt` (LeWM) y `.ckpt` serializado con pickle (H-JEPA), más `config.yaml`/`config.json` y `normalizer.pt` |

## Arquitectura y entrenamiento

El repositorio contiene cambios de checkpoints por tarea y variante. Las variantes H-JEPA se describen explícitamente en la model card: `hjepa_l2_stock` usa un MLP de un fotograma con stride 2 en el nivel 2; `hjepa_l2` sustituye ese MLP por un encoder de secuencia de ventana 3 con stride 3; `hjepa_l2_rollout5` entrena esa misma ventana 3 añadiendo una pérdida de rollout de 5 pasos en ambos niveles y sin teacher forcing (batch 96 en square, 64 en approach_ball); `hjepa_l3` añade un tercer nivel con encoder de secuencia de 3 tokens (ventana = stride = 3), de modo que un paso de nivel 3 cubre 9 fotogramas; y `hjepa_l3_noseq` mantiene tres niveles pero con MLP de un token y stride 3 en los niveles 2 y 3.

Todos los entrenamientos se ejecutaron durante 20 épocas con semilla 42. La model card no documenta el número de tokens o transiciones de entrenamiento, la composición del dataset, el optimizador ni el uso de RLHF/DPO (no aplica a este tipo de modelo). Los checkpoints H-JEPA se cargan con `torch.load(..., weights_only=False)` teniendo `h_jepa/` en `sys.path`, lo que implica una dependencia directa del código fuente del repositorio para reconstruir el objeto modelo.

## Capacidades

- Predicción de representaciones latentes en tareas de control continuo (world model), no generación de texto.
- Estimación de variables de estado por sonda MLP sobre un único token: posición (`x`, `y`, `z`), orientación (`sin4θ`) y velocidad (`vx`, `vy`, `vz`, `ω`).
- Soporte de predicción a varios pasos mediante rollout loss de 5 pasos sin teacher forcing en la variante `hjepa_l2_rollout5`.
- Representación jerárquica temporal con dos o tres niveles; en configuración `hjepa_l3` un paso de nivel 3 agrega 9 fotogramas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible en el sentido de agentes de lenguaje; los rollouts son predicción multi-paso de estado.
- Capacidades multilingües: no disponible (no es un modelo de lenguaje).
- Capacidad especial: comparación controlada de arquitecturas de encoder temporal (MLP de 1 token frente a secuencia de 3 tokens) sobre dos entornos sintéticos.

## Casos de uso

- Investigación en world models jerárquicos: el repositorio permite reproducir la comparación entre codificadores de ventana 1 y ventana 3 con semilla fija 42, usando las sondas MLP publicadas como referencia de las métricas R² esperadas.
- Aprendizaje de dinámicas de control en entornos sintéticos: los checkpoints de `square` y `approach_ball` sirven como bancos de prueba para validar si una representación latente conserva información de velocidad, algo que las variantes `stock L1` y `stock L2` no logran (R² de `vx`/`vz`/`ω` cercanos a 0 en square).
- Estudio de predicción multi-paso: la variante `hjepa_l2_rollout5` está diseñada para evaluar si una pérdida de rollout de 5 pasos sin teacher forcing mejora la coherencia temporal en comparación con la ventana 3 estándar.
- Evaluación de granularidad temporal: `hjepa_l3` y `hjepa_l3_noseq` permiten comparar el efecto de un tercer nivel con encoder de secuencia frente a MLP con ventana efectiva de 9 fotogramas.
- Integración en pipelines de investigación en PyTorch: los checkpoints `.pt` y `.ckpt` más `normalizer.pt` se pueden cargar directamente en scripts de evaluación, siempre que se incluya `h_jepa/` en `sys.path` y se respete `weights_only=False`.
- Reproducción de experimentos de sonda lineal/MLP: la model card detalla cómo medir R² sobre un único token para `x`, `z`, `sin4θ`, `vx`, `vz` y `ω`, lo que facilita validar los pesos antes de usarlos en un experimento propio.

## Benchmarks y rendimiento

Resultados de R² en held-out con sonda MLP sobre un único token, según la model card.

Square:

| Modelo | x | z | sin4θ | vx | vz | ω |
|---|---|---|---|---|---|---|
| LeWM | 1.00 | 1.00 | 0.97 | −0.01 | 0.07 | −0.01 |
| H-JEPA stock L1 | 1.00 | 1.00 | 0.97 | −0.01 | 0.08 | −0.01 |
| H-JEPA window3 L1 | 1.00 | 1.00 | 1.00 | −0.01 | 0.08 | 0.00 |
| H-JEPA stock L2 | 1.00 | 1.00 | 0.90 | −0.01 | 0.11 | −0.01 |
| H-JEPA window3 L2 | 1.00 | 1.00 | 0.96 | 0.53 | 0.93 | 0.63 |

Approach ball:

| Modelo | x | y | z | vx | vy | vz |
|---|---|---|---|---|---|---|
| LeWM | 1.00 | 1.00 | 0.72 | 0.35 | 0.03 | 0.08 |
| H-JEPA stock L1 | 1.00 | 1.00 | 0.97 | 0.35 | 0.04 | 0.13 |
| H-JEPA window3 L1 | 1.00 | 1.00 | 0.99 | 0.35 | 0.04 | 0.16 |
| H-JEPA stock L2 | 1.00 | 1.00 | 0.34 | 0.34 | 0.04 | 0.10 |
| H-JEPA window3 L2 | 1.00 | 1.00 | 0.39 | 0.81 | 0.80 | 0.13 |

Los objetivos de velocidad representan la media sobre un hueco de un token (1 fotograma en L1, 2 en stock L2 y 3 en window3 L2). No se han publicado resultados para las variantes `hjepa_l2_rollout5`, `hjepa_l3` ni `hjepa_l3_noseq`.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño de cada checkpoint individual no se desglosa, solo el total del repositorio (1,6 GB).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: únicamente carga directa en PyTorch (`torch.load` con `weights_only=False`); no se han publicado conversiones a GGUF, ONNX ni integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Descripción | Parámetros | Contexto | Rendimiento publicado | Licencia |
|---|---|---|---|---|---|
| `accel-jepa` (H-JEPA window3 L2) | World model jerárquico para tareas de control | no disponible | 3 fotogramas por paso (9 en L3) | R² `vz` 0,93 y `vx` 0,53 en square | no disponible |
| LeWM (incluido en el repo) | Línea base no jerárquica del mismo autor | no disponible | 1 fotograma | R² `vz` 0,07 en square | no disponible |
| H-JEPA stock L1 / L2 | Variantes del propio repo con MLP de 1 token | no disponible | 1 fotograma | R² `vx` ≈ 0 en square | no disponible |

No se dispone de información sobre modelos comparables externos (por ejemplo, otros world models JEPA como V-JEPA o I-JEPA publicados por terceros) en la información proporcionada.

## Limitaciones y advertencias

- Cobertura muy limitada: solo dos tareas sintéticas (`square` y `approach_ball`), 20 épocas y una única semilla (42); no hay evidencia de generalización.
- Las sondas muestran que las variantes con MLP de un fotograma no extraen información de velocidad en la tarea `square` (R² de `vx`, `vz` y `ω` entre −0,01 y 0,11).
- No se han publicado métricas para las variantes `hjepa_l2_rollout5`, `hjepa_l3` ni `hjepa_l3_noseq`, por lo que su rendimiento es desconocido.
- Los checkpoints H-JEPA se serializan con pickle (`weights_only=False`), lo que exige confiar en el código del repositorio y supone un riesgo de seguridad si se cargan pesos de origen no verificado.
- Licencia no especificada: no está claro si se permite uso comercial o redistribución.
- Sin información sobre número de parámetros, composición del dataset ni proceso de entrenamiento (optimizador, learning rate, arquitectura de red), lo que dificulta auditar el trabajo.
- No es un modelo de lenguaje: no ofrece capacidades multilingües, tool calling ni agentes; se limita a representaciones latentes de tareas de control.
- El repositorio tiene 0 descargas y 0 likes en Hugging Face; el autor no ha indicado si se trata de un release final o de un experimento en curso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahitagnied/accel-jepa
- Paper, blog, repositorio de código o demo: no disponible en la información proporcionada.
