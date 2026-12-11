# learner1119/pi05-posco-real10-square-eef29-50k

## Resumen

pi05-posco-real10-square-eef29-50k es una política robótica de una sola tarea (one-task policy) construida sobre el modelo base Pi0.5 (pi05) de Physical Intelligence, distribuida en formato LeRobot 0.4.4. El autor, el usuario de Hugging Face learner1119, la ha entrenado sobre datos de teleoperación reales recogidos en un entorno POSCO (12-09) con un robot FFW SH5, y su objetivo concreto es que el brazo y la mano derechos cojan el cuenco cuadrado (square saggar) y lo depositen en la bandeja derecha.

El modelo parte de `lerobot/pi05_base` y se ha afinado durante 50.000 pasos con normalización por cuantiles, batch de 32, learning rate 2,5e-5 con decaimiento coseno, precisión bf16 y un único acelerador NVIDIA B200. La representación de estado y acción es de tipo eef29: la pose del sitio de la palma (lpalm/rpalm) en el marco arm_base_link expresada como xyz más las dos primeras filas de la matriz de rotación, junto con las 20 articulaciones de la mano; las acciones se convierten en consignas articulares mediante la cinemática inversa del modelo rim_v6 en el momento de la inferencia.

Se trata de un artefacto muy específico, orientado a reproducir una tarea de manipulación concreta en un montaje físico concreto, no a un uso general. Su relevancia es la de los modelos de política entrenados sobre Pi0.5: demuestran cómo un modelo fundacional de robótica puede especializarse con relativamente pocos datos reales y desplegarse con el ecosistema LeRobot. El repositorio ocupa 7,5 GB y no registra descargas ni interacciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pi0.5 (pi05) de LeRobot 0.4.4, política visión-lenguaje-acción sobre modelo base `lerobot/pi05_base` |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (tokenizer con tamaño 200 según la model card) |
| Tipos de cuantizacion | no disponible (entrenamiento en bf16; no se documentan cuantizaciones para inferencia) |
| Idiomas soportados | no disponible (modelo de política robótica, no orientado a texto libre) |
| Licencia | no disponible |
| Formato de pesos | safetensors (carpeta `pretrained_model` de LeRobot por checkpoint) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de Pi0.5, la política visión-lenguaje-acción de Physical Intelligence integrada en LeRobot. La model card no detalla la arquitectura interna más allá de la referencia al modelo base, por lo que no se especifican número de parámetros, tipo de backbone ni mecanismos de atención. La interfaz de entrada y salida sí está bien definida: estado y acción con representación eef29, es decir, la pose del sitio de la palma en arm_base_link como xyz más las dos primeras filas de la matriz de rotación (9 dimensiones), más las 20 articulaciones de la mano de trabajo, con el vector rellenado (padding) hasta 32 dimensiones.

El entrenamiento usa el dataset `learner1119/261209-POSCO-merge-10fps-sim-text`, restringido a los episodios de la tarea del cuenco cuadrado a 10 fps, excluyendo 8 episodios reservados (uno de cada diez) para seleccionar el checkpoint según el error de acción. Se emplean dos cámaras: la de la cabeza y la de la muñeca en funcionamiento. La configuración es chunk de 30, normalización por cuantiles, batch 32, learning rate 2,5e-5 con decaimiento coseno durante 50.000 pasos, bf16, semilla 42, checkpoint cada 10.000 pasos y entrenamiento en una sola NVIDIA B200. La cinemática directa (para el estado) y la inversa (para las consignas articulares en inferencia) se calculan con el modelo rim_v6 del robot ffw_sh5.

## Capacidades

- Manipulación robótica de una sola tarea: coger el cuenco cuadrado con el brazo y la mano derechos y colocarlo en la bandeja derecha.
- Control de efector final en el espacio de pose de la palma (xyz más dos filas de rotación) con conversión a consignas articulares mediante IK.
- Control de mano articulada de 20 grados de libertad.
- Percepción visual con dos cámaras (cabeza y muñeca de trabajo).
- Generación de acciones en chunks de 30 pasos temporales.
- Integración con el ecosistema LeRobot: los checkpoints se cargan como carpetas `pretrained_model` con sus preprocesadores y posprocesadores.
- No se documentan capacidades de tool calling, razonamiento multi-paso, multilingüismo, visión general, audio ni modo de pensamiento.

## Casos de uso

