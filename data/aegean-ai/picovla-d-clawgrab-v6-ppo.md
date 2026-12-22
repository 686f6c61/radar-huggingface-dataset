# aegean-ai/picovla-d-clawgrab-v6-ppo

## Resumen

picovla-d-clawgrab-v6-ppo es una política de visión-lenguaje-acción (VLA) de tamaño muy reducido, con 915.853 parámetros, desarrollada por aegean-ai y publicada con licencia Apache 2.0. Se obtiene mediante ajuste fino con PPO durante 819.200 pasos de simulación sobre la política de imitación del mismo seed, picovla-d-clawgrab-v6-bc. El entorno es ClawGrab, una pequeña máquina de garra simulada en la que una instrucción nombra uno de tres cuadrados de color y la política debe depositarlo en la tolva.

El interés del modelo es metodológico más que de producto: demuestra que una política VLA de menos de un millón de parámetros puede aprender una tarea de control visuomotor con instrucciones en lenguaje natural a partir de una imagen de 64 x 64 píxeles y una frase corta, y que el ajuste con RL (PPO) sobre una recompensa de entrega mejora el éxito frente al experto programado en el arranque de referencia (76,3 % de media intercuartílica frente a 70,4 %). No es un modelo de propósito general: solo funciona en este simulador y con un vocabulario muy limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) de tipo PicoVLA-D; detalles internos no disponibles |
| Parametros totales | 915.853 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada: una imagen de 64 x 64 y una instrucción corta) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible; vocabulario de instrucciones muy reducido y en inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato de checkpoint de LeRobot 0.7.1) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna más allá de identificarla como PicoVLA-D, una política de visión-lenguaje-acción que recibe una observación visual de 64 x 64 píxeles y una instrucción textual y emite acciones de control de la garra. El checkpoint se publica en el formato de LeRobot 0.7.1 y requiere el paquete `lerobot_policy_picovla` para su carga.

El entrenamiento parte de la política clonada picovla-d-clawgrab-v6-bc (mismo seed) y aplica PPO sobre la recompensa de entrega durante 819.200 pasos de simulador, con tasa de aprendizaje 3e-5. Se publican cinco seeds (seed0 a seed4); la rama `main` contiene seed0, fijado antes del entrenamiento y no seleccionado por puntuación. El repositorio incluye `training.json` con ajustes, versiones y medidas, y `scores.json` con el resultado de cada episodio de test.

## Capacidades

- Control visuomotor en simulación: a partir de una imagen de 64 x 64 y una instrucción, ejecuta la secuencia de acciones para mover la garra y soltar el cuadrado nombrado en la tolva.
- Seguimiento de instrucciones de selección entre tres cuadrados de color, con vocabulario reducido.
- Política de un solo paso de decisión por observación; no es un modelo generativo de texto ni mantiene conversaciones.
- No soporta tool calling, function calling, agentes multi-paso ni razonamiento encadenado.
- No tiene capacidades multilingües documentadas; rechaza instrucciones con palabras fuera de su vocabulario.
- No incluye visión general, audio ni modo de razonamiento; la visión se limita a la observación de 64 x 64 del simulador.

## Casos de uso

- Investigación en aprendizaje por refuerzo aplicado a VLA: usar el checkpoint como punto de partida para experimentos de PPO sobre políticas de imitación en entornos simulados de bajo coste computacional.
- Evaluación reproducible de políticas robóticas: el comando `lerobot-eval` con 500 episodios y semilla fija permite comparar seeds y variantes con una métrica objetiva (porcentaje de entregas correctas).
- Docencia y prototipado de robótica simulada: el entorno ClawGrab y una política de menos de un millón de parámetros permiten montar un ciclo completo de entrenamiento y evaluación en hardware modesto.
- Estudio de brecha entre experto programado y política aprendida: sirve para analizar cómo el RL supera al experto en el arranque de referencia (76,3 % frente a 70,4 %) y cómo degrada fuera de distribución (11,3 % desde arranque aleatorio).
- Base para ablaciones de diseño de políticas VLA: al ser un modelo pequeño con cinco seeds publicados, permite medir varianza entre semillas e intervalos intercuartílicos en tareas de manipulación simples.
- Integración en pipelines de LeRobot: el checkpoint se carga con la librería estándar de LeRobot 0.7.1 y el paquete de política, lo que facilita incluirlo en flujos de evaluación automatizados.

