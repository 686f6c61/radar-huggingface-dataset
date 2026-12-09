# learner1119/gr00t-n1.7-posco-round-dart-mujoco-v4-50k

## Resumen

gr00t-n1.7-posco-round-dart-mujoco-v4-50k es un ajuste fino (fine-tuning) del modelo fundacional de robotica GR00T N1.7-3B de NVIDIA, publicado por el usuario learner1119 en Hugging Face. El modelo esta especializado en tareas de manipulacion bimanual sobre bandejas para el entorno industrial de POSCO: la mano derecha coloca un saggar cuadrado en la bandeja derecha y la mano izquierda coloca un saggar redondo (cuenco pequeno) en la bandeja izquierda. Se trata, por tanto, de un modelo de politica visuomotora (vision-language-action, VLA) orientado a control de robot, no de un modelo de lenguaje general.

El ajuste se ha realizado sobre el dataset `learner1119/posco_square_round_tray_mp_dart_mujoco`, compuesto por 150 episodios (75 por tarea) renderizados en MuJoCo a 10 fps, con objetos distribuidos sobre una rejilla de 5 x 5. El entrenamiento cubre 50.000 pasos con checkpoints cada 10.000, usando 54 articulaciones absolutas (ambos brazos y ambas manos), horizonte de accion de 30 y tres camaras (cam_head, cam_wrist_left, cam_wrist_right). La relevancia actual radica en que ejemplifica el flujo de trabajo de especializacion de modelos VLA fundacionales para tareas industriales concretas mediante fine-tuning ligero con el backbone congelado.

El repositorio ocupa 12,6 GB y contiene unicamente pesos en formato safetensors (checkpoints solo de modelo, sin estado del optimizador). No se dispone de informacion sobre licencia, idiomas ni pipeline en los metadatos publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action) basada en GR00T N1.7-3B de NVIDIA; backbone Cosmos-Reason2-2B |
| Parametros totales | 3B (modelo base GR00T N1.7-3B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de GR00T N1.7-3B, un modelo fundacional de robotica de NVIDIA que combina un backbone vision-language (Cosmos-Reason2-2B) con un cabezal de accion para generar comandos motores. En este ajuste, el VLM y el codificador de vision permanecen congelados; solo se entrena la parte de politica de accion. La configuracion de modalidad se define en `gr00t_ffw_sh5_posco_h30_config.py` y el `modality.json` debe colocarse en la carpeta `meta/` del dataset.

El entrenamiento se realizo durante 50.000 pasos con semilla 42, learning rate 1e-4, warmup de 0,05, weight decay de 1e-5 y batch global de 32, sobre una unica GPU NVIDIA B200. Se empleo la etiqueta de embodiment NEW_EMBODIMENT y el codigo de la rama n1.7-doyoung-h100 del repositorio KimDoYoung1997/Isaac-GR00T. El dataset de entrenamiento contiene 150 episodios de datos DART A (2-3 empujones fuera de la trayectoria por episodio), renderizados en MuJoCo a 10 fps con objetos distribuidos sobre una rejilla de 5 x 5. No se especifica el numero total de tokens ni si hubo RLHF o DPO, ya que no es un modelo de lenguaje.

## Capacidades

- Generacion de acciones motoras bimanuales para 54 articulaciones absolutas (ambos brazos y ambas manos).
- Control visuomotor a partir de tres camaras: cam_head, cam_wrist_left y cam_wrist_right.
- Prediccion con horizonte de accion de 30 pasos.
- Ejecucion de dos tareas concretas de manipulacion: colocacion de saggar cuadrado en bandeja derecha y saggar redondo en bandeja izquierda.
- Robustez ante perturbaciones leves derivada del entrenamiento con datos DART A (empujones fuera de trayectoria).
- No se documentan capacidades de tool calling, agentes, razonamiento multilingue ni modo thinking.

## Casos de uso

- Automatizacion de linea de bandejas en entorno industrial: el modelo puede gobernar una politica bimanual que coloque piezas cuadradas y redondas en sus bandejas correspondientes, aprovechando el horizonte de accion de 30 para trayectorias suaves.
- Investigacion en aprendizaje por imitacion: sirve como punto de partida reproducible (semilla 42, hiperparametros documentados) para estudiar el efecto del fine-tuning sobre un VLA fundacional.
- Evaluacion de robustez ante perturbaciones: los datos DART A permiten probar la resistencia del modelo a empujones fuera de trayectoria en simulacion MuJoCo.
- Benchmarking de politicas bimanuales: util como referencia para comparar arquitecturas VLA en tareas de pick-and-place con dos brazos.
- Desarrollo de pipelines de simulacion a real: el modelo puede integrarse en flujos Isaac-GR00T para validar politicas antes de transferirlas a hardware fisico.
- Docencia y prototipado en robotica: el repositorio incluye configuracion de modalidad y dataset, lo que facilita reproducir el entrenamiento en entornos academicos con una sola GPU de gran capacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base es de 3B parametros y el repositorio pesa 12,6 GB, por lo que se requiere al menos una GPU con 16-24 GB para pesos en precision completa o mixta.
- GPU recomendadas: NVIDIA B200 (usada en entrenamiento); para inferencia se puede emplear A100 o H100.
- Cabe en GPU consumer: no confirmado; previsiblemente en RTX 4090 (24 GB) con cuantizacion, aunque no se documenta soporte.
- Opciones de despliegue: el codigo de referencia es Isaac-GR00T (rama n1.7-doyoung-h100); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| gr00t-n1.7-posco-round-dart-mujoco-v4-50k | 3B (base) | no disponible | no disponible | Hugging Face (0 descargas) |
| nvidia/GR00T-N1.7-3B | 3B | no disponible | no disponible | Hugging Face (modelo base) |
| Alternativas VLA de tamano similar | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo con otros modelos VLA en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: solo cubre dos tareas concretas de colocacion de saggares en bandejas; no generaliza a otras tareas sin reentrenamiento.
- Entrenado exclusivamente en simulacion MuJoCo: el rendimiento en hardware real no esta validado y puede degradarse por la brecha sim2real.
- Dataset limitado a 150 episodios y 10 fps, lo que puede limitar la diversidad de situaciones cubiertas.
- Riesgo de sobreajuste a la distribucion de objetos en rejilla 5 x 5 y a las condiciones de iluminacion y camaras del simulador.
- La licencia no esta declarada, por lo que no se puede confirmar el uso comercial; ademas, hereda las restricciones del modelo base GR00T N1.7-3B de NVIDIA.
- Los archivos `config.json` y `processor_config.json` referencian el backbone mediante una ruta de servidor; es necesario cambiarla a `nvidia/Cosmos-Reason2-2B` o a una copia local para poder cargar el modelo.
- No se documentan sesgos linguisticos ni de otro tipo, al no ser un modelo de lenguaje; el riesgo principal es el fallo de politica motora en entornos no vistos.
- Sin descargas ni likes en el momento de la consulta, lo que implica ausencia de validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-round-dart-mujoco-v4-50k
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Dataset de entrenamiento: https://huggingface.co/datasets/learner1119/posco_square_round_tray_mp_dart_mujoco
- Repositorio de codigo (rama n1.7-doyoung-h100): https://github.com/KimDoYoung1997/Isaac-GR00T
- Backbone VLM: https://huggingface.co/nvidia/Cosmos-Reason2-2B
