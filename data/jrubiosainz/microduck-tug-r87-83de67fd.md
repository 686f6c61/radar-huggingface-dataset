# jrubiosainz/microduck-tug-r87-83de67fd

## Resumen

`jrubiosainz/microduck-tug-r87-83de67fd` es una política de control entrenada para la competición **Tug of War** de la Microduck Arena, un entorno de simulación robótica basado en MuJoCo y publicado en Hugging Face Spaces por Pollen Robotics. El modelo desarrollado por el usuario `jrubiosainz` no es un modelo de lenguaje ni un transformer de propósito general: es una política de robótica en formato ONNX que, dado un estado de la simulación, emite acciones de control para ganar un pulso entre dos agentes simulados.

La relevancia de esta entrada radica en su metodología de *search remix*: cada uno de los cinco episodios de rating (semillas 1 a 5) parte del mejor episodio publicado por otros autores de la comunidad (DenRakEiw, alinalabaz, rumezhak), y la búsqueda del autor modifica únicamente un conjunto reducido de acciones cerca del final del episodio, manteniendo intactas las primeras 26 acciones de cada *bout*. El resultado es una mejora marginal pero verificable, con una media de 169,007075 cm en el rating y un SHA-256 de política documentado.

El modelo se distribuye como un artefacto de 0,0 GB (sin pesos visibles en el repositorio) y está etiquetado con `pipeline_tag: robotics`, `library_name: microduck` y el tag `onnx`, lo que indica que la inferencia se realiza a través de ONNX Runtime. La model card advierte explícitamente de que es solo para simulación y no es un controlador para un robot real.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control en ONNX para simulación robótica (MuJoCo); arquitectura interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política de control por paso) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (no es un modelo de lenguaje) |
| Licencia | no disponible (las fuentes declaran licencias mixtas: Apache-2.0 para alexhegit; el resto sin licencia declarada) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la red (capas, número de parámetros, tipo de red neuronal). Lo que sí se documenta es el proceso de construcción: el modelo es un **merge** de 20 modelos base (`base_model_relation: merge`), entre ellos `DenRakEiw/microduck-git-pull-force-v17t-169007`, `alinalabaz/microduck-tug-rating-v23`, `rumezhak/microduck-tug-cup7-tug14-search-own` y `jrubiosainz/microduck-tug-cup8-a66-g66-centre`. Cada episodio de rating parte del mejor *bout* publicado para esa semilla y aplica una búsqueda local que ajusta unos pocos valores de acción cerca del final, conservando las primeras 26 acciones sin tocar.

El entrenamiento no es un entrenamiento clásico de gradiente: es una **búsqueda sobre acciones** (search) validada mediante replay sobre el código oficial de la Arena. La evidencia se aporta con dos procesos Linux x86_64 independientes en el runner 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4), que produjeron los mismos cinco resultados y la misma traza (`x86-replay-receipt.json`). La política tiene SHA-256 `83de67fd1d21a086235759b8ae3b716daf1275797164c8aadc962febc2a6b6d6`.

## Capacidades

- Control de política para el entorno Tug of War de Microduck Arena (simulación MuJoCo).
- Generación de acciones de control paso a paso a partir del estado de la simulación.
- Ejecución de cinco episodios de rating (semillas 1 a 5) con resultados verificados.
- Reproducibilidad verificada en dos procesos independientes con ONNX Runtime.
- Integración con el runner de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4).
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües: no es un modelo de lenguaje.
- Solo apto para simulación; no es un controlador para robot real.

## Casos de uso

- **Competición en Microduck Arena (Tug of War):** la política se registra como entrada en el Space `pollen-robotics/microduck-arena` y compite contra otras políticas en los cinco episodios de rating. Es adecuada porque los resultados están verificados con replay y con SHA-256 documentado.
- **Benchmarking de políticas de control en simulación:** sirve como referencia cuantitativa (media de 169,007075 cm) para comparar el rendimiento de nuevas políticas de la comunidad sobre las mismas semillas.
- **Reproducción de experimentos de búsqueda local:** el método de ajuste de acciones cerca del final del episodio puede replicarse como línea base en investigación sobre optimización de políticas sin reentrenamiento.
- **Validación de pipelines de replay en MuJoCo/ONNX Runtime:** el repositorio incluye `x86-replay-receipt.json` y detalles de versiones, lo que permite comprobar la reproducibilidad de un entorno de inferencia ONNX.
- **Estudio de técnicas de merge de políticas:** al ser un merge de 20 modelos base, es un caso de estudio de cómo combinar políticas de distintos autores y de la trazabilidad de créditos y licencias.
- **Investigación sobre atribución y licencias en modelos derivados:** la model card documenta explícitamente las fuentes, revisiones y licencias (Apache-2.0 para alexhegit, sin licencia para el resto), lo que sirve como ejemplo de gestión de créditos en modelos comunitarios.

