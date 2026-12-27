# alinalabaz/microduck-tug-rating-v42

## Resumen

`alinalabaz/microduck-tug-rating-v42` es una política neuronal en formato ONNX para la competición de simulación Microduck Arena, concretamente para la modalidad Tug of War (tirar de la cuerda). La publica el usuario alinalabaz el 26 de diciembre de 2026 como un "rating refresh" diario: un remix que combina cintas de acciones abiertas (open-loop action tapes) procedentes de entradas de otros participantes con una red neuronal afinada por refuerzo. Toma 61 observaciones como entrada y produce 14 acciones.

El modelo resuelve un problema muy concreto: maximizar la distancia de arrastre (medida en centímetros) frente a una policy rival en un entorno simulado de robótica. La red subyacente procede de una cadena de fine-tuning: parte de `rumezhak/microduck-tug-cup7-tug14-search-own` (a su vez derivado de `DenRakEiw/microduck-songkran-duck-tug14`, con la última capa reajustada por rumezhak) y sobre ella alinalabaz aplicó siete rondas de reinforcement learning contra el campo de la copa. Es relevante porque muestra el estado del arte de la arena en esa fecha: la puntuación de rating alcanzada es 169.007002 cm, por delante de la entrada líder de DenRakEiw (`git-pull-force-v17o-169007`, 169.007001 cm) y de la versión anterior del propio autor (`tug-rating-v41`, 169.006975 cm).

El modelo es de uso exclusivamente en simulación: el propio autor advierte de que no es un controlador para un robot real. No se dispone de información sobre arquitectura interna de la red más allá de que tiene cuatro capas, ni sobre número de parámetros, contexto o licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de 4 capas exportada a ONNX; entrada de 61 observaciones, salida de 14 acciones; normalizador de observaciones propio |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre observaciones por paso) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (no aplica; política de control robótico) |
| Licencia | no disponible |
| Formato de pesos | ONNX (un único fichero) |

## Arquitectura y entrenamiento

El modelo es una política de control con forma de red neuronal de cuatro capas cuyo export es un único fichero ONNX. Recibe 61 observaciones del entorno y emite 14 acciones por paso. El autor indica que la red tiene "la forma de su punto de partida", `rumezhak/microduck-tug-cup7-tug14-search-own` en la revisión `916771bdb7e9273f943ec581f8b6783e2aa2d125`, cuya estructura a su vez procede de `DenRakEiw/microduck-songkran-duck-tug14@b4d99d68` (capas ocultas y escala de observaciones) con la última capa y la media del normalizador reajustadas por rumezhak. Sobre ese punto de partida, alinalabaz ejecutó siete rondas sucesivas de fine-tuning por reinforcement learning contra el campo de la copa; el cambio máximo en cualquier peso fue de 0,088 (típico 0,01) y el normalizador de observaciones quedó intacto.

Además de la red, el modelo embebe cinco "rating tapes": cintas de acciones en lazo abierto para los cinco bouts de rating (semillas 1 a 5). La política reconoce el inicio de un rating a partir de los ángulos articulares de la pose inicial y reproduce la cinta correspondiente, indexada por la acción que emitió un paso antes. Las puntuaciones de esas cintas son 169,05825 cm (semilla 1), 169,12675 cm (semilla 2), 168,82380 cm (semilla 3), 169,46833 cm (semilla 4) y 168,55788 cm (semilla 5); en cuatro de las cinco semillas la búsqueda local del autor no aportó mejora (0,00000 cm) y en la quinta añadió 0,00001 cm. En cualquier outro bout, incluidos todos los de copa, actúa la red fine-tuned desde el primer paso; como los bouts de copa parten de una semilla aleatoria secreta, ninguna cinta llega a dispararse allí. El autor no documenta detalles sobre datos de entrenamiento, número de tokens (no aplica), RLHF o DPO, ni innovaciones técnicas adicionales más allá de la combinación de cintas en lazo abierto con política neuronal.

## Capacidades

