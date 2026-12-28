# alinalabaz/microduck-tug-rating-v156

## Resumen

`alinalabaz/microduck-tug-rating-v156` es una política de control entrenada para el juego Tug of War de la Microduck Arena, un entorno de simulación de robótica de código abierto asociado a Pollen Robotics. El modelo predice acciones de control para un robot simulado en un tirón de cuerda competitivo. Es un modelo de investigación, no un controlador de un robot físico: el propio autor indica explícitamente "Simulation only. Not a controller for a real robot".

Se trata de una entrada de la familia de políticas "tug-rating", con 156 iteraciones de refinamiento del autor. La versión 156 refresca la tabla de ratings a fecha de 2026-12-28 y recompone la cadena de bouts partiendo de `jrubiosainz/microduck-tug-r1020 search remix`; la red subyacente es heredada íntegramente de `tug-rating-v155`, por lo que en enfrentamientos de copa se comporta de forma idéntica a esa versión. Su relevancia radica en su uso como política de referencia en la arena y como ejemplo de entrenamiento por refuerzo aplicado a control continuo en robótica simulada.

La ficha se ha elaborado únicamente con la información disponible en la página de Hugging Face del modelo; muchos datos críticos (arquitectura, tamaño, licencia) no están publicados.

## Especificaciones teoricas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de control robótico, no de texto) |
| Licencia | no disponible |
| Formato de pesos | ONNX (etiqueta `onnx`), librería `microduck` |
| Tamaño del repositorio | 0,0 GB |

## Arquitectura y entrenamiento

