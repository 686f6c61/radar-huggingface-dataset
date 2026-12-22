# aegean-ai/picovla-d-clawgrab-v6-bc-nofilm

## Resumen

picovla-d-clawgrab-v6-bc-nofilm es un modelo de vision-language-action (VLA) desarrollado por aegean-ai y publicado en Hugging Face dentro del ecosistema LeRobot. Se trata de una política de imitación entrenada mediante clonado de comportamiento (behavior cloning) sobre las demostraciones del experto del entorno simulado ClawGrab v6, una pequeña máquina de garra en la que una instrucción en lenguaje natural indica a la política qué cuadrado de color debe depositar en la tolva. El modelo recibe una imagen de 64 x 64 píxeles junto con la instrucción y produce las acciones de control.

La variante `nofilm` corresponde a la versión de PicoVLA-D sin capa FiLM, es decir, sin el mecanismo que permite que la instrucción escale las características de imagen. Es, por tanto, un modelo de comparación dentro de una ablación más amplia. El entrenamiento consistió en 8.000 actualizaciones con lotes de 512 muestras, y el checkpoint principal (`seed0`) alcanza un 62,8 % de episodios correctos desde el inicio de referencia, frente al 70,4 % del experto programado.

Con 915.853 parámetros en el checkpoint, es un modelo extremadamente pequeño, pensado para investigación en políticas robóticas ligeras y para ejecutarse en entornos simulados, no para despliegue en robots reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PicoVLA-D (política vision-language-action, sin capa FiLM) |
| Parametros totales | 915.853 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (vocabulario de instrucciones muy reducido, limitado a nombres de colores y términos del entorno) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato LeRobot 0.7.1) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura PicoVLA-D, una política de visión-lenguaje-acción de tipo pequeño que consume una imagen de 64 x 64 y una instrucción textual y emite acciones de control. La variante `nofilm` elimina la capa FiLM, que en la versión completa permite modular las características visuales con la instrucción; en esta configuración la instrucción no escala las características de imagen. El entrenamiento se realizó mediante clonado de comportamiento sobre las demostraciones del experto del entorno ClawGrab v6, durante 8.000 actualizaciones con 512 muestras por lote, con el comando `python -m lerobot_policy_picovla.train clone out --policy picovla_d --seed 0 --set use_film=false`.

El autor documenta cinco semillas (`seed0` a `seed4`), con una variabilidad notable entre ellas. El checkpoint de la rama `main` es `seed0`, fijado antes del entrenamiento y no seleccionado por puntuación. No se documentan datos sobre número de tokens de entrenamiento, composición del dataset más allá de las demostraciones del experto, ni uso de RLHF o DPO.

## Capacidades

- Política de visión-lenguaje-acción para control robótico en simulación: recibe una imagen de 64 x 64 y una instrucción de texto y genera acciones para manipular el cuadrado indicado.
- Interpretación de instrucciones con un vocabulario muy reducido (nombres de colores y términos del entorno ClawGrab); rechaza instrucciones con palabras fuera de ese vocabulario.
- Ejecución de una tarea de manipulación concreta: depositar el cuadrado nombrado en la tolva de la máquina de garra.
- No dispone de generación de texto, razonamiento general, código, matemáticas, tool calling, agentes ni capacidades multilingües.
- No se documenta modo de pensamiento ni capacidades de visión más allá de la entrada de imagen de baja resolución del simulador.

## Casos de uso

