# learner1119/gr00t-n1.7-posco-r2s-v6-mp-isaacdr-square-joint27-50k

## Resumen

`gr00t-n1.7-posco-r2s-v6-mp-isaacdr-square-joint27-50k` es un checkpoint de política robótica de una sola tarea publicado por el usuario `learner1119` en Hugging Face. Se trata de un modelo derivado de la familia GR00T N1.7 (políticas de visión-lenguaje-acción para manipulación robótica) especializado en una tarea concreta: colocar con el brazo y la mano derechos un saggar cuadrado (un tipo de bandeja refractaria usada en siderurgia) sobre la bandeja derecha. El identificador del repositorio indica que se entrenó con 50.000 pasos sobre datos sintéticos generados en Isaac Lab con domain randomization, partiendo de layouts reales y estados iniciales reales.

El modelo no es un modelo de lenguaje: es una política de control motor que consume observaciones (cámaras de cabeza y muñeca) y estado articular, y emite acciones articulares de 27 dimensiones (de ahí el sufijo `joint27`). Se enmarca en el paradigma real2sim2real: los episodios se planifican por movimiento en un modelo MuJoCo de real2sim y luego se re-renderizan en Isaac Lab con aleatorización de dominio para robustecer la política antes de transferirla al robot real.

La relevancia es doble. Por un lado, ilustra un flujo de trabajo reproducible de entrenamiento de políticas robóticas con datos sintéticos y checkpoints periódicos. Por otro, el repositorio es de carácter experimental: cero descargas, cero likes, licencia no declarada y una model card mínima con placeholders sin rellenar (`{space}`, `{model}`, `{seed}`), lo que limita seriamente su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | política robótica derivada de GR00T N1.7 (detalles internos no disponibles en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (no aplica a una política de control) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 12,6 GB |
| Espacio de estado/acción | 27 dimensiones articulares (`joint27`) |
| Entradas | cámaras de cabeza y muñeca activa (render Isaac DR) |
| Pasos de entrenamiento | 50.000 (checkpoint cada 10.000) |
| Hardware de entrenamiento | una NVIDIA B200 |
| Fecha de creación | 2026-12-13 |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna más allá de identificarla como un checkpoint de GR00T N1.7. Por el nombre y el flujo de datos se trata de una política de imitación visomotora que mapea observaciones (imágenes de dos cámaras más estado) a acciones articulares de 27 dimensiones. El sufijo `joint27` confirma que el espacio de acción es articular conjunto, no cartesiano ni de efector final.

El entrenamiento se realizó sobre el dataset `posco_square_round_tray_mp_real2sim_isaac_dr_v6`, compuesto por episodios planificados por movimiento en un modelo MuJoCo de real2sim, generados a partir de layouts reales y estados iniciales reales (fichero `layout_real_v6.json`, sha256 `961b7a1b...`). Cada mano se planificó con su propio brazo. Posteriormente, las imágenes se re-renderizaron en Isaac Lab con domain randomization, manteniendo estados y acciones idénticos a los datos MuJoCo v6. Se incluyen además los episodios cuadrados de los layouts de entrenamiento compartidos (`meta/episodes.jsonl real_episode`). Se reservaron 10 layouts reales por tarea como conjunto de evaluación. El entrenamiento constó de 50.000 pasos con checkpoints cada 10.000, ejecutado en una única NVIDIA B200. No se documenta si hubo RLHF, DPO ni ninguna fase de ajuste por refuerzo.

## Capacidades

- Manipulación robótica de una sola tarea: coger un saggar cuadrado con la mano derecha y colocarlo sobre la bandeja derecha.
- Control articular de 27 dimensiones con el brazo y la mano derechos.
- Percepción visual multimodal a partir de dos cámaras (cabeza y muñeca activa).
- Generalización limitada a variaciones de layout, iluminación y apariencia gracias al domain randomization de Isaac Lab.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de los modelos de lenguaje.
- No tiene capacidades multilingües ni modo de pensamiento (thinking mode).
- No se documentan capacidades de visión general, audio ni generación de texto.

## Casos de uso

- Automatización de una celda de manipulación en siderurgia: el modelo ejecuta el ciclo de recogida y colocación del saggar cuadrado sobre la bandeja derecha, sustituyendo la programación manual de trayectorias por una política aprendida.
- Investigación en real2sim2real: sirve como referencia de un pipeline completo (planificación en MuJoCo, re-renderizado en Isaac Lab con DR, entrenamiento de política y despliegue en robot real) para replicar el método en otras tareas.
- Evaluación de robustez ante domain randomization: al haberse entrenado con imágenes re-renderizadas y estados idénticos, permite medir la brecha sim2real con 10 layouts reales reservados.
- Baseline para comparativas de políticas: útil como punto de partida para comparar arquitecturas de imitación en una tarea de pick-and-place con contacto mano-objeto.
- Pruebas de infraestructura de entrenamiento: el patrón de checkpoints cada 10.000 pasos y el tamaño de 12,6 GB permiten validar pipelines de carga, versionado y evaluación de políticas.
- Docencia y demostraciones: ejemplo concreto de política de una sola tarea con espacio de acción articular de 27 dimensiones para explicar imitación visomotora y planificación por movimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito, métricas de error articular ni comparaciones cuantitativas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el repositorio pesa 12,6 GB en safetensors, por lo que se requiere al menos esa cantidad de memoria para cargar los pesos en precisión nativa, y menos si se convierte a FP16/BF16.
- GPU recomendadas: no disponibles. El entrenamiento se realizó en una NVIDIA B200, pero no se documentan requisitos de inferencia.
- Compatibilidad con GPU de consumo: no confirmada; dado el tamaño del repositorio, una GPU con 16-24 GB de VRAM podría ser suficiente en precisión reducida, pero no hay datos que lo verifiquen.
- Opciones de despliegue: no documentadas. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje, no aplicables directamente a políticas robóticas). El despliegue requeriría el stack de GR00T N1.7 e Isaac/MuJoCo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La model card no identifica modelos comparables ni se dispone de información sobre otras políticas de la misma tarea o del mismo autor para establecer una comparación rigurosa.