- Control robótico en simulación para la tarea Tug of War de Microduck Arena: genera 14 acciones por paso a partir de 61 observaciones.
- Reconocimiento de poses iniciales de rating: detecta el inicio de un bout de rating por los ángulos articulares y reproduce la cinta open-loop asociada.
- Reproducción determinista de cinco cintas de rating optimizadas, con puntuaciones entre 168,55788 cm y 169,46833 cm.
- Política neuronal genérica para bouts de copa: actúa desde el primer paso sin depender de cintas, lo que le permite generalizar a semillas aleatorias secretas.
- Comportamiento idéntico a `tug-rating-v41` en bouts de copa (misma red subyacente), según el autor.
- Exportación en ONNX, lo que permite inferencia en runtime ligero sin dependencias de framework de entrenamiento.
- No dispone de capacidades de lenguaje, visión, tool calling, agentes, razonamiento multi-paso ni multilingüismo: no es un modelo de lenguaje.

## Casos de uso

- Participación en la Microduck Arena (Tug of War): el modelo está diseñado como entrada para los bouts de rating y de copa del espacio `pollen-robotics/microduck-arena`. Su cinta de rating embebida y su red fine-tuned están optimizadas específicamente para esa competición.
- Evaluación comparativa de políticas en simulación: sirve como referencia de puntuación (169,007002 cm) para medir el progreso de otras policies frente al campo existente.
- Reproducción de resultados de rating: las cinco cintas embebidas permiten reproducir de forma exacta los bouts de rating con sus puntuaciones documentadas, útil para auditar resultados de otros participantes.
- Investigación sobre combinación de policies open-loop y redes neuronales: el modelo es un caso de estudio de cómo las cintas en lazo abierto complementan a una red afinada por RL en un entorno de control.
- Benchmark de exportación ONNX para robótica simulada: al ser un único fichero ONNX con interfaz fija (61 entradas, 14 salidas), permite probar pipelines de inferencia ONNX en entornos de simulación ligera.
- Investigación de fine-tuning por RL con presupuesto mínimo: documenta cómo siete rondas de RL con cambios de peso máximos de 0,088 sobre una política base producen una entrada competitiva; puede servir de patrón para otras tareas de control.
- Diversificación de entradas en un campo de competición: al derivar de la cadena `songkran-duck-tug14` → `tug-cup7-tug14-search-own` → siete runs de RL, representa una línea de innovación distinta a las entradas de DenRakEiw o jrubiosainz, útil para analizar diversidad de estrategias.

## Benchmarks y rendimiento

El autor no publica tablas de benchmarks comparativos con modelos externos, pero sí documenta las puntuaciones de ratings del modelo y de sus referencias. La tabla recoge los datos disponibles directamente de la model card:

| Metrica | Valor |
|---|---|
| Rating global | 169,007002 cm |
| Rating `tug-rating-v41` (versión previa del mismo autor) | 169,006975 cm |
| Rating `DenRakEiw/microduck-git-pull-force-v17o-169007` (líder al construir v42) | 169,007001 cm |
| Cinta semilla 1 | 169,05825 cm (búsqueda local: +0,00000 cm) |
| Cinta semilla 2 | 169,12675 cm (búsqueda local: +0,00000 cm) |
| Cinta semilla 3 | 168,82380 cm (búsqueda local: +0,00000 cm) |
| Cinta semilla 4 | 169,46833 cm (búsqueda local: +0,00000 cm) |
| Cinta semilla 5 | 168,55788 cm (búsqueda local: +0,00001 cm) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible; no son aplicables a un modelo de control robótico.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repo ocupa 0,0 GB y el modelo es un único fichero ONNX con 61 entradas y 14 salidas; por su tamaño y naturaleza (política de 4 capas) es probable que sea ejecutable en CPU y en cualquier GPU, pero no hay datos explícitos de VRAM.
- GPU recomendadas: no disponibles. No hay información sobre requisitos de GPU ni sobre rendimiento en A100, H100 o RTX 4090.
- Cabe en GPU de consumo: no hay información explícita, aunque el tamaño del repositorio (0,0 GB) y la interfaz reducida (61→14) sugieren que sí cabe en GPUs de consumo; el dato no está confirmado en la model card.
- Opciones de despliegue: inferencia ONNX (runtime estándar de ONNX); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ni serían aplicables a un modelo de control.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No hay una comparativa formal en la información disponible, pero la model card referencia las entradas más cercanas de la arena. La tabla resume los datos conocidos:

