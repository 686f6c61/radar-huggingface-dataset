# frankzydou/RigidFormer

## Resumen

RigidFormer es un simulador aprendido de dinámica de cuerpos rígidos con múltiples objetos, desarrollado por Frank-ZY-Dou y publicado bajo licencia MIT. A diferencia de los modelos de lenguaje, es un modelo de visión y física: recibe nubes de puntos de una escena y predice el movimiento rígido (posición y rotación) de cada objeto a lo largo del tiempo. Está construido sobre un Transformer centrado en objetos (object-centric) y se distribuye como una familia de checkpoints, uno por cada subconjunto del dataset MOVi (MOVi-Sphere, MOVi-A y MOVi-B).

Cada checkpoint tiene 107,0 M de parámetros en el forward pass y 148,4 M almacenados, un tamaño contenido que permite evaluarlo en una sola GPU. El modelo resuelve el problema de la predicción de dinámica a largo plazo sin motor físico explícito: aprende las interacciones y colisiones a partir de datos y las aplica de forma autorregresiva durante cientos de pasos.

Es relevante para investigación en simulación aprendida, robótica y visión por computador, y también para quienes necesitan un sustituto ligero de motores físicos en entornos controlados. Incluye además variantes entrenadas con nubes de puntos parciales procedentes de una única cámara de profundidad, junto con una red de completado de geometría.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer object-centric para dinámica de cuerpos rígidos |
| Parametros totales | 107,0 M (forward pass); 148,4 M almacenados |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana temporal definida por la configuración de rollout) |
| Tipos de cuantizacion | no disponible (pesos en punto flotante, formato .pth) |
| Idiomas soportados | no aplica (modelo de visión y física, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pth) |
| Libreria | pytorch |
| Tamano del repositorio | 5,4 GB |
| Dataset de entrenamiento | frankzydou/RigidFormer-MOVi |
| Paper | arXiv:2605.09196 |

## Arquitectura y entrenamiento

RigidFormer emplea un Transformer centrado en objetos: la escena se representa como un conjunto de objetos, cada uno descrito por su nube de puntos, y el modelo razona sobre las relaciones entre ellos para predecir sus transformaciones rígidas (traslación y rotación) paso a paso. La predicción es autorregresiva: el estado predicho se realimenta para generar el siguiente fotograma físico, lo que permite hacer rollout durante cientos de pasos.

Se entrena sobre el dataset MOVi en sus variantes Sphere, A y B, con un checkpoint específico por variante. La model card no detalla el número de tokens, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables a este dominio). Las variantes parciales se obtienen por fine-tuning sobre nubes de puntos incompletas captadas por una cámara de profundidad, y se acompañan de una red de completado entrenada con las escenas de entrenamiento de MOVi-B más 2.400 escenas adicionales. No se documentan innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Predicción de dinámica de cuerpos rígidos multiobjeto: estima posición y rotación de cada objeto en pasos futuros.
- Rollout autorregresivo a largo plazo, con evaluaciones hasta el fotograma físico 400.
- Procesamiento de nubes de puntos completas (variantes estándar) y parciales de una sola cámara de profundidad (variantes `_partial`).
- Completado de geometría en la cara ocluida de cada objeto mediante la red `completion.pth`.
- Evaluación con distintos tamaños de paso (1, 5 y 10) y protocolos de estimación de posición (hopnet).
- No soporta tool calling, function calling, agentes, capacidades multilingües ni modos de razonamiento tipo thinking.

## Casos de uso

- Simulación aprendida en investigación: sustituir o complementar un motor físico en experimentos de dinámica de cuerpos rígidos, aprovechando el rollout autorregresivo hasta 400 pasos con errores de posición documentados.
- Robótica de manipulación: predecir cómo se moverán los objetos de una escena tras una interacción, usando las variantes parciales alimentadas por una cámara de profundidad real.
- Percepción con oclusión: emplear la red de completado para reconstruir la geometría oculta de los objetos antes de predecir su movimiento.
- Benchmarking de simuladores aprendidos: comparar nuevos métodos contra los RMSE de posición y errores de rotación publicados en la model card sobre MOVi-Sphere, MOVi-A y MOVi-B.
- Planificación en entornos controlados: integrar el modelo como predictor de estado en bucles de planificación de corto horizonte (fotogramas 25-100), donde el error de posición se mantiene en el orden de centímetros.
- Docencia y prototipado: experimentar con dinámica aprendida en una sola GPU gracias a los 107 M de parámetros del forward pass y a los checkpoints públicos con SHA-256 verificado.

## Benchmarks y rendimiento

Resultados en el split de test, paso 1, rollout desde cuatro fotogramas de referencia, error en los fotogramas físicos 25 a 400 (120 escenas de test, estimador de posición hopnet):

