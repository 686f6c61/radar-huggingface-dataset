# alinalabaz/microduck-tug-rating-v19

## Resumen

`microduck-tug-rating-v19` es una política de control para robótica publicada por el usuario `alinalabaz` en Hugging Face, pensada exclusivamente como participación en la competición Microduck Arena Tug of War. El modelo resuelve un problema muy concreto: generar secuencias de 14 acciones articulares a partir de 61 observaciones para que un robot simulado "Microduck" gane pulsos de tirar de la cuerda (tug of war) frente a otras políticas publicadas en la arena.

Técnicamente no es un modelo de lenguaje, sino una política neuronal muy pequeña empaquetada como un único fichero ONNX, con relación de modelo base de tipo `merge` sobre seis políticas previas de otros autores (`DenRakEiw`, `jrubiosainz`, `rumezhak`). La model card indica que las capas ocultas proceden de `rumezhak/microduck-tug-cup7-tug14-search-own` (revisión `916771bdb7e9273f943ec581f8b6783e2aa2d125`), a su vez derivada de `DenRakEiw/microduck-songkran-duck-tug14`, y que el autor afinó las cuatro capas mediante PPO con cambios máximos de peso de 0,014.

Su relevancia ahora es de nicho pero clara: es una entrada de rating actualizada el 2026-12-25 dentro de un ecosistema de políticas de arena donde los autores compiten por centésimas de centímetro en los pulsos de rating. La ficha sirve para documentar una política pequeña, de despliegue en ONNX y sin uso fuera de simulación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal pequeña de 4 capas exportada a ONNX (política de control; no es un transformer ni un LLM) |
| Parametros totales | No disponible en la información proporcionada |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; la política consume 61 observaciones por paso y emite 14 acciones |
| Tipos de cuantizacion | No disponible (distribución en ONNX, sin variantes cuantizadas documentadas) |
| Idiomas soportados | No aplica (control robótico; no procesa texto) |
| Licencia | No disponible |
| Formato de pesos | ONNX (un único fichero) |

## Arquitectura y entrenamiento

La política es una red de cuatro capas que recibe un vector de 61 observaciones (ángulos articulares y estado del entorno) y produce un vector de 14 acciones. El comportamiento tiene dos ramas: para los cinco pulsos de rating, la política reconoce el inicio por los ángulos articulares iniciales y reproduce una "cinta" de acciones en bucle abierto indexada por la acción anterior; para el resto de pulsos (incluidos todos los de copa), actúa desde el primer paso la red afinada. La arquitectura del bloque de capas es la heredada de `rumezhak/microduck-tug-cup7-tug14-search-own`, con normalizador de observaciones sin modificar y la media del normalizador reajustada por `rumezhak`.

El entrenamiento combina dos procesos. Por un lado, cada cinta de rating se obtiene por búsqueda local estocástica sobre la cinta registrada del seed, modificando unas pocas acciones cerca del final del pulso y conservando las variantes que suben la puntuación evaluada en el propio evaluador de la Arena; las puntuaciones son números de 32 bits con pasos de 0,000006 cm. Por otro, la red se afina con PPO en el entorno de entrenamiento oficial `microduck_challenges.tug_of_war`, con una modificación: en lugar de la pata de referencia, cada uno de los 4096 pulsos simulados en paralelo se enfrenta a una política de copa publicada y congelada, remuestreada en cada reinicio. Los rivales pesan 3 (rumezhak, jrubiosainz y DenRakEiw) o 1 (la lista de entradas de `suraj-phanindra`, `SSH111111`, GinDuck y otros), según la model card.

## Capacidades

- Control robótico en simulación: mapea 61 observaciones a 14 acciones con una frecuencia de paso determinada por el entorno de la Arena.
- Reproducción determinista de cinco cintas de rating en bucle abierto (seeds 1 a 5) cuando detecta la pose inicial correspondiente.
- Política reactiva en pulsos de copa, donde la semilla es aleatoria y ninguna cinta se activa.
- Generalización limitada a las condiciones de la arena Microduck (no es un controlador para un robot real).
- No dispone de capacidades de lenguaje, visión, audio, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Participación en la competición Microduck Arena: la política está pensada como entrada de rating; su uso natural es publicarla en la Arena y medir su puntuación en los cinco seeds de rating.
- Benchmarking de búsqueda local de cintas: las cinco cintas reportadas sirven como línea base reproducible (por ejemplo, seed 3: 168,82200 cm; seed 4: 169,46374 cm) para comparar algoritmos de optimización de acciones.
- Estudio de fusión de políticas en entornos de control continuo: el modelo es un caso real de merge secuencial entre cuatro autores con radios de edición de pesos acotados (máximo 0,014 en una capa), útil para investigación sobre técnicas de model merging aplicadas a RL.
- Evaluación de PPO con currículo autogenerado: el método de enfrentar cada uno de los 4096 entornos a políticas congeladas de la comunidad es directamente replicable para estudiar generalización frente a oponentes.
- Soporte para torneos comunitarios: los terminales de evaluación de la Arena pueden usar esta política como oponente fijo para calibrar a otros competidores.
- Análisis de robustez en despliegues ONNX pequeños: el fichero ONNX de 61→14 permite estudiar rendimiento en CPU, latencia y portabilidad sin necesidad de GPU.
- Reproducción de resultados de investigación: la correspondencia cinta-seed está documentada con revisiones exactas de los repositorios, lo que facilita replicar los experimentos de búsqueda local.

