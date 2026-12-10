# dene33/asimov1-forward-jump

## Resumen

Asimov 1 forward jump es una política de control robótico entrenada para ejecutar un salto vertical hacia delante sobre el comando de velocidad de la política de locomoción del robot humanoide Asimov 1. Lo desarrolla el usuario dene33 y se publica bajo licencia BSD-3-Clause. No es un modelo de lenguaje: es una red neuronal de política (policy) que mapea 78 observaciones de estado del robot a 23 objetivos de posición articular, con una frecuencia de control de 50 Hz. Resuelve el problema concreto de añadir una habilidad dinámica (salto) a un robot que ya dispone de una política de marcha, manteniendo exactamente el mismo contrato de despliegue.

El modelo se entrenó en Isaac Lab con PPO a partir de una captura de movimiento humana retargetizada (CMU Graphics Lab, sujeto 13, movimiento 11). Su relevancia radica en que reutiliza la interfaz de la política de locomoción `Menlo/asimov1-locomotion-26-09-24`: cualquier runtime que ejecute esa política puede ejecutar este salto con los mismos ajustes, sin reingeniería. Se distribuye en ONNX y TorchScript, con los ficheros de configuración de entrenamiento (`env.yaml`, `agent.yaml`) y el registro de código (`code_state.yaml`).

El checkpoint publicado es `model_5498.pt`, validado en simulación el 18 de octubre de 2026. No se ha probado en un robot físico. El tamaño del repositorio es de 0.0 GB (prácticamente despreciable), coherente con una red de política de pequeñas dimensiones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de política (policy) para control robótico; arquitectura interna no detallada en la model card |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX (`policy.onnx`) y TorchScript (`policy.pt`) |

Especificaciones de interfaz:

| Parámetro | Valor |
|---|---|
| Entrada | `obs` de forma (1, 78) |
| Salida | `actions` de forma (1, 23) |
| Frecuencia de control | 50 Hz |
| Escalas de acción | 0.08 en ankle rolls; 0.25 en el resto de articulaciones |
| Recorte de ankle rolls | ±0.09 rad |
| Comando de disparo | velocidad frontal de 0.3 m/s (entrenado con 0.25–0.4 m/s) |
| Duración del comando | ~2.2 s (el aterrizaje de referencia ocurre 1.4 s tras el inicio) |

## Arquitectura y entrenamiento

La política se entrenó con PPO en Isaac Lab sobre la tarea `Asimov1-Jump-v0`, partiendo de las recompensas de seguimiento de movimiento de `Asimov1-Tracking-v0` aplicadas sobre la captura `cmu_13_11_forward_jump_froude_nolift.npz`. Las recompensas incluyen simetría izquierda/derecha de las piernas, elevación y aterrizaje simultáneos, ángulos articulares de brazos y cintura, orientación (heading) y suavidad. La política nunca ve la secuencia de referencia: esta solo moldea las recompensas y lo que observa el crítico, de modo que no necesita la referencia para ejecutarse en despliegue.

Durante el entrenamiento se aplican dos restricciones relevantes para el despliegue: los objetivos de tobillo se recortan tal como lo hace el firmware de Asimov 1 (0.35 rad en pitch, 0.1 rad en roll), y la armadura (armature) de las articulaciones se aleatoriza. La observación de 78 dimensiones comprende la velocidad angular de la pelvis multiplicada por 0.25, la dirección de la gravedad, el comando de velocidad (velocidad frontal, lateral y tasa de guiñada), las posiciones articulares relativas a la pose por defecto y las velocidades articulares multiplicadas por 0.1 en el orden de slots de motor, más la acción previa. La salida de 23 objetivos de posición articular se calcula como la pose por defecto más la acción por su escala, con el recorte de ankle rolls indicado.

## Capacidades

- Ejecución de un salto vertical hacia delante bajo comando de velocidad, con despegue de ambos pies en una ventana de 20 ms.
- Mantenimiento de equilibrio estático con comando de velocidad cero (el robot se queda de pie y balanceándose).
- Repetición del salto si el comando se mantiene después del aterrizaje.
- Compatibilidad binaria con el contrato de despliegue de la política de locomoción: mismas entradas de metadatos ONNX, orden de articulaciones, escalas, offsets, clips, ganancias PD y tasa de 50 Hz.
- No incluye locomoción: no camina; debe cederse el control a la política de marcha una vez el robot está de pie.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Demostración de habilidades dinámicas en robótica humanoide: el salto sirve como caso de estudio de cómo una política de control especializada puede añadirse sobre una pila de locomoción existente sin cambiar el runtime, útil en laboratorios que investigan control de cuerpo completo.
- Validación sim2sim en MuJoCo: el flujo recomendado por el autor (`./cyclotron.sh --sim2sim`) permite comprobar la política en un simulador distinto al de entrenamiento antes de tocar hardware, reduciendo el riesgo de pruebas físicas.
- Pruebas sim2real con grúa de suspensión: el autor indica ejecutar `./cyclotron.sh --sim2real` colgando el robot de su gancho de grúa, un procedimiento habitual para validar políticas dinámicas con red de seguridad.
- Investigación en retargeting de movimiento: el pipeline parte de una captura humana de CMU retargetizada a Asimov 1, por lo que sirve de referencia para estudiar cómo se transfieren movimientos humanos a morfologías robóticas.
- Benchmark de robustez ante perturbaciones: la model card reporta caídas en Isaac Sim con empujones (7 de 1.024 robots), lo que permite usar la política como sujeto de pruebas de resistencia a perturbaciones externas.
- Integración en pilas de control con contrato fijo: al compartir los 14 campos del contrato de despliegue con la política de marcha, encaja en sistemas que ya gestionan observaciones, ganancias PD y límites de esfuerzo de Asimov 1.
- Docencia y reproducción de experimentos: los ficheros `env.yaml`, `agent.yaml` y `code_state.yaml` permiten reproducir el entrenamiento con el commit y las versiones de paquetes registrados.

