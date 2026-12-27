# jrubiosainz/microduck-tug-r312-c7e5c9b4

## Resumen

`jrubiosainz/microduck-tug-r312-c7e5c9b4` es una política de control entrenada para la competición Tug of War de la Microduck Arena, un entorno de simulación gestionado por Pollen Robotics en Hugging Face Spaces. No es un modelo de lenguaje ni un controlador de robot real: la propia model card advierte explícitamente que se trata de un artefacto de simulación ("Simulation only. Not a controller for a real robot").

El modelo es un remix construido por `jrubiosainz` a partir de veinte políticas publicadas por otros autores (`alinalabaz`, `DenRakEiw`, `rumezhak`, `alexhegit` y `GinDuck`), combinadas mediante fusión de pesos (`base_model_relation: merge`). Sobre cada una de las cinco "rating bouts" (combates de puntuación, uno por semilla) se parte del mejor resultado publicado y se aplica una búsqueda propia que ajusta únicamente las acciones finales del combate.

La relevancia de esta ficha es acotada: se trata de un experimento de optimización local sobre políticas de robótica simulada, con ganancias de centésimas de centímetro (entre 0,000018 y 0,000960 cm por bout) sobre las políticas de partida. El repositorio tiene 0 descargas, 0 likes y un tamaño de 0,0 GB en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (política neuronal de control; el autor no detalla la topología interna) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es una arquitectura MoE) |
| Longitud de contexto | No aplica (política de control robótico, sin ventana de contexto textual) |
| Tipos de cuantizacion | No disponible; el artefacto se distribuye como política en formato ONNX |
| Idiomas soportados | No aplica (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | No disponible para este repositorio; la card indica que las fuentes de `alexhegit` son Apache-2.0 y que el resto de fuentes no declaran licencia |
| Formato de pesos | ONNX (etiqueta `onnx`); política identificada por SHA-256 `c7e5c9b4c139fb54a2cb05ccd6c7fe3efaf39343abed76056cd3d8592a6dc2a1` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura de la red de la política: solo indica que es una política (`microduck-policy`) ejecutable con ONNX Runtime 1.24.4 y evaluada en el runner 5 de la Arena con numpy 2.4.1 y MuJoCo 3.10.0. El `library_name` declarado es `microduck`, una librería específica del entorno Microduck, y el `pipeline_tag` es `robotics`.

El proceso de construcción es una fusión de veinte modelos base (`base_model_relation: merge`) seguida de una búsqueda local sobre las acciones de cada combate. La política resultante se evalúa con el código propio de la Arena y solo se conserva una modificación si la puntuación mejora. El autor especifica que las primeras 26 acciones de cada combate quedan intactas y que solo se modifican unas pocas acciones cercanas al final; en la semilla 5 se ajustaron 25 valores de acción sin cambio en la puntuación. Los combates que no son de rating (todos los de copa) los juega la red de `jrubiosainz/microduck-tug-cup8-a66-g66-centre`, que es un fine-tuning de `alinalabaz` sobre `rumezhak/microduck-tug-cup7-tug14-search-own`, a su vez construido sobre `DenRakEiw/microduck-songkran-duck-tug14`.

Como evidencia de reproducibilidad, el autor reporta que dos procesos separados en Linux x86_64 produjeron los mismos cinco resultados y la misma traza, documentado en `x86-replay-receipt.json`.

## Capacidades

- Control de la política en el entorno simulado de Tug of War de la Microduck Arena.
- Fusión de políticas y búsqueda local de ajustes de acciones sobre los combates de rating.
- Reproducibilidad verificada por SHA-256 de la política y traza de replay en dos procesos independientes.
- Ejecución mediante ONNX Runtime sobre MuJoCo.
- No dispone de generación de texto, razonamiento simbólico, código, matemáticas, visión ni audio.
- No dispone de tool calling, function calling, modo agente ni razonamiento multi-paso.
- No dispone de capacidades multilingües.

## Casos de uso

- Reproducción de resultados en la Microduck Arena: el artefacto permite a un investigador replicar los cinco combates de rating con el mismo stack (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) y verificar la traza publicada frente al SHA-256 declarado.
- Estudio de optimización por búsqueda local sobre políticas existentes: sirve como referencia metodológica para analizar cuánto margen hay ajustando solo las últimas acciones de un episodio (en este caso, ganancias de entre 0,000018 y 0,000960 cm).
- Línea base para fusiones de políticas (`merge`): al estar construido como mezcla de veinte modelos, es un punto de partida útil para experimentos de model merging en robótica simulada.
- Comparación de políticas de rating entre autores: la tabla de la model card atribuye cada bout a su fuente original (`DenRakEiw`, `alinalabaz`), lo que permite medir la aportación incremental de cada contribución.
- Verificación de infraestructura de evaluación: la repetición con dos procesos separados valida el determinismo del runner 5 de la Arena, útil para equipos que diseñan sus propios pipelines de evaluación de políticas.
- Banco de pruebas para investigación sobre Tug of War simulado: el modelo contribuye a un ecosistema público de políticas comparables en la misma tarea y las mismas condiciones de simulación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los únicos números publicados son los resultados de la competición Tug of War de la propia Microduck Arena:

| Rating bout | Longitud (cm) | Fuente de partida | Ganancia de la búsqueda propia |
|---|---|---|---|
| Seed 1 | 169,07240 | `DenRakEiw/git-pull-force-v17zs-169009` (169,07144 cm) | +0,000960 cm |
| Seed 2 | 169,13252 | `alinalabaz/tug-rating-v66` (169,13251 cm) | +0,000018 cm |
| Seed 3 | 168,82381 | `alinalabaz/tug-rating-v23` sobre `DenRakEiw/git-pull-force-v16-169004` (168,82331 cm) | +0,000495 cm |
| Seed 4 | 169,47001 | `DenRakEiw/git-pull-force-v17zm-169009` (169,46935 cm) | +0,000662 cm |
| Seed 5 | 168,55804 | `DenRakEiw/git-pull-force-v17zt-169011` (168,55804 cm) | mismo resultado, 25 valores de acción ajustados |

La media de los cinco combates declarada por el autor es de 169,011357 cm.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamaño del repositorio es de 0,0 GB y la política no publica conteo de parámetros).
- GPU recomendadas: no disponible; el autor valida el artefacto con ONNX Runtime 1.24.4 en Linux x86_64, sin indicar acelerador hardware.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ONNX Runtime 1.24.4 sobre el entorno Microduck; la evaluación se hizo con numpy 2.4.1 y MuJoCo 3.10.0.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento (media rating) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r312-c7e5c9b4` | Política ONNX (fusión + búsqueda) | No aplica | 169,011357 cm (según el autor) | No disponible | Pública en HF; 0 descargas, 0 likes |
| `jrubiosainz/microduck-tug-cup8-a66-g66-centre` | Política ONNX | No aplica | No disponible | No disponible | Pública en HF |
| `DenRakEiw/microduck-git-pull-force-v17zs-169009` | Política (fuente directa de Seed 1) | No aplica | 169,07144 cm (según la card) | No declarada | Pública en HF |
| `alinalabaz/microduck-tug-rating-v66` | Política (fuente directa de Seed 2) | No aplica | 169,13251 cm (según la card) | No declarada | Pública en HF |

Las cifras de los modelos comparados provienen de la propia model card de `jrubiosainz`; no se han verificado de forma independiente.

## Limitaciones y advertencias

- El propio autor advierte: "Simulation only. Not a controller for a real robot." No debe utilizarse en un robot físico.
- Los modelos base son obra de otros autores (`alinalabaz`, `DenRakEiw`, `rumezhak`, `GinDuck` y `alexhegit`) y el autor reconoce que no solicitó permiso antes de publicar la fusión.
- Licencias: `alexhegit` publicó su trabajo bajo Apache-2.0, con el texto de la licencia incluido; el resto de fuentes no declara licencia. El autor indica que no relicencia el trabajo de terceros y que atenderá objeciones mediante una discusión en el repositorio.
- El repositorio no declara licencia propia ni idiomas, y la model card no incluye información sobre arquitectura ni número de parámetros.
- La mejora sobre las políticas de partida es mínima (entre 0,000018 y 0,000960 cm por combate), por lo que no debe interpretarse como una mejora sustancial de rendimiento.
- La reproducibilidad declarada se limita a dos procesos en Linux x86_64 sobre el runner 5 de la Arena con versiones concretas de numpy (2.4.1), MuJoCo (3.10.0) y ONNX Runtime (1.24.4); otros entornos no están verificados.
- Los combates de copa (no de rating) los juega una red distinta (`microduck-tug-cup8-a66-g66-centre`), no la política de rating descrita aquí.
- Sesgos conocidos y riesgo de alucinación: no aplica directamente por tratarse de una política de control, pero no hay análisis publicado sobre sensibilidad del modelo a variaciones de simulación o condiciones no vistas.
- No hay información disponible sobre latencia, throughput, consumo de memoria ni coste de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r312-c7e5c9b4
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Política base principal: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Fuente de Seed 1: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zs-169009
- Fuente de Seed 2: https://huggingface.co/alinalabaz/microduck-tug-rating-v66
- Fuente de Seed 3: https://huggingface.co/alinalabaz/microduck-tug-rating-v23 y https://huggingface.co/DenRakEiw/microduck-git-pull-force-v16-169004
- Fuente de Seed 4: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zm-169009
- Fuente de Seed 5: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zt-169011
- Origen de la cadena de fine-tuning de la política de copa: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own y https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Contribución bajo Apache-2.0: https://huggingface.co/alexhegit/microduck-tug-rocm
