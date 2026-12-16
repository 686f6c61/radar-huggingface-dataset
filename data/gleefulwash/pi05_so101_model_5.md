# GleefulWash/pi05_so101_model_5

## Resumen

`GleefulWash/pi05_so101_model_5` es un modelo de vision-lenguaje-accion (VLA) derivado de pi0.5 de Physical Intelligence, ajustado con LeRobot 0.7.0 para controlar un brazo robotico SO-101. El autor, GleefulWash, lo entrena sobre 152 demostraciones del dataset `so101_5_objects` durante 20.000 pasos con LoRA de rango 32 y tamano de lote 4, partiendo del checkpoint intermedio `SiddharthMaramreddy/pi05_so101_box_tray`, que a su vez desciende de `lerobot/pi05_base`.

El modelo recibe imagenes de dos camaras (muneca y frontal) a 640x480, seis posiciones articulares en grados (con pinza en rango 0-100) y una instruccion textual en ingles; como salida predice 50 posiciones articulares futuras a 30 fps. Esta especializado en cinco instrucciones literales de recogida de objetos ("pick up the tape", "pick up the blue box", "pick up the red box", "pick up the blackk box" y "pick up the juice box"), por lo que su utilidad fuera de ese conjunto de tareas y de ese brazo concreto es muy limitada.

Su relevancia es acotada: se trata de un experimento de ajuste fino de bajo coste (LoRA) sobre un VLA de proposito general, publicado con el codigo, los datasets y una guia asociados en un repositorio de GitHub. El propio autor advierte de que el escalado de acciones quedo distorsionado por lecturas defectuosas de articulaciones en las demostraciones y remite a `model_5b` como version corregida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) pi0.5, ajustada con LoRA (r=32) sobre `SiddharthMaramreddy/pi05_so101_box_tray` |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado y no debe inferirse el tamano de los pesos a partir de el) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la entrada es una unica frase de instruccion, sin ventana de contexto declarada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (las instrucciones de entrenamiento estan en ingles) |
| Licencia | gemma (se aplican los terminos de uso de Gemma) |
| Formato de pesos | safetensors (repo raiz con el modelo fusionado completo; `adapters/step_*` con los LoRA de cada checkpoint) |

Datos adicionales del repositorio: tamano de 9,7 GB, libreria `lerobot`, pipeline `robotics`, 28 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo es un VLA pi0.5: una politica que mapea observaciones multimodales (imagenes de camaras y estado articular) mas una instruccion en lenguaje natural a una secuencia de acciones motoras. La variante aqui publicada se obtiene por ajuste fino con LoRA de rango 32 sobre el checkpoint `SiddharthMaramreddy/pi05_so101_box_tray`, que a su vez parte de `lerobot/pi05_base` (pi0.5 de Physical Intelligence). El entrenamiento se realizo con LeRobot 0.7.0 durante 20.000 pasos, con tamano de lote 4, sobre 152 demostraciones del dataset `GleefulWash/so101_5_objects`.

La entrada combina dos camaras a 640x480 (muneca y frontal), seis posiciones articulares en grados con la pinza en rango 0-100 y una frase de instruccion. La salida son 50 posiciones articulares futuras a 30 fps, es decir, un horizonte de accion de aproximadamente 1,67 segundos. El repositorio raiz contiene el modelo fusionado completo; la carpeta `adapters/step_*` guarda el LoRA de cada checkpoint guardado, que requiere los pesos del modelo base junto con la lista de camaras y la normalizacion del `config.json` de este repositorio. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de trayectorias de accion para un brazo SO-101: predice 50 posiciones articulares futuras a 30 fps a partir de observaciones visuales y estado articular.
- Seguimiento de instrucciones en lenguaje natural, restringido a cinco frases literales de entrenamiento: "pick up the tape", "pick up the blue box", "pick up the red box", "pick up the blackk box" y "pick up the juice box" (la grafia "blackk" es la usada en el entrenamiento).
- Percepcion visual con dos camaras simultaneas (muneca y frontal) a 640x480.
- Control de pinza con rango 0-100 integrado en el vector de estado articular.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, modo de pensamiento, audio ni capacidades multilingues.

## Casos de uso

