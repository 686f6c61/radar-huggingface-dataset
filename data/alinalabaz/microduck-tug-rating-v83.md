# alinalabaz/microduck-tug-rating-v83

## Resumen

`microduck-tug-rating-v83` es una política de control para robótica desarrollada por el usuario alinalabaz, publicada como un único archivo ONNX que mapea 61 observaciones a 14 acciones. No es un modelo de lenguaje: se trata de una política entrenada específicamente para el entorno de simulación de Tug of War de la Microduck Arena, impulsada por el ecosistema de robots microduck de Pollen Robotics. El autor indica explícitamente que es "solo para simulación" y que no debe emplearse como controlador de un robot real.

Técnicamente combina dos componentes: un conjunto de cinco cintas de acciones en bucle abierto ("rating bouts") que la política reproduce cuando reconoce una pose inicial de rating a partir de los ángulos de las articulaciones, y una red neuronal afinada mediante aprendizaje por refuerzo que actúa desde el primer paso en el resto de combates (incluidos todos los de copa, que parten de una semilla aleatoria secreta). La red subyacente es idéntica a la de `tug-rating-v82` y deriva de siete rondas consecutivas de fine-tuning en las que partió de `rumezhak/microduck-tug-cup7-tug14-search-own`.

Su relevancia es acotada: es una entrada más del benchmark lúdico Microduck Arena, con una valoración declarada de 169,046786 cm, y sirve como caso ilustrativo de políticas ligeras exportadas a ONNX y de entrenamiento por RL sobre políticas preexistentes de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de cuatro capas exportada a ONNX (61 observaciones de entrada, 14 acciones de salida), complementada con cinco cintas de acciones en bucle abierto |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo secuencial de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | ONNX (un único archivo) |

## Arquitectura y entrenamiento

El modelo es una política de control muy compacta de cuatro capas. La entrada son 61 observaciones del entorno Microduck y la salida son 14 acciones. Sobre esa red se superpone una lógica de reconocimiento de arranques de rating: cuando la política detecta, por los ángulos articulares de la pose inicial, que un combate de rating ha comenzado, deja de actuar con la red y reproduce una cinta de acciones en bucle abierto, indexada por la acción que emitió en el paso anterior. En el resto de combates (todos los de copa) actúa la red desde el primer paso.

El entrenamiento de la red subyacente consistió en siete ejecuciones sucesivas de afinado por aprendizaje por refuerzo contra el campo de copa, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own` en la revisión `916771bdb7e9273f943ec581f8b6783e2aa2d125`. Esa política de partida es a su vez `DenRakEiw/microduck-songkran-duck-tug14` con la capa final reajustada por rumezhak. El fine-tuning modificó las cuatro capas ligeramente (ningún peso en más de 0,09) y dejó intacto el normalizador de observaciones. En paralelo, las cinco cintas de rating provienen de combates publicados por jrubiosainz (empezando por `microduck-tug-r438-fc09f18f@eb2689c9`) y fueron refinadas por búsqueda local del propio autor y de DenRakEiw, con ganancias declaradas de entre 0,00000 y 0,0001 cm.

## Capacidades

- Control de política para el entorno de simulación Tug of War de la Microduck Arena (pipeline `robotics`).
- Reconocimiento de poses iniciales de rating a partir de los ángulos articulares y reproducción de cintas de acciones en bucle abierto.
- Actuación reactiva mediante red neuronal en combates de copa a partir de semillas aleatorias secretas.
- Entrada de 61 observaciones y salida de 14 acciones continuas.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling, soporte de agentes ni capacidades multilingües.

## Casos de uso

- Participación en la Microduck Arena Tug of War: el modelo es una entrada directa del benchmark y se evalúa ejecutando combates de rating y de copa contra el resto de políticas participantes.
- Investigación sobre aprendizaje por refuerzo aplicado a políticas de control ligeras: sirve como ejemplo reproducible de siete rondas de fine-tuning RL sobre una política de terceros con modificación acotada de pesos.
- Estudio de exportación a ONNX de políticas de robótica: el repositorio demuestra un empaquetado de un solo archivo con entradas y salidas fijas, apto para integrarse en entornos de inferencia mínimos.
- Análisis de estrategias híbridas cinta más red: ilustra cómo combinar reproducción en bucle abierto para escenarios conocidos con una red reactiva para escenarios aleatorizados.
- Evaluación comparativa de políticas derivadas de la misma cadena genealógica (`songkran-duck-tug14`, `cup7-tug14-search-own`), útil para medir el efecto de ajustes incrementales en la puntuación final.
- Educación y divulgación sobre benchmarks de robótica simulada: el caso permite explicar el concepto de rating, remix y linaje de modelos dentro de la Microduck Arena.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Rating declarado (combates de rating, semilla 3) | 169,046786 cm |
| Referencia: `tug-rating-v82` original | 169,046599 cm |
| Referencia: `jrubiosainz/microduck-tug-r442 search remix` | 169,046775 cm |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K ni equivalentes) en la información disponible.

## Requisitos de hardware

- No disponible la VRAM estimada en la información proporcionada; el repositorio ocupa 0,0 GB y está compuesto por un único archivo ONNX, lo que sugiere un consumo muy reducido, pero no se confirma con datos.
- No disponible la lista de GPU recomendadas (A100, H100, RTX 4090 ni otras).
- Su reducido tamaño sugiere que cabría en GPU de consumo, pero la información disponible no lo confirma.
- Opciones de despliegue: ejecución mediante ONNX Runtime; el resto de runtimes (vLLM, llama.cpp, Ollama, TGI) no son aplicables a una política de control de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (rating) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v83` | no disponible | no aplica | 169,046786 cm | no disponible | Hugging Face |
| `jrubiosainz/microduck-tug-r442` (search remix) | no disponible | no aplica | 169,046775 cm | no disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v82` | no disponible | no aplica | 169,046599 cm | no disponible | Hugging Face |
| `jrubiosainz/microduck-tug-r438-fc09f18f` | no disponible | no aplica | 169,07326 cm (semilla 1 recogida) | no disponible | Hugging Face |

No disponible la comparación con modelos de la misma categoría (políticas de control para robótica) fuera del linaje Microduck.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no aplica a una política de control, pero la fiabilidad está limitada a la distribución de observaciones del simulador Microduck Arena.
- Limitación de contexto o idioma: no aplica; la política solo opera sobre 61 observaciones de estado y 14 acciones.
- Restricción de licencia: la licencia no disponible impide confirmar condiciones de uso comercial; conviene consultar al autor antes de cualquier empleo fuera de simulación.
- Caveat de producción: el propio autor advierte que el modelo es "solo para simulación" y que "no es un controlador para un robot real".
- Las cintas de acciones en bucle abierto solo se activan en los cinco combates de rating; en combates de copa con semilla secreta nunca actúan y la política depende íntegramente de la red.
- Las ganancias declaradas sobre las cintas base son mínimas (0,00000 a 0,0001 cm), lo que limita el margen frente a las políticas de referencia.
- El repositorio tiene 0 descargas y 0 me gusta, y fue creado y actualizado el 2026-12-27, por lo que no existe validación independiente.

## Enlaces

- https://huggingface.co/alinalabaz/microduck-tug-rating-v83
- https://huggingface.co/spaces/pollen-robotics/microduck-arena
- https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- https://huggingface.co/jrubiosainz/microduck-tug-r438-fc09f18f
- https://huggingface.co/jrubiosainz/microduck-tug-r442-8407f097
