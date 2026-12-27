# jrubiosainz/microduck-tug-r380-85b8adfd

## Resumen

`jrubiosainz/microduck-tug-r380-85b8adfd` es una política de control entrenada por el usuario jrubiosainz para la competición Tug of War del Microduck Arena, un espacio de simulación creado en el ecosistema de Pollen Robotics. Se trata de un modelo de la familia Microduck (etiquetas `microduck`, `microduck-policy`, `microduck-arena`, `robotics`), exportado al formato ONNX y pensado exclusivamente para simulación: la propia model card indica de forma explícita que no es un controlador para un robot real.

El modelo se genera mediante un proceso de "search remix": cada una de las cinco rondas de rating parte de la mejor ronda publicada por otra comunidad (DenRakEiw, alinalabaz) y aplica un ajuste local de acciones cerca del final de la ronda, que solo se conserva si mejora la puntuación al reproducirla con el código del Arena. El resultado reportado es una media de 169,018596 cm en las cinco rondas de rating, con mejoras marginales de entre 0,000060 cm y 0,035870 cm respecto a las rondas de origen.

Su relevancia es acotada: no aporta arquitectura o entrenamiento novedosos en el sentido de la IA general, sino una política especializada de bajo nivel con evidencia de reproducibilidad (hash SHA-256 del artefacto, reproducción en dos procesos separados de Linux x86_64) dentro de un entorno de competición abierto. El repositorio es de tamaño 0,0 GB y no contiene ficheros de peso visibles en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de política robótica para simulación, exportado a ONNX; sin detalle de arquitectura en la model card) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | ONNX (según etiquetas y librería `microduck`) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna (tipo de red, número de capas, dimensiones de entrada o salida). Los datos que sí aparecen indican que el artefacto es una política exportada a ONNX que consume observaciones y emite acciones en el entorno de simulación del Microduck Arena, ejecutándose con MuJoCo 3.10.0, ONNX Runtime 1.24.4 y NumPy 2.4.1.

El proceso de obtención es un *merge* de 20 modelos base (`base_model_relation: merge`), en su mayoría variantes de la serie `microduck-tug` publicadas por alinalabaz, DenRakEiw, rumezhak, alexhegit y el propio autor. Sobre esas bases se aplica un procedimiento de búsqueda local descrito en la model card: se dejan intactas las primeras 26 acciones de cada ronda y se ajustan valores de acción cerca del final; cada cambio se reproduce con el código del Arena y se conserva solo si la puntuación mejora. En la ronda 5 la puntuación no cambia, pero se ajustan 25 valores de acción. Las rondas de "cup" (copas) se juegan con la red de `jrubiosainz/microduck-tug-cup8-a66-g66-centre`, fine-tuning de alinalabaz sobre `rumezhak/microduck-tug-cup7-tug14-search-own`, a su vez construido sobre `DenRakEiw/microduck-songkran-duck-tug14`.

## Capacidades

- Control de política para la simulación Tug of War del Microduck Arena (entorno de MuJoCo).
- Ejecución reproducible en ONNX Runtime sobre Linux x86_64.
- Reproducción verificada en dos procesos independientes del runner 5 del Arena, con traza idéntica.
- Optimización local de acciones al final de cada ronda (search remix).
- Sin capacidades de lenguaje, visión, tool calling, agentes, matemáticas o multilingüismo.
- Sin modo de razonamiento ni funcionalidades de conversación.

## Casos de uso

- Participación en el Microduck Arena: el modelo se sube al leaderboard de Tug of War como entrada de rating y se evalúa con las rondas oficiales del Arena; es su único propósito declarado.
- Investigación de optimización de políticas en entornos físicos simulados: sirve para estudiar cómo la búsqueda local de acciones sobre un modelo base mejora la métrica de distancia recorrida sin reentrenar.
- Referencia metodológica para búsqueda híbrida sobre modelos de política: el patrón (merge de modelos base + ajuste de acciones + reproyección con el entorno honesto) es transferible a otros entornos de robotics con métricas objetivas.
- Auditoría de reproducibilidad en pipelines de simulación: la combinación de hash SHA-256 (`85b8adfd792dda4814154a1d4a71a546464d3620bbf99bb83956c7f430efea4d`) y recibo de rejar (x86-replay-receipt.json) sirve como plantilla de trazabilidad.
- Comparación de variantes en competiciones comunitarias: útil para estudiar la contribución de cada autor en la genealogía de fine-tunings de la serie microduck-tug.
- Docencia sobre cadenas de modelos base y merge en un dominio donde no hay modelo de lenguaje involucrado: ilustra cómo se documenta una genealogía de base_models de 20 entradas.

