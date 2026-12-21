# cagataydev/microduck-054-mood-ring

## Resumen

Microduck 054 Mood Ring es una política de control entrenada mediante aprendizaje por refuerzo (PPO) para un robot simulado tipo pato, desarrollada por el usuario cagataydev dentro de la colección "microduck" de 100 políticas experimentales. El modelo no es un modelo de lenguaje: es un actor neuronal exportado a ONNX que, junto con un host de simulación, ejecuta rutinas de expresión física (rebote oscilante, mirada lateral asimétrica y cabeceo lento) en un entorno simulado con mjlab.

La política recibe del llamador nombres de expresión y una intensidad, y genera correcciones motoras acotadas sobre una red base congelada (VelStand) que aporta los objetivos articulares originales. El entrenamiento se realizó con PPO en 1.024 mundos paralelos, 128 actualizaciones y un rollout de 32 pasos (semilla 317009). El resultado es un controlador de 10 segundos de rutina, solo para simulación, que no infiere estados de ánimo reales.

Es relevante como ejemplo reproducible de entrenamiento de controladores robóticos con RL y exportación a ONNX, con una evaluación rigurosa basada en firmas cinemáticas medidas (guiñada, cabeceo, alabeo y orientación del tronco) en lugar de métricas de lenguaje. Su alcance es experimental y de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de correcciones motoras acotadas sobre una red base congelada (VelStand); entrenada con PPO en mjlab; exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; control a 50 Hz con comandos temporizados por el host) |
| Tipos de cuantizacion | no disponible (exportación ONNX; no se documentan cuantizaciones) |
| Idiomas soportados | en (etiquetas de expresión en inglés) |
| Licencia | no disponible |
| Formato de pesos | ONNX (requiere host acompañante para ejecutar la rutina) |

## Arquitectura y entrenamiento

La política es un actor neuronal pequeño que produce correcciones motoras acotadas sobre los objetivos articulares de una red VelStand congelada. El host de simulación aporta la temporización e intención de cada comando (nombre de expresión e intensidad) y expira cada señal. El entrenamiento emplea PPO con recompensas basadas en cabeceo (pitch), guiñada (yaw), alabeo (roll) y orientación del tronco, en 1.024 mundos paralelos, 128 actualizaciones de PPO, rollout de 32 y semilla 317009. Un run separado de arranque con 64 mundos validó la tarea y la exportación ONNX, con cuatro checkpoints compitiendo en doce casos.

La evaluación se define por firmas cinemáticas: span medido de yaw y pitch del rebote, turno con signo y roll de la mirada lateral, y aumento de pitch con yaw limitado para el cabeceo, con umbrales escalados por intensidad y requisito de retorno al centro. Los casos frescos cubren 6,50–8,19 V, dos lados de arranque, tres multiplicadores de fricción y distintos retardos de actuador; el evaluador CAD comprueba límites articulares y contacto con el suelo cada 5 ms. Un contacto no podal, una inclinación máxima superior a 20° o una violación de límite articular hacen fallar el ensayo; en rutinas estacionarias se exige además un desplazamiento planar máximo de 40 mm.

## Capacidades

- Ejecución de rutinas de expresión física en simulación: rebote oscilante ("delighted"), mirada lateral asimétrica ("curious") y cabeceo lento ("sleepy").
- Control de intensidad: los umbrales de aceptación escalan con la intensidad solicitada por el llamador.
- Generación de correcciones motoras acotadas sobre una política base congelada (VelStand).
- Exportación a ONNX para integración con un host de simulación (stage_host.py) y un generador de comandos a 50 Hz.
- No infiere estados de ánimo: solo reproduce la expresión solicitada.
- No dispone de tool calling, agentes, visión, audio ni capacidades multilingües más allá de las etiquetas en inglés.

## Casos de uso

- Evaluación de controladores RL en simulación: usar el actor ONNX junto con el host y el generador de comandos a 50 Hz para reproducir rutinas y medir firmas cinemáticas (yaw, pitch, roll) frente a umbrales escalados por intensidad.
- Investigación en locomoción y control de robots tipo pato: comparar el actor entrenado con el walker base en los mismos 96 casos frescos para cuantificar ganancias de completitud (90/96 frente a 83/96) y error de cabeza (7,66° frente a 7,79°).
- Pruebas de robustez ante condiciones físicas: ejecutar el conjunto de estrés de 32 casos con retardo motor fijo de 35 ms y multiplicadores de fricción 0,71 y 1,29 para validar estabilidad (27/32 del entrenado frente a 25/32 del base).
- Generación de datos sintéticos de movimiento: producir trazas de articulaciones y orientación del tronco para entrenar o validar otros controladores o modelos de percepción.
- Docencia y demostración de RL aplicado a robótica: reproducir el pipeline completo (PPO en mjlab, exportación ONNX, evaluación CAD cada 5 ms) como ejemplo didáctico de entrenamiento y validación.
- Integración en pipelines de simulación a escala: desplegar el actor ONNX en un host que gestione comandos temporizados y expiración de señales para animar agentes simulados en escenarios de prueba.

