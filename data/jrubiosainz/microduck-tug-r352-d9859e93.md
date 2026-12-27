# jrubiosainz/microduck-tug-r352-d9859e93

## Resumen

`microduck-tug-r352-d9859e93` es una política de control para robótica simulación, publicada por el usuario `jrubiosainz` en Hugging Face, destinada específicamente a la prueba de "Tug of War" de la Microduck Arena (un espacio de competición gestionado por pollen-robotics). No es un modelo de lenguaje ni un controlador para un robot real: se trata de una red neuronal de política que genera acciones de control en un entorno simulado, empaquetada en formato ONNX.

El modelo es un "remix" o fusión (merge) de veinte checkpoints previos de otros autores (alinalabaz, DenRakEiw, rumezhak, alexhegit y el propio jrubiosainz), sobre los que el autor ha aplicado una búsqueda local que ajusta unas pocas acciones al final de cada combate. El resultado declarado son cinco puntuaciones de "bout" (una por semilla) con una media de 169,011554 cm, ligeramente superiores a las de sus predecesores.

Es relevante ahora únicamente en el contexto de la Microduck Arena, una competición de políticas de robótica simulada. El repositorio no publica información sobre arquitectura interna, número de parámetros, contexto, idiomas ni licencia, y su tamaño declarado es de 0,0 GB (lo que sugiere que los pesos pueden no estar subidos o ser muy pequeños).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (red de política para robótica simulada; se distribuye como ONNX) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no aplica; no es un modelo de lenguaje) |
| Licencia | No disponible (las fuentes declaran mayoritariamente "sin licencia"; `alexhegit` es Apache-2.0) |
| Formato de pesos | ONNX (librería `microduck`) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna de la red (capas, dimensiones, tipo de red neuronal, entrada/salida). Lo que sí indica la model card es que el modelo es una fusión (`base_model_relation: merge`) de veinte políticas previas, y que el autor aplicó una búsqueda sobre las acciones finales de cada combate: concretamente, las primeras 26 acciones de cada bout no se modifican y solo se ajustan "unos pocos valores de acción cerca del final" del combate. Cuando la replay sobre el código de la Arena con esos ajustes puntúa mejor, se conserva el cambio.

Para el resto de combates (todos los de copa) se emplea la red de `microduck-tug-cup8-a66-g66-centre` del propio autor, que es un fine-tuning de alinalabaz sobre `tug-cup7-tug14-search-own` de rumezhak, que a su vez se basa en `songkran-duck-tug14` de DenRakEiw. La model card indica que la comprobación se realizó en dos procesos Linux x86_64 independientes sobre el "runner 5" de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4), obteniendo los mismos cinco resultados y la misma traza; se referencia un archivo `x86-replay-receipt.json` como evidencia (no se incluye su contenido en la información disponible).

## Capacidades

- Generación de acciones de control en el entorno simulado de Tug of War de la Microduck Arena.
- Ejecución reproducible en dos procesos Linux x86_64 independientes (según la model card).
- Integración mediante ONNX Runtime (versión de referencia 1.24.4) y el entorno MuJoCo (3.10.0).
- Ajuste fino local de acciones en los tramos finales de cada bout (primeras 26 acciones intactas).
- No se declaran capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes.
- No se declara soporte multilingüe (no aplica, no es un modelo de lenguaje).

## Casos de uso

- Participación en la Microduck Arena (Tug of War): el modelo sirve como participante en el espacio de competición de pollen-robotics, donde las políticas se evalúan por la distancia (en cm) que consiguen en cada "bout".
- Reproducción experimental de políticas simuladas: los resultados por semilla (169,07 cm; 169,13 cm; 168,82 cm; 169,47 cm; 168,56 cm) permiten comparar frente a otros checkpoints publicados.
- Estudio de optimización de acciones: dado que solo se ajustan unas pocas acciones finales, el modelo es útil como caso de estudio de búsqueda local sobre trayectorias.
- Benchmark de pipelines de inferencia ONNX + MuJoCo: puede servir como test reproducible con versiones fijadas (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4).
- Pruebas de reproducibilidad deterministic en Linux x86_64: la model card documenta la verificación en dos procesos independientes.
- No se recomienda su uso fuera de la simulación: la propia model card advierte explícitamente de que no es un controlador para robot real.

## Benchmarks y rendimiento

