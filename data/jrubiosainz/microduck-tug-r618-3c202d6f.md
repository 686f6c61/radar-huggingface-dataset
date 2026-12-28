# jrubiosainz/microduck-tug-r618-3c202d6f

## Resumen

Microduck-tug-r618-3c202d6f es una política neuronal en formato ONNX publicada por el usuario jrubiosainz dentro del ecosistema Microduck, orientado a competiciones de robótica simulada. Concretamente, es una entrada para la prueba Tug of War de la Microduck Arena, un entorno de simulación basado en MuJoCo en el que dos políticas compiten por arrastrar un objeto. El modelo no es un modelo de lenguaje ni un controlador para robots reales: la propia model card indica explícitamente que es solo para simulación.

Se trata de un remix construido por fusión (merge) de diecinueve modelos base de autores distintos (alinalabaz, DenRakEiw, rumezhak, alexhegit y el propio jrubiosainz), al que se ha aplicado una búsqueda local sobre las acciones finales de cada combate. El resultado declarado es una media de 169,179854 cm en los cinco seeds de evaluación (rating bouts), con mejoras marginales respecto a las políticas de partida.

Su relevancia es acotada: sirve como referencia de ingeniería de políticas para entornos de simulación y como ejemplo de trabajo colaborativo con licencias poco claras, un aspecto que conviene revisar antes de reutilizarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política (policy network) exportada a ONNX; detalles de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (política de control robótico) |
| Tipos de cuantizacion | no disponible (pesos ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponibles (sin capacidades de lenguaje) |
| Licencia | no disponible (la model card indica que las fuentes no declararon licencia; alexhegit es Apache-2.0) |
| Formato de pesos | ONNX (ejecución con ONNX Runtime 1.24.4) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la política: se describe como una red neuronal exportada a ONNX y ejecutada con ONNX Runtime 1.24.4 sobre MuJoCo 3.10.0 y numpy 2.4.1 en Linux x86_64. El modelo procede de una fusión de múltiples políticas base (relación `merge`) y de un proceso de búsqueda posterior: según la model card, cada rating bout parte de la mejor política publicada para ese seed y la búsqueda local modifica unas pocas acciones cerca del final del combate, se replica sobre el código de la propia Arena y se conserva el cambio si la puntuación mejora. Las primeras 26 acciones de cada combate no se tocan.

Los cinco combates de rating evaluados parten de políticas de alinalabaz (`tug-rating-v88`, `v66`, `v94`) y de DenRakEiw (`git-pull-force-v17zm-169009`). El resto de combates (todos los de copa) los juega la red de `microduck-tug-cup8-a66-g66-centre`, un fine-tuning de alinalabaz sobre `tug-cup7-tug14-search-own` de rumezhak, construido a su vez sobre `songkran-duck-tug14` de DenRakEiw. No se documentan datos de entrenamiento, número de tokens ni técnicas como RLHF o DPO, que no aplican a este tipo de modelo. La trazabilidad se aporta mediante el SHA-256 de la política (`3c202d6f...`) y dos procesos independientes que reprodujeron los mismos cinco resultados y la misma traza (`x86-replay-receipt.json`).

## Capacidades

- Generación de acciones de control para la prueba Tug of War en la Microduck Arena (MuJoCo).
- Competir en combates de rating y de copa dentro de la simulación.
- Reproducibilidad verificada: misma puntuación y misma traza en dos procesos Linux x86_64 independientes.
- Ejecución en ONNX Runtime, sin dependencias de frameworks de deep learning propietarios.
- No incluye generación de texto, razonamiento, código, matemáticas, visión ni audio.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües; las etiquetas de idioma figuran como no disponibles.
- No es un controlador para un robot físico.

## Casos de uso

- Evaluación de políticas en la Microduck Arena: la política puede subirse como participante en los combates de Tug of War y compararse con otras entradas mediante la métrica de distancia en centímetros.
- Reproducción de experimentos de búsqueda de políticas: el repositorio incluye el recibo de replay (`x86-replay-receipt.json`), útil para validar que un cambio local sobre las acciones finales mejora la puntuación sin alterar el resto del combate.
- Línea base para fusiones de políticas: los 19 modelos base y la relación de merge documentada permiten estudiar cómo se combinan políticas de distintos autores y qué ganancia aporta cada una.
- Investigación en optimización de acciones por búsqueda local: el método descrito (modificar unas pocas acciones cerca del final, replicar y conservar si mejora) puede replicarse como técnica de mejora sobre políticas ya entrenadas.
- Pruebas de infraestructura de simulación: sirve para verificar versiones concretas del stack (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) y su consistencia entre procesos.
- Benchmarking interno de políticas de control en entornos de arena: la media de 169,179854 cm sobre cinco seeds es una referencia cuantitativa para comparar nuevas propuestas.

## Benchmarks y rendimiento

La model card publica los resultados de los cinco rating bouts en la Arena:

| Rating bout | Resultado (cm) | Política de partida | Ganancia de la búsqueda (cm) |
|---|---|---|---|
| Seed 1 | 169,71412 | alinalabaz `tug-rating-v88` (169,19082) | 0,523299 |
| Seed 2 | 169,21842 | alinalabaz `tug-rating-v66` (169,13251) | 0,085908 |
| Seed 3 | 168,93792 | alinalabaz `tug-rating-v88` (168,93774) | 0,000179 |
| Seed 4 | 169,47051 | DenRakEiw `git-pull-force-v17zm-169009` (169,46935) | 0,001162 |
| Seed 5 | 168,55830 | alinalabaz `tug-rating-v94` (168,55829) | 0,000012 |
| Media | 169,179854 | — | — |

No se han publicado resultados de benchmarks de propósito general (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio se declara como 0.0 GB y no se documenta el tamaño real de los pesos.
- GPU recomendadas: no disponibles; la ejecución documentada se realizó en CPU sobre Linux x86_64 con ONNX Runtime 1.24.4.
- GPU de consumo: no se especifica compatibilidad ni rendimiento en tarjetas como RTX 4090; al ser una política pequeña ejecutada con ONNX Runtime, es plausible que quepa en hardware modesto, pero no hay dato publicado que lo confirme.
- Opciones de despliegue: ONNX Runtime 1.24.4 sobre MuJoCo 3.10.0, con numpy 2.4.1, en el runner de la Microduck Arena. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| jrubiosainz/microduck-tug-r618-3c202d6f | Política ONNX para Tug of War (merge + búsqueda) | no disponible | no aplica | Media 169,179854 cm en 5 seeds | no disponible | Hugging Face (0 descargas, 0 likes) |
| alinalabaz/microduck-tug-rating-v88 | Política de partida (bout de referencia) | no disponible | no aplica | 169,19082 cm (seed 1) y 168,93774 cm (seed 3) | no disponible | Hugging Face |
| alinalabaz/microduck-tug-rating-v94 | Política de partida | no disponible | no aplica | 168,55829 cm (seed 5) | no disponible | Hugging Face |
| DenRakEiw/microduck-git-pull-force-v17zm-169009 | Política de partida | no disponible | no aplica | 169,46935 cm (seed 4) | no disponible | Hugging Face |

## Limitaciones y advertencias

- Solo simulación: la model card advierte explícitamente de que no es un controlador para un robot real.
- Licencias sin resolver: las fuentes de las que parte el merge no declaran licencia, salvo el trabajo de alexhegit (Apache-2.0). La model card indica que no se ha reclicenciado nada y que no se pidió permiso a los autores antes de publicar; si algún autor presenta una objeción, se pide abrir una discusión en el repositorio. El uso comercial queda, por tanto, sin garantías.
- Mejoras muy marginales en varios seeds: en los seeds 3, 4 y 5 la ganancia de la búsqueda es inferior a 0,002 cm, lo que hace dudoso que esas mejoras sean significativas fuera del entorno exacto de evaluación.
- Dependencia del entorno: los resultados se obtuvieron con versiones concretas (MuJoCo 3.10.0, ONNX Runtime 1.24.4, numpy 2.4.1) y en el runner 5 de la Arena; cambios de versión podrían alterar las puntuaciones.
- Trazabilidad de autoría: al ser un remix con 19 modelos base, es difícil atribuir el comportamiento a un componente concreto; la model card remite a las fichas de las fuentes.
- Sin datos de sesgo, alucinación ni cobertura idiomática porque el modelo no genera lenguaje.
- Popularidad nula en el momento de la consulta: 0 descargas y 0 likes, lo que limita la validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r618-3c202d6f
- Microduck Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelos base destacados:
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v88
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v66
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v94
  - https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zm-169009
  - https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
  - https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
  - https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
  - https://huggingface.co/alexhegit/microduck-tug-rocm
