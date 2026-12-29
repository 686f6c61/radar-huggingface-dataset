# aaravmaloo/praio

## Resumen

Praio es un agente de aprendizaje por refuerzo desarrollado por aaravmaloo que juega al juego Paper.io 2 en el navegador. No es un modelo de lenguaje, sino una política neuronal de 845.313 parámetros entrenada con PPO y self-play histórico a lo largo de 200 millones de pasos, pensada para ser inferida a 20 Hz sobre CPU mediante ONNX.

El agente combina dos ramas CNN de tipo IMPALA (una vista local de 8×48×48 y un radar completo de 6×32×32) con una capa recurrente GRU-256 y 20 variables escalares de estado. La salida son puntuaciones sobre 16 direcciones de giro separadas 22,5°, lo que permite un control de conducción discreto y rápido.

Es relevante porque ilustra un caso extremo de despliegue de RL en producción: una política diminuta, empaquetada en ONNX, con latencia declarada de 0,39 ms por paso en CPU, capaz de jugar partidas en vivo contra oponentes reales y de integrarse en un bucle de observación iterativa del que surgen mejoras sucesivas por iteraciones (i1, i2.1, i3 e i4).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional dual-stream de tipo IMPALA con bloques residuales y LayerNorm, seguida de una capa recurrente GRU-256 y cabeza de política de 16 acciones |
| Parametros totales | 845.313 (modelo i4); 844.000 en i2.1 e i3; 306.000 en i1 |
| Parametros activos | No aplica (no es un MoE) |
| Longitud de contexto | No aplica (memoria recurrente GRU de estado de dimensión 256) |
| Tipos de cuantizacion | No disponible; el modelo se distribuye en ONNX y PyTorch sin cuantización declarada |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | ONNX (inferencia) y PyTorch (archivo de iteraciones) |

## Arquitectura y entrenamiento

La entrada del agente se divide en tres componentes. Una vista local de forma 8×48×48 que codifica la rejilla alrededor del jugador (terreno propio, estela propia, terreno y estelas enemigas, cabezas enemigas, borde de la arena, un faro que señala el inicio de la estela y las posiciones enemigas del fotograma anterior). Un radar completo de 6×32×32 centrado en el jugador que cubre toda la arena, con los enemigos fuera de pantalla fijados al borde del radar. Y un vector de 20 escalares de estado que recoge rumbo, longitud de la estela, porcentaje de territorio, distancia a la pared, amenaza más cercana a la estela, distancia de retorno a zona segura, dirección objetivo bloqueada y velocidades relativas y distancias de corte de las dos amenazas más cercanas.

Cada rama visual pasa por una CNN residual de tipo IMPALA con normalización LayerNorm para equilibrar la contribución de las dos corrientes. Las características visuales y los 20 escalares convergen en una GRU de 256 unidades que aporta memoria a corto plazo para seguir enemigos en movimiento y comprometerse con bucles de captura. La cabeza de salida puntúa 16 direcciones de giro (22,5° entre cada una) y la selección greedy de la dirección con mayor puntuación ofrece el control más preciso en juego en vivo. El estado recurrente se reinicia a ceros al reaparecer.

El entrenamiento se realizó con PPO y self-play histórico en arenas de 16 jugadores frente a checkpoints pasados, un bot veterano de i1 congelado y bots programados. El simulador subyacente es un entorno en C99 multihilo replicado fielmente a las reglas de paperio.site (arena circular de radio 950 u, velocidad de 90 u/s, deslizamiento tangencial en el borde, corte de estela y captura por flood-fill). Tras cada iteración se evaluó el modelo en vivo en paperio.site, se diagnosticaron las causas reales de muerte y se corrigió esa debilidad en la siguiente ejecución: i2.1 incorporó el radar y LayerNorm para corregir la ceguera de mapa, i3 añadió física exacta de deslizamiento en el borde y i4 subió el precio de muerte con imperios grandes y practicó duelos de borde a corta distancia.

## Capacidades

- Control de conducción discreto a 20 Hz con una política que selecciona entre 16 ángulos de giro.
- Percepción dual: vista local de alta resolución alrededor del jugador y radar egocéntrico de toda la arena.
- Memoria temporal a corto plazo mediante GRU para seguimiento de enemigos y cierre de bucles de captura.
- Planificación reactiva basada en 20 atributos escalares de estado (amenazas, longitud de estela, distancia a paredes, etc.).
- Inferencia en CPU con latencia declarada de 0,39 ms por paso en ONNX Runtime.
- Política entrenada por self-play, sin dependencia de heurísticas manuales en tiempo de inferencia.
- Compatible con el bucle sense → remember → steer a 50 ms por fotograma.
- No dispone de capacidades de lenguaje, visión genérica, tool calling ni agentes basados en texto.

## Casos de uso

