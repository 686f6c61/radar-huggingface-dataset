# KaiLxxxxx/act_so101_orange_car

## Resumen

`act_so101_orange_car` es una política de imitación robótica basada en ACT (Action Chunking with Transformers) publicada por el usuario KaiLxxxxx en Hugging Face, empaquetada con la librería LeRobot. Resuelve una tarea concreta de manipulación con el brazo robótico SO-101: coger un coche de juguete naranja y dejarlo sobre un papel blanco. La política recibe dos cámaras RGB de 640x480 (vista cenital `front` y vista de muñeca `wrist`) junto con las posiciones articulares, y emite chunks de objetivos articulares a 30 Hz.

El interés del modelo es metodológico más que de escala: se entrenó desde cero con LeRobot a partir de demostraciones generadas de forma autónoma por un experto programado (scripted expert), no por teleoperación humana, lo que reduce el coste de recolección de datos. El repositorio ocupa 0,2 GB y declara 51.668.614 parámetros en los metadatos del Hub. La evaluación en robot real reporta 6/6 aciertos con un intervalo de confianza del 95 % de 61 % a 100 %, sobre un protocolo planificado de 20 ensayos que se detuvo tras 6.

Es relevante ahora porque ilustra el flujo completo de un pipeline de imitation learning reproducible end-to-end (dataset, entrenamiento, evaluación automática por vídeo y publicación en el Hub) y porque documenta de forma explícita las limitaciones del protocolo de evaluación, algo poco habitual en políticas robóticas publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), política de imitación con codificadores visuales y decodificador de chunks de acciones |
| Parametros totales | 51.668.614 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; ventana de observación de dos cámaras y estado articular) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponible (modelo de robótica, sin interfaz de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT es una política de imitación que combina observaciones visuales de varias cámaras con el estado de las articulaciones y predice un chunk de objetivos articulares en lugar de una única acción, lo que reduce el error de acumulación en tareas de manipulación de horizonte corto. En esta instancia el modelo consume dos flujos RGB de 640x480 (cámara `front` cenital y cámara `wrist` en el efector) más las posiciones articulares, y produce objetivos articulares a 30 Hz para el brazo SO-101.

El entrenamiento se realizó desde cero con LeRobot sobre demostraciones recogidas de forma autonóma por un experto programado, sin teleoperación humana. La política v3 se entrenó con 136 demostraciones; el dataset publicado (`KaiLxxxxx/so101_orange_car`) es una versión posterior depurada con 80 de esas demostraciones más 53 nuevas, empleada para una v4 que aún no se ha probado en el robot. No consta en la información disponible el número de pasos de entrenamiento, la composición del dataset ni el uso de técnicas de refuerzo o preferencias.

## Capacidades

- Manipulación robótica de un solo brazo en una tarea de pick-and-place concreta: coger el coche naranja y colocarlo sobre el papel blanco.
- Política de imitación visual-motora: fusión de dos cámaras RGB de 640x480 con el estado de las articulaciones.
- Salida de chunks de objetivos articulares a 30 Hz, adecuada para control de bajo nivel del SO-101.
- Evaluación automática de éxito a partir del vídeo cenital (el coche debe quedar sobre el papel y permanecer quieto mientras el brazo se retira).
- Integración nativa con LeRobot, incluyendo el formato de dataset y las utilidades de entrenamiento e inferencia del ecosistema.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Automatización de una celda de pick-and-place en laboratorio: la política puede ejecutar la tarea de colocar el coche sobre el papel a 30 Hz con dos cámaras, lo que permite montar una demo de manipulación visual-motora sin teleoperación en tiempo de ejecución.
- Banco de pruebas para imitation learning reproducible: el dataset y el código asociado permiten reproducir el pipeline completo de LeRobot (recolección con experto programado, entrenamiento ACT, evaluación en robot), útil para docencia e investigación metodológica.
- Generación sintética de demostraciones mediante experto programado: el patrón de este modelo sirve de plantilla para entrenar políticas sin teleoperación humana, reduciendo el coste de recolección en tareas con objetivos geométricos bien definidos.
- Evaluación automática de políticas por vídeo: el criterio de éxito implementado (coche sobre el papel y estable mientras el brazo se retira) se puede reutilizar como métrica estandarizada en comparativas de políticas para la misma celda.
- Investigación en generalización y robustez: la diferencia documentada entre la ejecución de 16/20 y la de 6/6 con protocolos de reinicio distintos convierte este modelo en un caso de estudio sobre cómo el diseño del reset afecta a las métricas reportadas.
- Integración en aplicaciones de robótica educativa con SO-101: el tamaño reducido del repositorio (0,2 GB) y la licencia Apache 2.0 facilitan desplegar la política en puestos de práctica con material de bajo coste.

## Benchmarks y rendimiento

Solo se reporta evaluación en robot real, no benchmarks de manipulación estandarizados:

| Evaluación | Resultado | Notas |
|---|---|---|
| Robot real, política v3 | 6/6 éxito (100 %, IC 95 % 61 %-100 %) | Protocolo planificado de 20 ensayos, detenido tras 6; resultado `{'placed': 6}` |
| Robot real, ejecución anterior | 16/20 éxito | Descartada como resultado: en 4 fallos el reinicio programado había dejado el coche parcialmente sobre el papel antes del ensayo |
| Política v4 | no evaluada en robot | Entrenada con el dataset publicado (80 demostraciones de v3 + 53 nuevas) |

No se han publicado resultados de benchmarks estandarizados (por ejemplo, suites tipo LIBERO o SimplerEnv) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 M de parámetros, el peso de los tensores en FP32 ronda los 0,2 GB, coherente con el tamaño del repositorio, por lo que cabe con holgura en cualquier GPU consumidora.
- GPU recomendadas: no disponible en la model card. La inferencia de una política ACT de este tamaño es viable en tarjetas tipo RTX 3060/4070/4090; en entornos de laboratorio se suele usar la GPU junto al robot, aunque no hay datos específicos para este modelo.
- Cabe en GPU consumidora: sí, previsiblemente en cualquier GPU con al menos unos pocos GB libres, dado el tamaño de los pesos.
- Opciones de despliegue: LeRobot (librería declarada en el repositorio, con soporte de inferencia sobre el SO-101). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a una política robótica.
- Latencia y throughput: no disponibles; la política está diseñada para emitir chunks de acciones a 30 Hz, equivalente a un periodo de 33 ms por paso de control, pero no se reportan latencias medidas.

## Comparativa con modelos similares

No se ha proporcionado información sobre modelos comparables para esta tarea concreta en el SO-101. Como referencia genérica, otras políticas de imitación del ecosistema LeRobot (por ejemplo, configuraciones de ACT o diffusion policy para brazos similares) comparten arquitectura y formato, pero no se dispone de datos concretos de parámetros, contexto o rendimiento de esas alternativas en la información disponible. Por tanto:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act_so101_orange_car | 51.668.614 | no aplica | 6/6 en robot real (protocolo detenido) | Apache 2.0 | Hugging Face + GitHub |
| Alternativas ACT para SO-101 | no disponible | no aplica | no disponible | no disponible | no disponible |
| Diffusion policy para SO-101 | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La tarea está sobrerrestrita: siempre el mismo coche naranja y el papel siempre en su sitio habitual; la política nunca se ha probado con el papel en otra posición.
- Resultado de éxito frágil desde el punto de vista estadístico: 6/6 se detuvo tras 6 ensayos según un protocolo de 20; el intervalo de confianza del 95 % (61 %-100 %) es muy amplio y no permite afirmar un rendimiento cercano al 100 %.
- La ejecución anterior de 20 ensayos (16/20) no debe tomarse como resultado válido, pero evidencia que el reset programado puede contaminar la métrica si el coche queda sobre el papel antes de empezar.
- El dataset publicado no coincide con el usado para entrenar la política v3: contiene 80 de las 136 demostraciones originales más 53 nuevas destinadas a v4, todavía sin evaluar en robot. Reproducir v3 exactamente no es posible con ese dataset.
- Las demostraciones provienen de un experto programado, no de personas: la política hereda los sesgos y el perfil de trayectorias del script, no el de una distribución humana de teleoperación.
- Riesgo de sobreajuste al puesto de trabajo y a las condiciones de iluminación, texturas y posiciones vistas en las demostraciones; no hay datos sobre robustez a perturbaciones.
- No hay información sobre sesgos, idiomas ni capacidades lingüísticas porque el modelo carece de ellas.
- Licencia Apache 2.0: permisiva para uso comercial, pero conviene revisar la licencia de las dependencias de LeRobot y del código del repositorio asociado, no detallada en la model card.
- Para producción exige un protocolo de evaluación con reset verificable y un número de ensayos estadísticamente suficiente antes de asumir el rendimiento mostrado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KaiLxxxxx/act_so101_orange_car
- Dataset: https://huggingface.co/datasets/KaiLxxxxx/so101_orange_car
- Código del proyecto: https://github.com/KaneLiX/so101-orange-car
- Documentación de LeRobot: no disponible en la información proporcionada
- Paper del método ACT: no disponible en la información proporcionada
