# learner1119/gr00t-n1.7-posco-tray-isaac

## Resumen

gr00t-n1.7-posco-tray-isaac es un fine-tune del modelo fundacional de robotica GR00T N1.7-3B de NVIDIA, publicado por el usuario learner1119 en Hugging Face. El modelo parte de la base de 3.000 millones de parametros de NVIDIA y se ha especializado en dos tareas concretas de manipulacion bimanual sobre el robot humanoide ROBOTIS FFW SH5 en un entorno industrial de POSCO: la mano derecha deposita una saggar cuadrada en la bandeja derecha y la mano izquierda coloca un cilindro gris en la bandeja izquierda.

El ajuste se ha realizado sobre el dataset posco_square_cylinder_tray_mp_isaac, compuesto por 100 episodios (50 por tarea) generados mediante planificacion de movimiento en MuJoCo, ejecutados con fisica PhysX de Isaac y renderizados en Isaac Sim. Se trata, por tanto, de un modelo de politica visuomotora (vision-language-action, VLA) para control de brazos y manos, no de un modelo de lenguaje generativo de proposito general.

Su relevancia es la de un ejemplo practico de adaptacion de un modelo fundacional abierto de robotica a una celula de trabajo industrial concreta mediante fine-tuning ligero: se congelan el VLM y el codificador visual, se entrena solo el cabezal de accion con 50.000 pasos y se emplea una etiqueta de embodiment nueva (NEW_EMBODIMENT) para el robot objetivo. El repositorio ocupa 12,6 GB y contiene unicamente pesos en formato safetensors, sin estado del optimizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en GR00T N1.7-3B (backbone VLM Cosmos-Reason2-2B + codificador visual + cabezal de accion entrenable) |
| Parametros totales | aproximadamente 3.000 millones (modelo base GR00T-N1.7-3B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | instrucciones en lenguaje natural (la frase de tarea); idiomas concretos no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (un directorio por checkpoint, solo modelo, sin optimizador) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de GR00T N1.7-3B de NVIDIA: un backbone vision-language basado en Cosmos-Reason2-2B que procesa las imagenes de camara y la instruccion en lenguaje natural, un codificador visual y un cabezal de accion que genera chunks de acciones. En este fine-tune se congelan el VLM y el codificador visual, de modo que el entrenamiento afecta unicamente al modulo de accion, lo que reduce drasticamente el coste computacional y el riesgo de olvido catastrofico en las capacidades perceptivas.

Los hiperparametros documentados son: action chunk de 30 pasos, batch de 32, learning rate 1e-4 con warmup del 5 % y decaimiento coseno, 50.000 pasos de entrenamiento, checkpoint cada 10.000 pasos y semilla 42. El espacio de estado y accion comprende 54 dimensiones: brazo izquierdo (7), brazo derecho (7), mano izquierda (20) y mano derecha (20), en posiciones articulares absolutas correspondientes a los indices 0-53 de las 57 dimensiones del dataset. Se emplean tres camaras (cam_head, cam_wrist_left, cam_wrist_right) y una etiqueta de embodiment NEW_EMBODIMENT para el robot ROBOTIS FFW SH5.

Los datos de entrenamiento son 100 episodios del dataset posco_square_cylinder_tray_mp_isaac, generados con planificacion de movimiento en MuJoCo y ejecutados con fisica PhysX en Isaac, con imagenes renderizadas en Isaac Sim. No se documenta el uso de RLHF ni DPO, algo esperable en un modelo de politica robotica.

## Capacidades

- Generacion de acciones de control bimanual para el robot ROBOTIS FFW SH5: 7 articulaciones por brazo y 20 por mano, en posiciones articulares absolutas.
- Ejecucion de dos tareas especificas de pick-and-place: saggar cuadrada en bandeja derecha con mano derecha y cilindro gris en bandeja izquierda con mano izquierda.
- Condicionamiento por instruccion en lenguaje natural (la frase de tarea) combinado con percepcion visual de tres camaras.
- Prediccion de chunks de accion de 30 pasos, lo que permite control a frecuencia reducida con interpolacion.
- Percepcion visual multi-camara (cabeza y ambas munecas).
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso generico, vision general, audio ni modo thinking; el modelo esta especializado en control motor.

## Casos de uso

- Automatizacion de una celula de ensamblaje POSCO: el modelo ejecuta las dos tareas de colocacion de saggar y cilindro en bandejas sobre el robot FFW SH5, sustituyendo la programacion manual de trayectorias por una politica aprendida condicionada por instruccion.
- Prototipado rapido de nuevas tareas de pick-and-place: al estar entrenado con un pipeline reproducible (MuJoCo + Isaac), sirve como plantilla para generar datos sinteticos y reentrenar el cabezal de accion para otras piezas o bandejas.
- Investigacion en modelos fundacionales de robotica: permite estudiar el efecto del fine-tuning con VLM congelado sobre un embodiment nuevo (NEW_EMBODIMENT) sin reentrenar el backbone completo.
- Validacion de pipelines de datos sinteticos: el modelo sirve para comprobar si las acciones planificadas en MuJoCo y ejecutadas en PhysX se transfieren correctamente a politica visual, midiendo la brecha sim-to-real.
- Benchmark interno de manipulacion bimanual: con 50 episodios por tarea y checkpoints cada 10.000 pasos, permite comparar curvas de aprendizaje y estabilidad entre configuraciones de chunk y learning rate.
- Demostraciones de laboratorio y docencia: un modelo de 3.000 millones de parametros con repositorio de 12,6 GB es manejable para experimentos en un solo nodo con GPU de 24-80 GB, adecuado para cursos de robotica aprendida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de aproximadamente 3.000 millones de parametros en safetensors (fp16/bf16) se necesitan del orden de 6-8 GB solo para pesos, mas memoria para el codificador visual y las tres camaras, por lo que se recomienda un minimo de 16-24 GB.
- GPU recomendadas: no documentadas por el autor; por tamano, encajan A100, H100, L40S, RTX 4090 y RTX A6000.
- Cabe en GPU de consumo: previsiblemente si en RTX 4090 (24 GB) y RTX 3090 (24 GB) en precision media; no confirmado por el autor.
- Opciones de despliegue: no documentadas; al ser un modelo de politica VLA con backbone Cosmos-Reason2-2B, el despliegue tipico requiere el stack de GR00T/Isaac y no es directamente compatible con llama.cpp u Ollama.
- Latencia y throughput: no disponibles.
- Nota de configuracion: config.json y processor_config.json referencian el backbone por una ruta de servidor; es necesario cambiarla a nvidia/Cosmos-Reason2-2B o a una copia local antes de cargar el modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gr00t-n1.7-posco-tray-isaac | ~3.000 M | no disponible | Politica VLA bimanual para FFW SH5 | no disponible | Hugging Face, 0 descargas |
| nvidia/GR00T-N1.7-3B | ~3.000 M | no disponible | Modelo fundacional VLA general | no disponible en la informacion | Hugging Face (modelo base) |
| Alternativas VLA open source (p. ej. OpenVLA, pi0) | no disponible | no disponible | Politica VLA general | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: solo cubre dos tareas concretas sobre un robot concreto; no generaliza a otras piezas, bandejas o embodiments sin reentrenamiento.
- Entrenado exclusivamente con datos sinteticos (MuJoCo + Isaac Sim); no se documenta validacion sim-to-real, por lo que el rendimiento en hardware fisico es incierto.
- El repositorio tiene 0 descargas y 0 likes, sin validacion externa ni resultados publicados.
- Licencia no disponible: no se puede confirmar el uso comercial; ademas, la licencia del modelo base NVIDIA GR00T N1.7 debe verificarse por separado.
- Los checkpoints contienen solo el modelo (sin estado del optimizador), lo que impide reanudar el entrenamiento exactamente desde un checkpoint.
- La configuracion apunta a una ruta de servidor para el backbone, lo que puede impedir la carga directa sin edicion manual.
- Riesgo de sobreajuste a las condiciones de iluminacion, camaras y disposicion fisica del dataset sintetico.
- No se documentan sesgos, idiomas soportados ni riesgos de alucinacion en el sentido de modelos de lenguaje; en un modelo de politica, el fallo se manifiesta como acciones incorrectas o inseguras.
- Uso en produccion: requiere validacion exhaustiva en entorno real, limites de seguridad fisica y supervision, dado que no hay evidencia publicada de robustez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-tray-isaac
- Dataset de entrenamiento: https://huggingface.co/datasets/learner1119/posco_square_cylinder_tray_mp_isaac
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Backbone VLM: https://huggingface.co/nvidia/Cosmos-Reason2-2B
