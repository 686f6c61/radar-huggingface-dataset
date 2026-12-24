# ErnestBeckham/MMM

## Resumen

MMM es un modelo de espacio de estados (state space model) orientado a la animación de personajes en tiempo real, desarrollado por ErnestBeckham y publicado en Hugging Face bajo licencia MIT. Su función es predecir la siguiente pose de un personaje a partir de una petición de joystick (12 dimensiones) y su propia pose anterior (151 dimensiones), sin recurrir a recuperación (retrieval) de una base de datos en la entrada, a diferencia del enfoque clásico de motion matching.

El modelo emplea un backbone Mamba de 4 capas con dimensión de modelo 256 y estado 16, con un total de 1.833.625 parámetros. Es un checkpoint de Fase 1 (pre-entrenamiento sobre mocap), entrenado durante 60 épocas contra una base de datos construida a partir de LaFAN1 con 962.891 fotogramas (77 clips) a 60 fps (0,0166 s por fotograma). Su relevancia radica en demostrar que un modelo de espacio de estados compacto puede sustituir la búsqueda en base de datos del motion matching tradicional, reduciendo el coste computacional en animación procedural en tiempo real.

El repositorio ocupa 0,1 GB, se distribuye en formato safetensors con metadatos JSON incrustados (arquitectura, configuración y pesos de pérdida calibrados) y no requiere pickle para su carga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MambaBackbone (state space model), 4 capas |
| Parametros totales | 1.833.625 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana: None) |
| Tipos de cuantizacion | no disponible (solo safetensors en precisión de entrenamiento) |
| Idiomas soportados | no disponible (modelo de animación, no de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (metadatos JSON en la cabecera) |

Detalles adicionales de arquitectura: d_model 256, d_state 16, d_conv 4, d_inner 512, head "full", pose_dim 151, joystick_dim 12, input_dim 163, output_dim 153, predict_contacts True.

## Arquitectura y entrenamiento

MMM es un modelo de espacio de estados basado en Mamba con 4 capas, d_model de 256, d_state de 16, d_conv de 4 y d_inner de 512. La entrada combina 12 dimensiones de joystick y 151 de pose previa (163 en total) y la salida es de 153 dimensiones (151 de pose siguiente más contacto). El modelo predice contactos (`predict_contacts: True`). No hay ventana de contexto explícita (`window: None`) ni mecanismo de retrieval en la entrada.

El entrenamiento se realizó durante 60 épocas sobre una base de mocap derivada de LaFAN1 (77 clips, 962.891 fotogramas, 


8.5% y la última 0.2112, con sobreajuste moderado en las últimas épocas. La base de datos no se distribuye con el checkpoint y debe reconstruirse con `scripts/build_databases.py` verificando el fingerprint `9eedcabf407c9605` para garantizar que las poses recuperadas estén en el mismo espacio que las aprendidas.

El autor cita como base técnica la validación cruzada de las matemáticas de rotación contra `quat.py` de GenoViewPython (MIT, Copyright 2024 Daniel Holden) con tolerancia 1e-9, el spring damper de Holden (*Spring-It-On*), la inertialization de Bollo (GDC 2018) y las rotaciones 6D de Zhou et al. (CVPR 2019). Learned Motion Matching (Holden et al., SIGGRAPH 2020) se menciona como trabajo de fondo y baseline, no como arquitectura del modelo.

## Capacidades

- Predicción de pose siguiente para animación de personajes a partir de joystick y pose previa.
- Predicción de contactos (foot contacts) además de la pose.
- Funcionamiento sin retrieval en la entrada: no requiere buscar poses en una base de datos durante la inferencia.
- Inferencia en tiempo real por el tamaño reducido del backbone (1,8 M de parámetros).
- No es un modelo de lenguaje: no genera texto, código, matemáticas ni visión.
- No dispone de tool calling, soporte de agentes ni capacidades multilingües.

## Casos de uso

- Animación procedural en tiempo real de personajes en videojuegos: el modelo genera la pose siguiente a 60 fps a partir del input de joystick, sustituyendo la búsqueda en base de datos del motion matching clásico por una pasada de inferencia de 1,8 M de parámetros.
- Controlador de avatar en aplicaciones interactivas: al predecir contactos, permite ajustar la altura de los pies y evitar deslizamiento en locomoción.
- Prototipado rápido de sistemas de animación basados en aprendizaje: el checkpoint de Fase 1 sirve como base para fine-tuning sobre dominios concretos (carreras, disparos, etc.) antes de aplicar Fase 2.
- Investigación en modelos de espacio de estados aplicados a series temporales de movimiento: comparar Mamba frente a transformers o a Learned Motion Matching como baseline.
- Integración en pipelines de generación de movimiento con ventana de estilo: el modelo consume 163 dimensiones (joystick + pose) y produce 153, lo que encaja en sistemas de control por recompensa o estilo añadidos externamente.
- Evaluación de reproducción de mocap: usar la base LaFAN1 reconstruida con el fingerprint indicado para reproducir las métricas de validación (loss 0.1990 en época 50) y comprobar la fidelidad del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo informa de las pérdidas de entrenamiento y validación:

| Epoca | Train loss | Validacion loss |
|---|---|---|
| 1 (primera) | 1.9577 | 1.1816 |
| 50 (mejor) | 0.1749 | 0.1990 |
| 60 (ultima) | 0.1706 | 0.2112 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 1,8 M de parámetros y safetensors sin cuantizar, la huella de pesos es de pocos MB, por lo que cabe holgadamente en cualquier GPU consumer y probablemente en CPU.
- GPU recomendadas: no disponible en la información; el tamaño del modelo permite RTX 4090, RTX 3060 o inferiores, así como A100/H100 sin aprovechamiento relevante.
- Cabe en GPU consumer: sí, por el reducido número de parámetros (1.833.625).
- Opciones de despliegue: no disponible; el checkpoint usa la librería `mmm` y formato safetensors, sin referencias a vLLM, llama.cpp, Ollama ni TGI (ninguna de ellas aplica a este tipo de modelo).
- Latencia y throughput estimados: no disponible. El autor indica que el modelo es para animación en tiempo real, pero no publica cifras de latencia ni fps.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MMM (este) | 1.833.625 | no disponible | Mamba SSM, sin retrieval | MIT | Hugging Face (0 descargas, 0 likes) |
| Learned Motion Matching (Holden et al., SIGGRAPH 2020) | no disponible | no disponible | Baseline de referencia citado por el autor | no disponible (paper) | Paper SIGGRAPH 2020 |
| Motion matching clásico (búsqueda en BD) | n/a | n/a | Retrieval sobre base de mocap | n/a | Estándar de la industria |

No se dispone de datos de rendimiento comparativos en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint de Fase 1 (pre-entrenamiento sobre mocap); no se ha validado en Fase 2 ni sobre tareas específicas.
- La base de datos de mocap no se distribuye. Sin reconstruirla con `scripts/build_databases.py` y verificar el fingerprint `9eedcabf407c9605`, las poses recuperadas estarán en un espacio distinto al aprendido y los resultados serán incorrectos.
- No es un modelo de lenguaje ni multimodal: no aplica MMLU, HumanEval ni similares.
- Sobreajuste moderado: la pérdida de validación empeora de 0.1990 en época 50 a 0.2112 en época 60.
- Riesgo de alucinación no aplicable en el sentido habitual, pero sí riesgo de poses no físicamente plausibles si la entrada de joystick está fuera de la distribución de entrenamiento.
- Cero descargas y cero likes en el momento de la ficha; sin comunidad que valide los resultados reproducción del readme.
- Licencia MIT permisiva para uso comercial, pero la atribución a los trabajos citados (Holden, Bollo, Zhou) debe mantenerse según `NOTICE.md`.
- Repositorio de solo 0,1 GB; verificar que contiene los pesos y scripts necesarios antes de usar en producción.

## Enlaces

- Hugging Face: https://huggingface.co/ErnestBeckham/MMM
- Referencia técnica citada: GenoViewPython `quat.py` (Daniel Holden, MIT, 2024)
- Referencia: Holden, *Spring-It-On* (spring damper)
- Referencia: Bollo, GDC 2018 (inertialization)
- Referencia: Zhou et al., CVPR 2019 (rotaciones 6D)
- Referencia: Holden et al., SIGGRAPH 2020, Learned Motion Matching (baseline)
- Base de datos origen: LaFAN1
- No se han proporcionado enlaces a paper, blog, repo del autor ni demos en la información disponible.
