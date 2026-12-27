# jrubiosainz/microduck-tug-r276-4a3125bb

## Resumen

`microduck-tug-r276-4a3125bb` es una política de control para la prueba de Tug of War de la Microduck Arena, un entorno de simulación robótica mantenido por Pollen Robotics. Lo publica el usuario `jrubiosainz` y pertenece a la familia de modelos `microduck`, una linea de políticas compactas orientadas a tareas de traccion en simulación. El modelo se distribuye en formato ONNX y se etiqueta con el pipeline `robotics`, con la libreria `microduck` como backend de ejecución.

Tecnicamente no es un modelo de lenguaje: es una red neuronal de política entrenada para producir acciones de control en un entorno MuJoCo. Su interes radica en que documenta de forma verificable una mejora de busqueda sobre cinco episodios de evaluacion (`rating bouts`), partiendo de los mejores resultados publicados por otros autores de la comunidad y aplicando una busqueda local sobre las ultimas acciones de cada episodio.

El repositorio tiene un tamano de 0,0 GB en Hugging Face y no registra descargas ni likes en el momento de redactar esta ficha. La model card advierte explicitamente de que el modelo es solo para simulación y no sirve como controlador de un robot real. La politica se identifica con el hash SHA-256 `4a3125bbe364f56616773890277a85c53cb8b971c8bc57266f2761d6cec833cd`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de control para simulación; se distribuye en ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; actua sobre observaciones del entorno) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (no es un modelo de texto) |
| Licencia | no disponible en el repositorio; las fuentes base no declaran licencia salvo `alexhegit/microduck-tug-rocm`, que es Apache-2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna de la red en la informacion disponible: la model card no especifica numero de capas, dimensión de las capas ocultas, tipo de red ni función de activación. Tampoco se indica el número de parámetros ni el esquema de observaciones y acciones. Lo que sí se documenta es el procedimiento de obtencion: el modelo es un `merge` de veinte políticas publicadas por la comunidad (`DenRakEiw`, `alinalabaz`, `rumezhak`, `alexhegit` y el propio `jrubiosainz`), y se etiqueta con `base_model_relation: merge`.

El metodo de busqueda descrito es de tipo *hill climbing* sobre episodios: cada `rating bout` parte del mejor episodio publicado para esa semilla, se modifican unas pocas acciones cerca del final del episodio, se reproduce con el codigo de la Arena y se conserva el cambio si la puntuacion mejora. Las primeras 26 acciones de cada episodio no se tocan. Los episodios del resto de la competicion (todos los `cup bouts`) los juega la red de `microduck-tug-cup8-a66-g66-centre`, un ajuste de `alinalabaz` sobre `rumezhak/microduck-tug-cup7-tug14-search-own`, a su vez construido sobre `DenRakEiw/microduck-songkran-duck-tug14`.

## Capacidades

- Control de política en simulación para la tarea de Tug of War de la Microduck Arena.
- Produccion de acciones de control en el entorno MuJoCo que ejecuta la Arena.
- Reproducción determinista verificada: dos procesos Linux x86_64 independientes con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4 obtuvieron los mismos cinco resultados y la misma traza (véase `x86-replay-receipt.json`).
- Mejora local de episodios ya existentes mediante busqueda sobre las acciones finales.
- Ejecución mediante ONNX Runtime, sin dependencia de un framework de entrenamiento para la inferencia.
- No dispone de generación de texto, razonamiento simbolico, tool calling, capacidades de agente, visión, audio ni multilingüismo.

## Casos de uso

- Evaluación reproducible de políticas en la Microduck Arena: el modelo se carga en el entorno con el runner de la Arena y se comparan las distancias obtenidas en los cinco episodios de rating (media de 169,011072 cm).
- Punto de partida para busqueda local adicional: cualquier autor puede partir de estos episodios y repetir el procedimiento de busqueda sobre las acciones finales para intentar mejorar la marca.
- Investigación sobre metodos de busqueda en políticas de control: sirve como caso de estudio de un metodo de edicion de acciones al final de episodio con validación por reproducción.
- Verificación de reproducibilidad en entornos de simulación: los recibos de replay permiten comprobar que dos ejecuciones independientes producen la misma traza.
- Integración en pipelines de evaluación continua de la Arena: al distribuirse en ONNX, puede cargarse con ONNX Runtime en un runner automatizado sin entorno de entrenamiento.
- Análisis comparativo de políticas de la comunidad: el repositorio documenta qué episodio parte de qué autor y cuánto añade la busqueda propia (entre 0,000012 cm y 0,004667 cm segun la semilla).