## Limitaciones y advertencias

- Model card incompleta: los campos `{space}`, `{model}` y `{seed}` aparecen como placeholders sin rellenar, lo que impide reproducir el entrenamiento.
- Licencia no declarada: no se puede asumir uso comercial; cualquier despliegue en producción requiere contacto con el autor.
- Cero descargas y cero likes: no hay evidencia de validación por parte de la comunidad.
- Especialización extrema: la política solo ejecuta una tarea (saggar cuadrado sobre bandeja derecha) y no generaliza a otras tareas ni objetos.
- Riesgo de sobreajuste al dominio sintético: aunque se aplicó domain randomization, la brecha sim2real no está cuantificada en la model card.
- Sin métricas de éxito ni de seguridad: no hay datos sobre tasas de fallo, colisiones ni comportamiento ante perturbaciones.
- Sin información sobre sesgos: al no ser un modelo de lenguaje, los sesgos relevantes serían de tipo físico (preferencias de trayectoria, asimetrías por brazo) y no se documentan.
- Riesgo de alucinación no aplicable en el sentido lingüístico, pero sí de acciones erróneas no acotadas: no se especifican límites de par, velocidad ni paradas de seguridad.
- Idiomas no aplicables; la model card está en inglés y no se declaran otros idiomas.
- Fecha de creación futura (2026-12-13) en los metadatos, lo que puede indicar un error de registro o un repositorio de prueba.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-r2s-v6-mp-isaacdr-square-joint27-50k
- No se han encontrado en la información proporcionada enlaces adicionales a papers, blogs, repositorios de código ni demos.
