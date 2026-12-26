# Dexverse-CSI/DexVerse_single_XL-VLA_smolvla_held-out

## Resumen

DexVerse_single_XL-VLA_smolvla_held-out es un checkpoint de política para manipulación robótica diestra (single arm) desarrollado por Dexverse-CSI, construido sobre la arquitectura SmolVLA de Lerobot y asociado al conjunto de datos y benchmark DexVerse. El modelo se ha entrenado en 54 celdas compuestas por tarea y tipo de mano (task, hand), y se publica como checkpoint de evaluación sobre seis celdas dejadas fuera del entrenamiento (held-out), lo que permite medir generalización composicional entre tareas y morfologías de mano.

El interés del checkpoint reside en su planteamiento cross-embodiment: la misma política debe ejecutar tareas de manipulación con manos robóticas distintas (shadow, allegro, leap, sharpa, wuji, inspire), cada una con su propia cinemática y espacio de acciones. El modelo se distribuye como política entrenada de LeRobot (`pretrained_model`), con 450 millones de parámetros según los metadatos del Hub y un tamaño de repositorio de 0,9 GB.

El repositorio incluye el espacio de acciones de la mano (`DexVerse_XL-VLA_space_single_right_held-out`) y métricas por celda en `eval/metrics.json`, lo que facilita reproducir la evaluación. La licencia y los idiomas soportados no están declarados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (vision-language-action), política robótica basada en VLM; detalles internos no disponibles |
| Parametros totales | 450.067.785 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoint LeRobot `pretrained_model`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura SmolVLA en su variante XL-VLA, es decir, una política de tipo vision-language-action que consume observaciones visuales y una instrucción de tarea para producir acciones de control de una mano robótica diestra. No se han publicado en la información disponible detalles sobre dimensiones internas, mecanismo de atención, número de capas ni tipo de tokenización de acciones.

El entrenamiento cubre 54 celdas de la combinación (tarea, mano), con manos como FunctionalHammerStrike:shadow, Lotus, entre otras. Las celdas retenidas para evaluación son seis: FunctionalHammerStrike:shadow, FunctionalPourCan:allegro, GraspPot:leap, LiftLid:sharpa, OpenMicrowave:wuji y PickCube:inspire. La evaluación se realiza con 50 episodios por celda y nuevas configuraciones iniciales (new start layouts). No hay información disponible sobre volumen de datos en tokens, composición del dataset, ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Ejecución de políticas de manipulación robótica diestra de un solo brazo a partir de observaciones visuales y una instrucción de tarea.
- Generalización composicional entre tareas y morfologías de mano: el checkpoint evalúa celdas no vistas con manos como shadow, allegro, leap, sharpa, wuji e inspire.
- Soporte cross-embodiment: adaptación a distintas manos robóticas mediante un espacio de acciones compartido (ver el espacio de acciones publicado por el autor).
- Representación de políticas para tareas concretas: martilleo funcional, vertido de líquidos con lata, agarre de olla, apertura de tapa de frasco, apertura de microondas y pick-and-place de cubo.
- Integración con el ecosistema LeRobot para carga, despliegue y evaluación del checkpoint.
- Generación de texto, razonamiento general, código, matemáticas, tool calling, agentes y capacidades multilingües: no disponible para este checkpoint de robótica.

## Casos de uso