## Benchmarks y rendimiento

| Rating bout | Resultado (cm) | Fuente base |
|---|---|---|
| Seed 1 | 169,05842 | `DenRakEiw/git-pull-force-v17t-169007` (169,05842 cm); 5 valores de acción ajustados |
| Seed 2 | 169,12681 | `DenRakEiw/git-pull-force-v17b-169006` (169,12675 cm); +0,000054 cm |
| Seed 3 | 168,82380 | `alinalabaz/tug-rating-v23` (168,82331 cm); +0,000489 cm |
| Seed 4 | 169,46837 | `DenRakEiw/git-pull-force-v17i-169006` (169,46826 cm); +0,000107 cm |
| Seed 5 | 168,55797 | `DenRakEiw/git-pull-force-v17r-169007` (168,55797 cm); +0,000006 cm |
| **Media** | **169,007075** | — |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repositorio ocupa 0,0 GB; la política ONNX es de tamaño reducido).
- GPU recomendadas: no disponible; la política está pensada para CPU en el runner de la Arena.
- Cabe en GPU de consumo: no disponible; no se especifica.
- Opciones de despliegue: ONNX Runtime 1.24.4 con numpy 2.4.1 y MuJoCo 3.10.0 (entorno del runner 5 de la Arena). No se documenta despliegue con vLLM, llama.cpp, Ollama ni TGI (no aplican).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Resultado rating (cm) | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r87-83de67fd` | Política ONNX (merge + search) | Media 169,007075 | no disponible | Hugging Face |
| `DenRakEiw/microduck-git-pull-force-v17t-169007` | Política (fuente de seed 1) | 169,05842 | no disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v23` | Política (fuente de seed 3) | 168,82331 | no disponible | Hugging Face |
| `jrubiosainz/microduck-tug-cup8-a66-g66-centre` | Política usada en el resto de bouts | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- **Solo simulación:** la model card advierte explícitamente de que no es un controlador para un robot real.
- **Mejoras marginales:** las ganancias sobre las fuentes base son del orden de 10⁻⁵ a 10⁻⁴ cm en la mayoría de semillas, por lo que la ventaja práctica frente a las políticas originales es mínima.
- **Licencias mixtas y sin declarar:** solo el trabajo de alexhegit es Apache-2.0; el resto de fuentes no declara licencia y el autor indica que no se relicencia ni se pidió permiso previo, ofreciendo abrir una discusión si algún autor objeta. El uso comercial queda por tanto sin garantías claras.
- **Trazabilidad de créditos:** al ser un merge de 20 modelos base, la atribución depende de las model cards de cada fuente.
- **Sin información de sesgos ni alucinación:** no aplica en el sentido habitual, pero no hay datos sobre robustez fuera de las cinco semillas de rating.
- **Sin datos de arquitectura ni parámetros:** no se puede estimar coste computacional ni requisitos de memoria a partir de la información disponible.
- **Repositorio de 0,0 GB:** no se listan pesos visibles en la información proporcionada; conviene verificar los archivos reales antes de usar en producción.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r87-83de67fd
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base principal: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Fuente seed 1: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17t-169007
- Fuente seed 2: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17b-169006
- Fuente seed 3: https://huggingface.co/alinalabaz/microduck-tug-rating-v23
- Fuente seed 4: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17i-169006
- Fuente seed 5: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17r-169007
- Fuente de cup8: https://huggingface.co/alinalabaz/microduck-tug-cup8
- Fuente de songkran: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Fuente de rumezhak: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Fuente de alexhegit: https://huggingface.co/alexhegit/microduck-tug-rocm
