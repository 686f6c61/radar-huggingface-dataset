# Dongkkka/GR00T-SH5-Tape-Peanut-ThreeCam-TTG-Tactile-12k-20261216

## Resumen

GR00T-SH5-Tape-Peanut-ThreeCam-TTG-Tactile-12k es un modelo de robotica basado en el backbone NVIDIA GR00T-N1.7-3B, afinado por el usuario Dongkkka para una tarea concreta de manipulacion: recoger cinta y cacahuetes con un robot SH5. El paquete de inferencia incluye el backbone vision-lenguaje congelado completo y un "action expert" entrenado especificamente para predecir trayectorias de articulaciones a partir de observaciones multimodales (tres camaras y sensores tactiles).

El modelo resuelve el problema de generar acciones motoras continuas para un robot de 54 articulaciones, usando como entrada imagenes de tres camaras (cabeza, muñeca izquierda y muñeca derecha), 45 canales tactiles por mano y una instruccion de tres palabras. Predice 40 fotogramas de objetivos articulares absolutos a 30 Hz junto con el tiempo hasta completar la tarea (TTG).

Es relevante como ejemplo de fine-tuning de un modelo fundacional de robotica sobre una tarea industrial o de laboratorio muy acotada, con integracion de modalidad tactil y estimacion de tiempo hasta meta. El repositorio ocupa 12,6 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone vision-lenguaje GR00T-N1.7-3B congelado + action expert entrenado |
| Parametros totales | No disponible (modelo base de 3B; el action expert anade parametros no especificados) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (instrucciones de tres palabras; idioma no especificado) |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Entradas | 3 camaras (cam_left_head, cam_left_wrist, cam_right_wrist), 54 posiciones articulares, 45 canales tactiles por mano, instruccion de 3 palabras |
| Salidas | 40 fotogramas de 54 objetivos articulares absolutos a 30 Hz + tiempo hasta meta (TTG) |
| Frecuencia de control | 30 Hz |
| Tamano del repositorio | 12,6 GB |
| Checkpoint recomendado | checkpoint-12000 |

## Arquitectura y entrenamiento

El modelo parte del backbone NVIDIA GR00T-N1.7-3B, que actua como torre vision-lenguaje congelada durante el afinado. Sobre el se entrena un action expert que procesa la representacion compartida de las tres camaras en el orden cam_left_head, cam_left_wrist y cam_right_wrist, junto con las 54 posiciones articulares, los 45 canales tactiles por mano y la instruccion textual, y produce una secuencia de 40 fotogramas de objetivos articulares absolutos a 30 Hz mas una prediccion de tiempo hasta meta.

El entrenamiento se dividio en dos fases. La torre visual se entreno durante 1.000 actualizaciones de MaskKL usando mascaras de la camara de cabeza. El action expert se entreno durante 12.000 actualizaciones con tamano de lote 128, tasa de aprendizaje maxima 2e-4, 1.000 pasos de calentamiento y decaimiento coseno. Los datos provienen de las tareas 1059, 1060, 1071 y 1072, con 323 episodios de entrenamiento y 36 episodios reservados. El checkpoint final fue el de menor perdida de validacion; el estado del optimizador se excluye del paquete.

La evaluacion sobre 108 observaciones reservadas, cada 3.000 pasos, alcanzo un minimo de MSE de flujo de accion mas 0,1 veces la perdida Huber normalizada de TTG de 0,01160087. El autor advierte explicitamente de que esta metrica de entrenamiento no demuestra exito fisico en la tarea y que las mascaras de segmentacion estan pendientes de revision humana.

## Capacidades

- Generacion de trayectorias motrices continuas: predice 40 fotogramas de 54 objetivos articulares absolutos a 30 Hz.
- Estimacion de tiempo hasta meta (TTG) como salida auxiliar.
- Fusion multimodal: combina tres vistas de camara, estado articular y senales tactiles.
- Control guiado por instruccion textual corta (tres palabras).
- Integracion tactil: 45 canales por mano procesados junto con vision y estado.
- Inferencia en un unico paquete: backbone congelado y action expert incluidos.
- No se documentan capacidades de generacion de texto libre, razonamiento simbolico, codigo, tool calling ni agentes multi-paso.

## Casos de uso

