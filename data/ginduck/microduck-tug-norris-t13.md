# GinDuck/microduck-tug-norris-t13

## Resumen

Tug Norris es una política de control robótico entrenada por refuerzo (reinforcement learning) para el robot cuadrúpedo de bajo coste microduck, desarrollado por Pollen Robotics. El modelo, publicado por el usuario GinDuck, es un fine-tune derivado de DenRakEiw/microduck-songkran-duck-tug13, del que hereda la práctica totalidad de su comportamiento, y está empaquetado como un grafo ONNX listo para desplegarse en el robot mediante el daemon robotctl.

La política es de tipo "perpetuo": ejecuta una marcha (gait) de forma continua hasta que se le indica lo contrario, y se carga en una ranura de política del robot. Trabaja a 50 Hz con un espacio de observación de 61 dimensiones y 14 acciones, lo que la sitúa en el ámbito de los controladores reactivos de locomoción más que en el de los modelos de lenguaje.

Su relevancia es acotada pero concreta: forma parte del ecosistema microduck, un proyecto de robótica abierta orientado a la experimentación y a competiciones (Arena, copas) documentadas a través de la aplicación QuackPack. No es un modelo de propósito general ni un LLM, sino un artefacto de control entrenado con RL y exportado a ONNX para inferencia en tiempo real en hardware embebido.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política de reinforcement learning exportada a ONNX (arquitectura de red no detallada) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política reactiva; observación de 61 dimensiones) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no aplica (modelo de control robótico) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (schema 2 de microduck policy manifest) |

## Arquitectura y entrenamiento

El modelo es una política de control entrenada mediante aprendizaje por refuerzo para el robot microduck. La información disponible no detalla la topología de la red neuronal subyacente; únicamente se especifica que opera con observaciones de 61 dimensiones, produce 14 acciones y se ejecuta a 50 Hz. El normalizador de observaciones está integrado dentro del propio `policy.onnx`, de modo que la política consume observaciones en crudo sin preprocesado externo.

El entrenamiento se realizó con el repositorio `pollen-robotics/microduck_rl`, en la rama `talent-3` y el commit `debcfcae0`, según indica la model card. El autor señala que la exportación se hizo desde una copia de trabajo con cambios sin confirmar. Tug Norris es un blend (mezcla) de pesos: un 90 % procede de DenRakEiw/microduck-songkran-duck-tug13 y un 10 % de tug12, según declara el autor. No se documentan el número de tokens, la composición del dataset de entrenamiento ni el uso de RLHF o DPO, que en este contexto no aplican.

## Capacidades

- Locomoción reactiva del robot microduck mediante una marcha (gait) perpetua que se ejecuta hasta recibir una orden de parada.
- Control a 50 Hz con observaciones de 61 dimensiones y 14 acciones, adecuado para bucles de control en tiempo real.
- Carga como ranura de política en el daemon del robot mediante `robotctl policy load <slot>`.
- Normalización de observaciones integrada en el grafo ONNX, lo que simplifica la integración.
- Habilidad de "tug" (arrastre/empuje) heredada del modelo base songkran-duck-tug13.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni capacidades multilingües.

## Casos de uso

- Competiciones de la Arena microduck: la política está pensada para participar en carreras y copas del ecosistema microduck, donde se evalúa la calidad de la marcha y la habilidad de tug frente a otras políticas.
- Demostraciones de locomoción en robótica educativa: permite mostrar en talleres y aulas cómo una política entrenada por RL controla un cuadrúpedo de bajo coste a 50 Hz.
- Pruebas de integración del daemon robotctl: sirve como política de referencia para validar la carga de ranuras, el manifiesto schema 2 y el flujo de despliegue en el robot.
- Investigación en aprendizaje por refuerzo aplicado a robótica: útil como punto de partida (fine-tune) para experimentar con mezclas de pesos y variantes de marcha.
- Benchmarking interno de políticas microduck: al ser un blend documentado, permite comparar el efecto de combinar dos políticas base sobre el rendimiento en la Arena.
- Seguimiento de competiciones desde la app QuackPack: el modelo se asocia a las tablas de clasificación y seguimiento de copas documentadas por el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; al ser un modelo ONNX de control embebido, se espera que su huella sea muy reducida, pero no se aportan cifras.
- GPU recomendadas: no disponibles. El despliegue previsto es en el propio robot microduck, no en GPUs de centro de datos.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: daemon microduck con `robotctl policy load <slot>` y ejecución del grafo `policy.onnx`.
- Latencia y throughput: se especifica una frecuencia de control de 50 Hz; no se detallan cifras de latencia por inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Observación / acciones | Frecuencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GinDuck/microduck-tug-norris-t13 | Política RL (ONNX) | 61-D / 14 acciones | 50 Hz | no disponible | Hugging Face |
| DenRakEiw/microduck-songkran-duck-tug13 | Política RL (modelo base) | no disponible | no disponible | no disponible | Hugging Face |
| tug12 | Política RL (componente del blend) | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo específico para el robot microduck; no es reutilizable fuera de ese hardware ni como modelo de lenguaje.
- La licencia no está disponible, por lo que no puede confirmarse el uso comercial.
- El autor indica que la exportación se realizó desde una copia con cambios sin confirmar, lo que reduce la reproducibilidad del entrenamiento.
- Al ser una mezcla de pesos (90 % songkran-duck-tug13, 10 % tug12), su comportamiento depende enteramente de los modelos base y no se documentan evaluaciones independientes.
- No se aportan datos sobre sesgos, alucinación ni robustez ante condiciones no vistas; en robótica, esto implica riesgo de fallos de locomoción en entornos distintos a los de entrenamiento.
- Sin métricas publicadas de rendimiento ni de tasa de éxito en la Arena.
- El repositorio figura con 0 GB de tamaño, lo que puede indicar que los artefactos no están completamente subidos o que la información está incompleta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-tug-norris-t13
- Modelo base: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug13
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: `pollen-robotics/microduck_rl` (rama `talent-3`, commit `debcfcae0`)
- App QuackPack: https://www.imundo.ch/quackpack/