| Modelo | Metrica | @25 | @50 | @75 | @100 | @200 | @300 | @400 |
|---|---|---|---|---|---|---|---|---|
| MOVi-Sphere | position RMSE (m) | 0,0052 | 0,0215 | 0,0451 | 0,0779 | 0,3183 | 0,7439 | 1,1911 |
| MOVi-Sphere | rotation error (deg) | 0,653 | 2,933 | 6,277 | 10,745 | 47,304 | 93,222 | 106,549 |
| MOVi-A | position RMSE (m) | 0,0109 | 0,0402 | 0,0860 | 0,1451 | 0,5181 | 1,0482 | 1,5685 |
| MOVi-A | rotation error (deg) | 1,369 | 4,809 | 10,637 | 17,568 | 56,553 | 91,524 | 106,223 |
| MOVi-B | position RMSE (m) | 0,0068 | 0,0298 | 0,0613 | 0,1080 | 0,4374 | 0,9402 | 1,4138 |
| MOVi-B | rotation error (deg) | 0,680 | 3,288 | 7,163 | 12,646 | 49,602 | 91,984 | 107,141 |

Variantes con nubes de puntos parciales (objetos observados: 756 de 772 en MOVi-Sphere, 751 de 772 en MOVi-A, 796 de 804 en MOVi-B):

| Modelo | Metrica | @25 | @50 | @75 | @100 | @200 | @300 | @400 |
|---|---|---|---|---|---|---|---|---|
| MOVi-Sphere | position RMSE (m) | 0,0063 | 0,0255 | 0,0540 | 0,0928 | 0,3644 | 0,8183 | 1,2783 |
| MOVi-Sphere | rotation error (deg) | 0,622 | 2,922 | 6,230 | 10,628 | 50,787 | 97,067 | 110,370 |
| MOVi-A | position RMSE (m) | 0,0130 | 0,0472 | 0,0924 | 0,1559 | 0,5918 | 1,2103 | 1,8153 |
| MOVi-A | rotation error (deg) | 1,345 | 4,709 | 9,775 | 16,441 | 60,517 | 99,837 | 113,083 |
| MOVi-B | position RMSE (m) | 0,0079 | 0,0335 | 0,0688 | 0,1199 | 0,4706 | 0,9822 | 1,4850 |
| MOVi-B | rotation error (deg) | 0,737 | 3,539 | 7,538 | 13,213 | 55,938 | 99,292 | 114,316 |

Los registros completos, con pasos 5 y 10 y el MAE de rotación, están en el directorio `eval/` del repositorio de código. No se proporcionan comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 107 M de parámetros en el forward pass, una estimación razonable es de unos pocos GB, pero no está confirmada en la model card.
- GPU recomendadas: no especificadas por el autor; por tamaño, cualquier GPU con suficiente memoria para el modelo y las nubes de puntos debería bastar.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño del modelo, aunque no se documenta qué tarjetas concretas se han probado.
- Opciones de despliegue: PyTorch con los scripts `scripts/eval.sh` del repositorio de código; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.
- Descarga de pesos: `hf download frankzydou/RigidFormer ...` con verificación SHA-256 incluida en la model card.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. Como referencia de categoría, RigidFormer se sitúa frente a simuladores aprendidos de dinámica de objetos (por ejemplo, enfoques basados en grafos de interacción o en predicción neuronal de estados), pero no se dispone de datos de esos modelos en la documentación proporcionada para establecer una tabla comparativa con parámetros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre MOVi (Sphere, A y B); la generalización a escenas del mundo real fuera de la distribución no está demostrada.
- El error crece de forma marcada con el horizonte: en MOVi-Sphere el RMSE de posición pasa de 0,0052 m en el paso 25 a 1,1911 m en el paso 400, y el error de rotación supera los 90 grados en el paso 300.
- Las variantes parciales solo evalúan los objetos observados (no todos los de la escena), lo que limita la comparación directa con las variantes completas.
- No es un modelo de lenguaje: no procesa texto, no soporta tool calling ni agentes, y su uso queda restringido a visión y simulación física.
- La licencia MIT permite uso comercial, pero no se documentan sesgos, riesgos de alucinación ni garantías de robustez en producción.
- No se detallan requisitos de hardware, latencia ni throughput, por lo que el despliegue en producción requiere una evaluación propia.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una adopción muy temprana y poca validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/frankzydou/RigidFormer
- Dataset: https://huggingface.co/datasets/frankzydou/RigidFormer-MOVi
- Paper: https://arxiv.org/abs/2605.09196
- Código: https://github.com/Frank-ZY-Dou/Dynamics-Modeling/tree/main/RigidFormer
- Documentación de nubes de puntos parciales: https://github.com/Frank-ZY-Dou/Dynamics-Modeling/blob/main/RigidFormer/docs/partial_point_clouds.md