## Benchmarks y rendimiento

Los unicos datos disponibles son los resultados de los cinco episodios de rating:

| Episodio | Resultado (cm) | Origen del episodio | Aportación de la busqueda propia (cm) |
|---|---|---|---|
| Seed 1 | 169,07201 | `DenRakEiw/microduck-git-pull-force-v17zs-169009` (169,07144) | 0,000572 |
| Seed 2 | 169,13162 | `DenRakEiw/microduck-git-pull-force-v17zp-169009` (169,12695) | 0,004667 |
| Seed 3 | 168,82381 | `alinalabaz/microduck-tug-rating-v23` (168,82331), busqueda de `alinalabaz` sobre `DenRakEiw/microduck-git-pull-force-v16-169004` | 0,000495 |
| Seed 4 | 169,46990 | `DenRakEiw/microduck-git-pull-force-v17zm-169009` (169,46935) | 0,000554 |
| Seed 5 | 168,55802 | `alinalabaz/microduck-tug-rating-v49` (168,55801) | 0,000012 |
| Media | 169,011072 | — | — |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no se trata de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB y el modelo se carga como grafo ONNX, por lo que la huella real no puede calcularse con los datos publicados.
- GPU recomendadas: no disponible. El modelo se ejecuta con ONNX Runtime 1.24.4 y el entorno de simulación MuJoCo 3.10.0, pero no se documentan dispositivos de prueba concretos.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ONNX Runtime (version 1.24.4 verificada) y el runner de la Microduck Arena; no se documenta soporte para vLLM, llama.cpp, TGI u Ollama.
- Latencia y throughput: no disponibles.
- Entorno de ejecución verificado: Linux x86_64, numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4, en el runner 5 de la Arena.

## Comparativa con modelos similares

| Modelo | Relación con este modelo | Resultado de referencia | Licencia |
|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v49` | Fuente del episodio Seed 5 | 168,55801 cm | no declara licencia |
| `alinalabaz/microduck-tug-rating-v23` | Fuente del episodio Seed 3 | 168,82331 cm | no declara licencia |
| `DenRakEiw/microduck-git-pull-force-v17zm-169009` | Fuente del episodio Seed 4 | 169,46935 cm | no declara licencia |
| `DenRakEiw/microduck-git-pull-force-v17zs-169009` | Fuente del episodio Seed 1 | 169,07144 cm | no declara licencia |
| `DenRakEiw/microduck-git-pull-force-v17zp-169009` | Fuente del episodio Seed 2 | 169,12695 cm | no declara licencia |
| `jrubiosainz/microduck-tug-cup8-a66-g66-centre` | Red usada en los episodios de copa | no disponible | no declara licencia |

No se dispone de datos de parametros, contexto ni licencias completas de estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es solo para simulación: la propia model card indica que no es un controlador para un robot real.
- La licencia no esta disponible. Las fuentes base no declaran licencia y la model card aclara que no se relicencia el trabajo de terceros; solo la obra de `alexhegit` es Apache-2.0 y su texto de licencia se incluye en `NOTICE`. Antes de un uso comercial o de redistribucion conviene revisar los terminos de cada fuente y abrir una discusion en el repositorio en caso de objeción de algun autor.
- Las mejoras aportadas por la busqueda propia son marginales: oscilan entre 0,000012 cm y 0,004667 cm sobre los episodios ya existentes, lo que indica un margen de mejora muy reducido sobre el estado de la técnica publicado.
- La busqueda solo modifica acciones cercanas al final del episodio; las primeras 26 acciones son las de la política de partida.
- El rendimiento fuera del entorno de la Microduck Arena (otras semillas, otras condiciones de simulación o el robot real) no esta documentado.
- El repositorio no presenta descargas ni likes, y tiene un tamano de 0,0 GB, lo que impide verificar el contenido exacto de los pesos desde los metadatos.
- No hay informacion sobre sesgos, idioma ni riesgo de alucinacion, porque no se trata de un modelo de lenguaje.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r276-4a3125bb
- Microduck Arena (espacio de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base destacado: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Fuente Seed 1: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zs-169009
- Fuente Seed 2: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zp-169009
- Fuente Seed 3: https://huggingface.co/alinalabaz/microduck-tug-rating-v23
- Fuente Seed 4: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zm-169009
- Fuente Seed 5: https://huggingface.co/alinalabaz/microduck-tug-rating-v49
- Linaje de la red de copa: https://huggingface.co/alinalabaz/microduck-tug-cup8, https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own, https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Fuente con licencia Apache-2.0: https://huggingface.co/alexhegit/microduck-tug-rocm
