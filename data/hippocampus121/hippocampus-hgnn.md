# Hippocampus121/hippocampus-hgnn

## Resumen

Hippocampus-hgnn es el repositorio de código oficial del artículo *A Hippocampus for a Driving Network: Brain-Faithful Memory as an Additional Input to a Hypergraph Planner*, actualmente en revisión. No se trata de un modelo de lenguaje al uso, sino de un sistema de conducción autónoma que combina un planificador basado en hipergrafos (HGNN) con un módulo de memoria inspirado en el hipocampo biológico. El repositorio incluye la totalidad del pipeline: percepción desde cámara frontal de NAVSIM, construcción de memoria (células, secuencias theta, conexiones CA3, actualización CA1), entrenamiento del planificador, ablaciones y evaluación.

El interés del trabajo reside en su tesis: dotar al planificador de una memoria que se construye y actualiza fotograma a fotograma, incluso durante la evaluación, y que se inyecta como entrada adicional. Sobre el benchmark NAVSIM navtest (PDMS v1), el sistema con hipocampo alcanza 85,91 PDMS en el mejor checkpoint y 85,49 de media, frente a 84,41 y 83,97 del HGNN solo, con entrenamiento idéntico salvo por esa entrada.

El repositorio se publica "tal como se ejecutó", con la afirmación de que cada fichero es idéntico byte a byte al que produjo los resultados, salvo un cambio mecánico de rutas. No se especifican parámetros, arquitectura interna del transformer ni longitud de contexto, ya que no es un modelo generativo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Planificador sobre hipergrafo (HGNN) con memoria hipocampal (células, theta, CA3, CA1) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (memoria secuencial por fotograma, no ventana de tokens) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (pesos descargables desde weights/, formato no especificado) |

## Arquitectura y entrenamiento

El sistema se compone de tres bloques. El pipeline de percepción convierte la cámara frontal de NAVSIM en registros por fotograma (detección, profundidad, tracking, apariencia y mapa). El hipocampo construye células, conexiones y fuerzas a partir de esos registros fotograma a fotograma, y sigue aprendiendo durante el conjunto de test. El planificador es un HGNN que recibe, además de sus entradas habituales, la señal estructurada del hipocampo.

Ambos sistemas comparados se entrenan de forma idéntica: mismos datos, mismo orden de batches, mismos pesos iniciales de las partes compartidas, mismo schedule y misma función de pérdida; la única diferencia es la entrada del hipocampo. El entrenamiento se divide en dos partes por sistema (hasta el paso 105.728 con schedule de 21 épocas, y reanudación hasta el paso 317.156 con schedule de 28 épocas). El sistema propuesto mide 0,311 s por paso, unas 27 horas en total en su clúster (una GPU de 24 GB y 40 procesos de CPU). El hipocampo se construye sobre 934 drives de entrenamiento en unas 2 horas y procesa después los 147 logs de navtest en modo vivo. Las ablaciones varían cómo se conecta el hipocampo (leído solo por el coche, o por el coche y el decodificador).

## Capacidades

- Planificación de trayectorias de conducción en el entorno NAVSIM a partir de percepción de cámara frontal.
- Memoria secuencial persistente que se actualiza fotograma a fotograma, incluso en test.
- Cumplimiento de área transitable, evitación de colisiones, tiempo hasta colisión, confort y progreso del ego (métricas NAVSIM).
- Integración con el devkit de NAVSIM v1 y el devkit de nuPlan.
- Evaluación reproducible mediante el scorer propio de NAVSIM.
- No dispone de generación de texto, tool calling, agentes, ni capacidades multilingües.

## Casos de uso

