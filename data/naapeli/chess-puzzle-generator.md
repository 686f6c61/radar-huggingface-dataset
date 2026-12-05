# naapeli/chess-puzzle-generator

## Resumen

Chess Puzzle Generator es un modelo de difusión enmascarada (masked diffusion) especializado en la generación de posiciones de ajedrez con solución única, condicionado por temas tácticos, nivel de dificultad, jugadas y tableros parciales. Lo desarrolla el usuario naapeli y se distribuye a través de Hugging Face bajo licencia MIT, con un repositorio de 6,5 GB que incluye dos variantes de pesos de 268 millones de parámetros cada una.

El modelo resuelve un problema muy concreto dentro del ámbito del ajedrez computacional: la creación automática de puzzles con características controladas. A diferencia de un generador de texto convencional, opera sobre una representación estructurada del tablero (FEN) y de la jugada solución en formato UCI, y permite condicionar la generación mediante 66 etiquetas temáticas (mates, horquillas, clavadas, sacrificios, finales de peones, etc.), una valoración de dificultad escalada según los ratings de Lichess y restricciones parciales sobre el tablero o la jugada.

Es relevante para desarrolladores de plataformas de entrenamiento de ajedrez, generadores de contenido educativo y herramientas de análisis táctico, porque ofrece una vía de síntesis de puzzles bajo demanda en lugar de depender de bases de datos preexistentes. La model card advierte explícitamente de que el modelo no garantiza que cada generación sea un puzzle válido, por lo que las salidas deben filtrarse posteriormente con un motor de ajedrez.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Difusión enmascarada (masked diffusion) sobre tokens de tablero y jugada; pipeline personalizado de diffusers |
| Parámetros totales | 268M por variante (V1 y V2) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo específico de ajedrez, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Librería | diffusers |
| Variantes | V1 (prioriza contraintuitividad y unicidad), V2 (prioriza cantidad de posiciones con solución única y fidelidad temática) |
| Pasos de difusión | 16 a 256 (por defecto 256) |
| Temas soportados | 66 etiquetas en 7 categorías |
| Tamaño del repositorio | 6,5 GB |

## Arquitectura y entrenamiento

El modelo emplea difusión discreta enmascarada: en lugar de generar tokens de forma autorregresiva, parte de una secuencia totalmente enmascarada y va desenmascarando tokens de tablero y de jugada a lo largo de un número configurable de pasos (por defecto 256). La secuencia codifica la posición en formato FEN junto con la jugada solución en notación UCI, y el condicionamiento se inyecta mediante los temas, el rating objetivo, un tablero parcial con comodines `?` y una jugada forzada o parcialmente especificada. El pipeline permite elegir el orden de generación entre tablero y jugada (simultáneo, jugada primero o tablero primero) y el esquema de ruido (lineal, coseno, geométrico o polinómico).

Existen dos variantes con el mismo tamaño de 268M parámetros y objetivos de entrenamiento distintos: V2 se orienta a maximizar el número de posiciones generadas que tienen solución única y coinciden con los temas solicitados, mientras que V1 prioriza la contraintuitividad y la unicidad por encima de la precisión temática. La model card no detalla el volumen de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO; tampoco se documentan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de posiciones de ajedrez en formato FEN con jugada solución en notación UCI.
- Condicionamiento por 66 temas tácticos agrupados en categorías: estado de la partida, tipo de final, tipo de mate, longitud del mate, longitud del puzzle, ventaja y motivos tácticos diversos.
- Control de dificultad mediante un rating escalado según Lichess.
- Condicionamiento sobre tableros parciales con comodines, permitiendo fijar piezas o casillas concretas.
- Forzado total o parcial de la jugada solución, incluyendo escaques desconocidos.
- Generación por lotes con condicionamiento independiente por posición.
- Control fino del proceso de muestreo: pasos de difusión, temperatura, esquema de ruido y orden de generación.
- No incluye tool calling, capacidades de agente, visión, audio ni generación de texto libre.

## Casos de uso

- Generación de puzzles para plataformas de entrenamiento táctico: el modelo permite solicitar lotes de posiciones con un tema concreto (por ejemplo, `fork` o `mateIn2`) y un rating objetivo, que después se validan con un motor antes de publicarse.
- Creación de material didáctico por niveles: ajustando el parámetro `rating` se pueden producir ejercicios para rangos de Elo específicos, desde principiantes hasta jugadores avanzados.
- Construcción de datasets sintéticos para investigación en ajedrez: la generación por lotes con condicionamiento temático permite ampliar corpus de puzzles con etiquetas controladas.
- Diseño de ejercicios con restricciones posicionales: el parámetro `partial_board` permite fijar estructuras de peones o piezas clave y generar puzzles que encajen en una posición didáctica concreta.
- Generación de problemas de mate con longitud controlada: los temas `mateIn1` a `mateIn5` permiten producir ejercicios de mate en un número determinado de jugadas.
- Pruebas de motores y heurísticas de evaluación: los puzzles generados, una vez filtrados, sirven como banco de pruebas para evaluar la capacidad táctica de motores de ajedrez.
- Investigación en modelos generativos discretos: el pipeline expone parámetros de schedule, temperatura y orden de generación que permiten estudiar el comportamiento de la difusión enmascarada sobre dominios estructurados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 268M parámetros por variante en precisión de 16 bits, el peso ronda los 0,5 GB, aunque el repositorio completo ocupa 6,5 GB e incluye ambas variantes y artefactos del pipeline.
- GPU recomendadas: no disponibles; por tamaño, cualquier GPU con al menos 4-8 GB de VRAM debería poder alojar una variante en FP16, aunque la model card no publica requisitos oficiales.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño de 268M parámetros, aunque no se confirma en la documentación.
- Opciones de despliegue: `DiffusionPipeline` de la librería diffusers con `trust_remote_code=True`, en CPU o CUDA.
- Latencia y throughput: no disponibles; dependen del número de pasos de difusión (16 a 256) y del tamaño del lote.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de generación de puzzles de ajedrez mediante difusión.

## Limitaciones y advertencias

- El propio autor advierte de que el modelo no garantiza generar un puzzle válido; las salidas deben filtrarse con un motor de ajedrez antes de usarse.
- La fidelidad temática no es perfecta, especialmente en la variante V1, que prioriza contraintuitividad y unicidad sobre la coincidencia con los temas solicitados.
- No se documentan sesgos conocidos, pero al entrenarse sobre ratings de Lichess puede heredar sesgos de distribución de ese corpus.
- No hay información sobre el dataset de entrenamiento, lo que dificulta evaluar cobertura y posibles lagunas.
- Licencia MIT: permite uso comercial, pero conviene revisar las dependencias del pipeline personalizado (`trust_remote_code=True` implica ejecutar código del autor).
- El modelo no es un generador de texto ni un asistente conversacional; no debe emplearse fuera del dominio del ajedrez.
- No se especifican requisitos de hardware ni latencias, por lo que el dimensionamiento en producción debe hacerse empíricamente.
- El repositorio incluye dos variantes de pesos; es necesario seleccionar la revisión adecuada (`V1` o la principal, V2) según el objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/naapeli/chess-puzzle-generator
- Repositorio de diffusers: https://github.com/huggingface/diffusers
- Lichess (referencia de ratings y temas de puzzles): https://lichess.org
