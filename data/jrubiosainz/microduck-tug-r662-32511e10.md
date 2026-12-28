# jrubiosainz/microduck-tug-r662-32511e10

## Resumen

`microduck-tug-r662-32511e10` es una política de control para robótica simulada desarrollada por el usuario de Hugging Face `jrubiosainz`, publicada como entrada para la competición Microduck Arena Tug of War. No es un modelo de lenguaje: es una red neuronal pequeña orientada a control motor, exportada en formato ONNX y distribuida con la librería `microduck`, etiquetada con el pipeline `robotics`. Su tarea es la de "tirar de la cuerda" (tug of war) en un entorno simulado, maximizando la distancia recorrida en centímetros antes de agotar el combate.

La ficha corresponde a un "search remix": el autor parte de los mejores bouts publicados por otros participantes (alinalabaz, DenRakEiw, rumezhak, entre otros) para cada una de las cinco seeds de rating y aplica una búsqueda local que modifica unas pocas acciones al final de cada bout, conservando el cambio solo si mejora la puntuación en el código oficial de la Arena. El resultado son cinco bouts con una media de 169,190136 cm, con mejoras de entre 0,000179 cm y 0,526232 cm respecto a las fuentes originales.

El modelo es relevante en el contexto de la comunidad Microduck Arena como ejemplo de optimización por búsqueda sobre políticas existentes, pero debe quedar claro que es estrictamente para simulación: la propia model card advierte de que no es un controlador para un robot real. El repositorio ocupa 0,0 GB, lo que confirma que se trata de un artefacto muy ligero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para control robótico en simulación (detalles internos no disponibles) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible (los fuentes declarados no especifican licencia salvo alexhegit, Apache-2.0; el autor indica que no se relicencia nada) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la red: la model card no incluye capas, dimensiones ni número de parámetros. Se sabe que el artefacto se exporta en ONNX y se ejecuta con ONNX Runtime 1.24.4 sobre MuJoCo 3.10.0 y numpy 2.4.1, según la evidencia de reproducción proporcionada por el autor. El pipeline declarado es `robotics` y la librería es `microduck`, lo que indica que se trata de una política de control entrenada para el entorno de simulación de Microduck Arena.

El proceso de construcción es un merge de 19 modelos base, con `base_model_relation: merge`, procedentes de autores como alinalabaz, DenRakEiw, rumezhak, alexhegit y el propio jrubiosainz. Sobre esos modelos, el autor aplica una búsqueda que modifica un número reducido de acciones cerca del final de cada bout y las reproduce con el código oficial de la Arena, manteniendo el cambio solo cuando la puntuación mejora. Las primeras 26 acciones de cada bout quedan intactas. Para el resto de bouts (todos los de cup), la red utilizada es la de `microduck-tug-cup8-a66-g66-centre`, un fine-tuning de alinalabaz sobre `tug-cup7-tug14-search-own` de rumezhak, construido a su vez sobre `songkran-duck-tug14` de DenRakEiw, con un pequeño ajuste adicional del autor.

## Capacidades

- Control motor en simulación para la tarea Tug of War de Microduck Arena.
- Ejecución determinista en ONNX Runtime sobre Linux x86_64 (dos procesos independientes produjeron los mismos cinco resultados y la misma traza).
- Reproducción verificable mediante el hash SHA-256 de la política (`32511e10c54975d0423d1ec309d0c16eb6be9c6ea438f7beeda538b34f65d9f0`) y el fichero `x86-replay-receipt.json`.
- Merge de políticas: combina el comportamiento de 19 modelos base publicados por la comunidad.
- Optimización por búsqueda local de acciones al final de cada bout.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Evaluación en Microduck Arena Tug of War: la política se envía como entrada a la competición y se mide la distancia en centímetros obtenida en cada seed, comparándola con las fuentes originales.
- Reproducción de resultados de investigación: el hash SHA-256 y el recibo de replay permiten verificar de forma independiente que los cinco bouts reportados se reproducen en el runner 5 de la Arena.
- Estudio de técnicas de búsqueda sobre políticas existentes: sirve como caso práctico de cómo una búsqueda local que modifica pocas acciones al final de un episodio puede mejorar una política publicada sin reentrenarla.
- Base para futuros merges de la comunidad: al declarar explícitamente sus 19 modelos fuente con `base_model_relation: merge`, otros participantes pueden partir de esta política para sus propias entradas.
- Benchmark comparativo de políticas de control en simulación: permite comparar la media de 169,190136 cm frente a las fuentes (169,19082 cm en seed 1 para `tug-rating-v88`, 169,13251 cm en seed 2 para `tug-rating-v66`, etc.).
- Análisis de robustez entre seeds: al reportar resultados individuales para las cinco seeds, permite estudiar la variabilidad del comportamiento de la política entre condiciones iniciales.
- Docencia en robótica simulada: como ejemplo didáctico de política neural exportada a ONNX ejecutada sobre MuJoCo, sin necesidad de hardware físico.