| Bout (semilla) | Puntuación (cm) | Origen | Incremento por búsqueda |
|---|---|---|---|
| Seed 1 | 169,07264 | `git-pull-force-v17zs-169009` (DenRakEiw) | +0,001204 cm |
| Seed 2 | 169,13317 | `tug-rating-v66` (alinalabaz) | +0,000662 cm |
| Seed 3 | 168,82390 | `tug-rating-v69` (alinalabaz) | +0,000054 cm |
| Seed 4 | 169,47002 | `git-pull-force-v17zm-169009` (DenRakEiw) | +0,000668 cm |
| Seed 5 | 168,55804 | `git-pull-force-v17zt-169011` (DenRakEiw) | mismo valor, 25 acciones ajustadas |
| **Media** | **169,011554** | | |

No hay datos de benchmarks de MMLU, HumanEval, GSM8K ni equivalentes (no es un modelo de lenguaje).

## Requisitos de hardware

- VRAM estimada: no disponible (el tamaño del repositorio es 0,0 GB; no se publican pesos ni parámetros).
- GPU recomendadas: no disponibles.
- Cabe en GPU de consumo: no hay información que permita confirmarlo; al ser una política ONNX pequena (no publicada), en principio podría ejecutarse en CPU, pero no está verificado.
- Opciones de despliegue: ONNX Runtime (versión de referencia 1.24.4) sobre numpy 2.4.1 y MuJoCo 3.10.0, según la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Puntuación media (Arena) | Licencia |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r352-d9859e93` | no disponible | no aplica | 169,011554 cm | no disponible |
| `DenRakEiw/microduck-git-pull-force-v17zs-169009` | no disponible | no aplica | 169,07144 cm (base del Seed 1) | no disponible |
| `alinalabaz/microduck-tug-rating-v66` | no disponible | no aplica | 169,13251 cm (base del Seed 2) | no disponible |
| `alinalabaz/microduck-tug-rating-v69` | no disponible | no aplica | 168,82384 cm (base del Seed 3) | no disponible |

Los valores anteriores son los declarados como origen en la propia model card; el modelo presente solo aporta mejoras marginales (inferiores a 0,0013 cm) sobre la mayoría de ellos y una puntuación idéntica en el Seed 5. No hay datos de parámetros ni de contexto porque no se han publicado.

## Limitaciones y advertencias

- Es un modelo exclusivamente de simulación: la model card advierte de forma explícita que no es un controlador para un robot real.
- Las mejoras respecto a los modelos base son muy pequenas (entre 0,000054 cm y 0,001204 cm en la mayoría de las semillas, y nula en el Seed 5), por lo que su utilidad práctica es limitada fuera de la competición.
- No se publica licencia propia; las fuentes de las que deriva no declaran licencia salvo `alexhegit`, cuya obra es Apache-2.0. La model card indica que no se ha relicenciado el trabajo de terceros y que no se pidió permiso a los autores originales, ofreciendo abrir discusiones si alguien objeta.
- No hay información sobre sesgos, riesgo de alucinación ni limitaciones de idioma (no aplica, al no ser un modelo de lenguaje).
- El repositorio declara un tamano de 0,0 GB y no contiene documentación sobre arquitectura, parámetros ni cuantizaciones, lo que impide auditar el modelo directamente a partir de esta ficha.
- La reproducibilidad documentada se limita a Linux x86_64 con versiones específicas de numpy, MuJoCo y ONNX Runtime; otros entornos no están verificados.

## Enlaces

- [Hugging Face: jrubiosainz/microduck-tug-r352-d9859e93](https://huggingface.co/jrubiosainz/microduck-tug-r352-d9859e93)
- [Microduck Arena (Space de pollen-robotics)](https://huggingface.co/spaces/pollen-robotics/microduck-arena)
- [alexhegit/microduck-tug-rocm](https://huggingface.co/alexhegit/microduck-tug-rocm)
- [DenRakEiw/microduck-songkran-duck-tug14](https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14)
- [rumezhak/microduck-tug-cup7-tug14-search-own](https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own)
- [alinalabaz/microduck-tug-cup8](https://huggingface.co/alinalabaz/microduck-tug-cup8)
- [alinalabaz/microduck-tug-rating-v66](https://huggingface.co/alinalabaz/microduck-tug-rating-v66)
- [alinalabaz/microduck-tug-rating-v69](https://huggingface.co/alinalabaz/microduck-tug-rating-v69)
- [jrubiosainz/microduck-tug-cup8-a66-g66-centre](https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre)
