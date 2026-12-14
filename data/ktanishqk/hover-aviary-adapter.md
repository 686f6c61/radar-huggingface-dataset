# ktanishqk/hover-aviary-adapter

## Resumen

HoverAviary adapter es un adaptador de política de control para un entorno de simulación de drones MuJoCo, publicado por el usuario ktanishqk bajo el identificador `ktanishqk/hover-aviary-adapter`. No se trata de un modelo de lenguaje ni de un modelo fundacional: es un artefacto de control (un conjunto de parámetros de ganancia para un lazo de control proporcional-derivativo) destinado a la competición White Circle Halo. El artefacto define una política de "joint-keep" en la que los cuatro rotores del dron permanecen bloqueados y la señal de empuje se calcula con una ley de control explícita.

La política aplica en cada rotor la ley `thrust = height_gain*(1-z) - vel_gain*vz`, con una ganancia de altura de 0,319 y una ganancia de velocidad de 0,443. El autor indica que la línea base sin editar emplea ganancias de 0,30 y 0,40 respectivamente, de modo que el adaptador supone un ajuste fino de esos dos parámetros sobre el entorno `tau-intelligence/MuJoCo-drones-gym` en el commit 664e736.

La relevancia de este artefacto es muy acotada: sirve como referencia reproducible para participantes de la competición y para quien quiera inspeccionar una política de hover sencilla en MuJoCo. No hay información pública sobre arquitectura de red neuronal, tamaño, contexto, licencia ni idiomas, por lo que la ficha se limita a documentar lo que el autor declara explícitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Controlador proporcional-derivativo (ley de empuje por rotor); no es una red neuronal |
| Parametros totales | 2 ganancias escalares (height_gain = 0,319; vel_gain = 0,443) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible |
| Formato de pesos | no disponible; el artefacto se describe como "adapter" de política, sin formato declarado |

## Arquitectura y entrenamiento

El artefacto no describe una arquitectura de aprendizaje profundo. La política es una ley de control analítica aplicada a cada uno de los cuatro rotores: el empuje se calcula como `height_gain*(1-z) - vel_gain*vz`, donde `z` es la altura y `vz` la velocidad vertical. Los cuatro rotores permanecen bloqueados ("joint-keep"), de modo que la política no modula rotores individualmente sino que aplica la misma consigna de empuje.

El entorno de entrenamiento y evaluación es `tau-intelligence/MuJoCo-drones-gym` en el commit 664e736. El autor declara que la línea base sin editar usa height gain 0,30 y velocity gain 0,40, y que este adaptador ajusta esos valores a 0,319 y 0,443. No se especifica el procedimiento de optimización, el número de episodios, la función de recompensa ni si hubo búsqueda de hiperparámetros; los registros de entrenamiento se remiten al repositorio `ktanishqk/hover-aviary-halo`, pero no se detalla su contenido.

## Capacidades

- Control de hover de un dron cuadrotor en simulación MuJoCo mediante una ley de empuje explícita.
- Mantenimiento de la altura objetivo a través de la componente proporcional (`height_gain*(1-z)`).
- Amortiguación de la velocidad vertical mediante la componente derivativa (`-vel_gain*vz`).
- Configuración de "joint-keep": los cuatro rotores permanecen bloqueados y reciben la misma consigna.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio ni tool calling.
- No soporta agentes, multi-step reasoning ni capacidades multilingües.
- No se declara modo thinking ni ninguna capacidad cognitiva.

## Casos de uso

- Reproducción de la competición White Circle Halo: el adaptador sirve como política de referencia para participantes que quieran comparar sus resultados contra una línea base ajustada.
- Evaluación de entornos MuJoCo de drones: permite validar la integración de `tau-intelligence/MuJoCo-drones-gym` en el commit 664e736 con una política conocida y determinista.
- Estudio de sintonización de ganancias PD: los valores 0,319 y 0,443 frente a 0,30 y 0,40 permiten analizar el efecto de pequeños ajustes en la estabilidad del hover.
- Docencia de control clásico: la ley de empuje es lo bastante simple para usarla como ejemplo introductorio de lazo proporcional-derivativo en un simulador físico.
- Pruebas de regresión de simuladores: al ser una política determinista y de dos parámetros, sirve para comprobar que un cambio en el entorno no altera el comportamiento esperado del dron.
- Punto de partida para búsquedas de hiperparámetros: las ganancias publicadas pueden usarse como semilla inicial en optimizaciones más amplias del controlador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; la política son dos escalares y una operación aritmética por rotor.
- GPU recomendadas: no aplica; el cuello de botella es la simulación MuJoCo, no la política.
- Cabe en cualquier GPU consumer o incluso en CPU: la inferencia de la política es trivial y el coste recae en el paso de simulación física.
- Opciones de despliegue: el entorno `tau-intelligence/MuJoCo-drones-gym` con MuJoCo; no se contemplan vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles; dependen del paso de simulación de MuJoCo y del hardware, no del adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HoverAviary adapter (ktanishqk) | 2 ganancias escalares | no aplica | no disponible | no disponible | Hugging Face |
| Línea base sin editar (height 0,30 / vel 0,40) | 2 ganancias escalares | no aplica | no disponible | no disponible | Referenciada en la model card |
| Otras políticas de hover en MuJoCo | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables adicionales en la información proporcionada.

## Limitaciones y advertencias

- El artefacto no declara licencia, lo que impide determinar si su uso comercial está permitido.
- No se especifican idiomas ni formato de pesos, por lo que no puede tratarse como un modelo de lenguaje en ningún pipeline estándar.
- La política asume rotores bloqueados ("joint-keep"); no es válida para control independiente de rotores ni para maniobras que requieran par diferencial.
- El ajuste se limita a dos ganancias; no hay evidencia de robustez ante perturbaciones, viento, ruido de sensores o cambios en la masa del dron.
- No se han publicado métricas de rendimiento, tasas de éxito ni curvas de recompensa, por lo que no puede evaluarse su calidad frente a la línea base más allá de la diferencia numérica declarada.
- El entorno de referencia está fijado al commit 664e736; cambios posteriores en `MuJoCo-drones-gym` pueden invalidar el comportamiento esperado.
- No hay información sobre sesgos, alucinación ni limitaciones de contexto porque el artefacto no es un modelo generativo.

## Enlaces

- Hugging Face: https://huggingface.co/ktanishqk/hover-aviary-adapter
- Registros de entrenamiento: https://huggingface.co/ktanishqk/hover-aviary-halo
- Entorno de simulación: https://github.com/tau-intelligence/MuJoCo-drones-gym (commit 664e736)
