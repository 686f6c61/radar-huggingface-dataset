# johyeongseob/rt-1-onnx

## Resumen

RT-1 ONNX es una conversión a formato ONNX del modelo RT-1 (Robotics Transformer) de Google, una política viso-lenguaje-acción (VLA) entrenada para control robótico de manipulación real. El modelo original fue presentado en el artículo "RT-1: Robotics Transformer for Real-World Control at Scale" (Brohan et al., 2022) y esta conversión comunitaria, publicada por el usuario johyeongseob, fragmenta la política en tres módulos ONNX independientes (codificador de imagen condicionado por lenguaje, token learner y transformer) junto con el codificador de instrucciones USE Large /5.

El paquete permite ejecutar la política RT-1 en ONNX Runtime y OpenVINO sin depender de TensorFlow, con una mejora de latencia medida de 5,4x en CPU (ONNX Runtime) y 19,2x en CPU (OpenVINO) respecto a la implementación oficial de TensorFlow. El modelo está verificado contra la política oficial sobre 100 episodios grabados del dataset Fractal (4.183 fotogramas, 46.013 tokens de acción) con cero discrepancias en CPU FP32.

Es relevante para desarrolladores de robótica que necesiten desplegar políticas VLA en hardware de borde o entornos sin TensorFlow, aunque el modelo no es utilizable de forma autónoma: requiere código auxiliar Python/NumPy del repositorio GitHub para el tokenizador USE, el preprocesado de imagen, el historial de seis fotogramas y la decodificación de acciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA): FiLM EfficientNet + Token Learner + Transformer sobre historial de 6 fotogramas; instrucción codificada con Universal Sentence Encoder Large /5 |
| Parametros totales | No disponible (repo de 0,8 GB; el checkpoint oficial `rt1main` es de ~35M, dato no confirmado en la información proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (historial fijo de 6 fotogramas; secuencia de entrada al transformer `[B, 114, 512]`) |
| Tipos de cuantizacion | No disponible (los ONNX se distribuyen en FP32; se menciona ejecución FP16 en GPU integrada como modo de ejecución, no como cuantización publicada) |
| Idiomas soportados | No disponible (las instrucciones se codifican con USE Large /5, multilingüe en origen, pero la información disponible no detalla idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`film_efficientnet.onnx`, `token_learner.onnx`, `transformer.onnx`, `use_large_v5.onnx`) + `vocab.txt` |

## Arquitectura y entrenamiento

La política RT-1 original combina un codificador de imagen EfficientNet con modulación FiLM condicionada por la instrucción en lenguaje, un módulo Token Learner que reduce cada mapa de características `[9, 9, 512]` a 8 tokens de 512 dimensiones, y un Transformer que procesa un historial móvil de 6 fotogramas (secuencia de 114 tokens de 512 dimensiones) para emitir 256 logits de acción por paso. Las instrucciones se codifican con el Universal Sentence Encoder Large /5 en un vector de 512 dimensiones.

Esta conversión divide la política en tres grafos ONNX y añade un cuarto para el codificador de instrucciones. El pipeline ejecuta el Transformer una sola vez por paso, mientras que la política oficial de TensorFlow lo ejecuta 11 veces, lo que explica parte de la aceleración reportada. Los parámetros proceden del checkpoint oficial `rt1main` de `google-research/robotics_transformer` (Apache 2.0). La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset más allá de las referencias al dataset Fractal/Everyday Robots, ni si se empleó RLHF o DPO.

## Capacidades

- Generación de acciones robóticas de efector final (deltas en el marco del robot Everyday Robots) condicionadas por una instrucción en lenguaje natural.
- Procesamiento viso-lenguaje-acción: combina 6 fotogramas RGB de 300x300 con una instrucción textual codificada (512 dimensiones).
- Codificación de instrucciones con USE Large /5, incluyendo palabras fuera del vocabulario según la model card.
- Ejecución en ONNX Runtime (CPU FP32) y OpenVINO (CPU FP32, GPU integrada FP16).
- Verificación numérica frente a la política oficial de TensorFlow con 0 tokens diferentes sobre 46.013 en CPU FP32.
- No dispone de tool calling, function calling, modo thinking, visión general más allá de la entrada robótica, audio ni razonamiento multilingüe documentado en la información disponible.

## Casos de uso

- Replay cinemático de episodios grabados: el paquete incluye `test_data/episode_00001/` con 66 fotogramas RGB y las acciones de referencia de TensorFlow, lo que permite validar la conversión y reproducir trayectorias sin robot físico, tal como ilustra el GIF de demostración sobre el episodio 3 ("move coke can near water bottle").
- Despliegue en hardware de borde sin TensorFlow: al ejecutarse en OpenVINO con 29,3 ms de mediana en CPU (Intel Core Ultra X7 358H), el modelo es apto para control de bucle cerrado en plataformas donde instalar TensorFlow 2.14 no es viable.
- Integración en pipelines de robótica existentes basados en ONNX Runtime: el formato ONNX permite cargar los cuatro grafos en cualquier runtime compatible, evitando la dependencia de la librería oficial `robotics_transformer`.
- Investigación sobre políticas VLA: el paquete expone los módulos por separado (`film_efficientnet`, `token_learner`, `transformer`), lo que facilita experimentar con componentes individuales (por ejemplo, sustituir el codificador de instrucciones).
- Benchmarking de runtimes de inferencia: la model card proporciona una comparativa reproducible (TensorFlow CPU vs ONNX Runtime CPU vs OpenVINO CPU/GPU) con latencias medianas y p95, útil como referencia para evaluar otros runtimes.
- Prototipado de control por instrucciones en laboratorio: permite probar comandos textuales del estilo "move X near Y" sobre un robot Everyday Robots o en simulación MuJoCo (el GIF usa el modelo MuJoCo Menagerie Google robot), siempre con controles de seguridad independientes.
- Verificación de integridad y reproducibilidad: el repositorio incluye `SHA256SUMS`, scripts de descarga y tests `pytest` que comparan cada fotograma del episodio 1 frente a la referencia oficial, útil en auditorías de conversiones de modelos.

## Benchmarks y rendimiento

La model card no publica benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.), pero sí una tabla de verificación y rendimiento de inferencia sobre 100 episodios Fractal (4.183 fotogramas, 46.013 tokens de acción):