## Benchmarks y rendimiento

Los datos de validación en simulación publicados por el autor son los siguientes:

| Métrica | Resultado |
|---|---|
| Robustez nominal (Isaac Sim, 1.024 robots) | 0 caídas |
| Robustez con randomización de entrenamiento (antes del comando de salto) | 1 caída de 1.024 |
| Robustez con empujones | 7 caídas de 1.024 |
| Elevación de pelvis (MuJoCo) | 12.9 cm |
| Desplazamiento horizontal (MuJoCo) | 40 cm |
| Desfase de despegue entre pies | < 20 ms |
| Rotación durante el salto | ~14 grados a la derecha |
| Aterrizaje | en cuclillas ligeramente más profundas que la referencia |
| Validación en robot físico | no realizada |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0.0 GB y la red es de pequeñas dimensiones (78 entradas, 23 salidas), por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no especificadas por el autor; por el tamaño de la red, cualquier GPU con soporte ONNX Runtime o PyTorch es suficiente.
- GPU consumer: sí, cabe en cualquier GPU consumer moderna; el cuello de botella real es el bucle de control a 50 Hz y la latencia del bus de comunicación con los actuadores, no el cómputo.
- Opciones de despliegue: ONNX Runtime (formato `policy.onnx`) o PyTorch con TorchScript (`policy.pt`); el autor proporciona el script `./cyclotron.sh` con modos `--sim2sim` y `--sim2real`.
- Latencia y throughput: no disponibles de forma explícita; la tasa de control del contrato es de 50 Hz (periodo de 20 ms).

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dene33/asimov1-forward-jump | Política de salto para Asimov 1 | no disponible | no aplica | BSD-3-Clause | Hugging Face (20 descargas) |
| Menlo/asimov1-locomotion-26-09-24 | Política de locomoción para Asimov 1 | no disponible | no aplica | no disponible | Hugging Face |
| Otros modelos de control de humanoides | no disponible | no disponible | no aplica | no disponible | no disponible |

La comparación más directa es con la política de locomoción `Menlo/asimov1-locomotion-26-09-24`, de la que hereda el contrato de despliegue de 14 campos. No se dispone de datos de benchmarks comparables entre ambas en la información proporcionada.

## Limitaciones y advertencias

- No probado en un robot físico: toda la validación es en simulación (Isaac Sim y MuJoCo); el propio autor recomienda pasar por sim2sim y sim2real con grúa antes de cualquier uso real.
- No camina: es una política de salto; debe combinarse con la política de locomoción para desplazamientos.
- Sesgo de rotación: gira unos 14 grados a su derecha durante el salto, lo que puede acumular error de orientación si se encadenan saltos sin corrección.
- Aterrizaje en cuclillas más profundas que la referencia, lo que puede afectar a la transición de vuelta a la política de marcha.
- Robustez limitada ante empujones: 7 caídas de 1.024 robots en Isaac Sim con perturbaciones.
- Dependencia estricta del contrato de despliegue: cualquier cambio en orden de articulaciones, ganancias PD, escalas o límites del firmware puede invalidar la política.
- Sin datos de sesgos lingüísticos ni de alucinación por no ser un modelo de lenguaje; el riesgo análogo es la divergencia entre simulación y realidad física.
- Licencia BSD-3-Clause: permite uso comercial con atribución y sin garantías; conviene revisar los términos exactos antes de integrarla en un producto.
- El modelo depende de una captura de CMU con financiación de NSF EIA-0196217; verificar condiciones de atribución si se redistribuye.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dene33/asimov1-forward-jump
- Política de locomoción de referencia: https://huggingface.co/Menlo/asimov1-locomotion-26-09-24
- Código de entrenamiento y evaluación: https://github.com/Dene33/cyclotron/tree/motion-tracking
- CMU Graphics Lab Motion Capture Database: https://mocap.cs.cmu.edu
