# ishika/Cosmos3-Edge-SO101-Busybox-FD-600eps-step846-20261203

## Resumen

Cosmos3-Edge-SO101-Busybox-FD-600eps-step846 es un ajuste fino (fine-tuning) del generador Cosmos3-Edge de NVIDIA, orientado especificamente a la prediccion de dinamica directa (forward dynamics) en robótica. El modelo toma un estado observado de un brazo robotico SO101 junto con una secuencia de acciones de control y genera el video de los fotogramas futuros resultantes, lo que permite simular el efecto de las acciones antes de ejecutarlas en el robot real. Lo publica el usuario ishika sobre la base nvidia/Cosmos3-Edge.

Se trata de un modelo de 3.369.657.024 parametros (aproximadamente 3,4 mil millones) empaquetado en safetensors y distribuido con la libreria cosmos-framework. El checkpoint corresponde a la actualizacion de optimizador numero 846 de una campana de entrenamiento de 1.000 pasos, exportado como media movil exponencial (EMA) y fijado el 3 de diciembre de 2026. El entrenamiento se realizo al 100% sobre datos de forward dynamics del entorno RLBench con el robot SO101.

Su relevancia radica en que proporciona un modelo world-model especializado y reproducible para una tarea concreta de manipulacion (pulsar un boton verde en una BusyBox), con metricas de evaluacion publicadas sobre 100 episodios retenidos y con el codigo de inferencia empaquetado. No es un modelo de lenguaje general, sino un componente de simulacion visual para pipelines de robotica y aprendizaje por refuerzo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Generador de video Cosmos3 (cosmos3_omni) con VAE de video Wan2.2-TI2V-5B |
| Parametros totales | 3.369.657.024 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ventana de accion de 16 pasos, 16 fotogramas futuros) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robotica; prompt en formato JSON) |
| Licencia | openmdw1.1-license (OpenMDW 1.1) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 10,6 GB |
| Modelo base | nvidia/Cosmos3-Edge (revision 6afc1256321c3a8e623d89be3bc5117a1e90f96b) |
| Dataset de entrenamiento | AutoRLBench/so101_busybox_push_green_button_rollouts_20261123 (revision d774b61a8d331dabc245223acc9f94c9a2ad78a8) |
| Resolucion de imagen | 832x480 (rejilla de primer fotograma), camaras a 416x240 |
| FPS | 20 |
| Libreria | cosmos-framework |

## Arquitectura y entrenamiento

El modelo es un generador de video condicionado por acciones, construido sobre la arquitectura Cosmos3 en su variante Edge (aproximadamente 4B de parametros en el generador). Utiliza un VAE de video Wan2.2-TI2V-5B empaquetado (revision 921dbaf3f1674a56f47e83fb80a34bac8a8f203e) para codificar y decodificar fotogramas. La entrada se organiza como una rejilla de primer fotograma de 832x480 con cuatro celdas: camara superior (top), camara frontal (front), camara de muneca (wrist) y una celda inferior derecha en blanco. Cada camara se reescala a 416x240. Las acciones se suministran como 16x6 controles en el orden shoulder_pan.pos, shoulder_lift.pos, elbow_flex.pos, wrist_flex.pos, wrist_roll.pos y gripper.pos, dividiendo los controles crudos entre 100.

El entrenamiento se realizo al 100% sobre forward dynamics, con batch de 250 por GPU y 2.000 global, distribuido en dos nodos con cuatro GPU GB200 cada uno (prioridad P2). El linaje del optimizador retiene 1.692.000 ventanas de entrenamiento observadas, de las cuales 218.013 son validas, lo que equivale a 7,761 epochs de ventana. El subconjunto de entrenamiento mayor contiene 4.900 episodios tras retener 100 episodios de validacion (IDs 25, 75, ..., 4975). El checkpoint subido es una exportacion EMA tras 846 actualizaciones de optimizador, mientras que la campana original de 1.000 actualizaciones continua de forma independiente.

## Capacidades

- Prediccion de dinamica directa: dado un estado visual (tres camaras) y una secuencia de 16 acciones de control, genera los 16 fotogramas futuros correspondientes.
- Simulacion visual de manipulacion robotica sobre el brazo SO101 en el entorno RLBench.
- Generacion de video condicionada por acciones con 30 pasos de muestreo y guidance de 1.0.
- Soporte de prompt en formato JSON dentro de la peticion de inferencia.
- Integracion con el framework NVIDIA Cosmos (commit de framework probado ef8a399c48c2e04d070e23d62c1287bfaa4b677b).
- No soporta tool calling, agentes multi-paso ni capacidades multilingues de texto: es un modelo de video para robotica.
- No dispone de modo thinking, vision general ni audio.

