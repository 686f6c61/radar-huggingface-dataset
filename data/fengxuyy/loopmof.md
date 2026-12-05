# fengxuyy/LoopMOF

## Resumen

LoopMOF es un modelo generativo de estructuras metal-orgánicas (MOF, metal-organic frameworks) desarrollado por Fengxu Yang y Jack D. Evans. A diferencia de los modelos de lenguaje, su propósito es generar materiales cristalinos completos: composición química, celda unidad y disposición atómica tridimensional con su grafo de enlaces. El modelo se publica en Hugging Face con pesos en PyTorch y código asociado en GitHub.

La generación se divide en dos etapas. La etapa 1 es un transformer causal de 3,9 millones de parámetros que escribe la composición y la celda unidad; la etapa 2 es un modelo de difusión "looped" (iterativo con reutilización de bloques) de 189 millones de parámetros que coloca los átomos dentro de esa celda junto con un grafo de enlaces explícito. Esta separación permite controlar primero la química y después la geometría, algo poco habitual en generación de cristales.

El modelo se distribuye en dos variantes: LoopMOF-base, entrenado desde cero sobre el conjunto QMOF, y LoopMOF-finetuned, ajustado para mejorar la realisabilidad y la estabilidad química de las estructuras generadas. Es relevante porque aborda la generación all-atom de MOF, un problema de descubrimiento de materiales donde la validez estructural y la plausibilidad física son cuellos de botella habituales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos etapas: transformer causal (etapa 1) + modelo de difusión con bucles (etapa 2) |
| Parametros totales | 3,9 M (etapa 1) + 189 M (etapa 2) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de generación de estructuras, no de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt) |

## Arquitectura y entrenamiento

La etapa 1 es un transformer causal de 3,9 M de parámetros que genera la composición química y los parámetros de la celda unidad en forma de secuencia. La etapa 2 es un modelo de difusión de 189 M de parámetros con un diseño "looped", que aplica bloques reutilizados de forma iterativa para colocar las coordenadas atómicas y el grafo de enlaces dentro de la celda definida por la etapa 1. El resultado es una estructura cristalina completa con enlaces explícitos, no solo posiciones atómicas.

El entrenamiento se realizó sobre el conjunto QMOF (CC BY 4.0). La variante base se entrenó desde cero sobre QMOF; la variante finetuned se ajustó posteriormente para mejorar la realisabilidad y la estabilidad química de las estructuras. La model card no detalla el número de tokens, la composición exacta del dataset ni si se emplearon técnicas de refuerzo o preferencias; esos datos figuran como no disponibles.

## Capacidades

- Generación de estructuras metal-orgánicas completas: composición, celda unidad, coordenadas atómicas y grafo de enlaces.
- Generación en dos etapas con control separado de la química (etapa 1) y de la geometría (etapa 2).
- Producción de archivos CIF mediante el script `write_cifs.py` del repositorio.
- Evaluación integrada de validez (as generated, tras relajación, validez estricta y plausibilidad).
- Ejecución de la etapa 1 en CPU y de la etapa 2 en una sola GPU.
- No soporta tool calling, agentes, visión, audio ni capacidades multilingües: es un modelo específico de dominio científico.

## Casos de uso

- Descubrimiento de nuevos MOF: el modelo genera candidatos estructuralmente válidos que pueden filtrarse por validez estricta y plausibilidad antes de síntesis, reduciendo el espacio de búsqueda experimental.
- Cribado computacional previo a simulación: las estructuras generadas se relajan con los scripts del repositorio y se usan como punto de partida para cálculos DFT o de adsorción.
- Generación condicionada por composición: la etapa 1 permite fijar la química deseada (metales y ligandos) y la etapa 2 construye la geometría coherente con esa celda.
- Aumento de datos para entrenamiento de modelos predictivos: las estructuras sintéticas amplían conjuntos como QMOF para tareas de regresión de propiedades.
- Exploración de MOF de gran tamaño: con más de 150 átomos, la variante finetuned mantiene un 65,5 % de validez al generar, útil para estructuras porosas grandes.
- Prototipado rápido en investigación: la etapa 1 corre en CPU y la etapa 2 en una GPU, lo que permite iterar en estaciones de trabajo sin clústeres grandes.
- Docencia y divulgación en ciencia de materiales computacional: el flujo completo (muestreo, escritura de CIF, relajación) es reproducible con pocos comandos.

## Benchmarks y rendimiento

Resultados de la model card, expresados como porcentaje de estructuras generadas que superan cada prueba:

| Modelo | Válidas al generar | Válidas tras relajación | Validez estricta | Plausibles |
|---|---:|---:|---:|---:|
| LoopMOF-base (todas las tallas) | 61,9 % | 61,0 % | 41,6 % | 31,0 % |
| LoopMOF-finetuned (todas las tallas) | 73,8 % | 73,7 % | 50,6 % | 37,7 % |
| LoopMOF-base (>150 átomos) | 46,4 % | 44,9 % | 31,1 % | 15,9 % |
| LoopMOF-finetuned (>150 átomos) | 65,5 % | 65,0 % | 47,9 % | 23,1 % |

No se han publicado en la información disponible resultados de benchmarks de lenguaje (MMLU, HumanEval, GSM8K) porque no aplican a este modelo.

## Requisitos de hardware

- Etapa 1: ejecutable en CPU; 3,9 M de parámetros, requisitos de memoria insignificantes.
- Etapa 2: requiere una GPU; 189 M de parámetros, con un consumo de VRAM no especificado en la model card (estimación orientativa de pocos GB en precisión completa, no confirmada por el autor).
- GPU recomendadas: no disponibles; basta una GPU consumer moderna para la etapa 2 según el flujo descrito.
- Despliegue: scripts de Python del repositorio (`sample_stage1.py`, `sample_stage2.py`, `write_cifs.py`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado en la información disponible modelos comparables con datos verificables de parámetros, contexto o licencia. La comparación con generadores de cristales de la literatura (por ejemplo, enfoques de difusión para materiales inorgánicos) requeriría datos que no figuran en la model card.

## Limitaciones y advertencias

- Tasa de validez estricta limitada: incluso la variante finetuned solo alcanza el 50,6 % en el conjunto completo y el 47,9 % en estructuras de más de 150 átomos.
- Plausibilidad física moderada: el 37,7 % de estructuras plausibles implica que una fracción importante de las generaciones no sería estable en la práctica.
- No es un modelo de lenguaje: no procesa texto, no soporta instrucciones en lenguaje natural ni tool calling.
- Dependencia del dominio: entrenado sobre QMOF, por lo que la cobertura química queda limitada a la distribución de ese conjunto.
- Licencia MIT para el modelo, pero los datos de entrenamiento (QMOF) son CC BY 4.0, lo que conviene verificar para usos derivados.
- El paper figura como "link to be added": la documentación metodológica completa no está disponible todavía.
- Sin métricas de sesgo, alucinación o robustez fuera del dominio de los MOF; no disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fengxuyy/LoopMOF
- Código: https://github.com/fengxuyy/LoopMOF
- Base de datos: https://loopmof.com
- Paper: pendiente de enlace según la model card (no disponible)
