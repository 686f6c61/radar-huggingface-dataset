# JerryYuu/BrickCraft

## Resumen

BrickCraft es un conjunto de checkpoints para una pipeline robotica de ensamblaje de ladrillos (bricks) con un brazo robotico unico, publicado por el usuario JerryYuu en Hugging Face bajo el identificador `JerryYuu/BrickCraft`. No es un modelo de lenguaje ni un modelo generativo de proposito general: agrupa una politica de difusion (Brick Diffusion) que predice la pose del efector final y las acciones del gripper, junto con dos checkpoints de segmentacion de instancias basados en YOLOv8n-seg (Ultralytics 8.4.8) para alinear la escena y localizar el ladrillo objetivo y el gripper.

El repositorio esta pensado para integrarse en el codigo del proyecto BrickCraft, que combina la politica de difusion (habilidad de ensamblaje) con una habilidad de picking programada por script y un modulo de segmentacion (SAM-2) que no se incluye en este repositorio. La relevancia actual es acotada: se trata de un artefacto de investigacion reproducible (pesos, configuracion y ficheros de procesador preservados, con sumas SHA256) orientado a quien quiera replicar el pipeline descrito en el paper asociado, no a un uso general de inferencia de lenguaje.

El tamano del repositorio es de 1,1 GB, la libreria declarada es LeRobot y la licencia global es AGPL-3.0 (aunque la configuracion guardada de la politica de difusion no especifica licencia, `license: null`). No se declaran idiomas soportados ni se proporcionan resultados de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica de difusion (diffusion policy) para control robotico + YOLOv8n-seg (segmentacion de instancias) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuyen pesos en safetensors y `.pt`) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 (global); checkpoints YOLO con aviso AGPL-3.0; politica de difusion con `license: null` en su configuracion |
| Formato de pesos | safetensors (politica de difusion), `.pt` (checkpoints YOLO) |

## Arquitectura y entrenamiento

El repositorio contiene tres artefactos diferenciados. Por un lado, `brickcraft_diffusion/pretrained_model/` aloja una politica de difusion (diffusion policy) que predice la pose del efector final y las acciones del gripper para el ensamblaje de un solo paso y para la habilidad de ensamblaje dentro de una ejecucion de horizonte largo. Por otro, `yolo/seg_structure.pt` y `yolo/seg_brick_gripper.pt` son dos checkpoints YOLOv8n-seg: el primero segmenta la estructura de ladrillos ya ensamblada (clase `0: object`) para alinear la escena; el segundo segmenta el ladrillo objetivo y el gripper (clases `0: brick`, `1: gripper`). Los metadatos de los checkpoints YOLO registran la version de Ultralytics `8.4.8`, sin pruebas de compatibilidad con otras versiones.

No se detallan en la informacion disponible el numero de tokens, la composicion del dataset, ni si hubo RLHF/DPO (no aplica en el sentido habitual de modelos de lenguaje). La model card indica que los pesos de la politica, la configuracion del modelo, los ficheros de procesador y los checkpoints YOLO se preservan sin modificacion; la configuracion de entrenamiento de la politica usa nombres de release para la ruta del dataset, el directorio de salida y el nombre del job, con el resto de campos sin cambios. Los ficheros de la politica se compararon con su origen mediante SHA256, y se verificaron la configuracion JSON, las referencias de estado del procesador y las cabeceras de safetensors; los ficheros YOLO conservan sus comprobaciones de integridad del archivo ZIP previo. `SHA256SUMS` cubre los ficheros incluidos. No se probaron la precision de inferencia, la ejecucion en CUDA ni la operacion fisica del robot durante el empaquetado.

## Capacidades

- Prediccion de pose del efector final y acciones del gripper mediante la politica de difusion, para ensamblaje de un solo paso y para la habilidad de ensamblaje en ejecuciones de horizonte largo.
- Segmentacion de instancias de la estructura de ladrillos ensamblada (clase `object`) para alineacion de escena.
- Segmentacion de instancias del ladrillo objetivo y del gripper (clases `brick` y `gripper`).
- Integracion con la libreria LeRobot para carga y ejecucion de la politica.
- No incluye SAM-2: el repositorio no proporciona el stack completo de ejecucion robotica.
- No incluye la habilidad de picking de horizonte largo, que en el pipeline se resuelve con un script separado.
- No soporta tool calling, function calling, razonamiento multi-paso generico ni capacidades multilingues (no es un modelo de lenguaje).
- No se documentan capacidades de vision general, audio ni modos de pensamiento.

