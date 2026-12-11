# herooooooooo/smolvla-geco-libero-goal

## Resumen

SmolVLA + GeCO sobre LIBERO-Goal es un checkpoint de política visión-lenguaje-acción (VLA) desarrollado por el usuario `herooooooooo` como parte de una reproducción pública del artículo "Generative Control as Optimization" (GeCO). Se trata de un ajuste fino de `lerobot/smolvla_base` (450 millones de parámetros) sobre las 428 demostraciones de entrenamiento del benchmark LIBERO-Goal, sustituyendo el objetivo estándar de flow matching por el flow matching independiente del tiempo que propone GeCO. El modelo genera trozos de acción (action chunks) de 50 pasos y, además, devuelve de forma gratuita una puntuación de novedad por llamada de planificación.

La relevancia del checkpoint es doble. Por un lado, demuestra que el objetivo de GeCO es viable sobre una arquitectura VLA real y pequeña, alcanzando un 97 % de éxito en LIBERO-Goal frente al 87 % de la misma receta con flow matching estándar. Por otro, la norma del campo de acción en el punto de parada de la optimización funciona como detector de fuera de distribución (OOD) sin red auxiliar, ensemble ni muestreo repetido: AUROC de 0,917 en LIBERO-Spatial frente a 0,854 del baseline.

