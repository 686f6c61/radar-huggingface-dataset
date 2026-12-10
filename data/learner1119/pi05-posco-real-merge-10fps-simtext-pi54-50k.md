# learner1119/pi05-posco-real-merge-10fps-simtext-pi54-50k

## Resumen

pi05-posco-real-merge-10fps-simtext-pi54-50k es un ajuste fino del modelo de robotica Pi0.5 (implementacion `pi05` de LeRobot 0.4.4, partiendo de `lerobot/pi05_base`) publicado por el usuario learner1119 en Hugging Face. El modelo esta especializado en una tarea concreta de manipulacion robotica bimanual sobre bandejas POSCO: la mano derecha coloca el saggar cuadrado en la bandeja derecha y la mano izquierda coloca el saggar redondo en la bandeja izquierda (tarea FFW SH5). No es un modelo de lenguaje general, sino una politica visuomotora entrenada con datos de teleoperacion de un robot real.

El entrenamiento se realizo sobre 161 episodios grabados a 10 fps, con textos de tarea identicos a los de simulacion, y utiliza un espacio de estado y accion de 54 dimensiones que cubre ambas articulaciones de brazo (7 por brazo) y ambas manos (20 por mano) como objetivos articulares absolutos. El modelo procesa tres camaras (cabeza y munecas izquierda y derecha) a 224 x 224 y predice chunks de 30 acciones (3 segundos a 10 fps).

La relevancia de esta ficha es acotada: se trata de un checkpoint de investigacion muy especifico, con cero descargas y cero likes en el momento de la consulta, sin licencia declarada ni resultados de benchmarks publicados. Resulta util como referencia para quienes trabajen con el ecosistema LeRobot y quieran reproducir o adaptar pipelines de ajuste fino de Pi0.5 sobre tareas de manipulacion bimanual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pi0.5 (implementacion `pi05` de LeRobot 0.4.4), politica visuomotora basada en modelo preentrenado `lerobot/pi05_base` |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | tokenizer_max_length 300 (texto de tarea) |
| Tipos de cuantizacion | no disponible (entrenamiento en bf16; no se documentan cuantizaciones para inferencia) |
| Idiomas soportados | no disponible (el modelo consume texto de tarea; el dataset usa textos en el mismo formato que simulacion) |
| Licencia | no disponible |
| Formato de pesos | carpeta `pretrained_model` de LeRobot con pesos, config y pre/post-procesadores (incluye estadisticas de normalizacion); formato de fichero no especificado |

Otros parametros relevantes documentados en la model card:

| Parametro | Valor |
|---|---|
| Dimension de estado | 54 (arm_l/r_joint1..7 + finger_l/r_joint1..20) |
| Dimension de accion | 54 (objetivos articulares absolutos) |
| max_state_dim / max_action_dim | 64 / 64 |
| Proyecciones de accion | mantienen las 32 columnas preentrenadas; el resto inicializan a cero |
| Camaras | cam_head, cam_wrist_left, cam_wrist_right (224 x 224) |
| chunk_size / n_action_steps | 30 / 30 (3 s a 10 fps) |
| Normalizacion | cuantilica de estado y accion |
| Episodios de entrenamiento | 161 (10 fps) |
| Pasos de entrenamiento | 50.000 |
| Batch size | 32 |
| Optimizador | AdamW, lr 2.5e-5, warm-up 1k, decaimiento coseno a 2.5e-6 |
| Precision | bf16 |
| Hardware de entrenamiento | 1 x NVIDIA B200 |
| Semilla | 42 |
| Checkpoints | cada 10.000 pasos (`checkpoint-<step>/`) |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/pi05_base`, la implementacion `pi05` de LeRobot 0.4.4 del modelo Pi0.5. Se trata de una politica visuomotora que combina observaciones visuales (tres camaras a 224 x 224) y estado propioceptivo con un texto de tarea, y produce secuencias de acciones articulares. La model card no detalla la arquitectura interna (tipo de backbone, mecanismo de atencion ni numero de parametros), por lo que esos datos deben consultarse en la documentacion de Pi0.5 y de LeRobot.

El ajuste fino se realizo sobre el dataset `learner1119/261209-POSCO-merge-10fps-sim-text`, con 161 episodios de teleoperacion real a 10 fps y textos de tarea identicos a los de simulacion. El espacio de estado y accion se fijo en 54 dimensiones (articulaciones de ambos brazos y dedos de ambas manos como objetivos absolutos), con `max_state_dim` y `max_action_dim` de 64. Un detalle tecnico destacable es que las proyecciones de accion de entrada y salida conservan las 32 columnas preentrenadas y el resto se inicializa a cero, lo que preserva parte del conocimiento del modelo base al adaptar la dimensionalidad. El entrenamiento duro 50.000 pasos con batch 32, AdamW a 2.5e-5 con decaimiento coseno hasta 2.5e-6, bf16 y una unica NVIDIA B200, guardando checkpoints cada 10.000 pasos. No se documenta en la model card el uso de RLHF, DPO ni otras fases de alineamiento.

## Capacidades

- Generacion de acciones de manipulacion bimanual: predice chunks de 30 acciones articulares absolutas (3 segundos a 10 fps) para ambos brazos y ambas manos.
- Percepcion visual multimodal: consume tres flujos de camara (cabeza, muneca izquierda, muneca derecha) a 224 x 224.
- Condicionamiento por lenguaje: utiliza el texto de tarea como instruccion (tokenizer_max_length 300).
- Ejecucion de una tarea especifica de pick-and-place sobre bandejas: saggar cuadrado a bandeja derecha con la mano derecha y saggar redondo a bandeja izquierda con la mano izquierda.
- Integracion con el ecosistema LeRobot mediante `PI05Policy.from_pretrained(path)` y `make_pre_post_processors(...)`.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, agentes, vision general, audio ni modo de pensamiento; es una politica robotica, no un modelo conversacional.

## Casos de uso

- Investigacion en manipulacion bimanual: servir como punto de partida o referencia para experimentos de colocacion de piezas en bandejas con dos brazos, aprovechando el chunk de 30 acciones para reducir la frecuencia de inferencia.
- Reproduccion de pipelines de ajuste fino de Pi0.5 en LeRobot: el checkpoint incluye config y pre/post-procesadores con estadisticas de normalizacion, lo que facilita replicar el flujo `from_pretrained` + procesadores en entornos de investigacion.
- Comparacion sim-a-real: al usar textos de tarea identicos a los de simulacion, el modelo permite estudiar la transferencia de politicas entrenadas en simulacion a datos reales de teleoperacion.
- Automatizacion de tareas de clasificacion de piezas en lineas de laboratorio: colocacion de saggares de distinta geometria en bandejas separadas, con camaras de muneca para precision en el agarre.
- Base para ajuste fino adicional: las proyecciones de accion inicializadas a cero sobre las 32 columnas preentrenadas permiten adaptar el modelo a nuevas dimensiones de estado/accion partiendo de este checkpoint.
- Docencia y formacion en robotica con LeRobot: ejemplo completo de configuracion de entrenamiento (pasos, batch, learning rate, normalizacion cuantilica) para ensenar el ciclo completo de ajuste de una politica visuomotora.
- Evaluacion de robustez con multiples camaras: el uso de camara de cabeza mas dos de muneca permite analizar el impacto de la percepcion egocentrica en tareas de colocacion precisa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (la model card no indica numero de parametros ni memoria necesaria).
- GPU de entrenamiento documentada: una NVIDIA B200, con 50.000 pasos, batch 32 y bf16.
- GPU recomendadas para inferencia: no disponible; por el hardware de entrenamiento (B200) y la ausencia de datos de tamano, no puede confirmarse que quepa en GPU de consumo.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el modelo esta pensado para cargarse mediante LeRobot (`PI05Policy.from_pretrained(path)` y `make_pre_post_processors(policy.config, pretrained_path=path)`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05-posco-real-merge-10fps-simtext-pi54-50k | no disponible | tokenizer_max_length 300 | sin benchmarks publicados | no disponible | Hugging Face (0 descargas, 0 likes) |
| lerobot/pi05_base | no disponible | no disponible | no disponible en la informacion | no disponible en la informacion | Hugging Face (modelo base de LeRobot) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con modelos de robotica comparables (por ejemplo, otras politicas de LeRobot o variantes de Pi0.5) en parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Especializacion extrema: el modelo esta ajustado para una unica tarea (FFW SH5 de bandejas POSCO) y no se espera que generalice a otras tareas sin ajuste adicional.
- Sin licencia declarada: la model card no especifica licencia, por lo que el uso comercial queda sin autorizacion explicita y debe consultarse con el autor.
- Sin datos de rendimiento: no hay benchmarks, metricas de exito ni evaluaciones publicadas; no puede afirmarse su fiabilidad en produccion.
- Riesgo de sobreajuste al entorno de captura: entrenado con 161 episodios de un robot y configuracion de camaras concretos (cam_head, cam_wrist_left, cam_wrist_right), por lo que cambios de iluminacion, camaras o calibracion pueden degradar el comportamiento.
- Dependencia de los pre/post-procesadores: la model card advierte de que siempre debe usarse `make_pre_post_processors`; omitirlos invalida la normalizacion cuantilica de estado y accion y produce salidas incorrectas.
- Riesgo de alucinacion en el sentido de acciones no validas: como politica visuomotora, puede generar trayectorias fisicamente invalidas o inseguras; requiere limites de seguridad y supervision en el robot.
- Idiomas: no se documenta soporte multilingue; el condicionamiento por texto usa el formato de tarea del dataset.
- Sin cuantizaciones documentadas: no se indica si existen versiones GGUF u otras para despliegue ligero.
- Fecha de creacion futura en los metadatos (2026-12-10): conviene verificar la integridad y procedencia del repositorio antes de reutilizarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/learner1119/pi05-posco-real-merge-10fps-simtext-pi54-50k
- Dataset de entrenamiento: https://huggingface.co/datasets/learner1119/261209-POSCO-merge-10fps-sim-text
- Modelo base: https://huggingface.co/lerobot/pi05_base
- LeRobot (repositorio): no disponible en la informacion proporcionada
- Paper de Pi0.5: no disponible en la informacion proporcionada
- Blog o demo: no disponible en la informacion proporcionada
