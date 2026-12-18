# lair-nyu/Astra_policies

## Resumen

Astra policies (LAIR) es un repositorio de políticas de control por aprendizaje por refuerzo para el robot cuadrúpedo Astra, publicadas por el laboratorio LAIR de la Universidad de Nueva York (lair-nyu). No es un modelo de lenguaje ni de visión: se trata de un conjunto de checkpoints de redes neuronales entrenadas con técnicas de imitación de movimiento (motion tracking, receta SuperMimic) para que un robot de cuatro patas reproduzca trayectorias de referencia manteniendo la postura y la altura del tronco.

El repositorio continúa la línea de publicaciones de Sparterr/Astra_policies manteniendo la misma estructura de carpetas y la misma interfaz de uso. Incluye diez políticas organizadas en cuatro familias (`edpose`, `ssoftb`, `ssoftb2` y sus variantes de paso 60000 a 72000), cada una con un compromiso distinto entre estabilidad de la postura, altura de las patas y tolerancia al retardo de actuación simulado (0-40 ms).

Su relevancia es acotada pero práctica: los ficheros están exportados en formato ONNX, lo que permite integrarlos directamente en bucles de control en tiempo real sobre el hardware del robot o en simuladores, sin depender de frameworks de entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (red de política para control continuo; no se detalla la topología en la información proporcionada) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de control, no de lenguaje) |
| Tipos de cuantización | No disponible (exportación en ONNX; no se mencionan variantes cuantizadas) |
| Idiomas soportados | No aplica (no es un modelo de lenguaje) |
| Licencia | other (licencia personalizada; consultar el repositorio) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La información disponible indica que las políticas se entrenaron con aprendizaje por refuerzo en el marco SuperMimic para imitación de movimiento (motion tracking) sobre el cuadrúpedo Astra, en una máquina Linux del laboratorio. No se detalla la arquitectura interna de la red (número de capas, tipo de observaciones, acciones o función de recompensa completa); el repositorio remite al código del proyecto `quadruped-locomotion`, rama `ssoftb-delay-fixes` (commit `0e5f68a`), y a la documentación `docs/specs/ssoftb.md` para los detalles de receta, ajustes y resultados.

Las cuatro familias reflejan variantes de entrenamiento: `edpose` combina la receta ED_56k + S_soft_d con términos de postura articular en reposo y altura de tronco (postura fija a 8 grados, elevación trasera 2,3 veces la delantera); `ssoftb` parte de P_dtight 60k + PACE con masa real y contacto blando, pero se entrenó sin retardo (bug documentado), lo que produce una inclinación de ~8 grados hacia delante; `ssoftb2` corrige añadiendo un retardo real de 0-40 ms y una penalización de cabeceo en reposo, logrando una postura nivelada (<1,5 grados) a costa de una postura más erguida sobre rodillas estiradas. Los pasos 60000-72000 son checkpoints intermedios de cada receta.

## Capacidades

- Control locomotor de un robot cuadrúpedo mediante imitación de trayectorias de referencia (motion tracking).
- Mantenimiento de postura en reposo con control de altura de tronco y cabeceo (según la variante).
- Tolerancia al retardo de actuación de 0-40 ms en la variante `ssoftb2`.
- Ejecución directa en inferencia mediante ONNX, sin necesidad de stack de entrenamiento.
- Interfaz y estructura de carpetas compatibles con las publicaciones previas de Sparterr/Astra_policies.
- No dispone de capacidades de lenguaje, visión, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Control en tiempo real del cuadrúpedo Astra: cargar el fichero ONNX de la carpeta elegida y ejecutar la política a la frecuencia de control del robot, sustituyendo o complementando controladores clásicos.
- Investigación en locomoción con patas: usar los checkpoints como línea base reproducible para comparar recetas de recompensa (postura, altura, retardo) en experimentos propios.
- Evaluación de robustez al retardo: desplegar `ssoftb` frente a `ssoftb2` para medir el impacto del retardo de 0-40 ms en la estabilidad del robot en banco de pruebas.
- Simulación de trayectorias de referencia: validar en simulador (por ejemplo, con el código de `quadruped-locomotion`) el seguimiento de movimientos antes de pasarlos al hardware.
- Selección de checkpoint por compromiso de postura: elegir entre variantes niveladas (`ssoftb2`) o con inclinación controlada (`edpose`) según los requisitos mecánicos del montaje.
- Reproducción de resultados del laboratorio: descargar una carpeta concreta con `hf download` y replicar los experimentos documentados en `docs/specs/ssoftb.md`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona cualitativamente ángulos de inclinación en reposo (~8 grados en `ssoftb`, <1,5 grados en `ssoftb2`) y ratios de elevación trasera/delantera (2,3x en `edpose`), pero no incluye tablas de métricas de seguimiento, recompensa ni comparativas numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 2,2 GB en total, pero cada carpeta de política es un subconjunto y el tamaño por checkpoint no se detalla. Al ser modelos de control en ONNX, es previsible que quepan en GPU de gama baja o incluso en CPU, aunque no hay datos confirmados.
- GPU recomendadas: no disponible. Para control en tiempo real se suele preferir latencia baja (GPU integrada, Jetson o CPU con ONNX Runtime), pero la información proporcionada no especifica requisitos.
- Cabe en GPU de consumo: probablemente sí por el tamaño del repositorio, pero no confirmado en la documentación.
- Opciones de despliegue: ONNX Runtime (formato de pesos ONNX); el código de entrenamiento y evaluación está en `quadruped-locomotion`, rama `ssoftb-delay-fixes`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|
| lair-nyu/Astra_policies | Políticas RL para cuadrúpedo Astra (10 checkpoints) | ONNX | other | Hugging Face |
| Sparterr/Astra_policies | Políticas previas para el mismo robot, misma interfaz | No disponible | No disponible | Hugging Face |
| Otras políticas de locomoción cuadrúpeda (p. ej. familias publicadas por laboratorios de robótica) | Políticas RL para cuadrúpedos | No disponible | No disponible | No disponible en la información proporcionada |

No se dispone de datos comparativos de parámetros, contexto ni rendimiento frente a alternativas; la comparación más directa es con la publicación previa de Sparterr, de la que este repositorio es continuación.

## Limitaciones y advertencias

- Sesgos conocidos: las políticas `ssoftb` se entrenaron sin retardo por un bug documentado y presentan una inclinación de ~8 grados hacia delante; `ssoftb2` corrige el retardo pero adopta una postura más erguida sobre rodillas estiradas.
- Riesgo de alucinación: no aplica (no es un modelo generativo de lenguaje); el riesgo equivalente es la divergencia de la política fuera de la distribución de entrenamiento.
- Limitaciones de contexto o idioma: no aplica; la limitación real es la dependencia del modelo del robot Astra concreto, su masa y su configuración de actuadores.
- Restricciones de licencia: licencia "other" sin texto detallado en la información disponible; es necesario revisar los términos del repositorio antes de uso comercial.
- Caveats para producción: los checkpoints son intermedios (pasos 60000-72000) y no se documenta cuál es el mejor por métrica objetiva; la integración requiere el código de `quadruped-locomotion` y validación en el hardware real. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia externa de uso.

## Enlaces

- Hugging Face: https://huggingface.co/lair-nyu/Astra_policies
- Repositorio previo: https://huggingface.co/Sparterr/Astra_policies
- Código: https://github.com/jhongover9000/quadruped-locomotion/tree/ssoftb-delay-fixes (commit `0e5f68a`)
- Documentación de la receta: https://github.com/jhongover9000/quadruped-locomotion/blob/ssoftb-delay-fixes/docs/specs/ssoftb.md
