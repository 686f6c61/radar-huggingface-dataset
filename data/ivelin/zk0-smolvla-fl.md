# ivelin/zk0-smolvla-fl

## Resumen

zk0-smolvla-fl es un checkpoint de SmolVLA afinado mediante aprendizaje federado para control robótico de manipulación sobre brazos SO-100 y SO-101. Lo publica el desarrollador ivelin dentro del proyecto zk0, y parte del modelo base lerobot/smolvla_base, un modelo vision-language-action (VLA) de unos 450 millones de parámetros que combina un codificador visual, un modelo de lenguaje y un cabezal de acciones para generar comandos motores a partir de instrucciones en lenguaje natural e imágenes de cámara.

El interés de este checkpoint no está en una mejora de capacidades frente al modelo base, sino en el método: el entrenamiento se organizó como un proceso federado con el framework Flower y el algoritmo FedProx, agregando datos de múltiples propietarios de robots sin centralizar los datasets. El repositorio documenta de forma explícita la procedencia de cada cifra y las licencias de cada dataset, algo poco habitual en checkpoints de robótica.

La información publicada corresponde a una ejecución muy temprana: una sola ronda de servidor, dos clientes registrados y dos épocas locales. Por tanto, debe interpretarse como una prueba de concepto del pipeline federado más que como un modelo listo para producción. El checkpoint se distribuye con licencia Apache-2.0 y solo declara soporte de inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (vision-language-action), derivada de lerobot/smolvla_base |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ) |
| Idiomas soportados | en |
| Licencia | Apache-2.0 (solo pesos; los datasets mantienen sus licencias) |
| Formato de pesos | safetensors (libreria lerobot) |
| Tamano del repositorio | 118,0 GB |
| Modelo base | lerobot/smolvla_base |
| Framework de entrenamiento | Flower, algoritmo FedProx |
| Pipeline | robotics |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SmolVLA del checkpoint base: un VLA compacto que procesa observaciones visuales de una o varias cámaras junto con una instrucción textual y emite una secuencia de acciones para el brazo robótico. No se detallan en la información disponible la composición exacta del backbone lingüístico ni el número de tokens de preentrenamiento del modelo base.

El ajuste se realizó con aprendizaje federado usando Flower y FedProx, con un coeficiente proximal μ de 0,01, tasa de aprendizaje inicial de 0,0001, tamaño de lote de 16 y dos épocas locales. La ejecución registrada en metrics.json comprende una ronda de servidor (con métricas de cliente para la ronda 0) y dos clientes. La pérdida de evaluación compuesta fue de 0,1541 sobre 256 ejemplos del dataset Hupy440/Two_Cubes_and_Two_Buckets_v2; la pérdida media de entrenamiento por cliente fue de 4,4934 (desviación típica 3,6132) y la norma media del gradiente de 16,9345. La model card advierte que cifras publicadas en versiones anteriores (250 rondas, 4 clientes, pérdida final 0,495) no aparecen en ningún artefacto del repositorio y fueron retiradas.

Los datos de entrenamiento provienen de doce datasets comunitarios de LeRobot con tareas de pick-and-place, clasificación de utensilios, manipulación de cubos y otras tareas de laboratorio. Once de ellos figuran como "VALIDATED CLEAN" en el registro del proyecto; uno (KeisukeSato1024/so101_pp_green_box) ya no está disponible en el Hub. No se documenta el número total de episodios ni de frames utilizados.

## Capacidades

- Generación de acciones de manipulación robótica a partir de instrucciones en lenguaje natural e imágenes de cámara, en el formato de política SmolVLA de LeRobot.
- Control de brazos SO-100 y SO-101 en tareas de pick-and-place, agarre y colocación en contenedores u organizadores.
- Ejecución de instrucciones condicionales sencillas del tipo "si el cubo es rojo, ponlo en el cubo blanco", según el dataset de evaluación empleado.
- Integración con el ecosistema LeRobot mediante `SmolVLAPolicy` y sus pre/post-procesadores estándar.
- Participación en pipelines de aprendizaje federado con Flower (capacidad del proceso de entrenamiento, no del modelo en inferencia).
- Soporte multilingüe: no disponible; solo se declara inglés.
- Tool calling, modo thinking, visión general, audio o agentes multi-paso: no disponibles como capacidades documentadas de este checkpoint.

## Casos de uso

- Investigación en aprendizaje federado para robótica: sirve como referencia reproducible de un ciclo FedProx con Flower sobre SmolVLA, útil para estudiar agregación de actualizaciones, pérdida proximal y heterogeneidad entre clientes.
- Prototipado de políticas de manipulación en laboratorio: permite cargar el checkpoint con LeRobot y evaluar el comportamiento en un brazo SO-100/SO-101 real con las tareas de los datasets de entrenamiento.
- Reproducción de experimentos académicos: el repositorio incluye metrics.json y un registro de procedencia que facilita auditar qué cifras corresponden a qué ejecución.
- Docencia sobre VLA y privacidad de datos: ilustra cómo entrenar con datos que permanecen en las máquinas de sus propietarios, sin rehosting en el Hub.
- Benchmark de infraestructura federada: con solo dos clientes y una ronda, es adecuado para medir latencia de comunicación, coste de agregación y estabilidad del entrenamiento antes de escalar.
- Base para futuros ajustes federados: al partir de smolvla_base y estar en Apache-2.0, puede reutilizarse como punto de partida en rondas adicionales con más clientes y datasets.
- Automatización de tareas de clasificación física sencilla (utensilios, cubos, piezas) en entornos controlados de laboratorio, siempre con supervisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las únicas métricas registradas son las de entrenamiento y evaluación del propio run federado:

| Metrica | Valor |
|---|---|
| Pérdida de evaluación compuesta | 0,1541 (256 ejemplos, Hupy440/Two_Cubes_and_Two_Buckets_v2) |
| Pérdida media de entrenamiento por cliente | 4,4934 (std 3,6132) |
| Norma media del gradiente por cliente | 16,9345 |
| Rondas de servidor registradas | 1 (métricas de cliente en ronda 0) |
| Clientes registrados | 2 |
| Épocas locales | 2 |
| Coeficiente proximal μ | 0,01 |
| Tasa de aprendizaje inicial | 0,0001 |
| Tamaño de lote | 16 |

No se dispone de tasas de éxito en tareas reales ni de comparación con el modelo base bajo el mismo protocolo de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 450 millones de parámetros, en fp32 los pesos ocupan aproximadamente 1,8 GB y en bf16/fp16 unos 0,9 GB; a ello hay que sumar el codificador visual, los buffers de preprocesado y las imágenes de entrada.
- GPU recomendadas: no documentadas. Por tamaño, una GPU consumer con 8 GB o más debería alojar el modelo en precisión reducida; para entrenamiento federado local se recomienda al menos 16-24 GB (RTX 4090, A5000, A100).
- Cabe en GPU consumer: previsiblemente sí, en tarjetas con 8 GB o más, aunque el dato no está confirmado por el autor.
- Opciones de despliegue: LeRobot con el extra `smolvla` (`pip install 'lerobot[smolvla]'`) es la vía documentada; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no aplican directamente a un pipeline de robótica.
- Latencia y throughput: no disponibles. El tamaño del repositorio (118 GB) sugiere que incluye artefactos de entrenamiento además de los pesos, por lo que la descarga completa no es necesaria para inferencia.
- El control robótico en tiempo real impone requisitos adicionales de latencia por paso de control que no se cuantifican en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ivelin/zk0-smolvla-fl | 450 M | no disponible | Federado (Flower, FedProx) sobre smolvla_base | Apache-2.0 | Hugging Face, 137 descargas |
| lerobot/smolvla_base | no disponible en la informacion | no disponible | Preentrenamiento centralizado | Apache-2.0 | Hugging Face (modelo base) |
| Otros VLA de manipulación (p. ej. familias OpenVLA o pi0) | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |

La comparación cuantitativa con alternativas no puede establecerse con los datos proporcionados: no hay benchmarks comunes ni métricas de éxito en tareas reales para este checkpoint.

## Limitaciones y advertencias

- Entrenamiento mínimo: una ronda de servidor y dos clientes no permiten esperar convergencia ni generalización; el modelo debe tratarse como prueba de concepto.
- Alta varianza entre clientes: la desviación típica de la pérdida de entrenamiento (3,61) es del mismo orden que la media (4,49), lo que indica una heterogeneidad muy marcada entre los dos clientes registrados.
- La pérdida de evaluación (0,1541) se calculó sobre un único dataset y 256 ejemplos, por lo que no es representativa del rendimiento general.
- Riesgo de sobreajuste a las tareas concretas de los datasets de entrenamiento (pick-and-place de objetos específicos); no hay evidencia de generalización a objetos, cámaras o entornos nuevos.
- Sesgos: no documentados. Los datasets comunitarios pueden contener sesgos de iluminación, disposición de mesa, tipo de robot y vocabulario de instrucciones que se trasladan al modelo.
- Riesgo de alucinación en el sentido de generar secuencias de acción plausibles pero incorrectas o inseguras; requiere supervisión humana y límites de par/velocidad en el robot.
- Idioma: solo se declara inglés; las instrucciones en castellano no están soportadas oficialmente.
- Licencia: los pesos son Apache-2.0, pero los datasets de entrenamiento conservan sus propias licencias. Uno de ellos (olingoudey/so101_stationary_mug445) no declara licencia y otro (KeisukeSato1024/so101_pp_green_box) ya no está disponible, lo que complica la trazabilidad legal para uso comercial.
- El aviso de la model card sobre cifras retiradas de versiones anteriores obliga a citar únicamente las métricas de metrics.json.
- El tamaño del repositorio (118 GB) puede encarecer el almacenamiento y la descarga; conviene descargar solo los ficheros de pesos necesarios.
- No hay garantías de soporte ni mantenimiento del proyecto más allá del repositorio zk0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ivelin/zk0-smolvla-fl
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Repositorio del proyecto: https://github.com/ivelin/zk0
- Dataset de evaluación: https://huggingface.co/datasets/Hupy440/Two_Cubes_and_Two_Buckets_v2
- Dataset de entrenamiento (ejemplo): https://huggingface.co/datasets/VoicAndrei/so100_cubes_three_cameras
- Framework Flower: https://flower.ai
- LeRobot: https://github.com/huggingface/lerobot
