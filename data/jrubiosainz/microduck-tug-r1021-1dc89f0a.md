# jrubiosainz/microduck-tug-r1021-1dc89f0a

## Resumen

`jrubiosainz/microduck-tug-r1021-1dc89f0a` es una política de control (policy) en formato ONNX para la competición **Tug of War** de la Microduck Arena, un entorno de simulación de robots articulados en MuJoCo promovido por Pollen Robotics. El modelo no es un modelo de lenguaje: se trata de una red neuronal de control entrenada para maximizar la distancia recorrida al tirar de un cable en un escenario físico simulado, y se publica exclusivamente para su uso en la arena simulada, no como controlador de un robot real.

Lo desarrolla el usuario de Hugging Face `jrubiosainz` y es un "remix" (fusión y ajuste) construido a partir de más de veinte políticas publicadas por otros participantes (alinalabaz, DenRakEiw, rumezhak, alexhegit y jrubiosainz). El autor aplica una búsqueda local sobre los últimos pasos de cada episodio de evaluación y conserva las modificaciones solo cuando mejoran la puntuación reproducida con el código oficial de la Arena.

Su relevancia ahora es acotada: se trata de un artefacto de leaderboard de robótica simulada (sim2sim) con evidencia de reproducibilidad (hash SHA-256 y recibo de replay en `x86-replay-receipt.json`), útil como referencia de metodología de búsqueda sobre políticas y de trazabilidad de fusiones en un contexto comunitario y sin licencia clara.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para control robótico (arquitectura interna no detallada en la model card); exportada en ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; es una política de control por pasos de simulación) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica; salida numérica de acciones) |
| Licencia | no disponible (la model card indica que las fuentes heredadas no declaran licencia; el componente de alexhegit es Apache-2.0) |
| Formato de pesos | ONNX (pesos referenciados por SHA-256 `1dc89f0a78ba83bb8518a98a57fee30ad1e7868b1d0bf64c760265c6e96d3551`) |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna de la red (número de capas, dimensiones, función de activación, entrada/salida exacta). Por el contexto de la Arena y el uso de ONNX Runtime 1.24.4 junto con MuJoCo 3.10.0, se infiere que la política mapea observaciones del entorno simulado a acciones de los actuadores en cada paso de control, pero la model card no aporta el detalle técnico. El pipeline declarado es `robotics` y la librería `microduck`.

El proceso de construcción combina dos estrategias. Para los episodios de "rating" (semillas 1 a 5), cada evaluación parte de la mejor ejecución publicada por otro autor para esa semilla y aplica una búsqueda local propia que modifica acciones cerca del final del episodio, manteniendo el cambio solo si mejora la puntuación tras replay con el código de la Arena; las primeras 26 acciones de cada episodio no se tocan. Para el resto de episodios ("cup"), se usa la red de `microduck-tug-cup8-a66-g66-centre`, un ajuste fino de alinalabaz sobre `rumezhak/microduck-tug-cup7-tug14-search-own`, a su vez basado en `DenRakEiw/microduck-songkran-duck-tug14`, con un pequeño ajuste adicional del autor. No hay información sobre datos de entrenamiento, tokens, RLHF/DPO ni innovaciones de decodificación, por ser un dominio completamente distinto al de los LLM.

## Capacidades

- Control de política en simulación: genera acciones para un robot articulado en el escenario Tug of War de la Microduck Arena.
- Ejecución determinista y reproducible: dos procesos independientes en Linux x86_64 con el runner 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) produjeron los mismos cinco resultados y la misma traza.
- Integración con el pipeline oficial de la Arena mediante exportación ONNX.
- Búsqueda local sobre trayectorias: la política incorpora mejoras puntuales en las acciones finales de los episodios evaluados.
- No soporta tool calling, function calling, agentes, razonamiento multilingüe ni generación de texto: es un artefacto numérico de control.

## Casos de uso

- Reproducción de resultados de leaderboard: cargar el modelo en el runner de la Microduck Arena con MuJoCo 3.10.0 y ONNX Runtime 1.24.4 para replicar las cinco puntuaciones de rating (media 169.720314 cm) y verificar el hash SHA-256.
- Investigación sobre búsqueda local de políticas: usar el método descrito (modificar acciones finales, replay y aceptar si mejora) como línea base para comparar algoritmos de optimización de trayectorias en entornos simulados.
- Trazabilidad de fusiones comunitarias: aprovechar la cadena de `base_model` y las tablas de fuentes para auditar qué aporta cada autor en cada episodio y qué añade este remix.
- Benchmark interno de políticas de control robótico simulado: comparar la puntuación de este modelo frente a las políticas originales de las que parte (por ejemplo, `tug-rating-v66` con 169.13251 cm frente a 169.23400 cm tras la búsqueda).
- Validación de infraestructura de inferencia: usar el recibo `x86-replay-receipt.json` para calibrar pipelines de CI que verifiquen reproducibilidad de modelos ONNX deterministas.
- Docencia y divulgación en robótica simulada: ejemplo práctico de sim2sim, evaluación por semillas y publicación de evidencia reproducible en Hugging Face Spaces.

