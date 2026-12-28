# alinalabaz/microduck-tug-rating-v89

## Resumen

`microduck-tug-rating-v89` es una política de control para robótica simulada publicada por el usuario `alinalabaz`, diseñada específicamente como participante en la competición Tug of War de la [Microduck Arena](https://huggingface.co/spaces/pollen-robotics/microduck-arena) de Pollen Robotics. No es un modelo de lenguaje ni un controlador para un robot real: es un artefacto de simulación que empaqueta en un único fichero ONNX una política de 61 observaciones de entrada y 14 acciones de salida.

Su relevancia radica en ser un ejemplo extremo de la práctica de "merge" y ajuste fino iterativo entre competiciones: la política combina cinco "tapes" (secuencias de acciones en lazo abierto) para los bouts de rating y una red neuronal fine-tuned por refuerzo para el resto de bouts, incluyendo los de copa, donde el estado inicial es una semilla secreta. La ficha técnica pública es escasa y el repo tiene 0,0 GB de tamaño declarado, sin licencia ni idiomas especificados.

El modelo aparece como un remix de la versión `tug-rating-v88`, con la que comparte la red subyacente (idéntica, según la model card) y difiere solo en los datos de los bouts de rating de las semillas 4 y 5, que parten del remix de búsqueda `tug-r537` de `jrubiosainz`. La puntuación de rating declarada es de 169,075131 cm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (fichero único ONNX; model card describe red de 4 capas con normalizador de observaciones) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (política de control, no secuencia) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | ONNX |

Metadatos adicionales: pipeline declarado `robotics`, librería `microduck`, 0 descargas, 0 likes, creado y actualizado el 2026-12-27. Repo de 0,0 GB, lo que sugiere que los pesos no están efectivamente subidos o son de tamaño despreciable.

## Arquitectura y entrenamiento

La model card describe un único fichero ONNX con 61 observaciones de entrada y 14 acciones de salida. La política tiene dos modos de operación diferenciados: para los cinco bouts de rating, reconoce el inicio a partir de los ángulos articulares de la pose de partida y reproduce un tape en lazo abierto indexado por la acción del paso anterior; para el resto de bouts (incluidos los de copa, donde el estado inicial es una semilla aleatoria secreta), actúa la red neuronal desde el primer paso.

La red subyacente es la de `tug-rating-v88`, y su forma coincide con la de `rumezhak/microduck-tug-cup7-tug14-search-own` en la revisión `916771bdb7e9273f943ec581f8b6783e2aa2d125`. Según la model card, el autor realizó siete ejecuciones de ajuste fino consecutivas por refuerzo contra el campo de la copa, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own` (que a su vez es `DenRakEiw/microduck-songkran-duck-tug14` con la última capa retocada por `rumezhak`). Esta versión `v89` es la séptima de esas ejecuciones; el ajuste modificó las cuatro capas (ningún peso en más de 0,09) sin tocar el normalizador de observaciones. Los cinco bouts de rating parten de bouts publicados por `jrubiosainz` y han sido mejorados alternativamente por búsqueda local del autor y de `DenRakEiw`, con ganancias de 0,00000 a 0,1175 cm sobre la fuente.

No se documenta número de tokens, composición de dataset, RLHF ni DPO, al tratarse de un modelo de control por refuerzo sin datos textuales.

## Capacidades

- Control robótico en simulación para la tarea Tug of War de la Microduck Arena, con observaciones de 61 dimensiones y acciones de 14 dimensiones.
- Reproducción de tapes de acciones en lazo abierto para los cinco bouts de rating identificados por pose de partida.
- Política neuronal en lazo cerrado para bouts de copa con semilla secreta.
- Reconocimiento de inicio de bout a partir de los ángulos articulares de la pose.
- Integración con la librería `microduck` y el ecosistema de la Microduck Arena.
- No incluye generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes, capacidades multilingües ni modo de razonamiento.

## Casos de uso

- Competición en Microduck Arena Tug of War: el modelo está diseñado específicamente para ser desplegado como competidor en bouts de rating y de copa, donde su red de 4 capas actúa desde el primer paso y la política de tapes solo interviene cuando se detecta la pose inicial correspondiente.
- Benchmarking de políticas de control por refuerzo: sirve como referencia cuantificada (rating de 169,075131 cm) frente a la que medir nuevas políticas de control generadas por búsqueda local o ajuste fino por refuerzo.
- Investigación en merging de políticas y modelos: el patrón de combinar tapes en lazo abierto con una red en lazo cerrado y encadenar ejecuciones de ajuste por refuerzo entre usuarios (alinalabaz, DenRakEiw, jrubiosainz, rumezhak) es un caso de estudio de entrenamiento colaborativo iterativo en competiciones de simulación.
- Análisis de robustez de políticas de control: al ejecutarse en bouts con semilla secreta en la copa, permite estudiar la generalización de la política a condiciones iniciales no vistas durante el ajuste.
- Docencia y divulgación en robótica simulada: el fichero ONNX único con interfaz bien definida (61 observaciones, 14 acciones) y la documentación de la model card sobre qué parte proviene de quién lo convierten en un ejemplo didáctico de trazabilidad de artefactos de aprendizaje por refuerzo.
- Evaluación de pipelines de conversión ONNX: el artefacto permite validar flujos de exportación, carga y ejecución de políticas de control en ONNX dentro de entornos de simulación, con la ventaja de que las dimensiones de entrada y salida son explícitas y fijas.
- Auditoría de procedencia de modelos (model provenance): las tablas de la model card documentan la cadena de derivación de cada tape y de la red base, lo que permite auditar qué contribución (búsqueda local, ajuste fino, retoque de capas) proviene de cada autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica disponible es la puntuación de rating declarada en la model card, que se ofrece como referencia del propio autor:

| Metrica | Valor | Contexto |
|---|---|---|
| Rating tug-rating-v89 | 169,075131 cm | Bouts de rating del 2026-12-27 (semillas 4 y 5 desde `jrubiosainz/tug-r537 search remix`) |
| Rating tug-rating-v88 | 169,075067 cm | Versión comparada por el autor |
| Rating tug-r537 search remix | 169,075129 cm | Líder declarado en el momento de construir esta versión |
| Ganancia de búsqueda local | 0,00000 a 0,1175 cm | Rango sobre las fuentes de cada bout |
| Modificación máxima de pesos | 0,09 | Siete ejecuciones de ajuste fino contra el campo de la copa |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamaño del parámetro no está documentado y el repo declara 0,0 GB).
- GPU recomendadas: no disponibles; el tamaño reducido de la red (4 capas) sugiere que no requiere GPU dedicada, pero no hay datos confirmatorios.
- Compatibilidad con GPU de consumo: no disponible (probablemente CPU suficiente, sin dato explícito).
- Opciones de despliegue: inferencia directa del fichero ONNX mediante ONNX Runtime; integración con la librería `microduck`; consumo a través de la Microduck Arena. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo de control por refuerzo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v89` | No disponible | No aplica | Rating 169,075131 cm | No disponible | HF, 0 descargas |
| `alinalabaz/microduck-tug-rating-v88` | No disponible | No aplica | Rating 169,075067 cm | No disponible | HF |
| `jrubiosainz/microduck-tug-r537-f066b5f1` (search remix lider al construir v89) | No disponible | No aplica | Rating 169,075129 cm | No disponible | HF |
| `rumezhak/microduck-tug-cup7-tug14-search-own` (red base de la política) | No disponible | No aplica | No disponible | No disponible | HF |
| `DenRakEiw/microduck-songkran-duck-tug14` (origen del ajuste) | No disponible | No aplica | No disponible | No disponible | HF |

No se dispone de datos de parámetros, licencia ni benchmarks públicos de los modelos comparables. La diferencia de rendimiento entre las tres primeras filas es mínima (en el orden de 0,0001 cm), lo que sugiere que las versiones son refinamientos incrementales sobre la misma política base.

## Limitaciones y advertencias

- Solamente simulación: la model card advierte explícitamente "Simulation only" y que "Not a controller for a real robot". No debe desplegarse en robots físicos.
- No es un modelo de lenguaje: no genera texto, no razona, no ejecuta código ni soporta tool calling. Cualquier uso fuera de la Microduck Arena es inapropiado.
- Licencia no disponible: no se especifica licencia en los metadatos ni en la model card, lo que impide conocer las condiciones de uso comercial, redistribución o modificación.
- Tamaño del repo de 0,0 GB: no se puede confirmar que los pesos del fichero ONNX estén realmente presentes o completos en el repositorio; antes de usarlo es necesario verificar la descarga.
- Trazabilidad parcial: aunque la model card documenta qué parte proviene de qué autor, la fuente de los bouts de rating 2, 3, 4 y 5 está truncada en la información disponible; las fuentes citadas en el aviso se limitan al seed 1.
- Dependencia del ecosistema: el artefacto está diseñado para el pipeline `microduck` y la Microduck Arena; fuera de ese entorno no hay documentación sobre el formato exacto de observaciones y acciones.
- Riesgo de sobreajuste al campo de la copa: el ajuste fino se realizó en siete ejecuciones contra el campo de la copa, por lo que el rendimiento fuera de ese ecosistema competitivo no está caracterizado.
- Sesgos conocidos: no disponible (no es aplicable el análisis de sesgos de modelos de lenguaje).
- Diferencia de rendimiento mínima con versiones anteriores: la mejora sobre `v88` y sobre el líder `r537` es del orden de décimas de micra (0,000064 cm y 0,000002 cm respectivamente), dentro del ruido experimental y por debajo de la ganancia de búsqueda local declarada por el propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v89
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Red base de la política: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own (revisión `916771bdb7e9273f943ec581f8b6783e2aa2d125`)
- Origen del ajuste fino: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Remix de búsqueda líder citado: https://huggingface.co/jrubiosainz/microduck-tug-r537-f066b5f1
- Paper, blog o repo adicional: no disponible en la información proporcionada.
