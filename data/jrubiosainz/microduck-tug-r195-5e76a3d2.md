# jrubiosainz/microduck-tug-r195-5e76a3d2

## Resumen

`jrubiosainz/microduck-tug-r195-5e76a3d2` es una política neuronal en formato ONNX publicada para la competición simulada Microduck Arena, concretamente para la prueba de Tug of War (tira y afloja) de robots Microduck. El autor es el usuario de Hugging Face jrubiosainz y el modelo se etiqueta con `pipeline_tag: robotics` y `library_name: microduck`, lo que indica que está pensado para ejecutarse dentro del entorno de simulación de la Arena y no como controlador de un robot físico.

Técnicamente es un *remix* por fusión (*merge*) de veinte políticas previamente publicadas por otros autores (alinalabaz, DenRakEiw, rumezhak, alexhegit y jrubiosainz), a las que se añade una búsqueda propia que modifica unas pocas acciones al final de cada episodio. El resultado se evalúa en cinco semillas ("rating bouts") con distancias entre 168,55801 cm y 169,46936 cm, y una media de 169,009824 cm. La búsqueda propia solo modifica acciones a partir de la acción 26 de cada episodio.

La relevancia de esta ficha es acotada: se trata de un artefacto de competición reproducible (incluye hash SHA-256 de la política y un recibo de repetición en dos procesos Linux x86_64 con NumPy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4), no de un modelo de lenguaje de propósito general. No hay información sobre arquitectura interna, número de parámetros ni longitud de contexto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (política neuronal exportada a ONNX para simulación robótica) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (no aplica: política de control, no modelo de lenguaje) |
| Tipos de cuantización | No disponible; el artefacto se distribuye en ONNX |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible (el autor declara que las fuentes no declaran licencia; el componente de alexhegit es Apache-2.0) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura de la red (capas, dimensiones, tipo de entrada o salida). Sí se documenta el proceso de construcción: el modelo es una fusión (`base_model_relation: merge`) de veinte políticas base, entre ellas `alinalabaz/microduck-tug-rating-v58`, `DenRakEiw/microduck-git-pull-force-v17zj-169009`, `DenRakEiw/microduck-git-pull-force-v17zm-169009`, `alinalabaz/microduck-tug-rating-v23`, `alinalabaz/microduck-tug-rating-v49`, `alinalabaz/microduck-tug-rating-v22`, `alinalabaz/microduck-tug-rating-v21`, `alinalabaz/microduck-tug-rating-v20`, `alinalabaz/microduck-tug-rating-v19`, `alinalabaz/microduck-tug-rating-v7`, `alinalabaz/microduck-tug-cup8`, `DenRakEiw/microduck-git-pull-force-v16-169004`, `DenRakEiw/microduck-git-pull-force-v17-169005`, `DenRakEiw/microduck-git-pull-force-rating-v2-169002`, `DenRakEiw/microduck-songkran-duck-tug14`, `rumezhak/microduck-tug-cup7-tug14-search-own`, `alexhegit/microduck-tug-rocm`, `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2`, `jrubiosainz/microduck-tug-cup7-rocm-acf0caaa` y `jrubiosainz/microduck-tug-cup8-a66-g66-centre`.

El procedimiento de búsqueda descrito por el autor parte del mejor episodio publicado para cada semilla, modifica unas pocas acciones cerca del final del episodio, reproduce el episodio con el código de la Arena y conserva el cambio solo si la puntuación mejora. Las primeras 26 acciones de cada episodio no se tocan. Las ganancias registradas son muy pequeñas: 0,000012 cm en las semillas 2 y 4, 0,000495 cm en la semilla 3, 0,000006 cm en la semilla 5, y la semilla 1 se mantiene sin cambios respecto a la fuente. No se documenta ningún proceso de entrenamiento con RLHF, DPO ni un dataset de texto.

## Capacidades

- Control de política para la prueba Tug of War de Microduck Arena en simulación.
- Ejecución en ONNX Runtime; el autor reporta repetición reproducible en Linux x86_64 con NumPy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4.
- Reproducibilidad verificable: hash SHA-256 de la política `5e76a3d2f8e0ea445aed292ed29a7ee45576c7c8d0d6457cc2f45ccb9e5e1c8d`.
- El resto de episodios (todos los de copa) los juega la red de `jrubiosainz/microduck-tug-cup8-a66-g66-centre`, que es un *fine-tuning* de alinalabaz sobre `rumezhak/microduck-tug-cup7-tug14-search-own`, construido a su vez sobre `DenRakEiw/microduck-songkran-duck-tug14`, con un pequeño ajuste del autor.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes, multilingüismo ni modo de pensamiento.

## Casos de uso