El modelo está pensado para investigación en robótica y evaluación de detección OOD, no para despliegue comercial en producción. Requiere el código de reproducción del autor (parche sobre LeRobot 0.7), no funciona con el pipeline estándar de SmolVLA de LeRobot y su licencia Apache 2.0 permite reutilización con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en SmolVLA: backbone SmolVLM2 congelado + experto de acción flow-matching de 100M (objetivo GeCO) |
| Parametros totales | 450.046.176 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin versiones GGUF publicadas) |
| Idiomas soportados | no disponible (modelo de acción robótica; el backbone es SmolVLM2) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/smolvla_base`: un backbone de visión-lenguaje SmolVLM2 congelado (unos 350M de parámetros) más un experto de acción de 100M entrenado con flow matching. El ajuste fino sustituye el objetivo estándar por el de GeCO: el experto recibe un chunk ruidoso con un tiempo de entrada fijo (t = 0) y se entrena para que las acciones expertas sean ceros de su campo vectorial. Las 25 dimensiones de acción de relleno se mantienen a cero tanto en entrenamiento como en inferencia, ya que de lo contrario filtrarían el nivel de ruido a un modelo que debe inferirlo.

El entrenamiento se realizó durante 10.000 pasos con batch de 16 (unas 3 épocas de LIBERO-Goal), semilla 1000, AdamW a 1e-4 con los valores por defecto de SmolVLA de LeRobot, en una única RTX 4090 de 16 GB. La normalización de estados y acciones usa únicamente las 428 episodios de LIBERO-Goal, evitando la fuga del conjunto OOD (LIBERO-Spatial) que produce la normalización por defecto de LeRobot. En inferencia se aplican 10 pasos de optimización con los tamaños de paso del artículo (0,25 decayendo geométricamente hasta 0,02) y se ejecutan 10 de las 50 acciones predichas por llamada.

## Capacidades

- Generación de acciones robóticas en formato de chunk de 50 pasos a partir de observaciones visuales e instrucciones en lenguaje natural.
- Control de manipulación de brazos robóticos en entornos tipo LIBERO (mesa con objetos).
- Detección de fuera de distribución por llamada de planificación: la norma del campo de acción en el punto de parada (score GeCO) es pequeña en escenas familiares y grande en escenas no vistas.
- Integración con el ecosistema LeRobot mediante un parche que reemplaza el sampler y el objetivo de entrenamiento de SmolVLA.
- Soporte de evaluación cerrada con las suites de LIBERO (Goal, Spatial) mediante el script `eval_variant.py` del autor.
- No soporta tool calling, agentes multi-paso ni capacidades de audio; el backbone es de visión-lenguaje pero el modelo está especializado en acción.

## Casos de uso

- Evaluación de detección OOD en robótica: usar el score GeCO (norma del campo) como alarma cuando el robot se enfrenta a layouts o instrucciones no vistas, sin entrenar un detector adicional. El umbral de 4,40 conserva el 90 % de llamadas in-distribution en la evaluación del autor.
- Reproducción de resultados académicos: validar la Tabla 5 del artículo GeCO sobre una VLA pequeña y comparar con el baseline de flow matching estándar usando el mismo seed y escenas de inicio emparejadas.
- Investigación en objetivos de entrenamiento para VLA: servir de punto de partida para experimentar con flow matching independiente del tiempo en lugar del condicionado por t, manteniendo el resto de la receta de SmolVLA.
- Prototipado de políticas de manipulación de bajo coste: con 450M de parámetros y entrenamiento en una RTX 4090, es viable iterar sobre datos propios de demostraciones de mesa antes de escalar a modelos mayores.
- Filtrado de datos en pipelines de aprendizaje por imitación: usar el score de OOD para descartar episodios de demostración que se alejan de la distribución de entrenamiento antes de reentrenar.
- Benchmarking de robustez: comparar la tasa de éxito y el AUROC de este checkpoint contra otras variantes de SmolVLA sobre LIBERO-Spatial para estudiar la transferencia entre suites.

## Benchmarks y rendimiento

Resultados del autor en LIBERO, evaluación cerrada, 100 episodios por suite. AUROC sobre llamadas de planificación, 20 muestreadas por episodio, intervalo bootstrap del 95 % sobre episodios.

| Metrica | Este modelo (GeCO) | Flow matching estándar | Articulo, Tabla 5 |
|---|---|---|---|
| AUROC OOD (score crudo por llamada) | 0,917 [0,894; 0,934] | 0,854 [0,822; 0,882] | 0,93 (GeCO) vs 0,53 (baseline) |
| Llamadas OOD marcadas reteniendo el 90 % de ID | 69,9 % | 53,8 % | 82,4-84,0 % |
| Éxito en LIBERO-Goal | 97 % | 87 % | no disponible |
| Éxito en LIBERO-Spatial | 0 % | 0 % | no disponible |

Diferencia emparejada GeCO menos baseline en AUROC: +0,063 [+0,033; +0,095] para esta semilla. Con los filtros online del artículo (media móvil o leaky bucket sobre los 10 pasos de refinamiento, umbrales calibrados para retener el 90 % de llamadas ID) el AUROC por llamada alcanza 0,98-0,99 y se marcan el 95-97 % de llamadas OOD, pero en ese punto de operación cerca del 40 % de episodios ID se detendrían al menos una vez. Score mediano por llamada: 2,65 en LIBERO-Goal retenido y 5,33 en LIBERO-Spatial.

## Requisitos de hardware

- VRAM estimada para inferencia: el entrenamiento cupo en una RTX 4090 de 16 GB con batch 16; la inferencia con batch 1 requiere bastante menos, aunque el autor no publica la cifra exacta.
- GPU recomendadas: RTX 4090 (validada por el autor), A100 o H100 para evaluación con batch mayor o varias suites en paralelo.
- Cabe en GPU de consumo: sí, al menos en RTX 4090; no hay datos para GPUs de 8 GB.
- Opciones de despliegue: LeRobot 0.7.0 con el parche GeCO del autor (obligatorio); no es compatible con el pipeline estándar de SmolVLA ni con llama.cpp, Ollama, vLLM o TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles. La inferencia implica 10 pasos de optimización por llamada de planificación, lo que multiplica el coste frente a un sampler de un solo paso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Éxito LIBERO-Goal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (SmolVLA + GeCO) | 450M | no disponible | 97 % | Apache 2.0 | Hugging Face |
| `lerobot/smolvla_base` | 450M | no disponible | no disponible (modelo base sin ajuste a LIBERO) | Apache 2.0 | Hugging Face |
| Misma receta con flow matching estándar | 450M | no disponible | 87 % | Apache 2.0 | no publicada como checkpoint |
| Artículo GeCO (Tabla 5, VLA del paper) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El éxito en LIBERO-Spatial es del 0 %: el modelo no generaliza a layouts e instrucciones no vistos, aunque su detector OOD sí los señala.
- El score GeCO depende de la escala: el umbral de 4,40 está calibrado sobre la evaluación del autor y debe recalibrarse con datos in-distribution propios, ya que la magnitud depende del tamaño del chunk y de la escena.
- Los filtros online que elevan el AUROC a 0,98-0,99 detienen al menos una vez cerca del 40 % de episodios in-distribution, lo que limita su uso en producción sin ajuste fino del punto de operación.
- Requiere el código de reproducción del autor y LeRobot 0.7.0 con torch 2.11; no funciona con el pipeline estándar de SmolVLA ni con herramientas de inferencia genéricas.
- Resultados de una sola semilla (1000) y de una reproducción independiente, no de los autores originales del artículo; las cifras pueden no replicarse exactamente.
- Riesgo de alucinación en el sentido de acciones plausibles pero incorrectas en escenas novedosas: el modelo ejecuta la política aprendida sin verificación externa.
- Sesgos: el dataset LIBERO-Goal está acotado a tareas de mesa con objetos concretos; el modelo hereda las limitaciones de diversidad visual y de instrucciones de ese conjunto.
- Licencia Apache 2.0 permite uso comercial, pero el checkpoint se distribuye sin garantías y el autor no documenta un proceso de validación en entornos reales.
- No hay información sobre cuantizaciones, latencia ni consumo de VRAM en inferencia, lo que dificulta planificar despliegues en hardware distinto al validado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/herooooooooo/smolvla-geco-libero-goal
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Space de reproducción: https://huggingface.co/spaces/herooooooooo/repro-generative-control-as-optimization
- Traza del agente (dataset): https://huggingface.co/datasets/herooooooooo/repro-generative-control-as-optimization-trace
- Artículo GeCO: https://arxiv.org/abs/2603.17834
- Dataset LIBERO: https://huggingface.co/datasets/HuggingFaceVLA/libero
