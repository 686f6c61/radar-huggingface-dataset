# alinalabaz/microduck-tug-cup-v3

## Resumen

`alinalabaz/microduck-tug-cup-v3` es una política de control para robótica de simulación publicada en Hugging Face bajo la librería `microduck` y el pipeline `robotics`. Se trata de un artefacto ONNX de una sola pieza que recibe 61 observaciones y emite 14 acciones, diseñado específicamente para la competición Tug of War de la Microduck Arena, un espacio de evaluación de políticas de agarre y tracción con el robot simulado Microduck.

El modelo es un "remix": no entrena una red nueva, sino que empaqueta la política de otro autor (`DenRakEiw/microduck-songkran-duck-tug13`, revisión `f43e9dc7`) sin modificar sus pesos para todos los combates de copa, y añade cinco cintas de acciones en lazo abierto (action tapes) para los cinco combates de rating, grabadas a partir de políticas de `jrubiosainz` y `GinDuck`. La selección de la política de copa se hizo midiendo 7.800 combates simulados entre las 39 políticas inscritas en la copa 7.

Su relevancia es acotada pero clara: sirve como referencia reproducible de cómo se empaqueta y evalúa una política en la Microduck Arena, con métrica oficial de rating de 168,98362 cm y un tiempo de inferencia de aproximadamente 0,1 ms por acción. No es un modelo de lenguaje ni un controlador para robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal exportada a ONNX (tipo exacto no disponible); 61 entradas, 14 salidas |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (política de control por paso, sin ventana de contexto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (un único archivo) |

## Arquitectura y entrenamiento

El artefacto es una política de control reactiva exportada a ONNX que mapea un vector de 61 observaciones a 14 acciones en cada paso de simulación. No se documenta la arquitectura interna de la red (capas, activaciones, número de parámetros) ni ningún proceso de entrenamiento propio: el autor declara explícitamente que los pesos de la política de copa son los de `DenRakEiw/microduck-songkran-duck-tug13` en la revisión `f43e9dc7af718c7a796cad9bd90382ace45baf61`, sin tocar.

La innovación técnica del paquete no está en la red sino en la lógica de enrutamiento: la política detecta el inicio de un combate de rating a partir de los ángulos articulares de la pose inicial y reproduce una cinta de acciones en lazo abierto asociada a ese inicio, indexada por la acción emitida en el paso anterior. Los combates de copa arrancan de una semilla aleatoria secreta, de modo que ninguna cinta se dispara en ellos y actúa siempre la red de `songkran-duck-tug13` desde el primer paso. Las cinco cintas se obtuvieron grabando políticas de terceros y, en tres casos, aplicando búsqueda local con ganancias de entre +0,00003 cm y +0,00040 cm.

La validación del proceso incluyó la descarga de las 39 políticas inscritas en la copa 7 (dos no eran descargables), la reproducción exacta de 30 combates emitidos de la copa 6 con el código de match local de la Arena y la simulación de 7.800 combates (diez por emparejamiento sobre semillas aleatorias). También se probaron ganancias de salida de 0,9, 1,1 y 1,2 y mezclas 50/50 de acciones con otras tres políticas, sin mejora clara fuera del ruido.

## Capacidades

- Control de tracción (tug of war) en simulación MuJoCo para el robot Microduck, con 61 observaciones de entrada y 14 acciones de salida.
- Inferencia de baja latencia: aproximadamente 0,1 ms por acción.
- Enrutamiento por pose inicial para distinguir combates de rating (cintas en lazo abierto) de combates de copa (red reactiva).
- Reproducción determinista de combates de rating a partir de semillas conocidas.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No tiene modo de razonamiento ni etiquetas think.
- No procesa visión, audio ni texto.

## Casos de uso

- Evaluación de referencia en la Microduck Arena: sirve como entrada lista para usar en la competición Tug of War y su copa semanal, con un rating medido de 168,98362 cm en el evaluador oficial.
- Reproducción de resultados de copa: al llevar los pesos de `songkran-duck-tug13` sin cambios, permite reproducir paso a paso los combates de copa de esa política en 24 combates de estilo copa sobre semillas aleatorias frente a cuatro oponentes.
- Benchmark de políticas propias: útil como rival de calibración al comparar una política nueva contra un oponente con rating conocido y comportamiento estable.
- Estudio de empaquetado de políticas: ejemplo práctico de cómo combinar una red reactiva con cintas en lazo abierto y enrutamiento por pose inicial en un único archivo ONNX.
- Análisis de sensibilidad a ganancias de salida: el autor documenta pruebas con ganancias de 0,9, 1,1 y 1,2 y mezclas 50/50, lo que sirve como plantilla metodológica para experimentos similares.
- Integración en pipelines de simulación MuJoCo 3.10.0 sobre x86-64 Linux con el runner versión 5 y el evaluador `arena.evaluate`.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Rating oficial (`arena.evaluate`, runner v5) | 168,98362 cm |
| Combates de rating ganados (`pit_won`) | 5 de 5 |
| Latencia por acción | ~0,1 ms |
| Combates de copa simulados contra `songkran-duck-tug13` desnudo | 24, idénticos paso a paso |
| Combates de simulación para seleccionar la política de copa | 7.800 (39 políticas, 10 por emparejamiento) |
| Derrotas de `songkran-duck-tug13` en esa simulación | 20 de 380 |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- El artefacto es un único archivo ONNX con 61 entradas y 14 salidas; el tamaño del repositorio figura como 0,0 GB, por lo que la huella en disco y en memoria es mínima.
- No se especifican requisitos de VRAM; por el tamaño del modelo, la inferencia cabe holgadamente en CPU.
- No se indican GPU recomendadas; el autor reporta mediciones en x86-64 Linux con MuJoCo 3.10.0, sin mencionar aceleración por GPU.
- Cabe en cualquier GPU de consumo e incluso en equipos sin GPU.
- Opciones de despliegue: runtime ONNX con la librería `microduck` y el evaluador `arena.evaluate`; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia estimada: aproximadamente 0,1 ms por acción; no se reporta throughput.

## Comparativa con modelos similares

| Modelo | Rol | Rating / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|
| `alinalabaz/microduck-tug-cup-v3` | Remix con red de copa + 5 cintas de rating | 168,98362 cm, 5 `pit_won` | no disponible | Público en HF |
| `DenRakEiw/microduck-songkran-duck-tug13` | Política base usada sin cambios en copa | Ganó la copa 6; 20 derrotas de 380 en la simulación del autor | no disponible | Público en HF |
| `jrubiosainz/microduck-tug-cup5-g20p2-6d2f13e2` | Fuente de las cintas de rating de semillas 1 y 3 | 169,04529 cm (semilla 1) | no disponible | Público en HF |
| `jrubiosainz/microduck-tug-cup6-d53m3-c833f3e7` | Fuente de la cinta de rating de semilla 2 | 169,10385 cm (semilla 2) | no disponible | Público en HF |
| `GinDuck/microduck-tug-norris-t07` | Fuente de las cintas de rating de semillas 4 y 5 | 169,46211 cm y 168,55054 cm | no disponible | Público en HF |

## Limitaciones y advertencias

- Solo simulación: el autor indica explícitamente que no es un controlador para un robot real.
- La habilidad de tracción en combates de copa es íntegramente de terceros; el mérito del paquete se limita a la selección de la política de copa y al empaquetado.
- Las cinco cintas de rating son en lazo abierto y dependen de reconocer la pose inicial; no generalizan a combates que arranquen de semillas aleatorias.
- El enrutamiento por pose inicial es frágil ante cambios en la configuración inicial o en la versión del simulador.
- La licencia no está disponible, lo que impide confirmar si el uso comercial está permitido; además, el paquete reutiliza pesos y grabaciones de otros autores, por lo que habría que verificar sus condiciones por separado.
- El autor pide que cualquier autor de las políticas reutilizadas que se oponga abra una discusión en el repositorio.
- Las mediciones dependen de versiones concretas: MuJoCo 3.10.0, runner versión 5 y x86-64 Linux.
- El repositorio no tiene descargas ni likes registrados y el tamaño reportado es de 0,0 GB, lo que sugiere que el archivo de pesos podría no estar presente o no estar contabilizado; conviene verificarlo antes de usarlo.
- No hay información sobre sesgos, alucinación o cobertura idiomática porque no es un modelo de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-cup-v3
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Política base de copa: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug13
- Fuente de cintas de rating (cup5): https://huggingface.co/jrubiosainz/microduck-tug-cup5-g20p2-6d2f13e2
- Fuente de cintas de rating (cup6): https://huggingface.co/jrubiosainz/microduck-tug-cup6-d53m3-c833f3e7
- Fuente de cintas de rating (norris): https://huggingface.co/GinDuck/microduck-tug-norris-t07