- Evaluación y reproducción de resultados de la Microduck Arena: el modelo permite repetir los cinco episodios de rating y comparar la media de 169,009824 cm frente a otras políticas publicadas.
- Comparación de estrategias de búsqueda: al modificar solo acciones posteriores a la 26, sirve como referencia para medir cuánto margen hay al final de un episodio.
- Referencia para fusiones de políticas (*model merging*): documenta una fusión de veinte modelos con trazabilidad de origen por semilla.
- Auditoría de reproducibilidad: el recibo `x86-replay-receipt.json` y el hash SHA-256 permiten verificar que el artefacto ejecutado coincide con el publicado.
- Integración en pipelines de evaluación de la Arena: al ser ONNX, se puede cargar con ONNX Runtime en un flujo de simulación MuJoCo sin dependencias de entrenamiento.
- Investigación sobre control robótico simulado en entornos de competición: sirve como punto de partida para estudiar qué ganancia marginal aportan ajustes locales al final de una trayectoria.

## Benchmarks y rendimiento

Resultados declarados por el autor en las cinco semillas de rating (distancia en cm):

| Semilla | Resultado (cm) | Origen del episodio | Aportación de la búsqueda propia |
|---|---|---|---|
| Seed 1 | 169,07101 | `alinalabaz/microduck-tug-rating-v58` (169,07101 cm) | Sin cambios |
| Seed 2 | 169,12693 | `DenRakEiw/microduck-git-pull-force-v17zj-169009` (169,12692 cm) | +0,000012 cm |
| Seed 3 | 168,82381 | `alinalabaz/microduck-tug-rating-v23` (168,82331 cm) | +0,000495 cm |
| Seed 4 | 169,46936 | `DenRakEiw/microduck-git-pull-force-v17zm-169009` (169,46935 cm) | +0,000012 cm |
| Seed 5 | 168,55801 | `alinalabaz/microduck-tug-rating-v49` (168,55801 cm) | +0,000006 cm |
| Media | 169,009824 | — | — |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamaño del repositorio es de 0,0 GB y el artefacto es un modelo ONNX de una política de simulación, por lo que el requisito de memoria es previsiblemente bajo, aunque no se publican cifras.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; la evidencia de ejecución aportada es sobre CPU en Linux x86_64 (dos procesos independientes en el *runner* 5 de la Arena).
- Opciones de despliegue: ONNX Runtime 1.24.4 (versión usada en la reproducción) dentro del entorno de simulación MuJoCo 3.10.0 con NumPy 2.4.1; la librería declarada es `microduck`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Resultado en rating (cm) | Licencia | Observaciones |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r195-5e76a3d2` | Política ONNX (fusión + búsqueda) | 169,009824 (media de 5 semillas) | No disponible | Este modelo |
| `alinalabaz/microduck-tug-rating-v58` | Política de rating | 169,07101 (seed 1) | No disponible | Fuente de la semilla 1 |
| `DenRakEiw/microduck-git-pull-force-v17zj-169009` | Política de rating | 169,12692 (seed 2) | No disponible | Fuente de la semilla 2 |
| `DenRakEiw/microduck-git-pull-force-v17zm-169009` | Política de rating | 169,46935 (seed 4) | No disponible | Fuente de la semilla 4 |

El resto de políticas base listadas (por ejemplo `alinalabaz/microduck-tug-rating-v23`, `alinalabaz/microduck-tug-rating-v49`, `rumezhak/microduck-tug-cup7-tug14-search-own`, `alexhegit/microduck-tug-rocm`) no publica en la información disponible un resultado comparable en las mismas cinco semillas.

## Limitaciones y advertencias

- El propio autor indica explícitamente: "Simulation only" y "Not a controller for a real robot". No debe utilizarse en un robot físico.
- La licencia no está declarada. El autor señala que, salvo el trabajo de alexhegit (Apache-2.0), las fuentes no declaran licencia, que no se relicencia nada de ellas y que no se pidió permiso a los autores antes de publicar. Esto supone un riesgo para cualquier uso comercial o redistribución.
- El autor solicita que cualquier autor que se oponga abra una discusión en el repositorio; el estado legal del artefacto es, por tanto, potencialmente controvertido.
- La mejora aportada por la búsqueda propia es marginal (entre 0,000006 cm y 0,000495 cm según la semilla) y solo afecta a acciones posteriores a la 26.
- No hay información sobre sesgos, riesgo de alucinación (no aplica a una política de control), idiomas ni contexto.
- Los resultados se han verificado en un entorno muy concreto (Linux x86_64, NumPy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4); otras versiones o plataformas pueden no reproducir los mismos valores.
- Las etiquetas del repositorio incluyen `region:us`, sin más detalle sobre implicaciones de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r195-5e76a3d2
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Política base principal: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Fuente semilla 1: https://huggingface.co/alinalabaz/microduck-tug-rating-v58
- Fuente semilla 2: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zj-169009
- Fuente semilla 3: https://huggingface.co/alinalabaz/microduck-tug-rating-v23
- Fuente semilla 4: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zm-169009
- Fuente semilla 5: https://huggingface.co/alinalabaz/microduck-tug-rating-v49
- Origen de la política de copa: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Contribución con licencia Apache-2.0: https://huggingface.co/alexhegit/microduck-tug-rocm