## Benchmarks y rendimiento

La model card reporta resultados específicos de las rondas de rating del Arena (distancia recorrida en centímetros), no benchmarks generales (MMLU, HumanEval, GSM8K no aplican).

| Ronda | cm | Modelo de origen | Mejora añadida por el search |
|---|---|---|---|
| Seed 1 | 169,07264 | `DenRakEiw/microduck-git-pull-force-v17zs-169009` | 0,001204 cm |
| Seed 2 | 169,16838 | `alinalabaz/microduck-tug-rating-v66` | 0,035870 cm |
| Seed 3 | 168,82390 | `alinalabaz/microduck-tug-rating-v69` | 0,000060 cm |
| Seed 4 | 169,47002 | `DenRakEiw/microduck-git-pull-force-v17zm-169009` | 0,000668 cm |
| Seed 5 | 168,55804 | `DenRakEiw/microduck-git-pull-force-v17zt-169011` | misma puntuación, 25 acciones ajustadas |
| Media | 169,018596 | — | — |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- No se detalla el tamaño de los pesos ni los parámetros; el repo es de 0,0 GB, por lo que no se puede estimar VRAM de forma fiable a partir de los datos disponibles.
- La ejecución declarada es en CPU sobre Linux x86_64 con ONNX Runtime 1.24.4, NumPy 2.4.1 y MuJoCo 3.10.0 (runner 5 del Arena); no se menciona uso de GPU.
- No hay datos de VRAM estimada, GPU recomendadas ni elección de consumo (RTX 4090, A100, H100, etc.). Por el contexto (política de baja dimensión para MuJoCo), lo razonable es asumir ejecución en CPU, pero esto no está confirmado y se indica como "no disponible".
- Opciones de despliegue: ONNX Runtime (vía de referencia documentada). No se menciona vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles. Se menciona que dos procesos independientes dieron los mismos resultados en las cinco rondas, sin medidas de tiempo.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento (Tug of War, cm) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r380-85b8adfd` | Política ONNX (merge + search) | No disponible | Media 169,0186 (5 rondas) | No disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v66` | Política microduck | No disponible | 169,13251 (base de Seed 2) | No disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v69` | Política microduck | No disponible | 168,82384 (base de Seed 3) | No disponible | Hugging Face |
| `DenRakEiw/microduck-git-pull-force-v17zs-169009` | Política microduck | No disponible | 169,07144 (base de Seed 1) | No disponible | Hugging Face |

La comparación directa con modelos de lenguaje comparables no aplica. Frente a sus modelos base, la mejora documentada es de entre 0,00006 y 0,03587 cm en las rondas donde se aplica el search, y de 0 cm con ajuste de acciones en la ronda 5.

## Limitaciones y advertencias

- Solo simulación: la model card advierte de forma explícita que no es un controlador para un robot real y que su uso en hardware físico no está soportado.
- Licencia: no disponible en la información del repo; la model card aclara que los modelos fuente de alinalabaz, DenRakEiw, rumezhak, GinDuck y alexhegit mayoritariamente "declararon sin licencia", que solo alexhegit es Apache-2.0 y que no se ha re-licenciado nada ni se ha pedido permiso previo a los autores. Conlleva riesgo legal para uso comercial y reenvío.
- Aviso de atribución: la model card pide abrir una discusión en el repositorio si algún autor fuente presenta objeción.
- Sesgos: no se detallan sesgos específicos; el comportamiento está acoplado al entorno del Arena y a los seed de evaluación.
- Alucinación: no aplica (no es un modelo generativo de texto).
- Riesgo de sobreajuste al entorno: los ajustes se quedan en las primeras 26 acciones intactas y solo versionan cambios al final de la ronda; la mejora es muy pequeña y depende de la fidelidad del simulador y de la versión del runner.
- Idiomas: no aplica; el modelo no tiene interfaz natural.
- Limitaciones de reproducibilidad: la evidencia se limita a dos procesos del runner 5 con versiones concretas (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4), no a un rango amplio de entornos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r380-85b8adfd
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base principal (Cup 8): https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Base de la ronda Seed 1: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zs-169009
- Base de la ronda Seed 2: https://huggingface.co/alinalabaz/microduck-tug-rating-v66
- Base de la ronda Seed 3: https://huggingface.co/alinalabaz/microduck-tug-rating-v69
- Base de la ronda Seed 4: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zm-169009
- Base de la ronda Seed 5: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zt-169011
- Base remota del linaje cup (rumezhak): https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Base remota del linaje cup (DenRakEiw): https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Contribución Apache-2.0 (alexhegit): https://huggingface.co/alexhegit/microduck-tug-rocm
