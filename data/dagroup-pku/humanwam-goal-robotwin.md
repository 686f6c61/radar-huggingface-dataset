# DAGroup-PKU/HumanWAM-Goal-RoboTwin

## Resumen

HumanWAM-Goal-RoboTwin es un modelo de accion-mundo (world-action model) condicionado por imagen objetivo, desarrollado por DAGroup-PKU, que ha sido post-entrenado sobre el conjunto de datos RoboTwin 2.0 para control robotico bimanual (Aloha-AgileX con control articular). El modelo resuelve el problema de generar trayectorias de accion a partir de una instruccion en lenguaje natural y una imagen del estado deseado, combinando la prediccion de video futuro con la generacion de acciones en un unico proceso de denoising.

Tecnicamente, el modelo recibe la instruccion, una imagen objetivo, las imagenes actuales de camara de cabeza y muneca (con un historial visual de 0,5 s y 2 s), y el estado del robot; a partir de ahi denoisa conjuntamente un video futuro y un chunk de 48 pasos de accion. El checkpoint liberado corresponde al paso 36.000 de post-entrenamiento con pesos EMA, exportado en safetensors bf16 junto con VAE, tokenizador de texto y ficheros de configuracion (processor.json, sampling.json, robot.json, export.json).

La relevancia actual del modelo radica en que reporta resultados de exito del 92,66 % en condiciones Clean y del 86,50 % en condiciones Randomized sobre 50 tareas del protocolo oficial de RoboTwin 2.0, con un total de 10.000 episodios de evaluacion. El repositorio ocupa 32,3 GB e incluye las caches de imagenes objetivo necesarias para reproducir la evaluacion oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World-action model con denoising conjunto de video futuro y acciones (difusion, UniPC) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (historial visual de 0,5 s y 2 s; chunk de accion de 48 pasos) |
| Tipos de cuantizacion | no disponible (pesos en bf16) |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16) en `transformer/`, `vae/`, `text_tokenizer/`; configuracion en `processor.json`, `sampling.json`, `robot.json`, `export.json` |

## Arquitectura y entrenamiento

El modelo es un world-action model condicionado por imagen objetivo que, en un mismo proceso de difusion, denoisa de forma conjunta un video futuro y un chunk de 48 pasos de accion. Las entradas son la instruccion textual, una imagen objetivo, las imagenes actuales de camara de cabeza y muneca con historial visual de 0,5 s y 2 s, y el estado del robot. El muestreo se realiza con el sampler UniPC en 10 pasos con flow shift de 2,0.

El post-entrenamiento se realizo sobre RoboTwin 2.0 (Aloha-AgileX, control articular) usando las 50 demostraciones limpias oficiales por tarea en 50 tareas, es decir, 2.500 demostraciones de entrenamiento. Durante el post-entrenamiento se empleo la cache `train_goal_cache.tar`, que contiene una imagen objetivo de 224x288 por episodio, generada a partir del frame inicial de camara de cabeza y la instruccion. El checkpoint seleccionado es el paso 36.000 con pesos EMA. La normalizacion (`clean_50` joint `q01`/`q99` + cotas EEF compartidas + `command_openness` de grippers en `[0, 1]`) se almacena en `robot.json`. No se detalla en la informacion disponible la composicion completa del dataset de preentrenamiento ni el uso de RLHF/DPO.

## Capacidades

- Generacion de acciones roboticas bimanuales: produce comandos absolutos en un layout de 49 dimensiones, con poses en el marco de la camara de cabeza, ejecutando las 6 articulaciones del brazo mas el gripper de cada brazo.
- Control condicionado por imagen objetivo: genera trayectorias hacia un estado visual deseado a partir de una unica imagen objetivo.
- Prediccion de video futuro: denoisa conjuntamente video futuro y acciones, lo que le permite anticipar la evolucion visual de la escena.
- Seguimiento de instrucciones en lenguaje natural (en ingles).
- Uso de historial visual multi-temporal (0,5 s y 2 s) para robustez ante cambios dinamicos.
- Chunking de acciones: emite 48 pasos de accion por consulta, de los cuales se ejecutan 32 en la evaluacion oficial.
- Integracion con el adaptador XPolicyLab `policy/HumanWAM_Goal` para conversion de datos, post-entrenamiento y evaluacion.
- No se documentan capacidades de tool calling, agentes multi-paso, vision general, audio ni modo thinking.

## Casos de uso

