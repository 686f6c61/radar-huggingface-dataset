# cagataydev/microduck-015-shy-duck

## Resumen

Microduck 015 Shy Duck es una política de control robótico entrenada mediante aprendizaje por refuerzo (PPO) para un robot bípedo simulado con forma de pato. Lo desarrolla el autor independiente cagataydev dentro de la colección Microduck, una serie de 100 políticas experimentales publicadas en Hugging Face. El modelo resuelve una tarea de comportamiento concreto: retroceder ante un visitante, mirar de lado y regresar solo cuando hay espacio libre, usando únicamente una señal de distancia simulada y comandos de dirección.

La política no es un modelo de lenguaje ni una red de propósito general: es una red neuronal pequeña que genera correcciones motoras acotadas sobre las consignas articulares de un controlador base congelado (VelStand). Se entrenó en el simulador mjlab y se exporta en formato ONNX, pero requiere un host acompañante (play_host.py) para reproducir la rutina, ya que la secuencia de comandos define el momento y la intención del movimiento.

Su relevancia es acotada y experimental: sirve como ejemplo reproducible de entrenamiento de controladores con RL en simulación, con métricas de validación detalladas (96/96 ensayos completados, 523/523 comprobaciones individuales) y una comparación honesta frente al controlador base que muestra que la ventaja del entrenamiento no está demostrada con una sola semilla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal pequeña de correcciones motoras acotadas sobre un controlador base congelado (VelStand); no disponible el detalle de capas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control robótico, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (exportación ONNX) |
| Idiomas soportados | en (etiqueta de la model card; no aplica a una política de control) |
| Licencia | no disponible |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La política se entrena con PPO (Proximal Policy Optimization) en el simulador mjlab. Un controlador base congelado, denominado VelStand, proporciona las consignas articulares originales, y esta tarea entrena una red pequeña de correcciones motoras acotadas por encima de esas consignas. La fuente de comandos aporta el momento y la intención del movimiento; no se usan muestras de Bluetooth.

La señal de distancia es una traza simulada con ruido que se interrumpe brevemente. El host aplica umbrales de 0,95 m y 1,17 m y suministra la dirección a partir del rumbo y la posición lateral simulados; la distancia es relativa al punto de partida y no existe detector de personas. La función de recompensa de PPO premia la velocidad, mantenerse en el carril y girar la cabeza. Un ensayo previo sobre el caminante base llevó a ampliar el retorno de 2,48 a 2,78 segundos para ambos actores. La rutina dura 15 segundos y el identificador de la política es SHY-159.

## Capacidades

- Control locomotor bípedo simulado: retroceso, desplazamiento lateral y retorno a la posición inicial.
- Seguimiento de comandos de cabeza y cuello: orientación lateral solicitada con un ángulo mínimo de 0,49 radianes multiplicado por la intensidad de la señal.
- Gestión de espacio libre: mantiene al menos 16,5 cm de holgura desde el inicio hasta la liberación y regresa dentro de 10 cm si el visitante se marcha.
- Comportamiento ante visitantes lejanos: menos de 35 mm de deriva cuando el visitante permanece lejos.
- Ejecución bajo condiciones variables: tensión de 6,50–8,19 V, dos lados de inicio, tres multiplicadores de fricción y retardos de actuador distintos.
- Sin detección de personas: depende exclusivamente de la traza de distancia simulada y de los comandos del host.
- Solo simulación: la model card indica explícitamente "Simulation only".
- No dispone de generación de texto, razonamiento, código, visión, tool calling ni capacidades de agente.

## Casos de uso

- Investigación en control con RL: usar la política como referencia reproducible para estudiar cómo una red de correcciones acotadas modifica el comportamiento de un controlador base congelado, con métricas de éxito por ensayo ya definidas.
- Evaluación de robustez de controladores: el conjunto de pruebas de 96 casos (tensión, fricción, retardo y lado de inicio) y el test de estrés de 32 casos con 35 ms de retardo y fricción 0,71/1,29 sirven como banco de validación para comparar variantes de política.
- Desarrollo de comportamientos sociales en robots de compañía: la lógica de retroceder y volver cuando hay espacio es un patrón reutilizable para robots domésticos que deben respetar el espacio personal de una persona.
- Docencia en simulación robótica: el repositorio incluye vídeos, trazas de movimiento (motion.png), JSON de ensayos y el host de reproducción, lo que facilita montar prácticas sobre PPO, recompensas y validación física.
- Integración en pipelines de simulación con ONNX: al exportarse en ONNX y ejecutarse a 50 Hz con un evaluador CAD que comprueba límites articulares y contacto con el suelo cada 5 ms, encaja en flujos de verificación automatizada de políticas.
- Estudio de buenas prácticas de publicación: la model card documenta tanto los aciertos como la ausencia de ventaja demostrada frente al controlador base (0 victorias y 0 derrotas en 96 casos), útil como ejemplo de reporte honesto de resultados.

## Benchmarks y rendimiento

Los datos disponibles provienen de los ensayos de simulación reportados en la model card, no de benchmarks estándar de modelos de lenguaje.

| Metrica | Controlador entrenado (SHY-159) | Caminante base |
|---|---|---|
| Ensayos completos | 96/96 | 96/96 |
| Comprobaciones individuales | 523/523 | 523/523 |
| Error medio de cabeza | 5,79° | 5,82° |
| Inclinación alta o contacto no podal | 0 | 0 |
| Test de estrés (35 ms de retardo, fricción 0,71/1,29) | 32/32 | 32/32 |

