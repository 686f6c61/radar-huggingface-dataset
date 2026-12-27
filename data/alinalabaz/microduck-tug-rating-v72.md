# alinalabaz/microduck-tug-rating-v72

## Resumen

`alinalabaz/microduck-tug-rating-v72` es una entrada de solo simulación para la prueba de Tug of War de Microduck Arena, distribuida como un único archivo ONNX con librería `microduck`. No es un modelo de lenguaje ni un controlador para robot real, pese a declarar el pipeline `robotics`: es una política de competición que consume 61 observaciones y produce 14 acciones en el simulador.

La entrada es un remix publicado el 27 de diciembre de 2026 y combina dos comportamientos: cinco cintas de acción en lazo abierto para las cinco rondas de rating y una red neuronal afinada mediante aprendizaje por refuerzo para cualquier otro combate, incluidos todos los de copa. Esa red es una continuación de `rumezhak/microduck-tug-cup7-tug14-search-own` (revisión `916771bdb7e9273f943ec581f8b6783e2aa2d125`) tras siete ejecuciones consecutivas de ajuste, mientras que las cintas proceden de entradas anteriores de `jrubiosainz`.

Su relevancia es acotada: sirve para evaluar políticas de Tug of War dentro del ecosistema Microduck y documenta un flujo de trabajo de hibridación entre cintas grabadas y políticas RL. El repositorio ocupa 0,0 GB y no registra descargas ni likes en la información disponible.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible. Red neuronal de cuatro capas según la descripción de las afinaciones; las cinco rondas de rating usan cintas de acción en lazo abierto |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no se describe como MoE) |
| Longitud de contexto | No aplica. Entrada de 61 observaciones y salida de 14 acciones por paso |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (no es un modelo de texto) |
| Licencia | No disponible |
| Formato de pesos | ONNX, un único archivo (`library_name: microduck`) |

## Arquitectura y entrenamiento

El archivo ONNX contiene una red de 61 entradas y 14 salidas. Su punto de partida es `rumezhak/microduck-tug-cup7-tug14-search-own`, que a su vez es `DenRakEiw/microduck-songkran-duck-tug14` con la última capa reajustada por `rumezhak`. Sobre esa base se realizaron siete ejecuciones consecutivas de ajuste por refuerzo contra el campo de la copa; esta entrada corresponde a la séptima. Las afinaciones modificaron las cuatro capas de forma leve (ningún peso cambió más de 0,09) y dejaron intacta la normalización de observaciones. No se indica el número de tokens ni el volumen de datos de entrenamiento, porque el entrenamiento es interactivo en el simulador.

La política funciona en dos modos. Para las cinco rondas de rating, reconoce el inicio a partir de los ángulos articulares de la pose inicial y reproduce la cinta correspondiente, indexada por la acción emitida un paso antes. Para el resto de combates, y siempre en la copa, actúa directamente con la red ajustada desde el primer paso. Las cintas provienen de `jrubiosainz/microduck-tug-r352-d9859e93@22ff8cc8` (semillas 1 y 3) y de `jrubiosainz/microduck-tug-r354-749ce945@f7266dc2` (semilla 2), con ganancia declarada de la búsqueda local de 0,00000 cm en cada caso. La puntuación de rating indicada es 169,011558 cm, frente a 169,011482 cm de `tug-rating-v71` y 169,011557 cm de `jrubiosainz/microduck-tug-r354 search remix`.

## Capacidades

- Reproducción de cintas de acción en lazo abierto para cinco poses de inicio de rating, con selección por ángulos articulares y por la acción anterior.
- Control continuo en combates de copa mediante la red ajustada, activa desde el primer paso y sin uso de cintas.
- Identificación de inicio de ronda a partir de la pose inicial y sincronización con la secuencia de acciones.
- Ejecución de un máximo de 14 acciones discretas y consumo de 61 observaciones por paso.
- Competición en el simulador Microduck Arena (Tug of War); no hay capacidades de texto, visión, audio, lenguaje natural, tool calling ni agentes.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Evaluación comparativa de políticas en Microduck Arena: publicar la entrada como participante de rating y comparar su puntuación de 169,011558 cm con las de otros agentes.
- Combates de copa contra un campo de rivales con semillas aleatorias: al no dispararse ninguna cinta, el comportamiento depende íntegramente de la red ajustada, lo que permite medir su generalización.
- Línea base para experimentos de fusión de políticas: la entrada sirve como referencia cuando se quiere comprobar si un ajuste posterior sobre cintas grabadas aporta mejora.
- Estudio de ajuste por refuerzo en simulación robótica: documenta un caso concreto de siete ejecuciones consecutivas de RL con cambios acotados (menos de 0,09 por peso) y normalización sin tocar.
- Análisis de híbridos cinta-red: permite medir el impacto de sustituir la red por cintas en un subconjunto fijo de rondas y mantener la red en el resto.
- Pruebas de reproducción de experimentos: las revisiones y los identificadores de ejecución citados en la model card permiten verificar la procedencia de cada cinta.
- Integración en pipelines de evaluación del proyecto `microduck` usando la librería homónima y el archivo ONNX como entrada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos cuantitativos son las puntuaciones de rating en centímetros:

| Entrada | Puntuación de rating |
|---|---|
| `alinalabaz/microduck-tug-rating-v72` | 169,011558 cm |
| `jrubiosainz/microduck-tug-r354 search remix` | 169,011557 cm |
| `alinalabaz/microduck-tug-rating-v71` | 169,011482 cm |

| Ronda de rating | Semilla | Puntuación | Origen de la cinta | Ganancia de búsqueda local |
|---|---|---|---|---|
| 1 | 1 | 169,07264 cm | `jrubiosainz/microduck-tug-r352-d9859e93@22ff8cc8` | +0,00000 cm |
| 2 | 2 | 169,13319 cm | `jrubiosainz/microduck-tug-r354-749ce945@f7266dc2` | +0,00000 cm |
| 3 | 3 | 168,82390 cm | `jrubiosainz/microduck-tug-r352-d9859e93@22ff8cc8` | +0,00000 cm |
| 4-5 | No disponible | No disponible | No disponible (la model card queda truncada) | No disponible |

## Requisitos de hardware

- Al tratarse de un archivo ONNX de 61 entradas y 14 salidas, la inferencia es de coste muy bajo; no se informa de VRAM requiere.
- Funciona en CPU sin GPU dedicada; no se especifican GPU recomendadas ni compatibilidad con aceleradores concretos.
- Cabe en cualquier GPU de consumo, aunque no hay datos de VRAM estimada para confirmarlo.
- Despliegue mediante la librería `microduck` dentro del entorno del simulador Microduck Arena; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- No hay latencia ni throughput medidos en la información disponible.
- El ADN de los enlaces base incluye entradas con etiqueta `rocm`, lo que apunta a experimentos previos en ese ecosistema, sin que se detallen requisitos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v72` | No disponible | No aplica (61 observaciones) | Rating 169,011558 cm | No disponible | Hugging Face, repo de 0,0 GB, 0 descargas, 0 likes |
| `alinalabaz/microduck-tug-rating-v71` | No disponible | No aplica | Rating 169,011482 cm | No disponible | Hugging Face |
| `jrubiosainz/microduck-tug-r354 search remix` | No disponible | No aplica | Rating 169,011557 cm | No disponible | Hugging Face |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | No disponible | No aplica | No disponible | No disponible | Hugging Face, revisión `916771bd` |

No se dispone de datos de parámetros ni de licencia de ninguna de las entradas comparadas; la comparación se limita a puntuación de rating y trazabilidad de origen.

## Limitaciones y advertencias

- Solo simulación: la propia model card advierte de que no es un controlador para un robot real y que está destinada exclusivamente a Microduck Arena.
- Comportamiento dependiente del modo: en las rondas de rating reconoce poses y reproduce cintas, por lo que su rendimiento ahí no refleja la calidad de la red; en copa, con semilla secreta, nunca se activan cintas.
- Ganancia nula de búsqueda local en las cintas documentadas (+0,00000 cm), de modo que su mejora frente a las fuentes es marginal y proviene de la red, no de las cintas.
- Información incompleta: la model card se corta en la tercera ronda de rating; faltan las rondas 4 y 5, la licencia, los idiomas y las métricas de inferencia.
- Dependencia de revisiones concretas de modelos de terceros (`916771bdb7e9273f943ec581f8b6783e2aa2d125`, `22ff8cc8`, `f7266dc2`); si esos artefactos cambian o desaparecen, la reproducibilidad queda comprometida.
- Sin datos de licencia no puede asumirse autorización para uso comercial ni redistribución.
- Sesgos, riesgo de alucinación y limitaciones de idioma no son aplicables, pero la falta de documentación sobre normalización y entrenamiento limita la auditoría técnica.
- Repositorio vacío en tamaño (0,0 GB) y sin descargas ni likes: el artefacto no está validado por terceros en el momento consultado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v72
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo de partida: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Entradas base enlazadas en la model card: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2, https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd, https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own, https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Fuentes de cintas citadas: https://huggingface.co/jrubiosainz/microduck-tug-r352-d9859e93, https://huggingface.co/jrubiosainz/microduck-tug-r354-749ce945
- No constan papers, blogs ni repositorios adicionales en la información disponible.