| Modelo | Valoracion (rating) | Relacion con v42 | Licencia | Disponibilidad |
|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v42` | 169,007002 cm | Este modelo | no disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v41` | 169,006975 cm | Version previa; misma red que v42 | no disponible | Hugging Face |
| `DenRakEiw/microduck-git-pull-force-v17o-169007` | 169,007001 cm | Fuente de las cintas de los seeds 1, 4 y 5; lider al construir v42 | no disponible | Hugging Face |
| `DenRakEiw/microduck-git-pull-force-v17b-169006` | 169,12675 cm (cinta semilla 2) | Fuente de la cinta del seed 2 | no disponible | Hugging Face |
| `jrubiosainz/microduck-tug-r27-8ad6477d` | 168,82380 cm (cinta semilla 3) | Fuente de la cinta del seed 3 | no disponible | Hugging Face |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | no disponible en la informacion | Punto de partida de la red subyacente | no disponible | Hugging Face |

No se documentan comparativas de parametros, contexto o rendimiento general frente a otras familias de modelos; no aplican al tratarse de políticas de control en simulación.

## Limitaciones y advertencias

- Restricción de uso crítico: el autor advierte explícitamente de que el modelo es "solo simulación" y "no es un controlador para un robot real". No debe desplegarse en hardware físico.
- Licencia no disponible: no se indica licencia en la model card ni en los metadatos, por lo que no se puede confirmar su uso comercial ni la redistribución; queda como advertencia para cualquier uso en producción.
- Idiomas no disponibles: no aplica, al no ser un modelo de lenguaje.
- Sesgo de sobreajuste a la arena: las cintas de rating están grabadas para cinco seeds concretas y solo se disparan al reconocer la pose inicial correspondiente; fuera de esas poses actúa la red, cuyo comportamiento en escenarios distintos al campo de la copa no está documentado.
- Dependencia de la versión base exacta: el autor ancla la política al commit `916771bdb7e9273f943ec581f8b6783e2aa2d125` de `tug-cup7-tug14-search-own`; cambios en esa base o en el entorno de simulación podrían invalidar el comportamiento documentado.
- Trazabilidad de pesos parcial: el autor indica que las cinco cintas provienen de bouts publicados de jrubiosainz y de DenRakEiw, mejorados mutuamente; la atribución exacta en algunos casos (menciona el caso de GinDuck "Tug Norris" y `rocm-2c9884b2` sin poder determinar quién llegó primero) no está completamente resuelta.
- Riesgo de alucinación: no aplica; el modelo no genera texto. Sí existe riesgo de comportamiento imprevisible en bouts de copa con semillas secretas no vistas durante el fine-tuning, dado el presupuesto reducido de RL (siete runs, cambios máximos de 0,088 por peso).
- Sin datos de benchmarks independientes: la única métrica disponible es el rating publicado por el autor en el entorno de la arena; no hay validación externa ni reproducibilidad verificada fuera de la model card.

## Enlaces

- Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v42
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base de la red subyacente: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base de la capa oculta y escala de observaciones: `DenRakEiw/microduck-songkran-duck-tug14` (enlace no proporcionado en la informacion; se cita la referencia `DenRakEiw/microduck-songkran-duck-tug14@b4d99d68`)
- Entrada fuente de las cintas de los seeds 1, 4 y 5: `DenRakEiw/microduck-git-pull-force-v17o-169007@cdb965ce` (enlace no proporcionado en la informacion)
- Entrada fuente de la cinta del seed 2: `DenRakEiw/microduck-git-pull-force-v17b-169006@a880221b` (enlace no proporcionado en la informacion)
- Entrada fuente de la cinta del seed 3: `jrubiosainz/microduck-tug-r27-8ad6477d@09609730` (enlace no proporcionado en la informacion)
