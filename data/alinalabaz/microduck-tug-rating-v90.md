# alinalabaz/microduck-tug-rating-v90

## Resumen

`alinalabaz/microduck-tug-rating-v90` es una política de control para el entorno de simulación Tug of War de la Microduck Arena, publicada por el usuario alinalabaz el 27 de diciembre de 2026. No es un modelo de lenguaje ni un controlador para un robot real: la propia model card lo declara explícitamente («Simulation only»), y su pipeline en Hugging Face es `robotics`.

El artefacto es un único archivo ONNX con 61 observaciones de entrada y 14 acciones de salida, empaquetado con la librería `microduck`. Internamente combina dos comportamientos: cinco cintas de acciones en lazo abierto que se reproducen cuando la política detecta el ángulo articular de la pose inicial de cada combate de rating, y una red neuronal afinada mediante aprendizaje por refuerzo que actúa desde el primer paso en el resto de combates (incluidos todos los de copa, que parten de una semilla aleatoria secreta).

Su relevancia es acotada pero concreta: es una instantánea diaria de una competición de búsqueda iterativa donde varios autores encadenan fusiones y ajustes fino sobre ramas publicadas por otros. En este caso la red subyacente es idéntica, respuesta por respuesta, a la de `tug-rating-v89`; el cambio respecto a la versión anterior es el punto de partida de los combates de rating, que ahora arranca desde el remix de jrubiosainz `tug-r538 search remix`.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal pequeña exportada a ONNX (61 entradas, 14 salidas); la model card menciona «cuatro capas» en el ajuste fino, sin detallar el tipo de capa |
| Parametros totales | No disponible (el repositorio ocupa 0,0 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (política de control paso a paso, sin ventana de contexto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | ONNX; librería `microduck` |

## Arquitectura y entrenamiento

La política es un único archivo ONNX que consume 61 observaciones y emite 14 acciones. Sobre esa red se superpone una lógica de reconocimiento de estado: cuando la política identifica el inicio de un combate de rating a partir de los ángulos articulares de la pose de partida, reproduce la cinta de acciones correspondiente a ese inicio, indexada por la acción emitida en el paso anterior. Fuera de esos cinco combates de rating —es decir, en cualquier combate de copa, que arranca con una semilla aleatoria secreta— actúa la red neuronal desde el primer paso.

El entrenamiento combina herencia de pesos y búsqueda local. La red procede de `rumezhak/microduck-tug-cup7-tug14-search-own` (revisión `916771bdb7e9273f943ec581f8b6783e2aa2d125`), que a su vez es `DenRakEiw/microduck-songkran-duck-tug14` con la última capa reajustada por rumezhak. Sobre esa base, alinalabaz ejecutó siete rondas consecutivas de ajuste fino por aprendizaje por refuerzo contra el campo de la copa, de `tug-rating-v7` a `tug-rating-v19`; esta versión es la séptima ronda. El ajuste movió las cuatro capas ligeramente (ningún peso en más de 0,09) y dejó intacto el normalizador de observaciones. Las cinco cintas de rating provienen de combates publicados por jrubiosainz y han sido mejoradas sucesivamente por la búsqueda local del autor y por la de DenRakEiw, con ganancias declaradas de entre 0,00000 y 0,0046 cm sobre el origen de cada cinta.

## Capacidades

- Control de política en el simulador Tug of War de la Microduck Arena: recibe 61 observaciones y emite 14 acciones por paso.
- Reconocimiento de la pose inicial de un combate de rating y reproducción determinista de la cinta de acciones asociada (lazo abierto).
- Política reactiva para combates de copa mediante la red afinada por RL, sin cintas pregrabadas.
- Fusión declarada de pesos (`base_model_relation: merge`) sobre decenas de modelos base de cuatro autores distintos (alinalabaz, jrubiosainz, rumezhak, DenRakEiw).
- No soporta generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Participación en combates de copa de la Microduck Arena: la red afinada actúa desde el primer paso en escenarios de semilla aleatoria secreta, donde las cintas pregrabadas no pueden dispararse.
- Reproducción de combates de rating: al reconocer la pose inicial, la política reproduce la cinta exacta de cada uno de los cinco inicios de rating, lo que permite replicar resultados de referencia de forma determinista.
- Banco de pruebas de búsqueda iterativa en robótica simulada: sirve como punto de partida reproducible para que otros autores apliquen nuevas rondas de RL o de búsqueda local y midan la mejora en centímetros.
- Ciclo de fusión y evaluación continua (pipeline diario): el modelo se reconstruye cada día a partir de los combates publicados por la comunidad, de modo que puede integrarse en un flujo automatizado de publicación y validación de políticas.
- Estudio de métodos de refuerzo con ajuste conservador de pesos: con movimientos máximos de 0,09 por peso y normalizador congelado, es un caso práctico para analizar cuánta mejora se obtiene con ajustes de baja magnitud sobre una red preentrenada.
- Punto de partida para nuevos derivados: cualquier interesado puede tomar esta política como base para su propia ronda de ajuste fino, tal y como el autor hizo con la de rumezhak.

## Benchmarks y rendimiento

La model card no publica métricas de benchmarks clásicos (MMLU, HumanEval, GSM8K), pero sí una medida específica del entorno: la puntuación de rating en centímetros obtenida en los cinco combates de rating.

| Modelo | Puntuacion de rating (cm) | Notas |
|---|---|---|
| `alinalabaz/microduck-tug-rating-v90` (este modelo) | 169,076117 | Red idéntica a la de `tug-rating-v89` |
| `alinalabaz/microduck-tug-rating-v89` | 169,075131 | Versión anterior del mismo autor |
| `jrubiosainz/microduck-tug-r538 search remix` | 169,076104 | Líder en el momento de construir este modelo |
| `jrubiosainz/microduck-tug-rating-r25-2066e92b` | No disponible | Base de componentes de este merge |

Mejora declarada por la búsqueda local del autor sobre cada cinta de origen: entre 0,00000 y 0,0046 cm. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 0,0 GB y el artefacto es un único archivo ONNX con 61 entradas y 14 salidas, por lo que se espera que quepa en memoria de cualquier dispositivo, aunque no se proporcionan cifras.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible explícitamente; por el tamaño del artefacto (0,0 GB) es compatible con CPU y con cualquier GPU de consumo, aunque el dato no está confirmado en la ficha.
- Opciones de despliegue: runtime de ONNX con la librería `microduck`; el ecosistema habitual de LLM (vLLM, llama.cpp, Ollama, TGI) no aplica a este tipo de política, y no se documentan alternativas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Rating (cm) | Relacion con este modelo | Licencia |
|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v90` | ONNX, política | 169,076117 | Este modelo | No disponible |
| `alinalabaz/microduck-tug-rating-v89` | ONNX, política | 169,075131 | Versión anterior; misma red | No disponible |
| `jrubiosainz/microduck-tug-r538 search remix` | Política Microduck | 169,076104 | Punto de partida de los combates de rating | No disponible |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Política Microduck | No disponible | Origen de la red afinada | No disponible |

No se dispone de datos de parámetros, contexto ni licencia de las alternativas; la comparación se limita, por tanto, a la métrica de rating publicada y a la relación de derivación entre modelos.

## Limitaciones y advertencias

- Solo simulación: la model card advierte de que no es un controlador para un robot real, por lo que no debe desplegarse en hardware físico.
- Licencia no disponible: sin licencia declarada, no puede asumirse permiso para uso comercial o redistribución; conviene contactar con el autor antes de cualquier uso fuera de la arena.
- Dependencia de la arena y de sus revisiones: la red se declara idéntica a la de `tug-rating-v89` y está ligada a la revisión `916771bdb7e9273f943ec581f8b6783e2aa2d125` del modelo de rumezhak; cambios en el entorno de simulación invalidarían las cintas y el comportamiento.
- Ausencia de documentación de arquitectura: la model card no detalla el tipo de capas, el número de parámetros ni el proceso de cuantización, lo que dificulta auditar la política.
- Resultados frágiles y de vida corta: la mejora respecto a la versión anterior es de 0,000986 cm y frente al líder del momento de 0,000013 cm, dentro del rango de las ganancias declaradas por búsqueda local (hasta 0,0046 cm), por lo que la ventaja puede revertirse en cualquier actualización.
- Cero descargas y cero me gusta en el momento de la consulta: no hay evidencia pública de uso ni de validación independiente.
- Sesgos y alucinación: no aplican en el sentido habitual de un modelo de lenguaje, pero sí existe riesgo de sobreajuste a los cinco inicios de rating y al campo de la copa contra el que se afinó.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v90
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base citado en la model card: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Repositorio de referencia de jrubiosainz: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2
- Repositorio de referencia de DenRakEiw: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