## Casos de uso

- Replicacion de experimentos de ensamblaje robotico: cargar `brickcraft_diffusion/pretrained_model` como `pretrained_path` del controlador de ensamblaje para reproducir la habilidad de ensamblaje descrita en el paper, fijando `--revision` al commit usado en el experimento.
- Alineacion de escena en laboratorio: usar `yolo/seg_structure.pt` para segmentar la estructura de ladrillos ya montada y calcular la transformacion necesaria entre la percepcion y el frame del robot antes de cada episodio.
- Deteccion del ladrillo y del gripper en tiempo de ejecucion: emplear `yolo/seg_brick_gripper.pt` para localizar el ladrillo objetivo y el estado del gripper durante la fase de aproximacion, alimentando al controlador con las mascaras correspondientes.
- Investigacion en politicas de difusion para manipulacion: servir como baseline reproducible (con sumas SHA256 y configuracion preservada) para comparar variantes de diffusion policy en tareas de ensamblaje de un solo brazo.
- Docencia y prototipado en robotica: montar un pipeline minimo de percepcion (YOLOv8n-seg) mas politica de difusion sobre LeRobot para practicar integracion de modulos de vision y control en un entorno controlado.
- Evaluacion de robustez de checkpoints YOLO: comprobar el comportamiento de los pesos con distintas versiones de Ultralytics y documentar la degradacion, ya que los metadatos solo garantizan `8.4.8`.
- Auditoria de artefactos de investigacion: verificar la integridad de los ficheros publicados mediante `SHA256SUMS` antes de desplegarlos en un banco de pruebas fisico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repositorio ocupa 1,1 GB en disco, pero no se desglosa el tamano de cada checkpoint ni su huella en memoria.
- GPU recomendadas: no disponible; la model card no especifica GPU objetivo ni requisitos de CUDA (de hecho, la ejecucion en CUDA no se probo durante el empaquetado).
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante LeRobot para la politica de difusion; los checkpoints YOLO se cargan con Ultralytics (version de referencia `8.4.8`). No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (politicas de difusion para ensamblaje robotico con checkpoints YOLOv8n-seg) ni datos de rendimiento que permitan una comparacion fundamentada.

## Limitaciones y advertencias

- El repositorio no constituye un stack completo de ejecucion robotica: falta SAM-2 y la habilidad de picking de horizonte largo se resuelve con un script separado.
- Los fallos de las habilidades requieren decision humana; no hay recuperacion autonoma documentada.
- No se probaron la precision de inferencia, la ejecucion en CUDA ni la operacion fisica del robot durante el empaquetado, por lo que el comportamiento real en produccion no esta verificado.
- Los checkpoints YOLO solo registran compatibilidad con Ultralytics `8.4.8`; otras versiones no se probaron.
- La configuracion de la politica de difusion no especifica licencia (`license: null`), lo que genera incertidumbre sobre las condiciones de uso comercial de esos pesos, mientras que los checkpoints YOLO y la licencia global son AGPL-3.0 (copyleft fuerte, con obligaciones de liberar el codigo derivado).
- No se declaran idiomas soportados ni sesgos conocidos; al no ser un modelo de lenguaje, no aplican riesgos de alucinacion textual, pero si riesgos de fallo de percepcion o de control en el dominio fisico.
- El uso de los pesos esta ligado a la pipeline y al codigo del proyecto BrickCraft; usarlos fuera de ese contexto carece de garantias.
- La fecha de creacion del repositorio (2026-11-08) y el identificador arXiv `2605.07605` deben verificarse antes de citarlos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/JerryYuu/BrickCraft
- Sitio web del proyecto: https://intelligent-control-lab.github.io/BrickCraft/
- Paper: https://arxiv.org/abs/2605.07605
- Notas de los checkpoints YOLO: `yolo/README.md` dentro del repositorio
- Notas del checkpoint de Brick Diffusion: `brickcraft_diffusion/README.md` dentro del repositorio
- Licencia YOLO: `yolo/LICENSE` dentro del repositorio
