# Ashu5555511111/BTP-TinyOD-CL-models

## Resumen

BTP-TinyOD-CL-models es un conjunto de 23 checkpoints de deteccion de objetos entrenados en el marco del proyecto de fin de grado "Tiny Object Detection with Continual Learning" de Ashutosh Shrivastava (IIT Goa, 2026). El repositorio no contiene un unico modelo, sino los pesos de estudiante de cada etapa de distintos experimentos de aprendizaje continuo (incremental object detection) sobre dos benchmarks de deteccion de objetos pequenos: AI-TOD-v2 (8 clases) y DIOR-IOD (20 clases).

El problema que aborda es el olvido catastrofico al anadir clases nuevas a un detector ya entrenado: en lugar de reentrenar desde cero, los checkpoints corresponden a etapas incrementales (por ejemplo, 4+4 clases o 2+2+2+2 clases en AI-TOD-v2; 10+10 o 5+5+5+5 en DIOR-IOD) y comparan tres estrategias: YOLO-IOD, un metodo "FULL" y "FULL" con un 5 % de replay de datos de etapas anteriores. La arquitectura subyacente es YOLO-World-X / YOLO-IOD, un detector abierto basado en YOLO con alineamiento texto-imagen mediante CLIP ViT-B/32.

Su relevancia es acotada pero concreta: es material reproducible de investigacion (codigo, configuraciones mmdet, prototipos "unknown" y muestras) para quien trabaje en deteccion incremental de objetos pequenos en imagenes aereas y de teledeteccion, con resultados de AP publicados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector YOLO-World-X / YOLO-IOD (familia YOLO con alineamiento texto-imagen CLIP ViT-B/32) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en precision completa `.pth` / `.pt`) |
| Idiomas soportados | no disponible (modelo de deteccion de imagenes) |
| Licencia | GPL-3.0 |
| Formato de pesos | PyTorch (`.pth` para estudiantes, `.pt` para prototipos "unknown"); configuraciones mmdet en `.py` y etiquetas en `.json` |

## Arquitectura y entrenamiento

Los checkpoints se construyen sobre YOLO-World-X / YOLO-IOD, un detector de objetos abierto que combina un backbone y cabeza de deteccion de la familia YOLO con un modulo de alineamiento texto-imagen basado en CLIP ViT-B/32 (incluido en el repo como `clip-vit-base-patch32/`). Cada archivo `<name>.pth` es el modelo estudiante de una etapa concreta, sin los profesores congelados ni el estado del optimizador, y va acompanado de su configuracion mmdet independiente (`<name>.py`), su fichero de clases (`<name>.json`) y, cuando procede, prototipos "unknown" de la etapa base (`*_unknown.pt`).

El entrenamiento sigue un regimen de aprendizaje continuo por etapas sobre dos conjuntos: AI-TOD-v2 (8 clases, particiones 4+4 y 2+2+2+2) y DIOR-IOD con los splits de STAR-IOD (20 clases, particiones 10+10 y 5+5+5+5). Se comparan tres variantes: YOLO-IOD como linea base incremental, una variante "FULL" y "FULL" con un 5 % de replay de datos de etapas previas. Ademas se incluyen modelos entrenados de forma conjunta (`aitod_joint`, `dior_joint`) como referencia superior. No se dispone de datos sobre numero de tokens, composicion detallada del dataset ni uso de RLHF/DPO (no aplica a un detector).

## Capacidades

- Deteccion de objetos en imagenes, con enfasis en objetos pequenos (tiny object detection).
- Aprendizaje continuo / incremental: los checkpoints representan etapas sucesivas que anaden clases sin reentrenar desde cero.
- Deteccion en dominios de teledeteccion e imagenes aereas (DIOR, AI-TOD-v2).
- Deteccion de clases abiertas mediante alineamiento texto-imagen con CLIP ViT-B/32.
- Gestion de clases "unknown" mediante prototipos (`*_unknown.pt`) en la etapa base.
- Inferencia y evaluacion mediante configuraciones mmdet stand-alone por checkpoint.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling ni agentes.

## Casos de uso