- Automatización de una celda de picking y placing: el modelo ejecuta la secuencia completa de aproximación, agarre y depósito del cuenco cuadrado en la bandeja derecha sobre el robot FFW SH5, sustituyendo la teleoperación por política autónoma.
- Reproducción de experimentos de aprendizaje por imitación: sirve como referencia para comparar el efecto del número de episodios, la frecuencia de muestreo (10 fps) y la selección de checkpoint por error de acción.
- Evaluación de pipelines LeRobot de extremo a extremo: al estar empaquetado como `pretrained_model` con pre/post-procesadores, permite probar el ciclo de carga, preprocesado, inferencia e IK en un montaje real.
- Selección y ajuste de checkpoints: los cinco checkpoints intermedios (cada 10.000 pasos) permiten estudiar la curva de aprendizaje y elegir el punto de mejor error de acción sobre los episodios reservados.
- Base para fine-tuning posterior: el modelo puede reutilizarse como inicialización para tareas relacionadas del mismo montaje (otras piezas, otras bandejas) con el mismo esquema eef29.
- Docencia y divulgación en robótica: ilustra de forma concreta cómo un modelo fundacional de política se especializa en una tarea física con datos reales y un único acelerador.
- Validación de cinemática: el uso de FK/IK del modelo rim_v6 sobre las articulaciones medidas y comandadas permite auditar la coherencia entre la pose de la palma y las consignas articulares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente menciona la existencia de 8 episodios reservados (uno de cada diez) para elegir el checkpoint por error de acción, pero no reporta los valores de dicho error ni métricas de éxito de la tarea.

## Requisitos de hardware

- El entrenamiento se realizó en una única NVIDIA B200; no se documentan requisitos de inferencia.
- VRAM estimada para inferencia: no disponible. El repositorio ocupa 7,5 GB en safetensors, lo que da una cota inferior orientativa del peso de los parámetros, pero no se especifica el tamaño del modelo ni el consumo en ejecución.
- GPU recomendadas: no disponible. Por el tamaño del repositorio, es plausible que quepa en GPU de consumo con suficiente memoria, pero no hay datos publicados que lo confirmen.
- Despliegue: el formato es la carpeta `pretrained_model` de LeRobot 0.4.4, por lo que el despliegue previsto es mediante LeRobot; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje, no a políticas robóticas).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Tarea | Contexto / chunk | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05-posco-real10-square-eef29-50k | Pi0.5 (LeRobot 0.4.4) | Una tarea: cuenco cuadrado a bandeja derecha | chunk 30 | no disponible | Hugging Face, 0 descargas |
| `lerobot/pi05_base` | Pi0.5 | Política generalista base | no disponible | no disponible | Hugging Face (referencia usada por este modelo) |
| Otras políticas one-task derivadas de Pi0.5 | Pi0.5 | Tareas específicas de cada autor | variable | variable | Hugging Face |

No se dispone de datos de rendimiento de alternativas comparables en la información proporcionada, por lo que la comparación se limita a la base y al formato de despliegue.

## Limitaciones y advertencias

- Modelo de una sola tarea y un solo montaje: no generaliza a otras piezas, bandejas, robots ni entornos distintos del POSCO 12-09 con FFW SH5.
- Dependencia fuerte del hardware y la calibración: requiere el modelo cinemático rim_v6 y el esquema eef29 exactos; cualquier cambio en la definición de la palma, la mano o los marcos invalida las acciones.
- Sin licencia declarada: no se especifican condiciones de uso comercial; debe tratarse como no autorizado para producción hasta confirmar la licencia con el autor.
- Sin métricas publicadas de éxito ni de error de acción, lo que impide evaluar su fiabilidad real.
- Riesgo de sobreajuste a los episodios de entrenamiento y de fallo ante variaciones de iluminación, posición inicial o textura del cuenco.
- Sin información sobre sesgos, idiomas ni alucinación en el sentido de los modelos de lenguaje; al ser una política robótica, el riesgo relevante es el fallo físico de agarre o colocación.
- Repositorio sin descargas ni validación externa: no hay evidencia de que el checkpoint funcione fuera del entorno del autor.
- Los checkpoints intermedios exigen usar los preprocesadores y posprocesadores correspondientes de LeRobot; mezclarlos con otras versiones puede producir acciones incorrectas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/learner1119/pi05-posco-real10-square-eef29-50k
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de entrenamiento: https://huggingface.co/datasets/learner1119/261209-POSCO-merge-10fps-sim-text
- LeRobot (framework): https://github.com/huggingface/lerobot
- Physical Intelligence (Pi0.5): https://www.physicalintelligence.company/