- Investigación en planificación con memoria: reproducir el experimento completo (percepción, hipocampo, planificador, scoring) para estudiar el efecto de la memoria biológicamente inspirada en la conducción.
- Evaluación comparativa en NAVSIM navtest: usar el pipeline para obtener PDMS y subpuntuaciones (NC, DAC, TTC, confort, EP) de sistemas con y sin memoria.
- Ablaciones de conexión de memoria: probar variantes de cómo se inyecta la señal del hipocampo (solo al coche, o al coche y al decodificador) y medir su impacto en PDMS.
- Estudio de memoria en línea: analizar el comportamiento del hipocampo que sigue aprendiendo durante el test, útil para investigar adaptación en despliegue.
- Reproducibilidad de resultados: los ficheros de puntuación por checkpoint permiten recalcular cada número con `python evaluation/all_runs_scores.py evaluation/scores`.
- Base para extensiones: reutilizar el módulo de memoria (código `m1_`, `m1n_`, `m1s`) como componente en otros planificadores de conducción.

## Benchmarks y rendimiento

NAVSIM navtest (v1 PDMS), evaluado con el scorer de NAVSIM. "Best" es el mejor checkpoint puntuado; "mean" es la media sobre once checkpoints (pasos 237.867 a 305.829), sin selección sobre test.

| Sistema | NC | DAC | TTC | Comf. | EP | PDMS best | PDMS mean |
|---|---|---|---|---|---|---|---|
| HGNN solo (paso 305.829) | 96,92 | 94,90 | 91,70 | 99,99 | 78,69 | 84,41 | 83,97 |
| HGNN + hipocampo (paso 260.521) | 97,39 | 95,69 | 92,80 | 100,0 | 79,95 | 85,91 | 85,49 |

Ablaciones (conexión del hipocampo), PDMS best / mean: leído solo por el coche 84,45 / 84,06; leído por el coche y el decodificador 84,53 / 84,06.

## Requisitos de hardware

- Entrenamiento y construcción de envíos de navtest: una GPU con 24 GB.
- El hipocampo y el scorer de NAVSIM se ejecutan en CPU (los scripts usan hasta 40 procesos).
- Entorno: Linux, devkit de NAVSIM v1 y devkit de nuPlan instalados según las instrucciones de NAVSIM, con datos OpenScene/NAVSIM (navtrain y navtest).
- Despliegue: scripts de Python con dependencias fijadas en `requirements.txt` y `requirements_frozen.txt`; no se mencionan vLLM, llama.cpp ni Ollama.
- Latencia/throughput: 0,311 s por paso de entrenamiento en su clúster; el hipocampo tarda unas 2 horas sobre 934 drives de entrenamiento.
- No cabe en GPU de consumo inferior a 24 GB según los requisitos indicados.

## Comparativa con modelos similares

| Sistema | Memoria | PDMS best | PDMS mean | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HGNN + hipocampo | Sí (en línea) | 85,91 | 85,49 | no disponible | Repositorio público |
| HGNN solo | No | 84,41 | 83,97 | no disponible | Incluido en el mismo repositorio |
| Otros planificadores NAVSIM | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje ni un modelo multimodal general: sus capacidades se limitan a la planificación de conducción en NAVSIM.
- El artículo está en revisión; los resultados no han pasado revisión por pares en el momento de la ficha.
- La licencia no está especificada, lo que impide confirmar condiciones de uso comercial.
- Los datos de conducción no se incluyen; se aplica la licencia de NAVSIM a los datos, y se requiere instalar los devkits de NAVSIM y nuPlan.
- El sistema está atado a una estructura de carpetas fija (`setup_workspace.sh`) y a versiones concretas del entorno.
- El hipocampo sigue aprendiendo durante el test, lo que conviene tener en cuenta al interpretar los resultados.
- Riesgo de sobreajuste a NAVSIM/navtest; no se documentan sesgos ni comportamiento fuera de ese benchmark.
- No hay información sobre alucinación, multilingüismo ni robustez en dominios distintos.

## Enlaces

- Hugging Face: https://huggingface.co/Hippocampus121/hippocampus-hgnn
- Repositorio de código: incluido en el propio repositorio de Hugging Face (carpetas perception/, data_preparation/, hippocampus/, planner/, evaluation/, weights/)
- Artículo: *A Hippocampus for a Driving Network: Brain-Faithful Memory as an Additional Input to a Hypergraph Planner* (en revisión; sin enlace disponible)
- NAVSIM: no disponible en la información proporcionada
- nuPlan devkit: no disponible en la información proporcionada