- Investigacion en aprendizaje continuo: usar los checkpoints por etapa para reproducir y comparar curvas de AP entre YOLO-IOD, FULL y FULL con replay en AI-TOD-v2 y DIOR-IOD.
- Deteccion de objetos pequenos en teledeteccion: aplicar los modelos `dior_joint` o `aitod_joint` sobre imagenes aereas para localizar vehiculos, barcos o infraestructura de pequeno tamano.
- Demo interactiva local: ejecutar `setup_demo.sh` y `start_demo.sh` del repositorio para servir en `http://localhost:8765` una demo con imagenes de muestra de AI-TOD-v2 val y DIOR test.
- Evaluacion comparativa de metodos incrementales: cargar cada `<name>.pth` con su `.py` de mmdet y medir el olvido catastrofico entre etapas (por ejemplo, s0 frente a s3 en 2+2+2+2).
- Deteccion de clases abiertas con vocabulario textual: aprovechar el componente CLIP ViT-B/32 para definir clases mediante texto en escenarios con categorias no vistas durante el entrenamiento.
- Punto de partida para reentrenamiento o fine-tuning: reutilizar los pesos de estudiante y las configuraciones mmdet como inicializacion en nuevos dominios de deteccion de objetos pequenos.
- Verificacion de integridad de pesos: el directorio `_check/` contiene las cajas de referencia de los modelos originales para validar las copias empaquetadas.

## Benchmarks y rendimiento

Resultados de AP publicados por el autor en la model card:

| Benchmark | Metodo | AP |
|---|---|---|
| AI-TOD-v2 4+4 | FULL | 22.5 |
| AI-TOD-v2 4+4 | YOLO-IOD | 16.6 |
| AI-TOD-v2 2+2+2+2 | FULL | 18.1 |
| AI-TOD-v2 2+2+2+2 | YOLO-IOD | 14.2 |
| DIOR-IOD 10+10 | FULL | 53.7 |
| DIOR-IOD 10+10 | YOLO-IOD | 45.8 |
| DIOR-IOD 10+10 | STAR-IOD | 48.6 |
| DIOR-IOD 5+5+5+5 | FULL | 49.5 |
| DIOR-IOD 5+5+5+5 | YOLO-IOD | 38.9 |
| DIOR-IOD 5+5+5+5 | STAR-IOD | 36.9 |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.), que no aplican a un modelo de deteccion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repositorio ocupa 6.9 GB e incluye 23 checkpoints, CLIP ViT-B/32 y muestras, por lo que el peso de un checkpoint individual es una fraccion de ese total.
- GPU recomendadas: no disponible; al estar basado en la familia YOLO-World-X / YOLO-IOD, es esperable que funcione en GPU consumer, pero no se especifican modelos concretos.
- Cabe en GPU consumer: no confirmado en la informacion disponible.
- Opciones de despliegue: mmdet (configuraciones `.py` por checkpoint) y la demo propia del repositorio (`setup_demo.sh` / `start_demo.sh`, servida en `http://localhost:8765`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AP DIOR-IOD 10+10 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BTP-TinyOD-CL FULL | no disponible | no aplica | 53.7 | GPL-3.0 | Hugging Face + GitHub |
| BTP-TinyOD-CL YOLO-IOD | no disponible | no aplica | 45.8 | GPL-3.0 | Hugging Face + GitHub |
| STAR-IOD | no disponible | no aplica | 48.6 | no disponible | referenciado en la model card |

La comparativa se limita a los metodos reportados por el propio autor (YOLO-IOD y STAR-IOD) sobre el mismo benchmark; no se dispone de datos de otros detectores de objetos pequenos en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia GPL-3.0: impone obligaciones de copyleft en obras derivadas y puede restringir su uso en productos propietarios; conviene revisar la compatibilidad antes de integrarlo en produccion.
- Los datos de entrenamiento AI-TOD-v2 tienen licencia CC BY-NC-SA 4.0 (no comercial), lo que anade una restriccion adicional al uso comercial del modelo entrenado con ellos.
- Repositorio con 0 descargas y 0 likes: sin validacion externa de la comunidad; los resultados de AP son los reportados por el autor.
- Es un conjunto de checkpoints de investigacion, no un modelo unico listo para produccion: requiere elegir la etapa y el metodo adecuados y cargar la configuracion mmdet correspondiente.
- No hay informacion sobre sesgos, riesgo de alucinacion (no aplica a deteccion) ni cobertura de dominios fuera de teledeteccion e imagenes aereas.
- El rendimiento en objetos pequenos depende fuertemente de la resolucion de entrada y de la similitud con AI-TOD-v2 y DIOR; no se garantiza generalizacion a otros dominios.
- No se dispone de informacion sobre cuantizacion, latencia ni requisitos de hardware verificados.

## Enlaces

- Hugging Face: https://huggingface.co/Ashu5555511111/BTP-TinyOD-CL-models
- Codigo, demo, informe y diapositivas: https://github.com/Ashutosh15Shrivastava/tiny-object-detection-continual-learning
- Dataset AI-TOD: https://huggingface.co/datasets/jwwangchn/AI-TOD
- Demo local (tras ejecutar el setup del repositorio): http://localhost:8765