- Manipulacion de laboratorio repetitiva: el modelo puede ejecutar la tarea de recoger cinta y cacahuetes en un banco de pruebas con el robot SH5, usando las tres camaras y la retroalimentacion tactil para ajustar la presion de agarre.
- Generacion de politicas de agarre con tacto: los 45 canales por mano permiten detectar contacto y deslizamiento, utiles en tareas donde la vision sola no basta para confirmar el agarre.
- Control a 30 Hz en lazo cerrado: la prediccion de 40 fotogramas a 30 Hz proporciona un horizonte de planificacion de aproximadamente 1,33 segundos, adecuado para control reactivo en manipulacion de objetos pequenos.
- Estimacion de tiempo hasta meta para supervision: la salida TTG puede usarse para monitorizar el progreso de la tarea y disparar recuperaciones cuando el tiempo estimado crece.
- Base para fine-tuning en tareas cercanas: al incluir el backbone GR00T-N1.7-3B congelado, sirve como punto de partida para reentrenar el action expert en tareas de recogida similares.
- Evaluacion offline de politicas: el checkpoint y las estadisticas incluidas permiten reproducir la evaluacion sobre observaciones reservadas antes de desplegar en hardware.
- Investigacion en fusion visio-tactil: util como referencia para estudiar como se combinan mascaras de segmentacion, camaras de muñeca y senales tactiles en un transformer de robotica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato de rendimiento reportado por el autor es la metrica de evaluacion interna:

| Metrica | Valor |
|---|---|
| MSE de flujo de accion + 0,1 x Huber normalizado de TTG (minimo sobre 108 observaciones reservadas, cada 3.000 pasos) | 0,01160087 |
| Episodios de entrenamiento | 323 |
| Episodios reservados | 36 |
| Observaciones de evaluacion | 108 |

El autor indica que esta metrica no establece exito fisico en la tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 12,6 GB en safetensors, lo que sugiere un requisito de al menos 12-16 GB en precision nativa, y mas si se anaden buffers de inferencia y procesadores.
- GPU recomendadas: no disponibles; por el tamano del paquete, GPUs con 16 GB o mas (RTX 4080/4090, A10, L4) serian el minimo razonable, y A100/H100 para mayor margen.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) y RTX 4080 (16 GB) en precision nativa; no confirmado por el autor.
- Opciones de despliegue: el autor indica cargar checkpoint-12000 con la implementacion SH5 GR00T enlazada en el README, junto con su procesador, IDs de embodiment y estadisticas incluidas. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La frecuencia de control objetivo es 30 Hz, pero no se reportan tiempos de inferencia medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GR00T-SH5-Tape-Peanut-ThreeCam-TTG-Tactile-12k | Backbone 3B + action expert (no especificado) | No disponible | Metrica interna 0,01160087 (no comparable con benchmarks estandar) | No disponible | Hugging Face, 0 descargas |
| nvidia/GR00T-N1.7-3B | 3B | No disponible | No disponible en la informacion proporcionada | No disponible | Modelo base en Hugging Face |
| Otros fine-tunes de GR00T | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base, ya que no se dispone de datos de otros fine-tunes equivalentes ni de benchmarks comunes.

## Limitaciones y advertencias

- Entrenado para una tarea muy concreta (tareas 1059, 1060, 1071 y 1072 de recogida de cinta y cacahuetes); no se espera generalizacion fuera de ese dominio sin reentrenamiento.
- La metrica reportada (0,01160087) es una perdida de entrenamiento y no demuestra exito fisico en el robot; el autor lo advierte explicitamente.
- Las mascaras de segmentacion usadas en el entrenamiento visual estan pendientes de revision humana.
- Licencia no disponible: no se puede confirmar el uso comercial ni las condiciones de redistribucion.
- Idiomas no disponibles: la instruccion es de tres palabras y no se especifica el idioma ni el vocabulario.
- No se documentan sesgos, riesgos de alucinacion ni comportamiento fuera de distribucion.
- El paquete excluye el estado del optimizador, por lo que no permite reanudar el entrenamiento tal cual.
- Requiere la implementacion SH5 GR00T especifica enlazada en el README, con su procesador, IDs de embodiment y estadisticas; no es un modelo directamente desplegable en frameworks estandar.
- Riesgo de sobreajuste a las condiciones de iluminacion, camaras y robot SH5 usadas en la recogida de datos.

## Enlaces

- Hugging Face: https://huggingface.co/Dongkkka/GR00T-SH5-Tape-Peanut-ThreeCam-TTG-Tactile-12k-20261216
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Implementacion SH5 GR00T (commit enlazado en el README): https://github.com/DonggeonKim1012/Isaac-GR00T/commit/822fe7aceb27a62df60b054bc9521b5b3880da54
