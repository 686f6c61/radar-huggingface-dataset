# johyeongseob/rt-1-onnx

## Resumen

RT-1 ONNX es una conversion a formato ONNX del checkpoint oficial `rt1main` de RT-1 (Robotics Transformer), el modelo vision-language-action desarrollado por Google Research para el control de robots manipuladores moviles. El modelo original fue presentado en el articulo "RT-1: Robotics Transformer for Real-World Control at Scale" (arXiv:2212.06817) y entrenado sobre el dataset Fractal (Everyday Robots / Google Robot). Esta conversion la mantiene el usuario de Hugging Face `johyeongseob` como proyecto independiente de la comunidad, sin respaldo oficial de Google.

El repositorio descompone la politica en cuatro modulos ONNX (`film_efficientnet.onnx`, `token_learner.onnx`, `transformer.onnx` y `use_large_v5.onnx`) que cubren la extraccion de caracteristicas visuales condicionada por lenguaje, la tokenizacion de imagenes, la prediccion de logits de accion a partir de un historial de seis fotogramas y la codificacion de instrucciones mediante Universal Sentence Encoder Large `/5`. El interes practico es que permite ejecutar RT-1 con ONNX Runtime u OpenVINO en CPU y GPU integrada, con 0 tokens de accion distintos frente a la referencia de TensorFlow en 46.013 tokens evaluados sobre 100 episodios de Fractal.

El repo ocupa unos 0,8 GB y se distribuye bajo licencia Apache 2.0. No es un modelo autonomo: requiere codigo auxiliar en Python y NumPy del repositorio GitHub del autor para el tokenizador USE, el preprocesado de imagen, el historial de seis fotogramas, la mascara de atencion y la decodificacion de acciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action: FiLM EfficientNet (vision) + Token Learner + Transformer (politica de acciones), con encoder de instrucciones Universal Sentence Encoder Large `/5` |
| Parametros totales | No disponible (no se detalla en la informacion proporcionada) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible como ventana de tokens; la politica procesa un historial de 6 fotogramas y una secuencia de 114 posiciones (`sequence` `[B, 114, 512]`), mas una instruccion codificada en un vector de 512 dimensiones |
| Tipos de cuantizacion | FP32 (recomendado). FP16 desaconsejado por el autor: altera 231 de 46.013 tokens de accion |
| Idiomas soportados | No disponible (las instrucciones se codifican con USE Large `/5`; el autor no documenta cobertura linguistica) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (cuatro ficheros: `film_efficientnet.onnx`, `token_learner.onnx`, `transformer.onnx`, `use_large_v5.onnx`) y `vocab.txt` para el tokenizador USE |

## Arquitectura y entrenamiento

La politica sigue el diseno original de RT-1: un backbone EfficientNet con modulacion FiLM condicionada por el embedding de la instruccion (`film_efficientnet.onnx`, entrada `image` `[N, 300, 300, 3]` float32 y `context` `[N, 512]` float32, salida `features` `[N, 9, 9, 512]`), seguido de un Token Learner que comprime cada mapa de caracteristicas en 8 tokens de 512 dimensiones (`token_learner.onnx`, salida `tokens` `[N, 8, 512]`). El Transformer (`transformer.onnx`) recibe una secuencia de `[B, 114, 512]` con una mascara de atencion `[114, 114]` y produce logits `[B, 114, 256]`, es decir, 256 bins discretos por dimension de accion. La instruccion en lenguaje natural se codifica con Universal Sentence Encoder Large `/5` en un vector de 512 dimensiones (`use_large_v5.onnx`, entrada `token_ids` int64, salida `embedding` `[1, 512]`).

Los parametros proceden del checkpoint `rt1main` publicado por Google en `google-research/robotics_transformer` (Apache 2.0); la conversion no modifica su procedencia. El modelo original se entreno sobre el dataset Fractal (Everyday Robots / Google Robot), con acciones expresadas como deltas del efector final en el marco de ese robot. El autor de la conversion no documenta cifras de tokens de entrenamiento, composicion del dataset, ni etapas de RLHF o DPO; la informacion disponible se limita al proceso de conversion, la verificacion de equivalencia numerica y el pipeline de inferencia.

## Capacidades

