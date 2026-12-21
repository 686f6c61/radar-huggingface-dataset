# cagataydev/microduck-arena-silent-alarm

## Resumen

Silent Alarm es una política de control entrenada por el usuario cagataydev para el entorno de simulación MicroDuck Arena, concretamente para el evento "6 m Sock Heist" (carrera de 6 metros con fases de vigilancia). No es un modelo de lenguaje: es un controlador neuronal exportado en formato ONNX que recibe 61 valores de entrada (comando de velocidad y lecturas de sensores) y produce 14 objetivos de articulación a 50 Hz.

La política se entrenó mediante PPO (resume en el update 1800 y usa el 1900) con 4.096 mundos paralelos de mjlab sobre Hugging Face Jobs. El objetivo es avanzar rápido con luz verde, frenar cuando el "gigante" gira y permanecer inmóvil durante la fase de observación, gestionando cualquier secuencia de luces con un único controlador entrenado.

Su relevancia es acotada pero concreta: es una entrada de competición en el Arena de Pollen Robotics, con resultados oficiales publicados (8,073 s y 5/5 llegadas en las cinco salidas estándar) y una validación posterior sobre 256 salidas no vistas (255/256 llegadas, mediana de 8,045 s). Está pensada exclusivamente para simulación y no ha sido validada en robots físicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal para control robótico (entrenada con PPO en mjlab); topología de la red no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje); entrada de 61 valores por paso |
| Tipos de cuantizacion | no disponible; exportación en ONNX |
| Idiomas soportados | no aplica |
| Licencia | no disponible en los metadatos; el vídeo local se publica bajo CC BY-NC-SA 4.0 |
| Formato de pesos | ONNX (`policy.onnx`) |
| Frecuencia de control | 50 Hz (salida de 14 objetivos de articulación) |
| Entrada | 61 valores (comando y lecturas de sensores) |
| Salida | 14 objetivos de articulación |
| Velocidad de comando seleccionada | 1,20 m/s (entrada de control, independiente de la velocidad real) |
| Tamaño del repositorio | 0,0 GB |

## Arquitectura y entrenamiento

La política es un controlador entrenado con PPO (Proximal Policy Optimization) sobre el simulador mjlab, con 4.096 mundos paralelos ejecutados en Hugging Face Jobs. El entrenamiento se reanudó en el update 1800 y la versión publicada corresponde al update 1900. El actor recibe el comando de velocidad junto con lecturas ordinarias de sensores; los cambios futuros de luz están ocultos para el actor, de modo que la política debe reaccionar a la observación en lugar de anticipar la secuencia.

La función de recompensa prioriza el avance hacia delante y penaliza frenar demasiado tarde, desplazarse durante la fase de vigilancia o moverse lateralmente entre carriles. Se realizó un barrido de siete límites internos de velocidad y se seleccionó 2,08; el grafo multiplica el comando de avance por 1,75 hasta ese límite y conserva la entrada cero. El marco de entrenamiento (`microduck_rl`) y la geometría simulada son de Pollen Robotics, y la evaluación se ejecuta con el evaluador del Arena (Python 3.12, runner versión 5).

## Capacidades

- Control robótico en simulación para el evento "6 m Sock Heist" de MicroDuck Arena.
- Gestión de secuencias de luces variables con un único controlador entrenado.
- Avance a velocidad de comando de 1,20 m/s, frenado ante el giro del "gigante" y congelación durante la fase de observación.
- Salida de 14 objetivos de articulación a 50 Hz a partir de 61 valores de entrada.
- Exportación en ONNX para inferencia local.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No incluye visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Evaluación en el Arena de Pollen Robotics: la política se puntúa con el comando `uv run arena score policy.onnx --event sock-heist-6m`, que reproduce las salidas estándar y aplica las reglas de puntuación oficiales.
- Comparación de políticas de control: al compartir las mismas 256 salidas Linux y las mismas reglas de puntuación que Night Shift, sirve como referencia reproducible para medir mejoras de mediana y media con penalizaciones.
- Investigación en aprendizaje por refuerzo: el repositorio documenta el currículum de recompensa (avance, frenado tardío, deriva en vigilancia, cruce de carril) y el barrido de límites de velocidad, útil como caso de estudio de diseño de recompensas.
- Desarrollo de controladores para entornos con fases de observación: el patrón de "avanzar, frenar y congelarse bajo observación" es transferible a tareas simuladas con restricciones temporales.
- Integración en pipelines de simulación: al ser un ONNX pequeño con entrada de 61 valores y salida de 14, se puede cargar en bucles de control a 50 Hz sin dependencias de un runtime de LLM.
- Validación de reproducibilidad: el repositorio incluye manifiesto, datos de evaluación y sumas de comprobación SHA256, lo que permite verificar que la política publicada coincide con la evaluada.

## Benchmarks y rendimiento

Resultados publicados en la model card (puntuación oficial del Arena y validación posterior):

