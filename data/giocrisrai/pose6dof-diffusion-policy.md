# giocrisrai/pose6dof-diffusion-policy

## Resumen

`pose6dof-diffusion-policy` es una política de difusión condicional para robótica de bin picking, desarrollada por Giocrisrai Godoy Bonillo y José Miguel Carrasco en el marco de su tesis de máster en la UNIR (2026). El modelo recibe la pose 6-DoF de una pieza y genera una trayectoria de 16 waypoints con formato `[x, y, z, rx, ry, rz, gripper]` que el brazo robótico ejecuta para recoger la pieza y depositarla en una bandeja. En el pipeline completo, la pose proviene de FoundationPose.

La red es una U-Net 1-D condicional entrenada como modelo de difusión sobre demostraciones generadas en el simulador CoppeliaSim. El checkpoint principal, `diffusion_policy_v9_pose_only.pth`, alcanza un 100 % de acierto en agarre y un 92 % en pick-and-place en simulación, tanto con distractores como sin ellos, y no requiere imagen: solo la pose de la pieza. El repositorio incluye además todas las iteraciones intermedias, incluidas las fallidas, lo que lo convierte en un caso documentado de evolución de una política de difusión en robótica.

Es relevante porque muestra un flujo completo y reproducible de pose 6-DoF más planificación de trayectorias con modelos de difusión, con checkpoints, dataset, código, dashboard de resultados y DOI asociados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net 1-D condicional entrenada como modelo de difusión (diffusion policy) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (horizonte de 16 waypoints por trayectoria) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de robótica, sin entrada de texto en el checkpoint principal) |
| Licencia | MIT |
| Formato de pesos | `.pth` (PyTorch, `state_dict` con diccionario `config` y `model_state_dict`) |

## Arquitectura y entrenamiento

El modelo es una U-Net 1-D condicional entrenada como modelo de difusión que predice trayectorias de 16 waypoints con 7 dimensiones por waypoint (posición, orientación y estado del gripper). La condición de entrada es la pose 6-DoF de la pieza objetivo. En las iteraciones con visión se añade un codificador visual (`visual_encoder_iterN.pth`) que procesa imágenes RGB-D, aunque el checkpoint principal (`v9_pose_only`) prescinde de la imagen.

El entrenamiento se realizó sobre demostraciones generadas en CoppeliaSim, con un dataset publicado en `giocrisrai/pose6dof-sim-pick`. La evolución documentada en la model card muestra el efecto del volumen de datos y de las decisiones de diseño: de 230 trayectorias (25 % de agarres plausibles) a 1.700 trayectorias con red más grande (36 %), la adición de condicionamiento RGB-D (78 %), la introducción de varias piezas en escena (sin mejora en evitación de colisiones), la fase de depósito (60 % pick-and-place), un ajuste con RL que degradó el agarre al 28 %, y finalmente las versiones post-tesis con formas y colores aleatorizados (96 % de agarre) y con distractores en imagen (100 % de agarre, 92 % de pick-and-place). El checkpoint `early/diffusion_policy_ultra_fast.pth` está destilado a un único paso de denoising, con 3,9 ms de mediana por trayectoria en un Apple M1.

## Capacidades

- Generación de trayectorias de agarre y depósito en 6-DoF más estado de gripper (16 waypoints, 7 dimensiones por waypoint).
- Planificación condicionada únicamente por la pose 6-DoF de la pieza (checkpoint `v9_pose_only`).
- Variantes con condicionamiento visual RGB-D mediante codificadores visuales específicos por iteración.
- Muestreo de múltiples trayectorias por pose (`n_samples=8` en los resultados reportados) y selección de la más adecuada según proximidad del punto de agarre a la pieza.
- Variante destilada de un solo paso para inferencia rápida (`ultra_fast`).
- Variantes tempranas con selección de pieza a partir de una instrucción de texto mediante CLIP (`early/`).
- No incluye tool calling, razonamiento multi-paso ni capacidades multilingües: es un modelo específico de robótica.

## Casos de uso

- Bin picking en línea de producción simulado: el modelo recibe la pose 6-DoF de cada pieza detectada por FoundationPose y genera la trayectoria de agarre y depósito en bandeja, con un 92 % de éxito medido en simulación sobre 25 picks por condición.
- Validación de pipelines de percepción-acción: al estar entrenado sobre poses de FoundationPose, sirve para evaluar de extremo a extremo la cadena de estimación de pose más planificación en CoppeliaSim antes de trasladarla a un robot real.
- Selección de estrategia de muestreo: el checkpoint `v9_pose_only` permite comparar el efecto de muestrear 8 trayectorias y elegir la mejor frente a ejecutar una sola, útil para estudiar compromisos entre latencia y tasa de éxito.
- Prototipado rápido en hardware de consumo: la variante destilada `ultra_fast` con 3,9 ms de mediana por trayectoria en un M1 permite iterar sobre escenas y parámetros de agarre sin GPU dedicada.
- Investigación en políticas de difusión para robótica: el repositorio conserva todas las iteraciones (incluidas las fallidas) con resultados medidos, lo que lo convierte en un banco de pruebas para estudiar el efecto del volumen de datos, el condicionamiento visual, el RL fine-tuning y la destilación.
- Evaluación de robustez frente a distractores: los checkpoints `v9_clutter` y `v9_pose_only` permiten comparar el rendimiento con y sin piezas distractoras en la escena (92 % frente a 88 % en pick-and-place con distractores para la variante visual).
- Docencia y reproducción de experimentos: el código, el dataset, el dashboard de resultados y el DOI permiten reproducir la tesis completa desde cero con `uv sync` y los checkpoints publicados.