## Benchmarks y rendimiento

| Metrica | microduck-tug-rating-v19 | microduck-tug-rating-v18 | git-pull-force-rating-v3-169003 |
|---|---|---|---|
| Puntuacion de rating global | 169,003434 cm | 169,002256 cm | 169,002882 cm |
| Seed 1 (cinta) | 169,04889 cm | No disponible | 169,04846 cm (base usada) |
| Seed 2 (cinta) | 169,12579 cm | No disponible | No disponible |
| Seed 3 (cinta) | 168,82200 cm | No disponible | No disponible |
| Seed 4 (cinta) | 169,46374 cm | No disponible | 169,46369 cm (base usada) |
| Seed 5 (cinta) | 168,55675 cm | No disponible | No disponible |

No se han publicado resultados de benchmarks genéricos en la información disponible. Las cifras anteriores son puntuaciones específicas del evaluador de la Arena medida en centímetros; la model card indica que la red subyacente es idéntica a la de `tug-rating-v18` en pulsos de copa, por lo que el único diferencial es la mejora en las cintas de rating.

## Requisitos de hardware

- VRAM estimada: no disponible; al ser una red de 4 capas en un único fichero ONNX con entradas de 61 y salidas de 14, el consumo de memoria es despreciable (los pesos no están documentados en la model card).
- GPU recomendadas: ninguna en particular; la inferencia es viable en CPU y GPU modestas.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3090, incluso iGPU) y en portátiles; el repositorio mide 0,0 GB, lo que confirme el tamaño mínimo.
- Opciones de despliegue: ONNX Runtime o cualquier runtime compatible con ONNX (por ejemplo, el propio entorno `microduck_challenges.tug_of_war` o el evaluador de la Arena); no hay documentación sobre vLLM, llama.cpp, Ollama o TGI, que además no aplican a este tipo de política.
- Latencia y throughput: no disponible en la información proporcionada; cabe esperar latencias de microsegundos a milisegundos por paso en CPU, pero no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Relation | Parametros | Contexto | Puntuacion de rating | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| alinalabaz/microduck-tug-rating-v19 | Merge sobre 6 politicas | No disponible | No aplica | 169,003434 cm | No disponible | Publico en Hugging Face |
| alinalabaz/microduck-tug-rating-v18 | Predecesor del autor | No disponible | No aplica | 169,002256 cm | No disponible | Publico en Hugging Face |
| DenRakEiw/microduck-git-pull-force-rating-v3-169003 | Oponente/contribuidor | No disponible | No aplica | 169,002882 cm | No disponible | Publico en Hugging Face |
| jrubiosainz/microduck-tug-cup7-rocm-acf0caaa | Oponente de copa | No disponible | No aplica | Mejores cintas en seeds 4 y 5 (169,46264 y 168,55365 cm) | No disponible | Publico en Hugging Face |

## Limitaciones y advertencias

- Solo simulación: la model card lo declara explícitamente; no es un controlador válido para un robot real.
- La política depende de la Arena y de sus condiciones: las cintas de rating se reproducen por coincidencia de ángulos articulares iniciales, por lo que fuera de la Arena no son garantía de comportamiento robusto.
- En pulsos de copa con semilla aleatoria las cintas no se activan; el rendimiento allí depende únicamente de la red, que la model card señala como idéntica a la de `tug-rating-v18`.
- La puntuación global se calcula sobre cinco seeds de rating con pasos de 0,000006 cm, por lo que las diferencias entre entradas son de microcentímetros y pueden ser ruido de la búsqueda local.
- La licencia no está disponible: no se puede asumir uso comercial ni redistribución.
- No hay información documentada sobre sesgos, datos de entrenamiento, semillas de entrenamiento ni reproducibilidad de la búsqueda local más allá de las revisiones citadas.
- La política incorpora cintas derivadas de terceros (`jrubiosainz`, `DenRakEiw`, `rumezhak`) cuya licencia tampoco queda documentada aquí.
- La model card asocia la política a un `pipeline_tag: robotics` y a la librería `microduck`, lo que restringe su ecosistema de despliegue a los runtimes que soportan ese formato.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v19
- Arena Microduck: https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base principal (rumezhak): https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own (revisión `916771bdb7e9273f943ec581f8b6783e2aa2d125`)
- Modelo base soporte (DenRakEiw): https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14 (revisión `b4d99d68`)
- Oponente citado en la comparativa: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2 (revisión `214749ed`)