| Comprobacion individual | Base | PPO |
|---|---:|---:|
| Visitantes que permanecen lejos | 8/8 | 8/8 |
| Visitantes que se marchan | 67/67 | 67/67 |
| Todos los retrocesos | 88/88 | 88/88 |

Otros datos reportados: retroceso máximo mediano de 45,4 cm, inclinación máxima de 7,0° y margen articular mínimo de 8,87° en los ensayos nuevos. PPO redujo el error de cabeza en 45 de 96 casos emparejados, con un cambio mediano por ensayo de +0,00°. La propia model card advierte de que una sola semilla no permite establecer una ventaja repetible.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio es de 0,0 GB y se trata de una red pequeña exportada en ONNX, por lo que la huella de memoria es mínima.
- GPU recomendadas: no disponibles; al ser una política de control a 50 Hz, no requiere aceleración de propósito general.
- GPU de consumo: presumiblemente cabe en cualquier GPU de consumo e incluso en CPU, aunque la model card no aporta requisitos explícitos.
- Opciones de despliegue: ejecución del ONNX junto con el host acompañante (play_host.py) y el generador de comandos a 50 Hz; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; la cadencia de comandos es de 50 Hz y el evaluador CAD comprueba límites articulares y contacto con el suelo cada 5 ms.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Microduck 015 Shy Duck | Política RL para robot bípedo simulado | no disponible | no aplica | 96/96 ensayos; 523/523 comprobaciones | no disponible | Hugging Face |
| Microduck 014 Boxing Coach | Política RL de la misma colección | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| Microduck 016 Stubborn Duck | Política RL de la misma colección | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| Caminante base VelStand | Controlador base congelado | no disponible | no aplica | 96/96 ensayos; 523/523 comprobaciones | no disponible | Incluido como referencia en la model card |

No se dispone de datos de modelos comparables fuera de la colección Microduck.

## Limitaciones y advertencias

- Solo simulación: la model card indica "Simulation only"; no hay evidencia de transferencia a hardware físico.
- Dependencia del host: el ONNX exportado necesita el host acompañante y la secuencia de comandos; una entrada constante de panel no reproduce la rutina completa.
- Sin detección de personas: el comportamiento se basa en una traza de distancia simulada con ruido e interrupciones, con umbrales fijos de 0,95 m y 1,17 m.
- Evidencia estadística insuficiente: con una sola semilla, el entrenamiento no demuestra ventaja frente al controlador base (0 victorias y 0 derrotas en 96 casos; cambio mediano de error de cabeza de +0,00°).
- Licencia no disponible: no se especifican términos de uso comercial ni restricciones, lo que impide asumir su reutilización en producción.
- Tamaño del repositorio de 0,0 GB y solo 20 descargas y 0 likes: proyecto experimental de baja adopción.
- Idiomas: la etiqueta indica inglés, pero no aplica a una política de control; no hay capacidades lingüísticas.
- Sesgos conocidos y riesgo de alucinación: no aplican en el sentido habitual de un modelo de lenguaje; el riesgo equivalente es el fallo de la política ante condiciones fuera del rango de entrenamiento (tensión, fricción, retardo).
- Restricciones de producción: los criterios de éxito son específicos del evaluador CAD (retroceso mínimo de 18 cm, error lateral máximo de 13 cm, inclinación máxima de 20°, sin contacto no podal ni violación de límites articulares), por lo que no se puede extrapolar su rendimiento a otras tareas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-015-shy-duck
- Colección Microduck (100 políticas): https://huggingface.co/collections/cagataydev/microduck-6b24c32e4031f985b078f6a2
- Modelo anterior (014 Boxing Coach): https://huggingface.co/cagataydev/microduck-014-boxing-coach
- Modelo siguiente (016 Stubborn Duck): https://huggingface.co/cagataydev/microduck-016-stubborn-duck
- Vídeo principal: https://huggingface.co/cagataydev/microduck-015-shy-duck/resolve/main/shy.mp4
- Vídeo por capítulos: https://huggingface.co/cagataydev/microduck-015-shy-duck/resolve/main/media/chapters.mp4
- Replay comparativo: https://huggingface.co/cagataydev/microduck-015-shy-duck/resolve/main/paired.mp4
- Host de reproducción: https://huggingface.co/cagataydev/microduck-015-shy-duck/blob/main/play_host.py
- Manifiesto de entradas: https://huggingface.co/cagataydev/microduck-015-shy-duck/blob/main/manifest.json
- Detalles del ensayo: https://huggingface.co/cagataydev/microduck-015-shy-duck/blob/main/shy.json
- Evidencia de ensayos nuevos (entrenado): https://huggingface.co/cagataydev/microduck-015-shy-duck/blob/main/evidence/fresh-shy-159.json
- Evidencia de ensayos nuevos (base): https://huggingface.co/cagataydev/microduck-015-shy-duck/blob/main/evidence/fresh-raw.json
- Evidencia de estrés (entrenado): https://huggingface.co/cagataydev/microduck-015-shy-duck/blob/main/evidence/stress-shy-159.json
- Evidencia de estrés (base): https://huggingface.co/cagataydev/microduck-015-shy-duck/blob/main/evidence/stress-raw.json
