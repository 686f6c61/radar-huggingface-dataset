# DavidSeyserHF/ripple-1-platonic

## Resumen

Ripple-1-Platonic es un modelo de vision-lenguaje-accion (VLA) para robótica desarrollado por DavidSeyserHF. Se construye sobre el modelo base `ripple-1` (checkpoint `v2-step-12000`) y aplica un alineamiento de representación platónica post-hoc mediante una única descomposición SVD de Procrustes semi-ortogonal, sin ningún paso de gradiente. El objetivo es inyectar en el espacio latente del VLA los tokens espaciales de un codificador visual congelado `facebook/dinov2-base`, orientado a geometría 3D, para complementar la señal del codificador SigLIP-2 que ya utiliza el modelo base.

El modelo pertenece a la familia de transformadores con bucles (looped transformer) y emplea flow matching para la generación de trayectorias de acción. Los metadatos del Hub declaran 1.434.652.673 parámetros en pesos, mientras que el título de la model card indica 2.6B, una discrepancia que conviene verificar antes de desplegar. El repositorio ocupa 3,2 GB y la licencia es Apache 2.0.

Su relevancia radica en que demuestra que es posible fusionar representaciones visuales de un modelo fundacional externo en un VLA ya entrenado sin reentrenamiento, con un coste de cómputo prácticamente nulo, y medir el efecto sobre el error de predicción de acciones en el benchmark LIBERO.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA con looped transformer y flow matching para acciones; fusión de codificadores visuales SigLIP-2 y DINOv2-base |
| Parametros totales | 1.434.652.673 según metadatos del Hub; la model card indica 2.6B (dato no coincidente) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, con código personalizado (`custom_code`) y artefacto adicional `platonic_rotation.pt` |

## Arquitectura y entrenamiento

El modelo base `ripple-1` es un VLA construido sobre un transformador con bucles que procesa observaciones visuales y produce trozos de acción (action chunks) mediante flow matching. La variante Platonic no modifica los pesos del VLA: parte del checkpoint `v2-step-12000` congelado y calcula una matriz de rotación `Q*` mediante una SVD de Procrustes semi-ortogonal de forma cerrada (`Q* = U V^T`, con `Q*^T Q* = I`). Esta rotación alinea los tokens espaciales de `facebook/dinov2-base`, también congelado, con el espacio latente del VLA, siguiendo el planteamiento de Balestriero y LeCun (arXiv:2610.39302).

El resultado se materializa en el fichero `platonic_rotation.pt`. En inferencia, las representaciones de DINOv2 rotadas se fusionan con las de SigLIP-2 mediante un peso `alpha`; el autor recomienda `best_alpha = 0.15`. No se realizó ningún paso de entrenamiento ni ajuste fino: todo el proceso es post-hoc y determinista. La alineación de coseno en tokens visuales retenidos entre DINOv2 tras `Q*` y SigLIP-2 es de 0,7364.

## Capacidades

- Predicción de acciones robóticas en forma de action chunks a partir de observaciones visuales, orientada a manipulación en entornos tipo LIBERO.
- Fusión de dos representaciones visuales complementarias: SigLIP-2 (semántica) y DINOv2-base (geometría 3D y estructura espacial).
- Control del grado de fusión mediante el parámetro `alpha` en tiempo de inferencia, sin reentrenar.
- Integración con el ecosistema del modelo base `ripple-1`, incluyendo su código personalizado.
- No se documentan capacidades de tool calling, agentes multi-paso, multilingüismo ni modo de razonamiento explícito.

## Casos de uso

