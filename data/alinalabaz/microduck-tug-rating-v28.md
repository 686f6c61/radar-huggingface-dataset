# alinalabaz/microduck-tug-rating-v28

## Resumen
`microduck-tug-rating-v28` es una política de control entrenada para la simulación Tug of War de la Microduck Arena de Pollen Robotics, publicada por el usuario alinalabaz. No es un modelo de lenguaje: es un checkpoint de inferencia en formato ONNX que recibe 61 observaciones del entorno y emite 14 acciones de control, pensado para el pequeño robot Microduck dentro de un simulador.

El artefacto combina dos comportamientos: cinco cintas de acciones en bucle abierto para las rondas de calificación (semillas 1 a 5) y una red neuronal afinada por refuerzo para el resto de combates, incluidos los de copa. La puntuación de calificación global es de 169.006584 cm, ligeramente por encima de las variantes anteriores (`tug-rating-v27`, con 169.006552 cm, y `git-pull-force-v17e-169006`, con 169.006582 cm).

Su relevancia es acotada pero clara: documenta una práctica de iteración competitiva con búsqueda local estocástica sobre cintas grabadas y ajuste fino por RL, con trazabilidad explícita del origen de cada fragmento. Es una entrada de benchmark recreativo, no un controlador para robots reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de cuatro capas (politica de control), exportada a ONNX; entradas de 61 observaciones y 14 acciones de salida |
| Parametros totales | No disponible (el tamaño del repositorio es de 0.0 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (politica de control de horizonte corto, sin ventana de contexto textual) |
| Tipos de cuantizacion | No disponible; el artefacto se distribuye como un unico archivo ONNX |
| Idiomas soportados | No aplica (modelo de robotica; la informacion disponible no lista idiomas) |
| Licencia | No disponible |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento
La red tiene cuatro capas y una normalizacion de observaciones heredada sin modificar de `rumezhak/microduck-tug-cup7-tug14-search-own` (revision `916771bd`), punto de partida cuya capa oculta procede de `DenRakEiw/microduck-songkran-duck-tug14`. Sobre ese checkpoint, el autor aplico siete ejecuciones sucesivas de ajuste fino por refuerzo contra el campo de la copa; el mayor cambio en cualquier peso fue de 0.088 y el cambio tipico de 0.01.

Las cinco cintas de calificacion se grabaron a partir de entradas de terceros y se refinaron con una busqueda local estocastica: los incrementos reportados sobre la grabacion original van de 0.00000 a 0.00070 cm (semilla 1: 169.05676 cm, +0.00070; semilla 2: 169.12675 cm, +0.00000; semilla 3: 168.82380 cm, +0.00000; semilla 4: 169.46796 cm, +0.00005; semilla 5: 168.55764 cm, +0.00000). La puntuacion de una ronda de calificacion es un numero de 32 bits, por lo que los saltos minimos son de 0.000006 cm. La politica detecta un inicio de calificacion por los angulos articulares de la pose inicial y reproduce la cinta correspondiente, indexada por la accion emitida un paso antes; en combates de copa, que parten de una semilla aleatoria secreta, nunca se dispara ninguna cinta y actua la red.

## Capacidades
- Control motor en simulacion: mapea 61 observaciones del entorno a 14 acciones continuas de traccion.
- Politica reactiva para combates de copa desde el primer paso, sin cintas pregrabadas.
- Reproduccion determinista de cintas en bucle abierto para las cinco semillas de calificacion.
- Deteccion de la pose inicial de calificacion para seleccionar la cinta correcta.
- Inferencia en un unico archivo ONNX, sin dependencias de un runtime de modelos de lenguaje.
- No dispone de generacion de texto, razonamiento, codigo, vision, audio, tool calling ni capacidades multilingues.

## Casos de uso
- Evaluacion de politicas en la Microduck Arena: sirve como entrada directa en el espacio de la arena para medir la puntuacion de traccion de la politica frente a otros candidatos, con la ventaja de que su comportamiento en calificacion es totalmente reproducible.
- Punto de partida para nuevas iteraciones de búsqueda local: las cintas grabadas permiten a otro participante aplicar una búsqueda estocastica sobre los mismos cinco arranques y comparar ganancias centesima a centesima.
- Investigacion sobre ajuste fino por RL en politicas pequenas: el modelo documenta siete ejecuciones de RL sobre un checkpoint de cuatro capas con un desplazamiento maximo de pesos de 0.088, un caso util para estudiar cuanto mejora la puntuacion con cambios pequenos.
- Pruebas de integracion de pipelines ONNX en robotica simulada: el archivo unico con 61 entradas y 14 salidas es adecuado para validar cargadores ONNX, normalizadores de observaciones y latencias de inferencia en tiempo real.
- Analisis de trazabilidad en artefactos de ML: el mapa de atribucion por semilla y por entrada de origen permite auditar de donde viene cada componente del checkpoint y como se encadena entre autores.
- Docencia sobre metricas de 32 bits y sensibilidad numerica: la puntuacion en pasos de 0.000006 cm y las diferencias de cinco decimales entre entradas son un ejemplo concreto de ruido de medida en una competicion de control.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta la puntuacion agregada de las cinco rondas de calificacion:

| Metrica | Valor |
|---|---|
| Puntuacion de calificacion (media de semillas 1-5) | 169.006584 cm |
| Ganancia de busqueda local sobre cintas grabadas | +0.00000 a +0.00070 cm |
| Mayor cambio de pesos en el ajuste fino RL | 0.088 |
| Cambio tipico de pesos en el ajuste fino RL | 0.01 |

## Requisitos de hardware
- VRAM estimada: no disponible; el repositorio ocupa 0.0 GB y el artefacto es un unico ONNX de una red de cuatro capas, por lo que cabe en cualquier equipo con CPU.
- GPU recomendadas: ninguna en concreto; el autor no publica requisitos. Un modelo de este tamano es viable en CPU y en cualquier GPU consumer.
- Opciones de despliegue: runtime de ONNX (ONNX Runtime, ONNX Runtime Web) en CPU o GPU; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a una politica de robotica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Puntuacion de calificacion | Licencia | Disponibilidad |
|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v28` | Politica Microduck (ONNX) | 169.006584 cm | No disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v27` | Politica Microduck (ONNX) | 169.006552 cm | No disponible | Hugging Face |
| `DenRakEiw/microduck-git-pull-force-v17e-169006` | Politica Microduck | 169.006582 cm | No disponible | Hugging Face |
| `jrubiosainz/microduck-tug-r27-8ad6477d` | Politica Microduck | No disponible | No disponible | Hugging Face |

La red subyacente de `v28` es, respuesta por respuesta, la de `tug-rating-v27`, de modo que en un combate de copa ambos se comportan de forma identica; la diferencia esta en las cintas de calificacion, que arrancan de entradas distintas.

## Limitaciones y advertencias
- Uso exclusivamente en simulacion: la propia model card advierte de que no es un controlador para un robot real.
- Licencia no especificada: no se puede determinar si el uso comercial esta permitido, por lo que debe tratarse como restringido hasta aclaracion del autor.
- Comportamiento en copa identico a `tug-rating-v27`, lo que limita el valor incremental del checkpoint fuera de las rondas de calificacion.
- Las puntuaciones dependen de cintas derivadas de entradas de terceros; ante conflictos de autoria, la propia model card reconoce no saber que entrada procede antes en al menos un caso (la entrada "Tug Norris" de GinDuck frente a `rocm-2c9884b2` de jrubiosainz).
- Sin soporte de texto, multilingue ni comprension general: cualquier expectativa de modelo fundacional es erronea.
- Metrica extremadamente sensible: diferencias de cinco decimales (por debajo de 0.0001 cm) no deben interpretarse como mejora sustantiva.
- No hay informacion sobre sesgos, riesgos de alucinacion ni evaluaciones de robustez al ruido de observaciones.

## Enlaces
- Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v28
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Punto de partida del ajuste fino RL (revision 916771bdb7e9273f943ec581f8b6783e2aa2d125): https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelos base referenciados: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2, https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd, https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own, https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14, https://huggingface.co/DenRakEiw/microduck-git-pull-force-rating-v2-169002, https://huggingface.co/DenRakEiw/microduck-git-pull-force-rating-v3-169003, https://huggingface.co/DenRakEiw/microduck-git-pull-force-rating-v4-169004, https://huggingface.co/DenRakEiw/microduck-git-pull-force-v16-169004, https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17-169005, https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17b-169006, https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17c-169006, https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17e-169006, https://huggingface.co/jrubiosainz/microduck-tug-rating-h-27147739, https://huggingface.co/jrubiosainz/microduck-tug-rating-r25-2066e92b, https://huggingface.co/jrubiosainz/microduck-tug-r26-ef18844f, https://huggingface.co/jrubiosainz/microduck-tug-r27-8ad6477d