## Benchmarks y rendimiento

| Seed | cm | Fuente de partida | Mejora añadida |
|---|---|---|---|
| Seed 1 | 169,71706 | `alinalabaz/tug-rating-v88` (169,19082 cm) | +0,526232 cm |
| Seed 2 | 169,21842 | `alinalabaz/tug-rating-v66` (169,13251 cm) | +0,085908 cm |
| Seed 3 | 168,93792 | `alinalabaz/tug-rating-v88` (168,93774 cm) | +0,000179 cm |
| Seed 4 | 169,47235 | `DenRakEiw/git-pull-force-v17zm-169009` (169,46935 cm) | +0,002998 cm |
| Seed 5 | 168,60494 | `alinalabaz/tug-rating-v94` (168,55829 cm) | +0,046653 cm |
| Media | 169,190136 | — | — |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, al tratarse de un modelo de control robótico y no de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB, lo que sugiere un artefacto ONNX muy pequeño que probablemente se ejecuta en CPU.
- GPU recomendadas: no disponibles en la información proporcionada; el entorno de reproducción declarado (MuJoCo 3.10.0, ONNX Runtime 1.24.4, numpy 2.4.1, Linux x86_64, runner 5) no especifica GPU.
- Ejecución en GPU de consumo: no confirmado, aunque por el tamaño del repositorio (0,0 GB) es plausible que quepa en cualquier GPU consumer o incluso en CPU; no obstante, no hay datos oficiales.
- Opciones de despliegue: ONNX Runtime 1.24.4 sobre MuJoCo 3.10.0 y numpy 2.4.1, según la evidencia de reproducción del autor.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Media/resultado | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r662-32511e10` | Política ONNX (merge + búsqueda) | 169,190136 cm (media de 5 seeds) | No disponible (fuentes sin licencia salvo alexhegit, Apache-2.0) | Pública en Hugging Face |
| `alinalabaz/microduck-tug-rating-v88` | Política ONNX | 169,19082 cm (seed 1) y 168,93774 cm (seed 3) | No disponible | Pública en Hugging Face |
| `alinalabaz/microduck-tug-rating-v66` | Política ONNX | 169,13251 cm (seed 2) | No disponible | Pública en Hugging Face |
| `DenRakEiw/microduck-git-pull-force-v17zm-169009` | Política ONNX | 169,46935 cm (seed 4) | No disponible | Pública en Hugging Face |
| `alinalabaz/microduck-tug-rating-v94` | Política ONNX | 168,55829 cm (seed 5) | No disponible | Pública en Hugging Face |

La comparación se limita a los resultados por seed reportados en la propia model card; no hay datos de benchmarks homogéneos para comparar arquitecturas, número de parámetros ni contexto, por lo que esos campos quedan como no disponibles.

## Limitaciones y advertencias

- Solo simulación: la propia model card advierte explícitamente de que no es un controlador para un robot real.
- Licencias: los modelos fuente no declaran licencia (excepto alexhegit, Apache-2.0); el autor indica que no relicencia el trabajo de terceros y que no contactó con los autores antes de publicar la entrada. Cualquier uso comercial debe verificarse con los autores originales.
- Riesgo de sobrerregistro en el entorno de la Arena: la búsqueda modifica pocas acciones cerca del final del bout y se acepta solo si mejora la puntuación en el código oficial; no hay garantía de que las mejoras se transfieran a otros entornos o condiciones iniciales.
- Sesgos conocidos: no hay información sobre sesgos; al ser una política de control, los riesgos relevantes son los de sobreajuste a la tarea Tug of War.
- Riesgo de alucinación: no aplica en el sentido habitual, al no ser un modelo de lenguaje.
- Reproducibilidad dependiente de versiones: los resultados se verificaron con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4 en Linux x86_64; no se ha reportado verificación en otras plataformas o versiones.
- Contexto e idiomas: no aplicables, al no ser un modelo de lenguaje.
- Repositorio de tamaño 0,0 GB: el peso real de los artefactos no está detallado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r662-32511e10
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base (red principal para cup bouts): https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Fuente de seed 1 y 3: https://huggingface.co/alinalabaz/microduck-tug-rating-v88
- Fuente de seed 2: https://huggingface.co/alinalabaz/microduck-tug-rating-v66
- Fuente de seed 4: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zm-169009
- Fuente de seed 5: https://huggingface.co/alinalabaz/microduck-tug-rating-v94
- Fuente de `tug-cup7-tug14-search-own`: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Fuente de `songkran-duck-tug14`: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Política base Apache-2.0: https://huggingface.co/alexhegit/microduck-tug-rocm