## Benchmarks y rendimiento

Resultados reportados en la model card (todos en simulación CoppeliaSim):

| Checkpoint | Configuración | Agarre | Pick-and-place |
|---|---|---|---|
| `diffusion_policy_v9_pose_only.pth` | Solo pose, con y sin distractores | 100 % | 92 % |
| `diffusion_policy_v7a_phase2.pth` + `visual_encoder_iter5.pth` | Pieza única conocida | no disponible | 84 % |
| `post-thesis/diffusion_policy_v9_clutter.pth` + `visual_encoder_iter9clut.pth` | Con distractores en imagen | 100 % | 92 % (88 % con distractores) |
| `post-thesis/diffusion_policy_v8_randomized.pth` + `visual_encoder_iter8rand.pth` | Formas y colores aleatorios | 96 % | no disponible |
| `early/diffusion_policy_ultra_fast.pth` | Destilado a un paso | no disponible | 3,9 ms mediana por trayectoria en M1 |

Notas de medición: el 92 % se midió sobre 25 picks por condición y el 84 % sobre 50 picks. Las dos cifras no son directamente comparables porque usan configuraciones distintas (la de 92 % incluye bandeja con paredes y una liberación más suave). Las iteraciones 1 a 7 se evaluaron sobre 50 picks con semilla fija.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el tamaño del repositorio es de 0,4 GB, lo que sugiere que el checkpoint cabe holgadamente en memoria de CPU y en cualquier GPU de consumo.
- GPU recomendadas: no disponible; la model card reporta tiempos en un Apple M1 para la variante destilada, lo que indica que el modelo principal puede ejecutarse en CPU.
- Cabe en GPU de consumo: sí, por el tamaño del repositorio y el ejemplo de uso con `device="cpu"`.
- Opciones de despliegue: PyTorch nativo mediante `DiffusionGraspPlanner` del repositorio `pose6dof-transformers-diffusion`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 3,9 ms de mediana por trayectoria en un Apple M1 para la variante `ultra_fast` destilada a un paso; no se reportan cifras para el checkpoint principal de 100 pasos de difusión.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. Como referencia cualitativa, el propio repositorio incluye la evolución interna entre iteraciones (v1 a v9), que puede usarse como línea base de comparación:

| Versión | Cambio principal | Resultado |
|---|---|---|
| v1 | 230 trayectorias simuladas | 25 % agarres plausibles |
| v2 | 1.700 trayectorias, red mayor | 36 % agarres plausibles |
| v3 | Condicionamiento RGB-D | 78 % agarres plausibles |
| v4 | Varias piezas en escena | Colisiones equivalentes al demostrador (54 %) |
| v5 | Añade depósito | 60 % pick-and-place |
| v6 | RL fine-tuning | 28 % pick-and-place (degradado) |
| v7a fase 1 | Currículo, solo agarre | Conduce al 7c (84 %) |
| v8 | Formas y colores aleatorios | 96 % agarre |
| v9 | Distractores en imagen | 100 % agarre, 92 % pick-and-place |
| v9 pose-only | Mismos datos sin imagen | 100 % agarre, 92 % pick-and-place |

## Limitaciones y advertencias

- Todo el entrenamiento y la evaluación se realizaron en simulación, con una única escena y formas simples; el modelo no se ha probado en un robot real.
- La imagen no mejoró el agarre: con el brazo en una postura distinta, la política visual cayó al 72 % de agarre mientras la de solo pose se mantuvo en el 100 %.
- Las demostraciones contienen una única trayectoria correcta por pose, por lo que la política no ofrece estrategias de agarre alternativas.
- Los resultados de 92 % y 84 % no son directamente comparables: usan configuraciones distintas (bandeja con paredes y liberación suave en el primero) y tamaños de muestra distintos (25 frente a 50 picks).
- Cada política visual solo funciona con el codificador visual de su propia iteración; mezclar checkpoints de iteraciones distintas no está soportado.
- El ajuste con RL (v6) degradó el rendimiento; no se recomienda usar ese checkpoint.
- No hay información sobre sesgos, alucinación o comportamiento fuera de la distribución de entrenamiento más allá de lo indicado en la model card.
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución; no se especifican restricciones adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/giocrisrai/pose6dof-diffusion-policy
- Código: https://github.com/Giocrisrai/pose6dof-transformers-diffusion
- Dashboard de resultados: https://giocrisrai.github.io/pose6dof-transformers-diffusion/
- Dataset de entrenamiento: https://huggingface.co/datasets/giocrisrai/pose6dof-sim-pick
- DOI: https://doi.org/10.5281/zenodo.24719056