- Generacion de acciones discretizadas de robot a partir de observaciones visuales y una instruccion en lenguaje natural: produce logits de 256 bins por dimension de accion.
- Control condicionado por lenguaje natural: la instruccion se inyecta como embedding USE Large `/5` en el bloque FiLM de la vision y en la politica.
- Razonamiento a partir de un historial corto: el Transformer consume un historial de 6 fotogramas (secuencia de 114 posiciones).
- Vision: procesa imagenes RGB de 300x300 y extrae mapas de caracteristicas de 9x9x512, reducidos a 8 tokens por fotograma mediante Token Learner.
- Ejecucion multiplataforma: los mismos ficheros ONNX se ejecutan con ONNX Runtime y OpenVINO, en CPU y en GPU integrada.
- No soporta tool calling, function calling, modo agente ni dialogos multi-turno; es una politica de control, no un asistente conversacional.
- Capacidades multilingues: no disponibles; no se documenta el conjunto de idiomas cubiertos por el tokenizador USE.
- Capacidad especial: la conversion permite reproducir la politica oficial de TensorFlow en entornos sin TensorFlow, con verificacion de equivalencia frente a las acciones de referencia.

## Casos de uso

- Replicacion de experimentos de RT-1 sin TensorFlow: investigadoras e investigadores pueden ejecutar la politica `rt1main` con ONNX Runtime en CPU y comparar acciones contra la referencia oficial almacenada en `test_data/episode_00001/tensorflow_reference.json`, util para auditar la conversion o como base de experimentos de reproduccion.
- Inferencia en hardware de bajo consumo: con OpenVINO en GPU integrada se obtiene una mediana de 15,0 ms por paso de politica (p95 15,9 ms), 5,7 veces mas rapido que ONNX Runtime en CPU, lo que permite prototipado en portatiles con grafica integrada Intel Arc.
- Control en bucle cerrado de un robot movil en laboratorio: el pipeline de seis fotogramas mas instruccion en lenguaje natural permite generar deltas del efector final sobre el robot Google Robot o sobre un gemelo cinematico, siempre con controles de seguridad independientes y limites de espacio de trabajo.
- Simulacion y replay cinematico: el repositorio incluye una reproduccion sin objetos ni contactos de un episodio de Fractal; la misma tuberia sirve para validar integraciones de control antes de pasar a robot fisico.
- Integracion en un stack de robotica basado en ONNX: al exponer los cuatro modulos como grafos ONNX separados, se pueden insertar en runtimes propios (ONNX Runtime, OpenVINO) y comparar latencias o precisiones sin reentrenar el modelo.
- Investigacion sobre Vision-Language-Action: sirve como referencia de comparacion para nuevos modelos VLA que se evalues frente a RT-1 en episodios de Fractal, usando las 46.013 salidas de la verificacion como base de reproducibilidad.
- Educacion y formacion en robotica: el pipeline en Python/NumPy del repositorio permite explicar paso a paso el preprocesado de imagen, el tokenizador USE, la mascara de atencion y la decodificacion de acciones sin depender de TensorFlow.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni metricas de exito de tarea). Lo que si se publica es la verificacion de equivalencia frente a la politica oficial de TensorFlow sobre 100 episodios de Fractal (4.183 fotogramas y 46.013 tokens de accion):

| Runtime | Dispositivo | Precision | Mediana (ms) | p95 (ms) | Aceleracion vs ONNX Runtime | Tokens distintos (de 46.013) |
|---|---|---|---|---|---|---|
| TensorFlow 2.14.0 (referencia) | CPU | FP32 | 562,2 | 601,9 | – | – |
| ONNX Runtime 1.32.0 | CPU | FP32 | 86,2 | 124,6 | 1,0x | 0 |
| OpenVINO 2026.5.1 | CPU | FP32 | 28,6 | 38,8 | 3,0x | 0 |
| OpenVINO 2026.5.1 | GPU integrada | FP32 | 15,0 | 15,9 | 5,7x | 1 (0,002 %) |

Los tiempos cubren un paso de politica sin carga de modelo ni codificacion de la instruccion, medidos sobre un Intel Core Ultra X7 358H con graficos Arc B390. La aceleracion se calcula respecto a la mediana de ONNX Runtime, ya que ambos runtimes ejecutan los mismos modelos ONNX. El tiempo de TensorFlow no es directamente comparable: su politica ejecuta el Transformer 11 veces por paso, mientras que el pipeline ONNX lo ejecuta una sola vez. En GPU integrada, un unico token difiere en 2 de los 256 bins de accion. Con FP16 cambian 231 tokens, por lo que el autor no lo recomienda.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo ocupa 0,8 GB en total, por lo que los cuatro grafos ONNX en FP32 caben en memoria de forma holgada en cualquier GPU de consumo actual.
- GPU recomendadas: no se publican recomendaciones por modelo; las mediciones del autor se hicieron en CPU (Intel Core Ultra X7 358H) y en GPU integrada Intel Arc B390.
- Cabe en GPU de consumo: si, por tamano de ficheros; no hay datos de rendimiento en GPU dedicadas como RTX 4090 o A100.
- Opciones de despliegue: ONNX Runtime (CPU y GPU) y OpenVINO 2026.5.1 (CPU y GPU integrada), segun las cifras publicadas. No se documenta soporte con vLLM, llama.cpp, Ollama ni TGI, que no aplican a una politica de robot de este tipo.
- Latencia y throughput: mediana de 15,0 ms por paso de politica en OpenVINO sobre GPU integrada; 28,6 ms en OpenVINO sobre CPU; 86,2 ms en ONNX Runtime sobre CPU. El throughput no se publica.
- Notas de despliegue: se requiere Python 3.11 o superior y el codigo auxiliar de `onnx/rt1_pipeline.py`; los modelos ONNX no son usables por si solos. Las instrucciones se codifican con USE Large `/5`, incluida la reimplementacion en Python del procesado de texto, que tambien maneja palabras fuera del vocabulario.
- Integridad: el repositorio incluye `SHA256SUMS` y un script `scripts/checksums.py` para verificar los ficheros tras la descarga.