## Benchmarks y rendimiento

Métrica: porcentaje de episodios que terminan con el cuadrado nombrado en la tolva, evaluado sobre los 500 layouts de test de ClawGrab v6 en el último checkpoint.

| Revision | Arranque de referencia | Arranque aleatorio |
|---|---|---|
| seed0 | 78,2 % | 14,2 % |
| seed1 | 74,6 % | 10,4 % |
| seed2 | 80,8 % | 9,4 % |
| seed3 | 76,0 % | 14,0 % |
| seed4 | 71,2 % | 9,6 % |
| Media intercuartílica (intervalo del 95 %) | 76,3 % (72,3 a 79,9) | 11,3 % (9,5 a 14,1) |
| Experto programado | 70,4 % | 80,8 % |
| Política aleatoria | 0,0 % | 0,0 % |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB para los pesos (915.853 parámetros en safetensors); el consumo real depende del entorno de simulación y de LeRobot, no disponible en la información proporcionada.
- GPU recomendadas: no se especifican; por tamaño, el modelo cabe en cualquier GPU consumer (por ejemplo, RTX 3060, RTX 4090) e incluso en CPU para inferencia.
- Cabe en GPU consumer: sí, con margen amplio.
- Opciones de despliegue: LeRobot 0.7.1 con `lerobot_policy_picovla` y `clawgrab`; el comando de evaluación usa `lerobot-eval` con `--env.type=envhub`. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| picovla-d-clawgrab-v6-ppo | 915.853 | Imagen 64 x 64 + instrucción corta | 76,3 % media intercuartílica (arranque de referencia) | Apache 2.0 | Hugging Face, LeRobot 0.7.1 |
| picovla-d-clawgrab-v6-bc (modelo base) | No disponible | Imagen 64 x 64 + instrucción corta | No disponible en esta ficha | Apache 2.0 | Hugging Face |
| Experto programado de ClawGrab | No aplica (script) | Estado del simulador | 70,4 % (referencia), 80,8 % (aleatorio) | No disponible | Incluido en el entorno |
| Política aleatoria | No aplica | Estado del simulador | 0,0 % | No disponible | Referencia del entorno |

No se han identificado en la información proporcionada otros modelos VLA comparables de tamaño similar; la comparación se limita a las variantes del propio proyecto y a las líneas base del entorno.

## Limitaciones y advertencias

- Entrenada solo desde el arranque de referencia (garra sobre la tolva): desde un arranque aleatorio falla en la mayoría de episodios (11,3 % de éxito).
- Rechaza instrucciones con palabras fuera de su vocabulario reducido; no es un modelo de lenguaje general.
- Funciona únicamente en el simulador ClawGrab, no en un robot real.
- Riesgo de sobreajuste al entorno y a los 500 layouts de test del dataset ClawGrab v6; no hay datos de generalización a otras distribuciones.
- No se documentan sesgos demográficos ni de otro tipo, pero el vocabulario y los colores están fijados por el entorno.
- Licencia Apache 2.0: permite uso comercial con atribución, pero el uso comercial del modelo fuera del simulador no está validado.
- Requiere versiones concretas de software (LeRobot 0.7.1 y paquetes fijados a un commit de GitHub), lo que puede complicar la reproducibilidad a medio plazo.
- No hay datos de latencia, throughput ni consumo de recursos en producción.

## Enlaces

- Hugging Face: https://huggingface.co/aegean-ai/picovla-d-clawgrab-v6-ppo
- Modelo base: https://huggingface.co/aegean-ai/picovla-d-clawgrab-v6-bc
- Dataset: https://huggingface.co/datasets/aegean-ai/clawgrab
- Entorno: https://huggingface.co/datasets/aegean-ai/clawgrab-env
- Repositorio de paquetes (lerobot_policy_picovla y clawgrab): https://github.com/pantelis/eng-ai-agents