| Runtime | Dispositivo | Precisión | Mediana (ms) | p95 (ms) | Aceleración | Tokens diferentes (de 46.013) |
|---|---|---|---|---|---|---|
| TensorFlow 2.14.0 (referencia) | CPU | FP32 | 562,2 | 601,9 | 1,0x | – |
| ONNX Runtime 1.18.1 | CPU | FP32 | 103,8 | 139,5 | 5,4x | 0 |
| OpenVINO 2026.4.1 | CPU | FP32 | 29,3 | 44,1 | 19,2x | 0 |
| OpenVINO 2026.4.1 | GPU integrada | FP16 | 14,1 | 15,6 | 39,9x | 231 (0,50%) |

Notas de la model card: los tiempos cubren un paso de política sin carga de modelo ni codificación de instrucción, medidos en Intel Core Ultra X7 358H con gráficos Arc B390. En GPU integrada, 223 fotogramas (5,3%) contienen al menos un token distinto y en dos fotogramas el comando de pinza cambió de casi estático a completamente abierto.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el tamaño total del repositorio es de 0,8 GB, lo que da una cota superior aproximada del peso en memoria en FP32.
- GPU recomendadas: no se especifican GPU discretas; las mediciones se hicieron en CPU Intel Core Ultra X7 358H y GPU integrada Arc B390 con OpenVINO.
- Compatibilidad con GPU de consumo: el modelo cabe con holgura en cualquier GPU de consumo por el tamaño del repositorio (0,8 GB), pero la información disponible no documenta resultados en RTX 4090 u otras.
- Opciones de despliegue: ONNX Runtime 1.18.1 y OpenVINO 2026.4.1 están verificados; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este tipo de modelo).
- Latencia y throughput: mediana de 103,8 ms (ONNX Runtime CPU FP32), 29,3 ms (OpenVINO CPU FP32) y 14,1 ms (OpenVINO GPU integrada FP16); p95 correspondientes de 139,5 ms, 44,1 ms y 15,6 ms.
- Requiere código auxiliar en Python y NumPy del repositorio GitHub (`onnx/rt1_pipeline.py`) para tokenizador, preprocesado, historial de 6 fotogramas, máscara de atención y decodificación; los modelos no son utilizables por sí solos.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / historial | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RT-1 ONNX (esta ficha) | VLA robótico en ONNX | No disponible | Historial fijo de 6 fotogramas | Apache 2.0 | Hugging Face (johyeongseob/rt-1-onnx) |
| RT-1 oficial (TensorFlow) | VLA robótico | No disponible | Historial fijo de 6 fotogramas | Apache 2.0 | google-research/robotics_transformer |
| USE Large /5 | Codificador de texto | No disponible | No aplica | Apache 2.0 | Kaggle Models / TF Hub |

La información disponible no incluye datos comparativos frente a otros modelos VLA (por ejemplo, RT-2, Octo o OpenVLA), por lo que no se dispone de una comparativa de rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- La equivalencia con la política oficial se midió sobre episodios grabados; no certifica el éxito en tareas ni la seguridad física del robot.
- El despliegue en robot real requiere controles de seguridad independientes, límites de espacio de trabajo, prevención de colisiones y sistemas de parada de emergencia.
- La política fue entrenada para el manipulador móvil Everyday Robots; las acciones son deltas de efector final en el marco de ese robot y no son directamente transferibles a otras cinemáticas.
- En GPU integrada con FP16 aparecieron 231 tokens diferentes de 46.013 (0,50%) y en dos fotogramas el comando de pinza cambió de casi estático a completamente abierto, lo que desaconseja FP16 en GPU integrada para control crítico.
- El modelo no es utilizable de forma autónoma: depende de código Python y NumPy del repositorio GitHub para tokenizador, preprocesado, gestión del historial, máscara de atención y decodificación de acciones.
- La información disponible no documenta sesgos conocidos, riesgos de alucinación específicos ni cobertura idiomática de las instrucciones.
- Es una conversión comunitaria independiente, no un producto oficial de Google ni avalado por Google.
- Riesgo adicional no evaluado: al ser un modelo de política robótica, errores en los tokens de acción tienen consecuencias físicas directas.

## Enlaces

- Hugging Face: https://huggingface.co/johyeongseob/rt-1-onnx
- Repositorio GitHub (código, scripts de conversión y documentación): https://github.com/johyeongseob/rt-1-onnx
- Paper RT-1: https://arxiv.org/abs/2212.06817
- Implementación oficial de Google: https://github.com/google-research/robotics_transformer
- Universal Sentence Encoder Large /5 en Kaggle Models: https://www.kaggle.com/models/google/universal-sentence-encoder/tensorFlow2/large/2
- Dataset Fractal RT-1: https://www.tensorflow.org/datasets/catalog/fractal20220817_data
- MuJoCo Menagerie (robot Google): https://github.com/google-deepmind/mujoco_menagerie/tree/main/google_robot
- GIF de demostración: https://raw.githubusercontent.com/johyeongseob/rt-1-onnx/main/assets/google_robot_demo.gif