## Benchmarks y rendimiento

| Metrica | Base walker | Entrenado (Mood Ring) |
|---|---|---|
| Ensayos completos (96 casos frescos) | 83/96 | 90/96 |
| Comprobaciones individuales | 371/384 | 378/384 |
| Error mediano de cabeza | 7,79° | 7,66° |
| Alta inclinación o contacto no podal | 0 | 0 |
| Ensayos de estrés (32 casos, retardo 35 ms, fricción 0,71/1,29) | 25/32 | 27/32 |

Otros datos medidos: en el ensayo ejemplo a 7,4 V el controlador seleccionado completó 90/96 ensayos, con giro máximo de cabeza de 47,6°, inclinación máxima de 7,0° y margen articular mínimo de 11,96°. En el conjunto de estrés, el margen articular mínimo fue de 11,46° y no se registraron banderas de alta inclinación ni contacto con el suelo. Los fallos en casos frescos fueron delighted × 1 y sleepy × 5; bajo estrés, sleepy × 5. El entrenado ganó 8 ensayos y perdió 1 respecto al base en los mismos 96 casos, aunque el autor advierte que una sola semilla no establece una ventaja repetible.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo es un actor ONNX pequeño, pero no se publican parámetros ni tamaño de tensor.
- GPU recomendadas: no disponible; el entrenamiento se ejecutó en mjlab con 1.024 mundos paralelos, lo que sugiere aceleración GPU, pero no se especifica modelo.
- Compatibilidad con GPU de consumo: no disponible.
- Despliegue: ejecución del ONNX con el host acompañante (stage_host.py) y el generador de comandos a 50 Hz; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles; el control opera a 50 Hz y la evaluación CAD a 5 ms, pero no se publican cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| microduck-054-mood-ring | Actor RL para control robótico simulado (ONNX) | no disponible | no aplica | 90/96 ensayos frescos; 27/32 en estrés | no disponible | Hugging Face (27 descargas) |
| microduck-053-high-five | Actor RL de la misma colección | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| microduck-055-curious-inspector | Actor RL de la misma colección | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| VelStand (red base congelada) | Política base de objetivos articulares | no disponible | no aplica | 83/96 ensayos frescos; 25/32 en estrés | no disponible | Referenciada en la model card |

## Limitaciones y advertencias

- Solo simulación: el modelo no está validado en hardware físico y requiere el host acompañante para reproducir la rutina; una entrada constante del panel no reproduce la secuencia completa.
- No infiere estados de ánimo: solo ejecuta la expresión solicitada por el llamador; cualquier interpretación emocional es externa.
- Fallos concentrados en la expresión "sleepy" (5 fallos en casos frescos y 5 en estrés).
- Evaluación con una sola semilla: el autor indica que no se puede establecer una ventaja repetible frente al walker base.
- Las firmas cinemáticas requieren interpretación humana independiente; las métricas automáticas no sustituyen una validación cualitativa.
- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones de redistribución.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no aplica (no es un modelo generativo de texto).
- Idiomas: solo etiquetas en inglés; no hay soporte multilingüe documentado.
- Tamaño del repositorio de 0,0 GB y 27 descargas: proyecto experimental de baja adopción y sin mantenimiento garantizado.

## Enlaces

- Hugging Face: https://huggingface.co/cagataydev/microduck-054-mood-ring
- Colección completa (100 políticas): https://huggingface.co/collections/cagataydev/microduck-6b24c32e4031f985b078f6a2
- Política anterior (053 High Five): https://huggingface.co/cagataydev/microduck-053-high-five
- Política siguiente (055 Curious Inspector): https://huggingface.co/cagataydev/microduck-055-curious-inspector
- Job de entrenamiento PPO: https://huggingface.co/jobs/cagataydev/6b2587b51ba84414f2840139
- Vídeo de la rutina: https://huggingface.co/cagataydev/microduck-054-mood-ring/resolve/main/mood.mp4
- Vídeo comparativo base/entrenado: https://huggingface.co/cagataydev/microduck-054-mood-ring/resolve/main/paired.mp4
- Vídeo con capítulos: https://huggingface.co/cagataydev/microduck-054-mood-ring/resolve/main/media/chapters.mp4
- Detalles de entrada: https://huggingface.co/cagataydev/microduck-054-mood-ring/resolve/main/manifest.json
- Detalles del ensayo: https://huggingface.co/cagataydev/microduck-054-mood-ring/resolve/main/mood.json
- Host de simulación: https://huggingface.co/cagataydev/microduck-054-mood-ring/resolve/main/stage_host.py
