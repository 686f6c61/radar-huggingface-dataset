# alinalabaz/microduck-tug-rating-v126

## Resumen

`alinalabaz/microduck-tug-rating-v126` es una política neuronal para el juego Tug of War de la Microduck Arena, desarrollada por el usuario alinalabaz dentro del ecosistema Microduck impulsado por Pollen Robotics. No es un modelo de lenguaje ni un controlador para un robot real: es una entrada de simulación, tal y como advierte explícitamente la model card, pensada para competir en los bouts de la arena. La librería asociada es `microduck` y el formato de pesos publicado es ONNX.

Se trata de un remix construido a partir de más de cien modelos base de la comunidad (principalmente de los usuarios jrubiosainz, DenRakEiw y rumezhak), con una cadena de linaje que refleja iteraciones sucesivas de búsqueda local y fine-tuning por refuerzo. Su red subyacente es idéntica, respuesta por respuesta, a la de `tug-rating-v125`, por lo que en un bout de copa se comporta exactamente igual que esa versión. La novedad de esta revisión es que los bouts de rating de la semilla 1 parten del remix `tug-r790 search remix` de jrubiosainz.

El resultado de rating declarado es 169,337560 cm, frente a los 169,326780 cm de `tug-rating-v125` y los 169,328986 cm del líder en el momento de su construcción. Es relevante porque documenta el estado del arte local dentro de la Microduck Arena y muestra la dinámica de mejora incremental (ganancias de entre 0,00000 y 0,0538 cm) que caracteriza a este tipo de competiciones simuladas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para política de robótica simulada (detalles concretos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna de la red, más allá de identificarla como una política (`microduck-policy`) para la tarea Tug of War de la Microduck Arena. El linaje de modelos base sugiere una red pequeña, coherente con el tamaño del repositorio (0,0 GB reportados) y con el enfoque de búsqueda local iterativa sobre pesos ya entrenados.

El entrenamiento combina dos aproximaciones. Por un lado, los cinco bouts de rating provienen de bouts publicados por jrubiosainz y han sido mejorados sucesivamente por búsqueda local del autor y de DenRakEiw, cada uno partiendo de las cintas publicadas por el otro. Por otro lado, la red usada en los bouts de copa se obtuvo mediante fine-tuning por refuerzo contra el campo de copa en siete ejecuciones consecutivas, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own`, que a su vez es `DenRakEiw/microduck-songkran-duck-tug14` con su última capa reajustada por rumezhak.

## Capacidades

- Política de control para el juego Tug of War en el entorno simulado Microduck Arena.
- Competición en bouts de rating y de copa dentro de la arena.
- Comportamiento idéntico, respuesta por respuesta, al de `tug-rating-v125` en bouts de copa.
- Mejora incremental sobre los bouts de rating heredados de jrubiosainz, con ganancias declaradas de entre 0,00000 y 0,0538 cm.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión ni capacidades multilingües.
- No dispone de tool calling, function calling ni soporte de agentes.

## Casos de uso

- Evaluación comparativa en la Microduck Arena: el modelo puede inscribirse en bouts de rating para medir su rendimiento frente a otras políticas publicadas, gracias a que la arena proporciona un entorno estandarizado y reproducible.
- Investigación sobre búsqueda local en políticas pequeñas: sirve como punto de partida para experimentos de optimización iterativa de pesos, ya que su linaje documenta cada paso de mejora y permite reproducir la cadena.
- Estudio de dinámicas de remix comunitario: al combinar más de cien modelos base de varios autores, es un caso de estudio de cómo se propaga y acumula la mejora en un ecosistema abierto.
- Benchmark de fine-tuning por refuerzo en simulación: los siete pases de RL contra el campo de copa documentados permiten analizar la estabilidad y las ganancias de este tipo de ajuste en redes pequeñas.
- Referencia para el desarrollo de políticas Tug of War: otros autores pueden partir de este modelo para sus propios remixes, como ha ocurrido con las versiones anteriores de la serie `tug-rating`.
- Validación de pipelines ONNX en robótica simulada: el formato de pesos permite probar la carga y ejecución de políticas en entornos de inferencia estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta el rating de la arena:

| Metrica | Valor |
|---|---|
| Rating (esta version) | 169,337560 cm |
| Rating (`tug-rating-v125`) | 169,326780 cm |
| Rating (`tug-r790 search remix` de jrubiosainz) | 169,328986 cm |
| Ganancia de busqueda local declarada | 0,00000 a 0,0538 cm |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB y el formato es ONNX, lo que sugiere un modelo muy pequeño.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: previsiblemente sí, dado el tamaño reducido, aunque no se especifica.
- Opciones de despliegue: librería `microduck` y ejecución de pesos ONNX; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Rating | Relacion con este modelo | Licencia |
|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v126` | 169,337560 cm | Este modelo | no disponible |
| `alinalabaz/microduck-tug-rating-v125` | 169,326780 cm | Version anterior, red identica | no disponible |
| `jrubiosainz/microduck-tug-r790 search remix` | 169,328986 cm | Lider al construir este modelo; fuente de los bouts de rating | no disponible |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | no disponible | Punto de partida del fine-tuning por refuerzo para copa | no disponible |

## Limitaciones y advertencias

- Solo para simulación: la model card advierte explícitamente de que no es un controlador para un robot real.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido.
- Idiomas no disponibles: no aplica, al no ser un modelo de lenguaje.
- En bouts de copa se comporta exactamente igual que `tug-rating-v125`, por lo que no aporta mejora en ese escenario.
- La mejora sobre los bouts de rating es muy pequeña (hasta 0,0538 cm), lo que limita su impacto práctico.
- El linaje de más de cien modelos base puede dificultar la trazabilidad completa; la model card indica que los pasos antiguos están en las fichas de entradas anteriores.
- No se documentan sesgos, riesgo de alucinación ni limitaciones de contexto porque no son aplicables a este tipo de política.

## Enlaces

- Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v126
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