- Manipulación robótica en simulación: usar el modelo para predecir trayectorias de acción en tareas de LIBERO, aprovechando la fusión con DINOv2 para tareas que requieren comprensión geométrica fina.
- Investigación en alineamiento de representaciones: servir como referencia reproducible de alineamiento platónico post-hoc sobre un VLA, comparando el efecto de distintos valores de `alpha` sobre el error de acción.
- Evaluación de codificadores visuales en robótica: permite medir, sin reentrenar, si un codificador alternativo (DINOv2) aporta señal útil frente a SigLIP-2 en la predicción de acciones.
- Prototipado de políticas visuales: al ser un VLA con flow matching, puede integrarse en pipelines de simulación para generar políticas iniciales antes de un ajuste fino específico de tarea.
- Estudio de robustez geométrica: el sesgo hacia geometría 3D de DINOv2 puede explorarse en escenarios con oclusiones o cambios de punto de vista, ajustando `alpha` según la tarea.
- Docencia y divulgación: ejemplo compacto (3,2 GB de repositorio) de cómo aplicar una rotación de Procrustes cerrada a un modelo fundacional congelado.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 60 chunks de acción retenidos de LIBERO, variando el peso de fusión `alpha` (0,0 = solo SigLIP-2; 1,0 = 100% DINOv2 tras `Q*`):

| Fusion alpha | Action L1 | Action MSE |
|---|---|---|
| 0,0 | 0,1097 | 0,0637 |
| 0,15 | 0,1108 | 0,0677 |
| 0,3 | 0,1146 | 0,0742 |
| 0,5 | 0,1419 | 0,1083 |
| 1,0 | 0,1990 | 0,1790 |

Dato adicional: alineación de coseno en tokens visuales retenidos (DINOv2 tras `Q*` frente a SigLIP-2) de 0,7364. No se han publicado comparativas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 1.434.652.673 parámetros en safetensors, en FP16 serían necesarios aproximadamente 2,9 GB solo para pesos, más el codificador DINOv2-base y el de SigLIP-2, además de las activaciones.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: previsiblemente sí en GPUs con suficiente VRAM para pesos más codificadores visuales, aunque no se documenta una cifra oficial.
- Opciones de despliegue: no se documentan; el modelo requiere `custom_code` y el artefacto `platonic_rotation.pt`, por lo que vLLM, llama.cpp u Ollama no están confirmados como soportados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ripple-1-Platonic | 1.434.652.673 (metadatos) / 2.6B (model card) | no disponible | VLA con looped transformer, flow matching y fusión SigLIP-2 + DINOv2 | apache-2.0 | Hugging Face |
| ripple-1 (base) | no disponible | no disponible | VLA con looped transformer y flow matching, solo SigLIP-2 | no disponible | Hugging Face |
| Otros VLA comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos alternativos en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- El alineamiento platónico no mejora el error de acción en el punto recomendado: con `alpha = 0,15` el L1 (0,1108) y el MSE (0,0677) son ligeramente peores que con `alpha = 0,0` (0,1097 y 0,0637). La fusión con DINOv2 degrada la métrica en la evaluación publicada.
- Discrepancia entre el número de parámetros de los metadatos (1.434.652.673) y el título de la model card (2.6B); conviene verificar antes de dimensionar el despliegue.
- El modelo depende de `custom_code` y de un artefacto adicional (`platonic_rotation.pt`), lo que complica la portabilidad a frameworks de inferencia estándar.
- Entrenado y evaluado en LIBERO; no hay evidencia de generalización a otros entornos o robots.
- No se documentan sesgos, comportamiento multilingüe ni riesgos de alucinación textual, ya que el modelo es de acción robótica y no de generación de lenguaje.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base `ripple-1` y los codificadores DINOv2 y SigLIP-2 pueden tener sus propias condiciones que deben revisarse por separado.
- Cero descargas y cero likes en el Hub en el momento de la consulta: no hay validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DavidSeyserHF/ripple-1-platonic
- Modelo base: https://huggingface.co/DavidSeyserHF/ripple-1
- Paper de representación platónica (Balestriero y LeCun): https://arxiv.org/abs/2610.39302
- Codificador visual DINOv2: https://huggingface.co/facebook/dinov2-base
