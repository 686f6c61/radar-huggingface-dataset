# GleefulWash/pi05_so101_model_5

## Resumen

model_5 es un modelo vision-language-action (VLA) derivado de pi0.5, la arquitectura de Physical Intelligence para control robótico, y ajustado con LeRobot 0.7.0 para el brazo robótico de bajo coste SO-101. Lo publica el usuario GleefulWash como un fine-tune de SiddharthMaramreddy/pi05_so101_box_tray, que a su vez parte de lerobot/pi05_base. El modelo resuelve una tarea muy acotada: dado un par de imagenes de camara (muneca y frontal) y una instruccion de texto entre cinco posibles, genera una secuencia de posiciones articulares para ejecutar agarres sobre objetos concretos.

Se entreno durante 20.000 pasos con batch 4 y LoRA de rango 32 sobre 152 demostraciones del dataset GleefulWash/so101_5_objects. El repositorio ocupa 9,7 GB e incluye tanto el modelo fusionado como los adaptadores LoRA de cada checkpoint. Es un ejemplo tipico de adaptacion de un VLA generalista a un montaje fisico concreto: mismo brazo, misma calibracion, mismas camaras y mismos objetos que en los datos de entrenamiento.

Su relevancia es practica para quien experimenta con robotica de sobremesa: demuestra el flujo completo de fine-tuning de pi0.5 con LeRobot sobre hardware asequible, aunque con limitaciones declaradas por el propio autor (escalado de acciones distorsionado por lecturas defectuosas y necesidad de reajuste en otros montajes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action pi0.5 (VLA basado en modelo vision-lenguaje con cabeza de acciones) |
| Parametros totales | no disponible (el autor indica que el recuento no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar en el repo) |
| Idiomas soportados | no disponible (las instrucciones de entrenamiento estan en ingles) |
| Licencia | gemma (terminos de uso de Gemma) |
| Formato de pesos | safetensors (modelo fusionado en la raiz; adaptadores LoRA en adapters/step_*) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura pi0.5 de Physical Intelligence, un VLA que combina un backbone vision-lenguaje con un cabezal de prediccion de acciones. La entrada son dos camaras (muneca y frontal) a 640x480, seis posiciones articulares en grados (con pinza en rango 0-100) y una frase de instruccion; la salida son 50 posiciones articulares futuras a 30 fps. El ajuste se realizo con LeRobot 0.7.0 mediante LoRA de rango 32 durante 20.000 pasos con batch de 4, sobre 152 demostraciones del dataset so101_5_objects.

Las frases de entrenamiento son cinco, con la ortografia exacta empleada en los datos: "pick up the tape", "pick up the blue box", "pick up the red box", "pick up the blackk box" (con la errata incluida) y "pick up the juice box". El repositorio contiene el modelo fusionado en la raiz y, en adapters/step_*, los LoRA de cada checkpoint guardado, que requieren los pesos del modelo base SiddharthMaramreddy/pi05_so101_box_tray junto con la lista de camaras y la normalizacion del config.json de este repo. No se documentan innovaciones adicionales ni detalles sobre el dataset de preentrenamiento del modelo base.

## Capacidades

- Generacion de acciones roboticas: produce 50 posiciones articulares futuras a 30 fps a partir de observaciones visuales y una instruccion textual.
- Percepcion visual multi-camara: procesa simultaneamente imagenes de muneca y frontales a 640x480.
- Seguimiento de instrucciones de agarre: reconoce cinco comandos concretos (cinta, caja azul, caja roja, caja negra, caja de zumo).
- Control de pinza: modela la apertura y cierre del gripper en el rango 0-100.
- Integracion con LeRobot: cargable mediante PI05Policy.from_pretrained con la libreria lerobot.
- No se documenta soporte de tool calling, agentes multi-paso, vision generalista, audio ni modo de razonamiento explicito.

## Casos de uso

- Investigacion en robotica de sobremesa: sirve como punto de partida reproducible para estudiar el fine-tuning de pi0.5 con LeRobot sobre un brazo SO-101, ya que el flujo completo (dataset, LoRA, checkpoints) esta documentado en el repo.
- Demostraciones de pick-and-place en laboratorio: el modelo ejecuta agarres de objetos concretos sobre una mesa fija, util para validar pipelines de percepcion-accion antes de escalar a tareas mas complejas.
- Base para nuevos fine-tunes: los adaptadores LoRA en adapters/step_* permiten reanudar el entrenamiento o adaptar el modelo a un nuevo conjunto de objetos partiendo del modelo base.
- Docencia en VLA: su tamano de dataset (152 demos) y su alcance acotado lo hacen manejable para cursos o talleres sobre aprendizaje por imitacion.
- Pruebas de integracion con LeRobot 0.7.0: sirve para verificar la carga de politicas PI05Policy y la coherencia de config.json en entornos de desarrollo.
- Evaluacion de robustez ante errores de calibracion: el propio autor documenta un fallo de escalado de acciones por lecturas defectuosas, lo que lo convierte en un caso de estudio sobre calidad de datos en robotica.
- No es adecuado como componente de produccion sin reentrenamiento: su alcance esta limitado a un brazo, una calibracion y cinco objetos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el escalado de acciones se vio distorsionado por lecturas defectuosas de articulaciones en las demostraciones y que model_5b corrige ese problema, sin cifras de exito ni comparativas cuantitativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el recuento de parametros no esta verificado y el autor advierte explicitamente de no inferir tamano ni VRAM a partir del mismo.
- Tamano en disco: 9,7 GB para el repositorio completo (modelo fusionado mas adaptadores LoRA).
- GPU recomendadas: no disponibles en la documentacion; al tratarse de un VLA con backbone vision-lenguaje, se requiere una GPU con memoria suficiente para el modelo base pi0.5, cuyo requisito concreto no se detalla.
- Compatibilidad con GPU de consumo: no confirmada; depende del backbone subyacente y de la precision empleada.
- Opciones de despliegue: carga mediante lerobot (PI05Policy.from_pretrained); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no estan orientados a politicas roboticas.
- Latencia y throughput: no disponibles; la salida esta especificada a 30 fps (50 acciones futuras), pero no se publican mediciones reales de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GleefulWash/pi05_so101_model_5 | no disponible | no disponible | VLA para SO-101, 5 objetos | gemma | Hugging Face |
| SiddharthMaramreddy/pi05_so101_box_tray | no disponible | no disponible | VLA para SO-101 (modelo base del fine-tune) | no disponible | Hugging Face |
| lerobot/pi05_base | no disponible | no disponible | VLA generalista pi0.5 | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado para un unico brazo con su calibracion, posiciones de camara, mesa y objetos concretos; el autor recomienda fine-tuning con demostraciones propias antes de usarlo en otro montaje.
- Escalado de acciones distorsionado por lecturas defectuosas de articulaciones en las demostraciones originales; el autor remite a model_5b como version corregida.
- Vocabulario de instrucciones muy limitado: solo cinco frases, una de ellas con errata ("blackk"), por lo que instrucciones fuera de ese conjunto no estan garantizadas.
- Riesgo de alucinacion en el sentido de generar trayectorias no validas fisicamente; no hay evaluacion cuantitativa de tasa de exito publicada.
- Licencia gemma: los terminos de uso de Gemma imponen condiciones adicionales para uso comercial que deben revisarse antes de desplegar el modelo.
- Uso en robot real con riesgo fisico: el autor pide limitar la velocidad y mantener la mano cerca del boton de parada.
- Sin datos de sesgos, cobertura multilingue ni rendimiento en dominios fuera del entrenamiento.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay validacion externa de la calidad del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GleefulWash/pi05_so101_model_5
- Modelo base: https://huggingface.co/SiddharthMaramreddy/pi05_so101_box_tray
- Modelo original pi0.5 de LeRobot: https://huggingface.co/lerobot/pi05_base
- Dataset de entrenamiento: https://huggingface.co/datasets/GleefulWash/so101_5_objects