## Comparativa con modelos similares

| Modelo | Formato | Contexto / historial | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RT-1 ONNX (`johyeongseob`) | ONNX (4 modulos) | Historial de 6 fotogramas, secuencia de 114 posiciones | 0 tokens distintos en ONNX Runtime CPU y OpenVINO CPU; 1 de 46.013 en GPU integrada | Apache 2.0 | Hugging Face y GitHub |
| RT-1 oficial (`google-research/robotics_transformer`, checkpoint `rt1main`) | TensorFlow | Misma politica; ejecuta el Transformer 11 veces por paso | Referencia: mediana de 562,2 ms por paso en CPU | Apache 2.0 | GitHub de Google Research |
| RT-2 (mencionado en la literatura de VLA) | No disponible | No disponible | No disponible en la informacion proporcionada | No disponible | No disponible |

La unica alternativa directamente comparable en la informacion disponible es el checkpoint original de TensorFlow del que derivan estos pesos; no se incluido detalles en la ficha para otros modelos VLA porque la fuente no los aporta.

## Limitaciones y advertencias

- La equivalencia numerica se midio sobre episodios grabados; no certifica exito de tarea ni seguridad fisica del robot.
- El despliegue en robot real exige controles de seguridad independientes, limites de espacio de trabajo, prevencion de colisiones y sistemas de parada de emergencia.
- La politica se entreno sobre el manipulador movil Everyday Robots; las acciones son deltas del efector final en el marco de ese robot, por lo que no son transferibles sin adaptacion a otra cinematica.
- Las predicciones de accion son una reproduccion cinematica sin objetos ni contactos; no modela dinamica fisica ni friccion.
- Es una conversion independiente de la comunidad: no es un producto oficial de Google y no cuenta con su respaldo.
- No usa FP16: altera 231 de 46.013 tokens de accion; hay que ejecutar en FP32.
- No es un modelo autonomo: sin el codigo de pegamento en Python y NumPy del repositorio GitHub, los ficheros ONNX no producen acciones utiles.
- No constan sesgos conocidos especificos en la informacion disponible, pero el dataset de origen (Fractal) esta limitado a un unico robot y a tareas de manipulacion de laboratorio, lo que restringe la generalizacion fuera de ese dominio.
- No se documenta cobertura linguistica del tokenizador USE ni el comportamiento con instrucciones fuera de distribucion.
- Restricciones de licencia: Apache 2.0 para los pesos ONNX y el vocabulario USE; los datos de `test_data/` provienen de Fractal RT-1 bajo CC BY 4.0; el GIF de demostracion usa el modelo MuJoCo Menagerie Google Robot (Apache 2.0) y imagenes del mismo dataset (CC BY). Es necesario mantener la atribucion en `LICENSE` y `NOTICE`.

## Enlaces

- [Hugging Face: johyeongseob/rt-1-onnx](https://huggingface.co/johyeongseob/rt-1-onnx)
- [Repositorio GitHub: johyeongseob/rt-1-onnx](https://github.com/johyeongseob/rt-1-onnx)
- [Documentacion de validacion](https://github.com/johyeongseob/rt-1-onnx/blob/main/docs/validation.md)
- [Paper RT-1: Robotics Transformer for Real-World Control at Scale](https://arxiv.org/abs/2212.06817)
- [Implementacion oficial: google-research/robotics_transformer](https://github.com/google-research/robotics_transformer)
- [Universal Sentence Encoder Large `/5` (Kaggle Models)](https://www.kaggle.com/models/google/universal-sentence-encoder/tensorFlow2/large/2)
- [Dataset Fractal RT-1 (TensorFlow Datasets)](https://www.tensorflow.org/datasets/catalog/fractal20220817_data)
- [MuJoCo Menagerie: Google Robot](https://github.com/google-deepmind/mujoco_menagerie/tree/main/google_robot)
- [Demo GIF de la conversion](https://raw.githubusercontent.com/johyeongseob/rt-1-onnx/main/assets/google_robot_demo.gif)