- Evaluación de generalización composicional: el checkpoint sirve para medir la tasa de éxito en las seis celdas held-out con 50 episodios por celda y nuevas configuraciones iniciales, comparando frente a las 54 celdas de entrenamiento (67,3 % de éxito).
- Investigación en cross-embodiment: permite estudiar cómo una misma política se adapta a manos con cinemáticas distintas (shadow, allegro, leap, sharpa, wuji, inspire) dentro de un espacio de acciones común.
- Transferencia de tareas de manipulación fina: sirve como base de referencia para experimentos de manipulación diestra en tareas de precisión como vertido (FunctionalPourCan) o apertura de microondas (OpenMicrowave).
- Punto de partida para ajuste fino en laboratorio: investigadores con menos de 100 episodios por tarea pueden partir de un checkpoint de 450 M de parámetros y 0,9 GB de peso, viable en GPUs de gama alta para servidor y de consumo con cuantización de precisión reducida no verificada.
- Benchmark reproducible de políticas robóticas: la presencia de settings.json, CONVENTION.md y eval/metrics.json permite integrar el modelo en pipelines de comparación con otras políticas SmolVLA o VLA.
- Docencia y prototipado enrobótica: el tamaño moderado del checkpoint facilita demostraciones en entornos con una sola GPU sobre simuladores o bancos de pruebas con cámaras fijas.

## Benchmarks y rendimiento

| Celdas | Episodios | Éxitos | Tasa de éxito |
|---|---|---|---|
| Held-out (6) | 300 | 96 | 32,0 % |
| Entrenamiento (54) | 2700 | 1816 | 67,3 % |

50 episodios por celda, con nuevas configuraciones iniciales (new start layouts). No se proporcionan desgloses por tarea o por mano en la información pública del repositorio. Otros benchmarks habituales (MMLU, HumanEval, GSM8K) no son aplicables ni están disponibles.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 450 M de parámetros, la inferencia en fp32 ronda 1,8 GB de pesos y en fp16/bf16 cerca de 0,9 GB, a lo que hay que sumar el coste de las observaciones visuales y el estado del robot.
- GPU recomendadas: no publicadas; el tamaño permite ejecución en GPUs de consumo modernas (RTX 4090, RTX 3090, RTX 4080) y en GPUs de servidor (A100, H100, L40S) con margen amplio.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con 8 GB o más, aunque no hay validación oficial en la información disponible.
- Opciones de despliegue: LeRobot (carga como `pretrained_model`); otras opciones (vLLM, llama.cpp, Ollama, TGI) no están documentadas para este checkpoint al ser una política robótica y no un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DexVerse_single_XL-VLA_smolvla_held-out | 450.067.785 | no disponible | 32,0 % en held-out; 67,3 % en entrenamiento | no disponible | Hugging Face (32 descargas) |
| SmolVLA base (referencia de arquitectura) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Otras políticas VLA (OpenVLA, π0, etc.) | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay datos comparativos en la información proporcionada.

## Limitaciones y advertencias

- Licencia no declarada: no se puede determinar si el uso comercial está permitido.
- Rendimiento en generalización limitado: la tasa de éxito en las celdas held-out es del 32,0 %, muy inferior al 67,3 % en celdas entrenadas, lo que indica una brecha significativa de generalización composicional.
- Diseñado para una sola mano (single arm): no es un modelo generalista para bimanual ni para control de cuerpo completo.
- Tareas y morfologías acotadas: solo se han evaluado seis celdas held-out y las 54 celdas de entrenamiento; no hay evidencia de comportamiento fuera de ese conjunto.
- Riesgo de sobreajuste a las nuevas configuraciones iniciales (new start layouts) y a los sensores y convenciones del benchmark DexVerse.
- Idiomas soportados: no disponible; no se debe asumir soporte multilingüe en instrucciones.
- Sesgos: no se documentan sesgos de comportamiento ni fallos sistemáticos.
- Recomendación de verificación: antes de desplegar en producción, revisar `CONVENTION.md`, `settings.json` y `eval/metrics.json` para conocer las convenciones de control y las tasas de éxito por celda.

## Enlaces

- Hugging Face: https://huggingface.co/Dexverse-CSI/DexVerse_single_XL-VLA_smolvla_held-out
- Espacio de acciones: https://huggingface.co/Dexverse-CSI/DexVerse_XL-VLA_space_single_right_held-out
- Paper, blog, repositorio y demos: no disponibles en la información proporcionada.