- Investigación en políticas VLA ligeras: el modelo sirve como línea base de ablación para medir el efecto de eliminar la capa FiLM en una política de imitación, comparando su rendimiento con la variante completa.
- Evaluación reproducible en simulación: con 500 layouts de test de ClawGrab v6 y el comando `lerobot-eval` documentado, permite reproducir resultados y comparar semillas en un entorno controlado.
- Estudio de sensibilidad a la semilla: las cinco semillas publicadas (38,8 % a 62,8 %) permiten analizar la varianza del entrenamiento por clonado de comportamiento en modelos muy pequeños.
- Benchmark de referencia para entornos de garra: el modelo puede usarse como política base frente al experto programado (70,4 %) y frente a una política aleatoria (0,0 %) en el mismo entorno.
- Pruebas de integración con LeRobot 0.7.1: sirve para validar pipelines de evaluación y carga de checkpoints en el formato de LeRobot con el paquete `lerobot_policy_picovla`.
- Docencia y experimentación en robótica simulada: por su tamaño inferior al millón de parámetros, es adecuado para experimentos de laboratorio con recursos muy limitados en el entorno ClawGrab.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre los 500 layouts de test de ClawGrab v6, en el último checkpoint. La métrica es el porcentaje de episodios que terminan con el cuadrado nombrado en la tolva.

| Revision | Inicio de referencia | Inicio aleatorio |
|---|---|---|
| `seed0` | 62,8 % | 6,8 % |
| `seed1` | 59,0 % | 3,0 % |
| `seed2` | 59,8 % | 4,4 % |
| `seed3` | 47,2 % | 5,2 % |
| `seed4` | 38,8 % | 3,2 % |
| Media intercuartil (intervalo del 95 %) | 55,3 % (41,6 a 61,8) | 4,3 % (3,1 a 6,3) |
| Experto programado | 70,4 % | 80,8 % |
| Política aleatoria | 0,0 % | 0,0 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 915.853 parámetros, el checkpoint es del orden de kilobytes y cabe en cualquier GPU, e incluso en CPU.
- GPU recomendadas: no se especifican; cualquier GPU consumer (por ejemplo, RTX 4090) o incluso CPU es suficiente por el tamaño del modelo.
- Cabe en GPU consumer: sí, con margen amplio, dado el tamaño inferior al millón de parámetros.
- Opciones de despliegue: LeRobot 0.7.1 con el paquete `lerobot_policy_picovla` y el entorno `clawgrab`, mediante `lerobot-eval`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en ClawGrab v6 (inicio de referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| picovla-d-clawgrab-v6-bc-nofilm | 915.853 | no disponible | 62,8 % (seed0); media intercuartil 55,3 % | apache-2.0 | Hugging Face |
| Experto programado (referencia del entorno) | no aplica | no aplica | 70,4 % | no disponible | Script del entorno ClawGrab |
| Política aleatoria (referencia del entorno) | no aplica | no aplica | 0,0 % | no disponible | Script del entorno ClawGrab |

No se dispone de datos de otras políticas VLA comparables en la información proporcionada.

## Limitaciones y advertencias

- Entrenado solo desde el inicio de referencia (garra suspendida sobre la tolva); desde un inicio aleatorio falla en la mayoría de episodios (media intercuartil del 4,3 %).
- Gran variabilidad entre semillas: los resultados van del 38,8 % al 62,8 % desde el inicio de referencia.
- Rechaza instrucciones con palabras fuera de su vocabulario reducido.
- Funciona únicamente en el simulador ClawGrab, no en un robot real.
- Es una variante de ablación sin capa FiLM; no debe interpretarse como la versión completa de PicoVLA-D.
- No se documentan sesgos, riesgo de alucinación ni restricciones adicionales de licencia más allá de apache-2.0; el uso comercial está permitido por la licencia, pero la aplicabilidad real del modelo está limitada al simulador.
- Requiere versiones concretas: LeRobot 0.7.1 y los paquetes `lerobot_policy_picovla` y `clawgrab` desde el repositorio indicado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aegean-ai/picovla-d-clawgrab-v6-bc-nofilm
- Dataset ClawGrab v6: https://huggingface.co/datasets/aegean-ai/clawgrab
- Entorno ClawGrab en el Hub: https://huggingface.co/aegean-ai/clawgrab-env
- Repositorio con los paquetes `lerobot_policy_picovla` y `clawgrab`: https://github.com/pantelis/eng-ai-agents
