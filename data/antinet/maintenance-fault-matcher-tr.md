# Antinet/maintenance-fault-matcher-tr

## Resumen

Antinet/maintenance-fault-matcher-tr es un adaptador LoRA experimental publicado por Antinet sobre el modelo Qwen3-4B en su version cuantizada a 4 bits para MLX (mlx-community/Qwen3-4B-4bit). Su proposito es ordenar por relevancia las fallas de un manual tecnico a partir de una descripcion escrita en turco cotidiano por un tecnico de mantenimiento, de modo que la causa mas probable aparezca entre las tres primeras opciones.

El adaptador ocupa 29 MB y la libreria base (2,3 GB) se descarga en el primer uso. No permite generacion libre: el script incluido puntua la probabilidad de cada nombre de falla de una lista proporcionada por el usuario y resta la puntuacion base de una frase neutra, de forma que la salida es siempre un nombre de la lista.

Es relevante porque demuestra un caso de uso muy acotado de adaptacion LoRA para ranking de texto en un dominio industrial, con un metodo de puntuacion que evita alucinaciones al restringir la salida a un catalogo cerrado. Su estado es experimental y solo funciona en Mac con Apple silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Qwen3-4B (transformer denso) en version 4-bit MLX |
| Parametros totales | 4B en el modelo base; adaptador LoRA de 29 MB (rango 8 en 16 capas) |
| Parametros activos | No aplica: modelo denso, no MoE |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4-bit (MLX; la version base usa mlx-community/Qwen3-4B-4bit) |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | Adaptador LoRA para MLX (el modelo base en formato MLX 4-bit) |

## Arquitectura y entrenamiento

El adaptador se entrena con LoRA (rango 8 sobre 16 capas) sobre Qwen3-4B en 4 bits para MLX. El entrenamiento uso 500 pasos, batch 4, tasa de aprendizaje 5e-5 con mlx-lm en un MacBook Air M4 de 16 GB. El conjunto de entrenamiento consta de 680 frases escritas por Claude, un modelo de IA, que cubren 170 fallas de 17 maquinas (transportador, caldera, fresadora CNC, carretilla elevadora, grua, turbina eolica, entre otras). Cada frase se uso tres veces con una lista de fallas distinta.

El metodo de inferencia no es generacion de texto sino ranking por probabilidad: `match_fault.py` consulta la probabilidad que el modelo asigna a cada nombre de falla de la lista y descuenta la mitad de la puntuacion que obtiene esa misma falla para una frase neutra ("Makinede bir arıza var."). Asi la respuesta pertenece siempre al catalogo del manual. En una prueba nueva de 80 frases sobre 4 maquinas (ascensor, brazo robotico, prensa hidraulica, camara frigorifica) con 10 fallas cada una, el adaptador acerto la falla correcta en primer lugar en 59 casos frente a 47 sin adaptador, y en el top-3 en 71 frente a 65.

## Capacidades

- Ranking de fallas de una lista cerrada (pipeline text-ranking) a partir de una descripcion libre en turco.
- Emparejamiento semantico entre sintomas descritos coloquialmente y nombres de fallas de un manual.
- Soporte de listas de fallas de maquinas no vistas en entrenamiento.
- Salida restringida al catalogo: la respuesta es siempre un nombre de la lista, sin generacion libre.
- Solo idioma turco.
- Sin capacidades de vision, audio, tool calling ni modo de razonamiento exponico.

## Casos de uso

- Triaje de averias en taller: el tecnico describe un sintoma en turco y el modelo devuelve una terna de fallas ordenada para consultar el manual antes de intervenir.
- Asistente de mantenimiento en entorno industrial: integrar el script en una app interna que presente las tres primeras causas sugeridas junto al procedimiento asociado del manual.
- Indexacion de guias de servicio: usar el ranking para ordenar secciones del manual por relevancia ante una consulta de sintoma.
- Formacion de tecnicos: generar ejercicios donde el aprendiz describe fallas y el modelo valida si la causa identificada coincide con la esperada del material didactico.
- Clasificacion de tickets de mantenimiento: pre-clasificar tickets escritos por operadores hacia una taxonomia de fallas cerrada.
- Apoyo a sistemas de orden de trabajo: proponer causa probable en la orden para revision del responsable tecnico.
- Prototipado: experimentar con ranking de texto en un catalogo propio sin entrenar modelos de zero-shot.

## Benchmarks y rendimiento

Evaluacion del adaptador en 80 frases nuevas sobre 4 maquinas no vistas (10 fallas cada una):

| Metodo | Acierto en 1.a posicion | Acierto en top-3 |
|---|---:|---:|
| Grupos de letras compartidas, sin modelo | 22 (28%) | 43 (54%) |
| Qwen3-4B sin adaptador | 47 (59%) | 65 (81%) |
| Con este adaptador | 59 (74%) | 71 (89%) |

El adaptador gano 16 frases y perdio 4 en primera posicion (test de signos, p = 0,01) y gano 9 y perdio 3 en top-3 (p = 0,15, posible azar). En un conjunto anterior de 145 frases sobre 10 maquinas distintas, el adaptador no aporto mejora: 108 aciertos en primera posicion frente a 109 sin adaptador, y 138 frente a 138 en top-3; esas frases se usaron ademas para ajustar el metodo de ranking y elegir entre dos checkpoints.

## Requisitos de hardware

- VRAM/RAM: el modelo base en 4 bits ocupa 2,3 GB; el adaptador suma 29 MB. Requiere Mac con Apple silicon (MLX).
- GPU recomendadas: MacBook Air M4 de 16 GB es suficiente (configuracion de entrenamiento e inferencia probada).
- Compatibilidad con GPU consumer x86/NVIDIA: no disponible en la informacion proporcionada.
- Opciones de despliegue: mlx y mlx-lm (script `match_fault.py` incluido); vLLM, llama.cpp, Ollama y TGI no estan documentados en la informacion proporcionada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Ranking de texto turco industrial | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Antinet/maintenance-fault-matcher-tr | 4B + LoRA 29 MB | No disponible | Si (eval. propia, top-3 89%) | Apache 2.0 | Hugging Face, experimental |
| Qwen3-4B (base) | 4B | No disponible | Si, 59% top-1 en la misma evaluacion, sin adaptacion | Apache 2.0 (modelo base) | Hugging Face |
| Otros adaptadores de ranking en turco | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Estado experimental: no se ha probado en un taller real; todas las frases de prueba fueron creadas para el proyecto.
- No aporta mejora si la maquina no es del tipo visto en entrenamiento (0 de mejora en 145 frases de 10 maquinas distintas).
- Si la falla real no esta en la lista, las tres primeras son erroneas; debe ofrecerse "ninguna de estas".
- Confunde fallas semanticamente cercanas y puede omitir una falla si el sintoma usa un nombre de pieza que no relaciona con ella.
- Solo identifica el nombre de la falla; las acciones a tomar deben leerse en el manual.
- No debe usarse en solitario para decisiones de seguridad.
- Solo turco; no se documenta soporte multilingue.
- Requiere Mac con Apple silicon; no hay version documentada para GPU x86.

## Enlaces

- Hugging Face: https://huggingface.co/Antinet/maintenance-fault-matcher-tr
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Version base 4-bit MLX: https://huggingface.co/mlx-community/Qwen3-4B-4bit