No se especifica la arquitectura de red en la model card. Los tags indican que el modelo usa la librería `microduck` y el formato ONNX, con pipeline `robotics`. El autor describe un entrenamiento mediante refuerzo (RL): una red fue ajustada contra el campo de la copa en siete ejecuciones consecutivas, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own`, que a su vez es `DenRakEiw/microduck-songkran-duck-tug14` con su última capa reajustada por rumezhak. No se detalla el algoritmo RL empleado (PPO, SAC, etc.), la función de recompensa, el número de pasos, ni el dataset de simulación.

La versión 156 es una mezcla (merge) sobre la familia `tug-rating`. Los "rating bouts" de semilla 4 se reinician desde `jrubiosainz/microduck-tug-r1020 search remix`, mientras que la red subyacente es la de `tug-rating-v155` sin modificación. El autor reporta un rating de 169,720277 cm frente a 169,720113 cm de la versión 155 y 169,720272 cm de la referencia inicial. El modelo hereda decenas de checkpoints intermedios de `jrubiosainz` (r178 a r1020) y de `DenRakEiw`, documentados en el campo `base_model` del repo.

## Capacidades

- Control robótico continuo en simulación: genera acciones de control para el robot Microduck en la tarea Tug of War.
- Participación en torneos de la Microduck Arena, con formato de bouts y copa.
- Política optimizada para el campo de competencia de la copa (cup field), no para el juego libre.
- No tiene capacidades de texto, visión, código, tool calling, razonamiento multi-turno ni generación de lenguaje; es exclusivamente una política de control.
- No soporta agentes multi-paso en el sentido de LLM; su equivalente es el bucle de control RL por episodio.
- Compatible con el entorno de evaluación `pollen-robotics/microduck-arena` en Hugging Face Spaces.

## Casos de uso

- Evaluación de algoritmos RL en robótica simulada: usar el modelo como política de referencia (baseline) en la arena para medir el rating de nuevas políticas contra un contendiente fuerte y reproducible.
- Investigación en control continuo: estudiar cómo evoluciona una política a lo largo de 156 iteraciones de búsqueda local y merge, con checkpoints intermedios accesibles en el Hub.
- Reproducicibilidad experimental: al ser un merge que hereda la red de la versión 155, permite comparar configuraciones sin variar el peso de la política.
- Generación de datos de entrenamiento por imitación: grabar las trayectorias de la política en la arena y usarlas como dataset demonstrativo para entrenar otros controladores.
- Docencia en RL aplicado: la tarea de Tug of War sobre Microduck es un entorno simple de control continuo ideal para enseñar PPO/SAC y técnicas de rating.
- Participación en competiciones de la Microduck Arena: inscribir el modelo en la copa para medir su posición en el ranking con el rating reportado (169,720277 cm).
- Pruebas de infraestructura de despliegue ONNX: al exportarse a ONNX y ser de tamaño muy pequeño (repo de 0,0 GB), sirve como caso de prueba de pipelines de inferencia ligera.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K, etc.) porque el modelo no es un LLM. La única métrica reportada es el rating en la Microduck Arena:

| Métrica | Valor |
|---|---|
| Rating en Tug of War (semilla 4) | 169,720277 cm |
| Rating de `tug-rating-v155` | 169,720113 cm |
| Rating de `jrubiosainz/microduck-tug-r1020 search remix` | 169,720272 cm |
| Ganancia de la búsqueda local del autor | 0,00000 a 0,0007 cm |

La diferencia frente a la versión 155 es de 0,000164 cm, del orden de la precisión reportada. No hay comparación frente a políticas de otros autores más allá de la referencia indicada.

## Requisitos de hardware

- Almacenamiento: el repositorio reporta 0,0 GB, por lo que los pesos son muy pequeños (compatible con ejecución en CPU).
- VRAM estimada: no disponible, pero al ser un modelo de control en ONNX y de tamaño inferior a 1 GB, cabe en cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) e incluso en CPU.
- GPU recomendadas: ninguna en particular; cualquier GPU con soporte ONNX Runtime o CPU es suficiente. jrubiosainz entrenó variantes con ROCm en GPU AMD, según los nombres de sus repositorios (`microduck-tug-cup7-rocm-*`).
- Opciones de despliegue: ONNX Runtime (formato declarado), el entorno `pollen-robotics/microduck-arena` en Hugging Face Spaces y la librería `microduck`. No aplican vLLM, llama.cpp ni TGI, que son específicos de LLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No hay datos públicos de arquitectura ni rendimiento de las políticas competidoras más allá de sus nombres y de los ratings citados en la model card.

| Modelo | Tipo | Rating reportado | Licencia | Tamaño repo |
|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v156` | Política RL (ONNX) | 169,720277 cm | no disponible | 0,0 GB |
| `alinalabaz/microduck-tug-rating-v155` | Política RL | 169,720113 cm | no disponible | no disponible |
| `jrubiosainz/microduck-tug-r1020-edaf9eaf` | Política RL | 169,720272 cm (referencia `search remix`) | no disponible | no disponible |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Política RL (base del entrenamiento RL) | no disponible | no disponible | no disponible |
| `DenRakEiw/microduck-songkran-duck-tug14` | Política RL (base remota) | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo para simulación: el autor advierte que "no es un controlador para un robot real". No debe desplegarse en hardware físico.
- Licencia no especificada: no hay licencia publicada, lo que impide determinar si su uso comercial es lícito. Ante la duda, tratar como uso restringido a investigación.
- Sin datos de arquitectura ni entrenamiento: no se conocen hiperparámetros, número de parámetros, función de recompensa ni número de pasos RL, lo que limita la reproducibilidad del entrenamiento.
- Dependencia del campo de la copa: la política está optimizada contra el cup field concreto, por lo que su rendimiento fuera de ese entorno o frente a políticas no vistas no está evaluado.
- Evaluación estrecha: el único criterio de desempeño es el rating en Tug of War, que depende de la configuración de la arena y del seed; no es una medida generalizable de calidad.
- Sin soporte multilingüe: como modelo de control robótico, no procesa lenguaje.
- Riesgo de sobreajuste a los bouts de la arena: el modelo es un merge sobre 100+ checkpoints de `base_model`, lo que puede favorecer sobreajuste a las condiciones específicas del torneo.
- Los ratings difieren en decenas de microcentímetros entre versiones; diferencias de ese orden no deben interpretarse como mejoras significativas.

## Enlaces

- Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v156
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Repositorios base de `jrubiosainz` (entre otros): https://huggingface.co/jrubiosainz/microduck-tug-r1020-edaf9eaf
- Repositorio base de `rumezhak`: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Repositorio base de `DenRakEiw`: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