## Casos de uso

- Validacion de politicas de control antes de ejecutarlas en el robot fisico: el modelo predice el video de la trayectoria resultante de una secuencia de acciones, lo que permite descartar comandos peligrosos o ineficaces sin riesgo sobre el hardware.
- Entrenamiento de modelos de politica por refuerzo en simulacion: las predicciones de forward dynamics pueden alimentar bucles de RL donde el agente aprende a pulsar el boton verde sin necesidad de un simulador fisico completo.
- Deteccion de anomalias en ejecucion: comparando el video real con el predicho por el modelo ante las mismas acciones, se puede detectar desviaciones (fallos de agarre, colisiones) y activar paradas de seguridad.
- Aumento de datos para robotica: generar rollouts sinteticos de la tarea BusyBox para ampliar el dataset de entrenamiento de politicas con variaciones controladas.
- Investigacion en world models: banco de pruebas reproducible para estudiar la calidad de la prediccion visual condicionada por acciones con metricas publicadas (PSNR, dPSNR, SSIM).
- Evaluacion comparativa de checkpoints: el modelo sirve como referencia de un paso concreto (846) para comparar snapshots intermedios de la misma campana de entrenamiento.

## Benchmarks y rendimiento

Evaluacion sobre los 800 fotogramas fijos de 100 episodios retenidos (semilla 20261202 + ID global de ventana; 16 fotogramas futuros, tres vistas, 30 pasos, guidance 1.0):

| Metrica | Valor | Desviacion tipica entre ventanas |
|---|---|---|
| PSNR (dB) | 24,6432 | 2,9635 |
| dPSNR (dB) | 19,8569 | 3,2595 |
| SSIM | 0,8414 | 0,0455 |
| PSNR repitiendo primer fotograma (dB) | 23,7765 | 5,6437 |
| Ganancia de PSNR sobre estatico (dB) | 0,8667 | 3,3815 |

La perdida de flow-matching con ruido fijo (mean fixed-noise flow-matching loss) es de 0,52101051 (menor es mejor). La evaluacion historica del paso 500 se registra por separado en historical_step500_evaluation.json. No se dispone de comparaciones con otros modelos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 10,6 GB y el modelo tiene 3,37 mil millones de parametros, por lo que la inferencia en precision nativa requerira previsiblemente mas de 10 GB de VRAM, aunque no se confirma en la informacion.
- GPU recomendadas: el entrenamiento se realizo con GPU GB200; el entorno de inferencia probado es el entorno GPU compatible de Cosmos Framework.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; no se indica que quepa en RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: NVIDIA Cosmos Framework (repositorio oficial) con sus dependencias CUDA; script infer.py incluido en el repositorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.
- Dependencias: VAE de video Wan2.2-TI2V-5B empaquetado y revisiones fijas del modelo base y del dataset.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros modelos de forward dynamics comparables ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- Modelo altamente especializado: solo predice forward dynamics del robot SO101 en la tarea BusyBox (pulsar el boton verde); no es un modelo de proposito general.
- Entrenado con un unico dataset de 4.900 episodios de entrenamiento tras el holdout; el rendimiento fuera de esa distribucion (otras tareas, objetos o robots) no esta garantizado.
- La ganancia de PSNR sobre la repeticion estatica del primer fotograma es de solo 0,87 dB, lo que indica que la prediccion de movimiento aporta una mejora modesta frente a una linea base estatica.
- Riesgo de alucinacion visual: como generador de video, puede producir fotogramas plausibles pero fisicamente incorrectos; no debe usarse como unica fuente de verdad para control de seguridad.
- Sesgos conocidos: no documentados en la informacion disponible.
- Limitaciones de idioma: no aplica (no es un modelo de texto); el prompt se suministra en formato JSON.
- Licencia OpenMDW 1.1: es necesario revisar sus terminos para uso comercial; la model card incluye los archivos de licencia y procedencia upstream.
- Checkpoint intermedio (paso 846 de 1.000): la campana original continua, por lo que pueden aparecer versiones mas entrenadas.
- El modelo base es nvidia/Cosmos3-Edge, sujeto a su propia licencia y condiciones de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ishika/Cosmos3-Edge-SO101-Busybox-FD-600eps-step846-20261203
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Edge
- Framework NVIDIA Cosmos: https://github.com/NVIDIA/cosmos-framework
- Dataset de entrenamiento: https://huggingface.co/datasets/AutoRLBench/so101_busybox_push_green_button_rollouts_20261123
- Informe de snapshots intermedios: https://huggingface.co/datasets/ishika/so101-busybox-cosmos3-edge-fd-evaluations-20261202/blob/main/intermediate_snapshots/README.md
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- VAE Wan2.2-TI2V-5B: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
