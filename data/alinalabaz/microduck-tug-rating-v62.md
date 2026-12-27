# alinalabaz/microduck-tug-rating-v62

## Resumen

`microduck-tug-rating-v62` es una política de control para robótica simulada publicada por el usuario `alinalabaz` en Hugging Face, pensada para competir en la modalidad Tug of War de la Microduck Arena, un entorno de simulación gestionado por Pollen Robotics. No es un modelo de lenguaje ni un controlador utilizable en un robot real: la propia model card lo califica como "simulation only" y advierte de que no debe emplearse como controlador físico.

Técnicamente es un único fichero ONNX que mapea 61 observaciones de entrada a 14 acciones de salida. Su comportamiento combina dos mecanismos: para los cinco bouts de rating reconocidos (identificados por los ángulos articulares de la pose inicial) reproduce cintas de acción en lazo abierto, y para el resto de bouts aplica una red neuronal afinada. La red subyacente es idéntica, acción por acción, a la de la versión anterior `tug-rating-v61` del mismo autor.

La relevancia es acotada pero concreta: la política obtiene una puntuación de rating de 169,010004 cm, por encima de la versión previa del autor (169,009932 cm) y de `tug-r240 search remix` de `jrubiosainz` (169,009987 cm), que era líder en el momento de la construcción. Los identificadores de seeds y las cifras de centímetros corresponden a la unidad de evaluación del propio entorno de la Arena.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal small de 4 capas exportada a ONNX (61 observaciones de entrada, 14 acciones de salida) |
| Parametros totales | No disponible (el tamaño del repositorio es de 0,0 GB) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (política de control; el sentido "histórico" se limita a la acción dada en el paso anterior) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La política se apoya en un resolvedor de dos vías. La primera vía, activa solo en los cinco bouts de rating del juego Tug of War, compara la pose inicial (ángulos articulares) con las poses de inicio conocidas y reproduce la cinta de acciones correspondiente, encadenando los pasos mediante la acción emitida en el step previo. La segunda vía, aplicada a cualquier otro bout (incluidos todos los de copa), ejecuta la red neuronal desde el primer paso. Una de las particularidades del formato es que los bouts de copa se inicializan con una semilla aleatoria secreta, de modo que ninguna cinta de rating llegará a dispararse en competición de copa.

La red procede de `rumezhak/microduck-tug-cup7-tug14-search-own` (revisión `916771bdb7e9273f943ec581f8b6783e2aa2d125`), que a su vez deriva de `DenRakEiw/microduck-songkran-duck-tug14` con la última capa reajustada. Sobre esa base, el autor ha ejecutado siete rondas consecutivas de ajuste por refuerzo (RL) contra el campo de copa, de las que esta publicación es la séptima; las versiones `tug-rating-v7` a `tug-rating-v19` corresponden a la primera. El ajuste movió las cuatro capas sin que ningún peso variase más de 0,09, y el normalizador de observaciones quedó intacto. Los bouts de rating provienen de publicaciones de `jrubiosainz` (r240 de fecha 2026-12-27T09:20:12Z, r134 del 2026-12-27T03:16:29Z y r190) a las que el autor añadió su propia búsqueda local, con ganancias de entre 0,00000 y 0,00008 cm según seed.

## Capacidades

- Generación de acciones motrices en el simulador Microduck Arena, no generación de texto.
- Inferencia en formato ONNX (export único), sin dependencias de frameworks de pesos propietarios.
- Detección de bouts de rating por pose inicial y reproducción exacta de cintas en lazo abierto.
- Ejecución de política neuronal en bouts de copa con semilla aleatoria, sin disparar cintas.
- Integración con la librería `microduck` y despliegue como entrada de la Microduck Arena (`pollen-robotics/microduck-arena`).
- Puntuación de rating verificable en los cinco bouts: 169,010004 cm en la refresh del 2026-12-27.
- No soporta tool calling, function calling, razonamiento multi-paso, visión, audio ni capacidades multilingües.

## Casos de uso