| Metrica | Silent Alarm | Night Shift (referencia) |
|---|---:|---:|
| Cinco salidas estándar (Arena) | 8,073 s | 8,405 s |
| Llegadas en cinco salidas estándar | 5/5 | no disponible |
| Llegadas en 256 salidas no vistas | 255/256 | 255/256 |
| Mediana en salidas exitosas (256) | 8,045 s | 8,330 s |
| Media con todas las salidas (256) | 8,139 s | 8,451 s |
| Validación separada | 64/64 llegadas, media 7,905 s | no disponible |
| Comprobación en Apple silicon | 5 salidas estándar y 64/64 adicionales, media 7,912 s | no disponible |

Comparación interna usada para elegir la versión (mismas 256 salidas Linux y reglas del Arena):

| Controlador | Cinco salidas estándar | Nuevas llegadas | Mediana | Media con penalizaciones |
|---|---:|---:|---:|---:|
| Night Shift | 8,405 s | 254/256 | 8,270 s | 8,535 s |
| Silent Alarm | 8,073 s | 256/256 | 8,010 s | 7,987 s |

La model card indica que Silent Alarm redujo la mediana en 285 ms en las ejecuciones exitosas frente a Night Shift. No se han publicado resultados de benchmarks adicionales (tipo MMLU, HumanEval o GSM8K), que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,0 GB y la política es un ONNX pequeño, por lo que la inferencia es viable en CPU.
- GPU recomendadas: no disponible; no se especifica hardware objetivo. La model card menciona comprobaciones en Apple silicon y en Linux x86-64.
- GPU de consumo: no hay datos específicos, pero por el tamaño del artefacto (0,0 GB) no se anticipan requisitos de GPU dedicada.
- Despliegue: inferencia mediante el evaluador del Arena (`uv run arena score policy.onnx --event sock-heist-6m`) con Python 3.12 y runner versión 5; el artefacto es un ONNX estándar, por lo que puede cargarse con cualquier runtime de ONNX.
- Latencia y throughput: no disponibles; el bucle de control opera a 50 Hz.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento (Arena) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Silent Alarm | Política de control ONNX (PPO) | no disponible | no aplica | 8,073 s; 255/256 llegadas | no disponible | Hugging Face |
| Night Shift | Política de control ONNX (PPO) | no disponible | no aplica | 8,405 s; 255/256 llegadas | no disponible | Hugging Face |

No se dispone de información sobre otros controladores comparables en la información proporcionada.

## Limitaciones y advertencias

- Uso exclusivamente en simulación: la model card indica explícitamente que la exportación de competición no ha sido validada para robots físicos.
- Licencia no disponible en los metadatos del repositorio; el vídeo local se publica bajo CC BY-NC-SA 4.0, que restringe el uso comercial de esa obra.
- La velocidad de comando (1,20 m/s) es una entrada de control y no equivale a la velocidad real alcanzada.
- El actor no observa cambios futuros de luz; su comportamiento depende por completo de la secuencia observada en cada paso.
- En las 256 salidas no vistas se registró una llegada fallida (255/256), con penalización de tiempo aplicada en la media.
- Los resultados dependen de la versión del Arena (0.7.0), del runner (versión 5) y de la plataforma (Linux x86-64); otras versiones pueden producir puntuaciones distintas.
- La CLI del Arena busca velocidades de comando en las carreras, por lo que puede seleccionar un ajuste diferente al usado en la evaluación.
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, código, razonamiento ni multilingüismo.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de idioma por no aplicar a este tipo de artefacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-arena-silent-alarm
- Política ONNX: https://huggingface.co/cagataydev/microduck-arena-silent-alarm/blob/main/policy.onnx
- Manifiesto: https://huggingface.co/cagataydev/microduck-arena-silent-alarm/blob/main/manifest.json
- Datos de evaluación: https://huggingface.co/cagataydev/microduck-arena-silent-alarm/blob/main/evaluation.json
- Sumas de comprobación: https://huggingface.co/cagataydev/microduck-arena-silent-alarm/blob/main/SHA256SUMS
- Resultados de las cinco salidas: https://huggingface.co/cagataydev/microduck-arena-silent-alarm/blob/main/official.json
- Resultados emparejados: https://huggingface.co/cagataydev/microduck-arena-silent-alarm/blob/main/frozen.json
- Revisión de competición: https://huggingface.co/cagataydev/microduck-arena-silent-alarm/tree/630256f6d41a756589a2065f7d1eacbed410d4a9
- Arena de Pollen Robotics: https://huggingface.co/spaces/pollen-robotics/microduck-arena#/r/01MABCAWN9XQPTY5W02AJE
- Marco de entrenamiento microduck_rl: https://github.com/pollen-robotics/microduck_rl
- Retos microduck-challenges: https://github.com/pollen-robotics/microduck-challenges/tree/5cee942d8b434aafd395070facb659034aac3b5e
- Modelo de referencia Night Shift: https://huggingface.co/cagataydev/microduck-arena-night-shift
- Licencia del vídeo local: https://creativecommons.org/licenses/by-nc-sa/4.0/
