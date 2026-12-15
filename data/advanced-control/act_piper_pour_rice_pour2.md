# advanced-control/act_piper_pour_rice_pour2

## Resumen

`advanced-control/act_piper_pour_rice_pour2` es una política de imitación robótica entrenada con el método Action Chunking with Transformers (ACT), publicado en el paper arXiv 2304.13705. La desarrolla el usuario `advanced-control` y se distribuye a través de LeRobot, la librería de Hugging Face para aprendizaje automático en robótica del mundo real. El modelo resuelve una tarea muy concreta: controlar un robot tipo Piper para verter arroz, prediciendo trozos cortos de acciones (action chunks) a partir de observaciones visuales y del estado articular.

No es un modelo de lenguaje: es una política visuomotora de ~51,7 millones de parámetros que consume tres cámaras RGB (mano, pecho y vista superior) a 360x640 y un vector de estado de 7 dimensiones, y produce un vector de acción de 7 dimensiones. Su relevancia es práctica: demuestra el flujo completo de LeRobot (grabación de datos teleoperados, entrenamiento y despliegue en robot real) para una tarea de manipulación concreta, con licencia Apache 2.0 y pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.670.663 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (política robótica; ventana de observación por paso, sin contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo no lingüístico) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que predice secuencias cortas de acciones en lugar de pasos individuales, lo que reduce el error de acumulación y mejora la estabilidad en tareas de manipulación. La política combina un backbone visual (procesa tres cámaras: `camera_hand`, `camera_chest` y `camera_top`, cada una de 3x360x640) con un transformer que fusiona las observaciones visuales y el estado articular `(7,)` para emitir un chunk de acciones `(7,)`.

El entrenamiento se realizó con LeRobot 0.6.1 sobre el dataset `advanced-control/piper_pour_rice_pour2`: 96 episodios, 96.124 frames a 15 FPS, tarea etiquetada como "task". Configuración: 100.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-05 y semilla 1000. No se indica en la información disponible si hubo aumentos de datos, regularización específica ni refuerzo por retroalimentación humana.

## Capacidades

- Generación de acciones robóticas en chunks a partir de observaciones multimodales (tres vistas RGB + estado articular).
- Control visuomotor para manipulación: la tarea entrenada es verter arroz con un robot Piper.
- Entrada multimodal: tres cámaras sincronizadas (`camera_hand`, `camera_chest`, `camera_top`) más `observation.state` de 7 dimensiones.
- Salida de acción continua de 7 dimensiones (típicamente posición articular o efector final, según la configuración del robot).
- Integración nativa con el ecosistema LeRobot para despliegue (`lerobot-rollout`) y reentrenamiento (`lerobot-train`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades lingüísticas: es una política de control, no un modelo generativo de texto.

## Casos de uso

- Automatización de tareas de vertido en laboratorio: la política está entrenada específicamente para verter arroz con el robot Piper; puede desplegarse en la celda de trabajo para reproducir la tarea con las mismas condiciones de cámara y robot.
- Punto de partida para fine-tuning en tareas similares: al estar en formato LeRobot, se puede reentrenar con un dataset propio de vertido de otros materiales granulares cambiando solo el `--dataset.repo_id`.
- Validación de pipelines de imitación: sirve como referencia reproducible (configuración, semilla y versión de LeRobot documentadas) para comprobar que el flujo de entrenamiento y despliegue funciona antes de escalar a tareas más complejas.
- Investigación en action chunking: permite estudiar el efecto del tamaño de chunk y de la fusión de múltiples vistas en el éxito de la tarea, comparando con políticas entrenadas desde cero.
- Demostraciones de robótica en entornos educativos: el modelo y su dataset asociado (96 episodios, 96.124 frames) son un ejemplo completo y de tamaño manejable para enseñar el ciclo teleoperación-datos-entrenamiento-despliegue.
- Benchmark interno de hardware: con ~51,7 M de parámetros y pesos en safetensors de 0,2 GB, es adecuado para medir latencia de inferencia en GPU consumer y en dispositivos embebidos antes de invertir en modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que aún no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 M de parámetros en safetensors (0,2 GB de repo) la huella de pesos es inferior a 1 GB en fp32, por lo que la VRAM vendrá dominada por las tres imágenes de entrada (3x3x360x640) y las activaciones del transformer.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con al menos ~2-4 GB de VRAM libre debería ser suficiente, pero no hay datos publicados que lo confirmen.
- Cabe en GPU consumer: previsiblemente sí (gama RTX 30/40 y superiores), aunque no hay mediciones publicadas.
- Opciones de despliegue: LeRobot (`lerobot-rollout --strategy.type=base --policy.path=advanced-control/act_piper_pour_rice_pour2`), con integración en el resto de herramientas de LeRobot. No se documentan exportaciones a ONNX, TensorRT ni otros runtimes.
- Latencia y throughput estimados: no disponible. El dataset se grabó a 15 FPS, pero no se especifica la frecuencia de control en despliegue.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / observacion | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| advanced-control/act_piper_pour_rice_pour2 | 51,7 M | 3 camaras 360x640 + estado (7,) | Vertido de arroz con robot Piper | apache-2.0 | Hugging Face (LeRobot) |
| ACT original (paper 2304.13705) | no disponible | no disponible | Manipulacion general (referencia metodologica) | no disponible | Paper |
| Otras politicas LeRobot (p. ej. diffusion policy, pi0) | no disponible | no disponible | Manipulacion general | no disponible | Hugging Face (LeRobot) |

No se dispone de datos comparativos de rendimiento entre esta política y alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. Al ser una política entrenada con 96 episodios de una única tarea, es esperable una fuerte dependencia de las condiciones de entrenamiento (posiciones de objetos, iluminación, cámara y robot concretos), aunque no hay evaluación publicada que lo cuantifique.
- Riesgo de alucinación: no aplica en el sentido lingüístico; el riesgo equivalente es la generalización fuera de distribución, que puede producir acciones erróneas o inseguras.
- Limitaciones de contexto o idioma: no aplica (modelo no lingüístico). La ventana de observación es por paso y depende de las tres cámaras entrenadas; cambiar nombres o resoluciones de cámara invalida la política.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación, con obligación de incluir aviso de licencia y atribución; se recomienda citar también LeRobot y el paper de ACT.
- Caveats para producción: no hay resultados de evaluación en robot real publicados; la tarea está etiquetada genéricamente como "task"; el modelo depende de la versión 0.6.1 de LeRobot y de la configuración exacta de hardware; no se documentan medidas de seguridad para el robot.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/advanced-control/act_piper_pour_rice_pour2
- Dataset de entrenamiento: https://huggingface.co/datasets/advanced-control/piper_pour_rice_pour2
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=advanced-control/piper_pour_rice_pour2
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Chuleta de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