## Benchmarks y rendimiento

Los únicos resultados disponibles son las puntuaciones de la competición Tug of War para las cinco semillas de rating:

| Episodio | Resultado (cm) | Punto de partida | Ganancia de la búsqueda |
|---|---|---|---|
| Seed 1 | 169.71931 | `alinalabaz/tug-rating-v123` (169.71912 cm) | +0.000197 cm |
| Seed 2 | 169.23400 | `alinalabaz/tug-rating-v66` (169.13251 cm) | +0.101489 cm |
| Seed 3 | 170.01645 | `alinalabaz/tug-rating-v155` (170.01645 cm) | sin cambios |
| Seed 4 | 170.31004 | `alinalabaz/tug-rating-v116` (169.47455 cm) | +0.835496 cm |
| Seed 5 | 169.32176 | `alinalabaz/tug-rating-v150` (169.32176 cm) | sin cambios |
| **Media** | **169.720314** | — | — |

No se han publicado resultados de benchmarks estándar de IA (MMLU, HumanEval, GSM8K, etc.) en la información disponible, dado que el modelo no pertenece a esa categoría.

## Requisitos de hardware

- VRAM estimada: no disponible (el tamaño del repositorio se lista como 0.0 GB en Hugging Face y la model card no aporta número de parámetros; el modelo se ejecuta con ONNX Runtime, por lo que el consumo será bajo, pero no se ha cuantificado).
- GPU recomendadas: no especificadas. La evidencia de reproducibilidad se obtuvo en CPU mediante procesos Linux x86_64 con ONNX Runtime 1.24.4, por lo que no se requiere GPU.
- Compatibilidad con GPU de consumo: probablemente viable en cualquier GPU al no requerir recursos significativos, pero no confirmado en la model card.
- Opciones de despliegue: ONNX Runtime sobre MuJoCo 3.10.0 y numpy 2.4.1, en el runner de la Microduck Arena. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de artefacto).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Dominio | Resultado rating (cm) | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r1021-1dc89f0a` (este) | Arena Tug of War | 169.720314 (media) | no disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v123` | Arena Tug of War | 169.71912 (seed 1, punto de partida) | no disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v66` | Arena Tug of War | 169.13251 (seed 2, punto de partida) | no disponible | Hugging Face |
| `jrubiosainz/microduck-tug-cup8-a66-g66-centre` | Arena Tug of War (cup) | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- La model card indica explícitamente: **solo simulación** y "no es un controlador para un robot real". No debe desplegarse en hardware físico.
- Licencia no disponible: las fuentes declaradas (salvo alexhegit, Apache-2.0) no especifican licencia y el autor indica que no se ha relicenciado su trabajo. El uso comercial queda sin claridad y sujeto a los términos de Hugging Face; cualquier autor puede abrir una discusión para objetar el remix.
- La ganancia sobre las políticas originales es muy pequeña (media +0.035 cm frente a las mejores bases de cada semilla) y se limita a acciones cercanas al final del episodio (las primeras 26 acciones no se modifican), lo que reduce la generalización.
- No hay información sobre arquitectura interna, número de parámetros, ni contexto de observación, lo que dificulta evaluar riesgos de sobreajuste a las semillas evaluadas.
- Las puntuaciones se han verificado solo con el runner 5 y paquetes muy concretos (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4); cambios en versiones pueden alterar el resultado.
- No se dispone de métricas fuera de la propia arena (transferencia a otros escenarios, robustez a perturbaciones, etc.).
- En modelos de este tipo el concepto de "sesgos" o "alucinación" no aplica en el sentido habitual: el riesgo relevante es sobreajuste a la simulación y ausencia de validación fuera de las semillas conocidas.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r1021-1dc89f0a
- Microduck Arena (Space oficial): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- `jrubiosainz/microduck-tug-cup8-a66-g66-centre`: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- `alinalabaz/microduck-tug-rating-v123`: https://huggingface.co/alinalabaz/microduck-tug-rating-v123
- `alinalabaz/microduck-tug-rating-v66`: https://huggingface.co/alinalabaz/microduck-tug-rating-v66
- `alinalabaz/microduck-tug-rating-v155`: https://huggingface.co/alinalabaz/microduck-tug-rating-v155
- `alinalabaz/microduck-tug-rating-v116`: https://huggingface.co/alinalabaz/microduck-tug-rating-v116
- `alinalabaz/microduck-tug-rating-v150`: https://huggingface.co/alinalabaz/microduck-tug-rating-v150
- `rumezhak/microduck-tug-cup7-tug14-search-own`: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- `DenRakEiw/microduck-songkran-duck-tug14`: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- `alexhegit/microduck-tug-rocm`: https://huggingface.co/alexhegit/microduck-tug-rocm