- Recogida de objetos en laboratorio: el modelo ejecuta las cinco instrucciones de pick-up aprendidas sobre la mesa, los objetos y la calibracion exactos del autor; es adecuado como banco de pruebas reproducible para experimentos de VLA.
- Punto de partida para ajuste fino propio: al estar publicado con LoRA y con los datasets, sirve como inicializacion para quien quiera adaptar un pi0.5 a su propio brazo SO-101 con sus propias demostraciones.
- Evaluacion comparativa de metodos de ajuste: permite contrastar LoRA r=32 con 20.000 pasos y lote 4 frente a otras configuraciones (por ejemplo, `model_5b` o `model_6` del mismo autor) sobre el mismo dataset.
- Docencia e investigacion en robotica: el repositorio asociado incluye codigo, panel y guia, lo que facilita reproducir el pipeline completo de LeRobot 0.7.0 en un entorno academico.
- Pruebas de integracion de politicas en LeRobot: la carga se reduce a `PI05Policy.from_pretrained("GleefulWash/pi05_so101_model_5")`, util para validar infraestructura de inferencia robotica antes de entrenar modelos propios.
- Analisis de robustez ante datos defectuosos: el autor documenta que unas lecturas defectuosas de articulaciones distorsionaron el escalado de acciones, lo que convierte a este checkpoint en un caso de estudio sobre control de calidad de demostraciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de exito, metricas de error de posicion ni comparaciones cuantitativas con otros checkpoints.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repositorio es de 9,7 GB, pero el recuento de parametros no esta verificado y no debe inferirse el tamano de los pesos ni la VRAM a partir de el.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: LeRobot 0.7.0 mediante `PI05Policy.from_pretrained`; el resto de backends (vLLM, llama.cpp, Ollama, TGI) no se documentan para este modelo.
- Latencia y throughput estimados: no disponible; la salida se define a 30 fps (50 posiciones articulares futuras), pero no se publican mediciones reales de latencia.

## Comparativa con modelos similares

| Modelo | Base | Entrenamiento | Uso previsto | Licencia | Estado |
|---|---|---|---|---|---|
| `GleefulWash/pi05_so101_model_5` | `SiddharthMaramreddy/pi05_so101_box_tray` (desde `lerobot/pi05_base`) | 20.000 pasos, lote 4, LoRA r=32, 152 demos | SO-101, 5 instrucciones literales | gemma | Publicado; el autor senala que el escalado de acciones esta distorsionado |
| `GleefulWash/pi05_so101_model_5b` | Mismo linaje | No disponible | SO-101 | gemma | Correccion del problema de escalado de acciones de model_5 |
| `GleefulWash/pi05_so101_model_6` | Mismo linaje | No disponible | SO-101 | gemma | Version mas reciente segun el autor |
| `SiddharthMaramreddy/pi05_so101_box_tray` | `lerobot/pi05_base` | No disponible | SO-101, tarea de caja y bandeja | No disponible | Modelo base del ajuste fino |
| `lerobot/pi05_base` | pi0.5 (Physical Intelligence) | No disponible | VLA de proposito general | No disponible | Modelo fundacional |

## Limitaciones y advertencias

- El escalado de acciones esta distorsionado por unas pocas lecturas defectuosas de articulaciones en las demostraciones; el autor indica que `model_5b` corrige ese problema.
- Entrenado con un unico brazo, su calibracion, sus posiciones de camara, su mesa y sus objetos: no se espera que funcione en otro montaje sin ajuste fino con demostraciones propias.
- Solo reconoce cinco frases literales en ingles, incluida la grafia "blackk"; cualquier otra instruccion queda fuera de la distribucion de entrenamiento.
- El autor recomienda limitar la velocidad y mantener una mano cerca del boton de parada al ejecutarlo en un brazo real.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; al ser una politica motora, el fallo se manifiesta como acciones erroneas sobre hardware fisico.
- Licencia gemma: se aplican los terminos de uso de Gemma, que imponen condiciones y restricciones para uso comercial; deben revisarse antes de cualquier despliegue productivo.
- El recuento de parametros del repositorio no esta verificado; no deben inferirse requisitos de memoria a partir del tamano del repo.
- Publicado como experimento con 28 descargas y 0 likes; no hay evidencia de validacion externa ni de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GleefulWash/pi05_so101_model_5
- Codigo, panel y guia: https://github.com/Tushaarkolipakula/LeRobot
- Dataset `so101_5_objects`: https://huggingface.co/datasets/GleefulWash/so101_5_objects
- Dataset `so101_black_box`: https://huggingface.co/datasets/GleefulWash/so101_black_box
- Modelo `model_6`: https://huggingface.co/GleefulWash/pi05_so101_model_6
- Modelo `model_5b`: https://huggingface.co/GleefulWash/pi05_so101_model_5b
- Modelo `black_box_v1`: https://huggingface.co/GleefulWash/pi05_so101_black_box_v1
- Modelo base del ajuste fino: https://huggingface.co/SiddharthMaramreddy/pi05_so101_box_tray
- Modelo fundacional pi0.5 de LeRobot: https://huggingface.co/lerobot/pi05_base
