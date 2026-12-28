# alinalabaz/microduck-tug-rating-v157

## Resumen

`alinalabaz/microduck-tug-rating-v157` es una política de control para robótica publicada por el usuario alinalabaz en Hugging Face, etiquetada dentro del ecosistema Microduck y destinada exclusivamente a competiciones de simulación: concretamente, es una entrada para la prueba de Tug of War de la Microduck Arena (Space de pollen-robotics). No es un modelo de lenguaje ni un controlador válido para robots reales, tal y como advierte de forma explícita la model card.

El modelo es un remix de un conjunto muy amplio de políticas predecesoras de la misma familia (más de cien entradas `base_model` con relación `merge`, procedentes de autores como jrubiosainz, DenRakEiw y rumezhak). La ficha indica que la red subyacente es idéntica a la de `tug-rating-v156` (respuesta por respuesta) y que solo cambian las "cintas de rating" empleadas en la evaluación: la entrada reporta una puntuación de 169,720690 cm en la prueba, frente a 169,720277 cm de su versión anterior y 169,720314 cm de la entrada líder en el momento de su construcción.

Su relevancia es acotada pero ilustrativa: muestra un flujo de trabajo de búsqueda local y remezcla iterativa sobre políticas de control entrenadas por refuerzo para una tarea concreta, con diferencias de rendimiento en el orden de milésimas de centímetro, y con un formato de publicación orientado a ONNX y a la librería `microduck`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de control para la tarea Tug of War de Microduck Arena; no se detalla la topología de red) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se describe como MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (el repositorio se etiqueta con ONNX) |
| Idiomas soportados | no disponibles (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | no disponible explícitamente; el empaquetado declarado es ONNX y la librería es `microduck` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de la red: no se indican capas, número de parámetros, función de activación ni dimensiones de entrada y salida. Lo que sí se documenta es el proceso de construcción. La política es un remix con relación `merge` sobre una cadena larga de políticas microduck, y su parte propia consiste en cinco "bouts" de rating que parten de bouts publicados por jrubiosainz y que han sido mejorados sucesivamente por búsqueda local del propio autor y de DenRakEiw, cada uno arrancando de las cintas publicadas por el otro. El documento cifra la ganancia de la búsqueda local en un rango de 0,00000 a 0,0021 cm.

En cuanto al entrenamiento, la ficha menciona que la red se ajustó por aprendizaje por refuerzo contra el campo de la copa en siete ejecuciones consecutivas, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own`, que a su vez es `DenRakEiw/microduck-songkran-duck-tug14` con la última capa reajustada por rumezhak. No se aportan datos sobre número de episodios, función de recompensa, hiperparámetros, algoritmos de RL ni composición de los datos de simulación. Tampoco se documenta ningún método de alineación tipo RLHF o DPO, que no resultaría aplicable a este tipo de política.

## Capacidades

- Control de una política para la prueba de Tug of War dentro de la Microduck Arena, en entorno de simulación.
- Participación en "bouts" de la Arena frente a otras políticas de la misma familia.
- Ejecución como entrada de competición (entry) con empaquetado ONNX y librería `microduck`.
- Reutilización directa del comportamiento de `tug-rating-v156` en un bout de copa, según declara el autor.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio ni capacidades multilingües.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.

## Casos de uso

- Evaluación comparativa de políticas de control en simulación: la entrada se puede cargar en la Microduck Arena para medir su puntuación en la prueba de Tug of War (169,720690 cm reportados) y compararla con otras entradas de la misma familia.
- Reproducción de resultados de la cadena de remezclas: al declarar que la red es la misma que `tug-rating-v156` y detallar las fuentes de cada bout, sirve para auditar cómo cambia la puntuación al variar únicamente las cintas de rating.
- Investigación sobre búsqueda local en políticas de RL: el rango de mejora declarado (hasta 0,0021 cm) permite estudiar el rendimiento marginal de la búsqueda local sobre políticas ya optimizadas.
- Banco de pruebas de pipelines de fusión de modelos: la entrada es un ejemplo real de `merge` con más de cien modelos base, útil para validar herramientas de trazabilidad de linaje de pesos.
- Integración en flujos de CI que validen el empaquetado ONNX y la carga mediante la librería `microduck` antes de publicar una entrada en la Arena.
- Docencia y divulgación sobre competiciones de agentes simulados: ilustra el ciclo completo de publicar, remezclar, buscar localmente y volver a publicar con métricas reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica reportada es la puntuación de la prueba de rating:

| Metrica | Valor |
|---|---|
| Rating en Tug of War (esta entrada, 2026-12-28) | 169,720690 cm |
| Rating de `tug-rating-v156` | 169,720277 cm |
| Rating de `jrubiosainz/tug-r1021 search remix` (líder al construirla) | 169,720314 cm |
| Ganancia declarada de la búsqueda local | 0,00000 a 0,0021 cm |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB según los metadatos, pero no se detalla el tamaño de los pesos.
- GPU recomendadas: no disponibles.
- Viabilidad en GPU de consumo: no disponible.
- Opciones de despliegue: empaquetado ONNX y librería `microduck`; el resto de runtimes (vLLM, llama.cpp, Ollama, TGI) no se mencionan y no son aplicables a una política de control.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Rating reportado | Licencia | Disponibilidad |
|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v157` | Política de control, entrada de Arena | 169,720690 cm | no disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v156` | Política de control, entrada de Arena | 169,720277 cm | no disponible | Hugging Face |
| `jrubiosainz/microduck-tug-r1021` (search remix) | Política de control, entrada de Arena | 169,720314 cm | no disponible | Hugging Face |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Política base de la que parte el ajuste | no disponible | no disponible | Hugging Face |

Las diferencias de rating entre las tres entradas comparadas son de milésimas de centímetro, por lo que la ventaja de v157 sobre v156 y sobre la entrada líder es marginal y debe interpretarse con cautela.

## Limitaciones y advertencias

- El autor indica de forma explícita que el modelo es solo de simulación y que no es un controlador para un robot real.
- Licencia no disponible: no hay información sobre condiciones de uso comercial, redistribución ni atribución.
- No hay datos de arquitectura, tamaño de parámetros ni requisitos de cómputo, lo que impide estimar costes de despliegue.
- Las diferencias de rendimiento reportadas (milésimas de centímetro) están dentro del ruido de la propia métrica y del proceso de búsqueda, por lo que no debe asumirse una superioridad robusta.
- La red es idéntica a la de `tug-rating-v156`; cualquier mejora observada proviene de las cintas de rating, no del comportamiento de la política.
- El linaje de modelos base es muy extenso (más de cien entradas) y la model card advierte que el límite de 100 entradas de base_model del Hub obliga a consultar las fichas anteriores para reconstruir la cadena completa, lo que dificulta la reproducibilidad.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas porque el modelo no es de lenguaje; no obstante, al tratarse de una política entrenada en entornos simulados, su comportamiento fuera de esa distribución no está caracterizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v157
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base principal: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base intermedio: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Papers, blogs, repos y demos adicionales: no disponibles en la informacion proporcionada.