- Agente jugador en vivo en el navegador: se integra en paperio.site como bot que consume el estado del juego a 20 Hz y emite la dirección de giro seleccionada por argmax sobre los logits, con la GRU gestionando la memoria entre fotogramas.
- Referencia docente para RL por self-play: el archivo de iteraciones (i1 a i4) con curvas de entrenamiento y checkpoints permite estudiar cómo cada corrección de diseño (radar, LayerNorm, currículum de duelos) se traslada a una mejora medible en métricas de juego.
- Investigación sobre entornos simulados en C99: el simulador multihilo con física de paperio.site sirve como banco de pruebas reproducible para PPO y currículums en juegos de territorio.
- Despliegue embebido con ONNX Runtime: la combinación de 845.313 parámetros y 0,39 ms por paso en CPU permite ejecutar la política en un servidor modesto o en un equipo portátil sin GPU, gestionando múltiples partidas en paralelo.
- Benchmarking de políticas recurrentes pequeñas: útil como caso base para comparar IMPALA-CNN + GRU frente a alternativas (transformadores pequeños, políticas feedforward) en tareas de control visual parcialmente observable.
- Evaluación de currículums de dificultad: el escalado i1 → i4, con métricas de área máxima, kills y supervivencia, sirve de plantilla para diseñar currículums en otros juegos de captura de territorio.

## Benchmarks y rendimiento

| Iteracion | Parametros | Pasos totales | Area maxima mediana | Mejor area maxima | Kills mediana / max | Supervivencia mediana | Mejora clave |
|---|---:|---:|---:|---:|---:|---:|---|
| i1 | 306k | 50,1 M | No disponible | No disponible | No disponible | No disponible | Línea base de visión local |
| i2.1 | 844k | 100,0 M (evaluado a 52 M) | 6,6 % | 29,8 % | 1 / 11 | 105 s | Radar egocéntrico completo y LayerNorm |
| i3 | 844k | 140,1 M | 11,2 % | 38,4 % | 3 / 19 | 159 s | Física exacta de deslizamiento en el borde (0 muertes en borde) |
| i4 | 845k | 200,1 M | 27,1 % | 35,1 % | 10,5 / 30 | 488 s | Precio de muerte creciente, currículum de duelos y 20 escalares |

En la evaluación offline de 32 episodios de 5 minutos con política greedy frente a 15 bots, i4 superó a i3 con 568 frente a 498 kills, la mitad de muertes en duelos por debajo de 90 u y 2,5 veces menos vueltas en círculo, y se impuso 2 a 0 (sin muertes) en partidas cara a cara 8 contra 8.

En juego en vivo, i4 alcanzó el puesto número 1 en 6 de 6 rondas limpias y registró 27,1 % de área máxima mediana, 30 kills máximas y 8,1 minutos de supervivencia mediana.

## Requisitos de hardware

- VRAM estimada: inferior a unos pocos megabytes para los pesos en float32 (845.313 parámetros), por lo que cabe en memoria principal de CPU sin necesidad de GPU.
- GPU recomendadas: ninguna obligatoria; cualquier GPU NVIDIA o Apple Silicon sirve, aunque la latencia declarada de 0,39 ms por paso se obtiene en CPU con ONNX Runtime.
- Cabe en cualquier GPU de consumo (incluso integradas) y en CPU de sobremesa o portátil.
- Opciones de despliegue: ONNX Runtime con CPUExecutionProvider (documentado en el quickstart), exportación a PyTorch desde los checkpoints de `iterations/` y empaquetado como modelo ONNX de cualquier runtime compatible (por ejemplo, TensorRT o OpenVINO, no verificados en la información disponible).
- Latencia y throughput: 0,39 ms por paso en CPU ONNX según el autor, equivalente a 2.000+ pasos por segundo; el bucle objetivo en juego es de 50 ms por fotograma (20 Hz), muy por encima del presupuesto necesario.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la misma categoría (agentes de RL entrenados por self-play para juegos de captura de territorio en navegador). La información disponible no permite construir una tabla comparativa fiable con parámetros, contexto, rendimiento y licencia de alternativas.

## Limitaciones y advertencias

- Autocortes: según el autor, 2 de 6 muertes en vivo de i4 fueron autocortes no forzados durante giros cerrados tras eliminar a un rival, incluida la partida con 35,1 % de área y 30 kills.
- Estelas largas: en ocasiones mantiene el compromiso con estelas de 280 a 350 u cuando un enemigo fuera de pantalla se aproxima.
- Física específica del juego: la política está ajustada a la arena circular de paperio.site (radio 950 u, 90 u/s, deslizamiento tangencial en el borde); cambiar la física del entorno o el tamaño de la arena degrada el rendimiento.
- Dependencia del estado recurrente: la GRU debe reiniciarse a ceros al reaparecer; si no se hace, la política opera con memoria corrupta.
- Licencia MIT: permite uso comercial y modificaciones con atribución y sin garantía; conviene revisar el aviso de copyright del autor antes de redistribuir.
- Repo de 0.0 GB según la ficha de Hugging Face: los pesos y las iteraciones disponibles en el repositorio pueden no coincidir exactamente con el contenido de la model card en el momento de la consulta.
- Riesgo de alucinación: no aplica (no es un modelo generativo de lenguaje).
- Sesgos de idioma o contexto: no aplica.

## Enlaces

- Hugging Face: https://huggingface.co/aaravmaloo/praio
- Juego objetivo (paperio.site): https://paperio.site/
