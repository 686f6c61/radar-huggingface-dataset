# Dexverse-CSI/DexJoCo-X_combined_OPFA_smolvla_full

## Resumen

DexJoCo-X_combined_OPFA_smolvla_full es un checkpoint de politica robotica desarrollado por Dexverse-CSI que combina tareas de manipulacion diestra con un brazo y con dos brazos en un unico modelo, entrenado sobre el framework SmolVLA y la representacion de accion OPFA. El modelo actua sobre un espacio de manos DexJoCo-X compartido y cubre las 42 celdas (tarea, mano) del benchmark DexJoCo-X, con 30.000 pasos de entrenamiento.

El checkpoint contiene 450.097.062 parametros y ocupa 0,9 GB en el repositorio del Hub. La innovacion principal es el enfoque cross-embodiment: una sola politica se emplea tanto en configuraciones de un brazo como en bimanuales, operando en las 32 coordenadas principales del espacio latente OPFA en lugar del latente completo de 1024 dimensiones, lo que constituye una desviacion explicita respecto al articulo original.

Los resultados publicados en la model card son modestos: 395/1050 episodios exitosos (37,6 %) en las 21 celdas de un brazo y 119/1050 (11,3 %) en las 21 celdas bimanuales, con 50 episodios por celda. Es relevante ahora como punto de partida reproducible para investigacion en politicas VLA cross-embodiment y como referencia para comparar variantes de representacion de accion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en SmolVLA (politica vision-lenguaje-accion) |
| Parametros totales | 450.097.062 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | no disponible (modelo de robotica, no de texto) |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoint LeRobot `pretrained_model`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura SmolVLA, una politica vision-lenguaje-accion que procesa observaciones visuales y consignas de tarea para predecir acciones continuas. La cabeza de accion no opera directamente sobre el espacio articular o el latente bruto de 1024 dimensiones, sino sobre las 32 coordenadas principales del latente OPFA, lo que reduce la dimension efectiva de salida y unifica las representaciones entre manos y configuraciones.

El entrenamiento cubre las 42 celdas (tarea, mano) del benchmark DexJoCo-X, incluidas 21 de un brazo y 21 bimanuales, durante 30.000 pasos. La model card no detalla el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Los espacios de mano asociados son DexJoCo-X_OPFA_space_combined_right_full y DexJoCo-X_OPFA_space_combined_left_full, ambos enlazados desde la ficha del autor.

## Capacidades

- Generacion de acciones motoras para manipulacion diestra en robotica.
- Control de configuraciones de un solo brazo y de dos brazos con una misma politica (cross-embodiment).
- Ejecucion de tareas guiadas por observacion visual y consigna de tarea dentro del framework SmolVLA.
- Operacion en el espacio latente OPFA reducido a 32 coordenadas principales.
- Integracion con el ecosistema LeRobot como checkpoint `pretrained_model`.
- No se documentan capacidades de generacion de texto, razonamiento simbolico, codigo, vision general, tool calling ni agentes.

## Casos de uso

- Investigacion en politicas VLA cross-embodiment: usar el checkpoint como linea base para medir el efecto de unificar tareas de uno y dos brazos en una sola politica dentro del benchmark DexJoCo-X.
- Evaluacion reproducible de representaciones de accion: al actuar en 32 coordenadas OPFA en vez de 1024, permite comparar variantes de compresion del latente sobre las mismas 42 celdas.
- Prototipado de manipulacion diestra de un brazo: cargar el checkpoint en LeRobot y evaluar las 21 celdas de un brazo, donde el autor reporta un 37,6 % de exito.
- Estudio de cuellos de botella bimanuales: las 21 celdas bimanuales con un 11,3 % de exito sirven para analizar donde falla el control coordinado de dos manos.
- Base para fine-tuning por tarea: partir de los pesos entrenados en las 42 celdas y ajustar en una tarea concreta con datos propios.
- Comparacion de frameworks de despliegue: validar la integracion del checkpoint en pipelines de LeRobot frente a alternativas de inferencia para politicas VLA.
- Analisis de transferencia entre manos: emplear los espacios OPFA izquierdo y derecho enlazados para estudiar la transferencia de politicas entre configuraciones.

## Benchmarks y rendimiento

| Categoria | Celdas | Episodios exito / total | Tasa de exito |
|---|---|---|---|
| Un brazo | 21 | 395 / 1050 | 37,6 % |
| Bimanual | 21 | 119 / 1050 | 11,3 % |

Cada celda se evalua con 50 episodios. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 450 millones de parametros, en fp32 los pesos ocupan aproximadamente 1,8 GB y en fp16/bf16 unos 0,9 GB, a lo que se sumaria el coste del encoder visual y del preprocesado de observaciones.
- GPU recomendadas: no disponible en la model card.
- Cabe en GPU consumer: no confirmado, pero por tamano de pesos es plausible en tarjetas con 8-12 GB de VRAM; no disponible dato oficial.
- Opciones de despliegue: checkpoint LeRobot `pretrained_model`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DexJoCo-X_combined_OPFA_smolvla_full | 450.097.062 | no disponible | 37,6 % un brazo; 11,3 % bimanual | no disponible | Hugging Face (Dexverse-CSI) |
| SmolVLA base | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |
| Otras variantes DexJoCo-X del autor | no disponible | no disponible | no disponible | no disponible | espacios OPFA izquierdo y derecho enlazados en la model card |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Tasa de exito bimanual baja (11,3 %), lo que limita su uso directo en produccion para tareas con dos manos.
- Tasa de exito de un brazo del 37,6 %, insuficiente para despliegues autonomos sin supervision.
- La politica actua sobre 32 coordenadas del latente OPFA en lugar del latente completo de 1024 dimensiones, una desviacion explicita respecto al articulo original que puede afectar la comparabilidad de resultados.
- Licencia no disponible: no se puede confirmar el uso comercial ni las condiciones de redistribucion.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no aplica como modelo de texto, pero no se documenta la robustez ante observaciones fuera de distribucion.
- Limitaciones de contexto o idioma: no disponible; las consignas de tarea no especifican cobertura linguistica.
- Al no existir benchmarks estandar publicados, la evaluacion se limita a las tasas de exito del benchmark propio del autor.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion externa conocida.

## Enlaces

- Hugging Face: https://huggingface.co/Dexverse-CSI/DexJoCo-X_combined_OPFA_smolvla_full
- Espacio de mano derecho: https://huggingface.co/Dexverse-CSI/DexJoCo-X_OPFA_space_combined_right_full
- Espacio de mano izquierdo: https://huggingface.co/Dexverse-CSI/DexJoCo-X_OPFA_space_combined_left_full