- Manipulacion robotica bimanual en entornos simulados: el modelo puede ejecutar tareas de RoboTwin 2.0 como apilar, verter o ensamblar objetos, usando la imagen objetivo como referencia del estado final deseado.
- Investigacion en world-action models: sirve como checkpoint de referencia post-entrenado para comparar tecnicas de denoising conjunto de video y accion frente a politicas puramente de accion.
- Evaluacion reproducible de politicas roboticas: la inclusion de `goal_cache.tar` con 10.000 casos oficiales y cadena SHA-256 permite reproducir la evaluacion del protocolo RoboTwin 2.0 bit a bit con la libreria cuBLASLt indicada.
- Post-entrenamiento con datos propios: el modelo puede servir como punto de partida (junto con HumanWAM-Goal-Base) para adaptar la politica a nuevas tareas mediante el pipeline `goalwam_train` y el adaptador XPolicyLab.
- Generacion de imagenes objetivo sinteticas para entrenamiento: la cache `train_goal_cache.tar` demuestra un flujo en el que un modelo de imagen externo genera objetivos a partir del frame inicial y la instruccion, reutilizable para aumentar datos.
- Benchmarking de robustez ante instrucciones no vistas: la evaluacion Randomized con instrucciones no vistas permite medir la generalizacion semantica del modelo en tareas de manipulacion.

## Benchmarks y rendimiento

Protocolo oficial de RoboTwin 2.0: 50 tareas x 100 semillas expertas aceptadas de 100000, Clean con instrucciones vistas y Randomized con instrucciones no vistas, 10.000 episodios, 32 pasos ejecutados por consulta, semilla `9000 + query`.

| Metrica | Resultado |
|---|---:|
| Exito Clean (%) | 92,66 (4.633 / 5.000) |
| Exito Randomized (%) | 86,50 (4.325 / 5.000) |
| Media (%) | 89,58 |

No se han publicado en la informacion disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K) ni comparativas numericas con otros modelos roboticos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio completo ocupa 32,3 GB, por lo que se requiere una GPU con al menos esa capacidad para cargar todos los componentes en bf16, o bien planificar la carga por partes.
- GPU recomendadas: la model card indica GPU Hopper (por ejemplo, H100) para inferencia y post-entrenamiento con PyTorch 2.10 + CUDA 12.8.
- Compatibilidad con GPU de consumo: no confirmada; el volumen de pesos y el uso de bf16 con cuBLASLt especifico hacen poco probable su ejecucion comoda en GPUs de consumo sin cuantizacion, que no esta documentada.
- Opciones de despliegue: libreria `goalwam` (paquete `humanwam_goal`, Python 3.13) con backend `native`; adaptador XPolicyLab `policy/HumanWAM_Goal` para evaluacion en RoboTwin 2.0. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. El muestreo usa UniPC con 10 pasos y flow shift 2,0, y se ejecutan 32 pasos de accion por consulta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HumanWAM-Goal-RoboTwin | no disponible | no disponible | 89,58 % medio en RoboTwin 2.0 | no disponible | Hugging Face |
| HumanWAM-Vanilla-RoboTwin | no disponible | no disponible | no disponible en la informacion | no disponible | Hugging Face |
| HumanWAM-Goal-Base | no disponible | no disponible | no disponible (checkpoint preentrenado) | no disponible | Hugging Face |

No se dispone de datos numericos de modelos de terceros comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre RoboTwin 2.0 con el robot Aloha-AgileX y control articular; no se garantiza su transferencia a otras morfologias o entornos sin post-entrenamiento adicional.
- Solo soporta instrucciones en ingles.
- Depende de una imagen objetivo de calidad; la cache oficial indica que 26 de 10.000 objetivos no superaron la revision tras tres regeneraciones, lo que sugiere sensibilidad a la calidad del objetivo.
- La reproduccion bit a bit de las acciones reportadas requiere cuBLASLt 12.8.3.14 precargado sobre PyTorch 2.10, lo que introduce una dependencia fragil del entorno de ejecucion.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- Riesgo de alucinacion visual o de acciones no fisicamente plausibles en escenarios fuera de distribucion, dado que el modelo genera video futuro y acciones de forma generativa.
- No se documentan sesgos especificos, pero al ser un modelo entrenado en simulacion no incorpora la variabilidad fisica del mundo real.
- El tamano del repositorio (32,3 GB) y la necesidad de GPU Hopper limitan su despliegue en entornos con recursos modestos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DAGroup-PKU/HumanWAM-Goal-RoboTwin
- Codigo y documentacion de post-entrenamiento: https://github.com/DAGroup-PKU/HumanNet/tree/Open-HumanWAM/humanwam_goal
- Checkpoint preentrenado HumanWAM-Goal-Base: https://huggingface.co/DAGroup-PKU/HumanWAM-Goal-Base
- Coleccion Open-HumanWAM: https://huggingface.co/collections/DAGroup-PKU/open-humanwam
- HumanWAM-Vanilla-RoboTwin: https://huggingface.co/DAGroup-PKU/HumanWAM-Vanilla-RoboTwin