- Competición en Microduck Arena (Tug of War): la política está construida específicamente para esta modalidad y el pipeline declarado es `robotics`; el uso canónico es inscribirse en la Tug of War y dejar que la política ejecute los bouts de rating (cinta fija en seeds 1-5) y los de copa (red afinada).
- Investigación en RL aplicado a política de control: el historial de siete rondas de ajuste por refuerzo sobre una base de 4 capas permite reproducir y extender la cadena de entrenamiento, comparando versiones `tug-rating-v7` a `v19` con la actual `v62`.
- Benchmark de políticas de control en simulación: sirve como punto de referencia frente a las cintas publicadas por `jrubiosainz` (`tug-r240`, `tug-r134`, `tug-r190`) y frente a la propia versión `v61` del autor, con diffs cuantificados en cm (0,000072 cm de mejora sobre `v61`, 0,000017 cm sobre `tug-r240 search remix`).
- Integración en pipelines de evaluación de la librería `microduck`: al ser un único ONNX de 61→14, se puede cargar en un runner propio de la Arena para correr seeds 1 a 5 de forma determinista y verificar la reproducción de las cintas.
- Evaluación de robustez de controladores neuronales: comparar el comportamiento en bouts de copa (red actuando desde el primer paso) frente a bouts de rating (cinta en lazo abierto) permite estudiar cuánta ventaja aporta el ajuste por refuerzo sobre la base de `rumezhak`.
- Reproducción de la cadena de búsqueda: el desglose por seed y la tabla "What is whose" permiten reconstruir qué bout proviene de qué publicación intermedia (`r240@f8ea62f7`, `r134@7791fff0`, `r190@77664dc7`), útil para auditar ganancias de búsqueda local paso a paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es la puntuación de rating del propio entorno Tug of War (en cm):

| Versión | Rating |
|---|---|
| `microduck-tug-rating-v62` (esta) | 169,010004 cm |
| `microduck-tug-rating-v61` (misma red) | 169,009932 cm |
| `jrubiosainz/microduck-tug-r240 search remix` (líder al construir) | 169,009987 cm |

No hay datos de MMLU, HumanEval, GSM8K ni benchmarks estándar de NLP: el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,0 GB, lo que sugiere un artefacto de tamaño muy reducido, pero no hay cifra de parámetros ni de VRAM declarada.
- GPU recomendadas: no disponible.
- Cabida en GPU de consumo: no disponible; no hay dato explícito de requisitos mínimos.
- Opciones de despliegue: inclusión en la Microduck Arena (`pollen-robotics/microduck-arena`), carga mediante la librería `microduck`; el artefacto está en formato ONNX, por lo que sería desplegable con runtimes de ONNX si se dispone de un runner compatible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento (rating) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v62` | Política ONNX 61→14 | No aplica | 169,010004 cm | No disponible | Hugging Face (esta ficha) |
| `alinalabaz/microduck-tug-rating-v61` | Política ONNX (red idéntica) | No aplica | 169,009932 cm | No disponible | Hugging Face |
| `jrubiosainz/microduck-tug-r240-2748a5ec` | Política ONNX | No aplica | 169,009987 cm (search remix) | No disponible | Hugging Face |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Política base de `v62` | No aplica | No disponible en esta ficha | No disponible | Hugging Face |

Las alternativas son todas políticas del mismo entorno de simulación; no hay comparativa frente a controladores de robótica reales ni frente a otros formatos.

## Limitaciones y advertencias

- **No usar en robot real**: la model card advierte explícitamente de que es "simulation only" y "not a controller for a real robot".
- **Licencia no disponible**: no consta el tipo de licencia en los metadatos; no se debe asumir uso comercial libre sin consultar el repositorio.
- **Compatibilidad estricta con el entorno**: las observaciones (61) y acciones (14) están atadas al formato de Microduck Arena; fuera de ese entorno el ONNX no es utilizable.
- **Cintas en lazo abierto**: los cinco bouts de rating dependen de poses iniciales exactas; cualquier cambio de pose, semilla o configuración de simulación invalida la detección y desplaza la ejecución a la red neuronal, con resultados distintos.
- **Ganancias marginales en rating**: la mejora frente a `v61` (0,000072 cm) y frente a `tug-r240 search remix` (0,000017 cm) es inferior a la décima de milímetro, lo que deja poco margen de reproducibilidad experimental entre ejecuciones.
- **Sin sesgos lingüísticos ni alucinación aplicables**: no es un modelo generativo de texto.
- **Documentación parcial**: no hay tabla de parámetros, ni datos de cuantización, ni benchmarks adicionales más allá del rating de la Arena.

## Enlaces

- Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v62
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Base directa de la red: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own (revisión `916771bdb7e9273f943ec581f8b6783e2aa2d125`)
- Base de `rumezhak`: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Fuente de las cintas de rating: https://huggingface.co/jrubiosainz/microduck-tug-r240-2748a5ec (revisión `f8ea62f7`); https://huggingface.co/jrubiosainz/microduck-tug-r134-d7d8e28d (revisión `7791fff0`); `jrubiosainz/microduck-tug-r190-3c0703fc` (revisión `77664dc7`)
