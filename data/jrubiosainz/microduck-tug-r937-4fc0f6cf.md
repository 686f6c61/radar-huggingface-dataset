# jrubiosainz/microduck-tug-r937-4fc0f6cf

## Resumen

`microduck-tug-r937-4fc0f6cf` es una política neuronal publicada en Hugging Face por el usuario jrubiosainz, orientada al entorno de simulación Microduck Arena en la disciplina Tug of War (tirar de la cuerda). No se trata de un modelo de lenguaje, sino de una policy de robótica simulada que genera secuencias de acciones de control a partir de observaciones del entorno, exportada en formato ONNX y etiquetada con el pipeline `robotics` y la librería `microduck`.

El modelo es un remix construido por fusión de pesos de una veintena de políticas previas de otros autores (alinalabaz, DenRakEiw, rumezhak, alexhegit y el propio jrubiosainz), según el campo `base_model` con relación `merge`. Sobre esa base, el autor aplica una búsqueda local que modifica un número reducido de valores de acción al final de cada combate de rating y conserva el cambio solo si mejora la puntuación medida en el código oficial de la Arena.

Su relevancia es acotada pero concreta: documenta un resultado verificado de 169,642003 cm de media en cinco combates de rating, con hash de la política (`4fc0f6cf...`) y reproducción confirmada en dos procesos Linux x86_64 independientes con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4. El repositorio ocupa 0,0 GB y registra 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (política neuronal para simulación robótica; red cuyas capas no se detallan en la información disponible) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es un modelo MoE según la información disponible) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; la política opera por pasos de simulación y los 26 primeros valores de acción de cada combate quedan sin tocar) |
| Tipos de cuantización | No disponible (se distribuye como artefacto ONNX) |
| Idiomas soportados | No disponible (no aplica: salida numérica de acciones, no texto) |
| Licencia | No disponible en el repositorio; el autor indica que las fuentes no declaran licencia salvo el trabajo de alexhegit, bajo Apache-2.0 |
| Formato de pesos | ONNX (biblioteca `microduck`; SHA-256 `4fc0f6cfac8ac7b2f751e1e226c4fbf34dde50680cde853cdece3ed0bf1e4098`) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna de la red (número de capas, dimensión de las representaciones, tipo de bloque ni función de activación). Lo que sí se detalla es el procedimiento de construcción: el modelo resulta de fusionar veinte políticas base y de aplicar una búsqueda local sobre los valores de acción de los combates. Cada combate de rating parte de la mejor participación publicada para esa semilla, y la búsqueda del autor altera únicamente unas pocas acciones cerca del final del combate, manteniendo el cambio si la puntuación sube al reproducirlo con el código de la Arena.

Para los combates de copa, la red empleada es la de `jrubiosainz/microduck-tug-cup8-a66-g66-centre`, que a su vez es un ajuste fino de alinalabaz sobre `rumezhak/microduck-tug-cup7-tug14-search-own`, construida sobre `DenRakEiw/microduck-songkran-duck-tug14`, con un pequeño ajuste adicional del autor. No se indica entrenamiento con RLHF, DPO ni datos de texto; el histórico de revisiones y contribuciones de cada fuente aparece listado en el archivo `NOTICE` del repositorio.

## Capacidades

- Generación de acciones de control para el entorno de simulación Microduck Arena, concretamente en la tarea Tug of War.
- Reproducibilidad verificada: la política produce los mismos cinco resultados y la misma traza en dos procesos Linux x86_64 independientes.
- Puntuación documentada por semilla en los combates de rating: Seed 1 con 169,71931 cm; Seed 2 con 169,23400 cm; Seed 3 con 169,62762 cm; Seed 4 con 170,30734 cm; Seed 5 con 169,32175 cm.
- Mejora incremental medible frente a los modelos fuente en cuatro de las cinco semillas (por ejemplo, +0,832790 cm en Seed 4 respecto a `alinalabaz/tug-rating-v116`, y +0,101489 cm en Seed 2 respecto a `alinalabaz/tug-rating-v66`); en Seed 3 la puntuación se mantiene y en Seed 5 se conserva el mismo valor con 47 valores de acción ajustados.
- Ejecución mediante ONNX Runtime sobre MuJoCo, con dependencias versionadas (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni multilingüismo, por tratarse de una política de control numérico.

## Casos de uso

- Participación en la Microduck Arena: el artefacto está pensado para inscribirse en los combates de Tug of War del espacio `pollen-robotics/microduck-arena`, cargando la política ONNX en el runner de la Arena.
- Reproducción de resultados de investigación: el hash y el archivo `x86-replay-receipt.json` permiten verificar de forma independiente los cinco combates de rating en un entorno equivalente.
- Estudio de métodos de búsqueda local sobre políticas ya entrenadas: el repositorio documenta un esquema de mutación de acciones sesgado al tramo final del episodio, dejando intactos los 26 primeros valores de acción.
- Experimentos de fusión de modelos (`merge`): con veinte modelos base declarados, sirve como caso práctico para analizar cómo componer políticas heterogéneas y medir el efecto en la métrica de distancia.
- Banco de pruebas de infraestructura ONNX/MuJoCo: las versiones de librerías indicadas permiten fijar un entorno reproducible en el que validar el pipeline de inferencia y la determinista ejecución de políticas.
- Auditoría de procedencia de modelos: el archivo `NOTICE` recopila las revisiones exactas de cada fuente, útil para trazabilidad de artefactos derivados.
- Evaluación comparativa de políticas de Tug of War: los valores por semilla y la media (169,642003 cm) permiten contrastar contra otras entradas de la Arena.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos resultados cuantitativos son los del propio autor en los cinco combates de rating de la Arena:

| Semilla | Distancia (cm) | Fuente de partida | Aportación de la búsqueda |
|---|---|---|---|
| Seed 1 | 169,71931 | `alinalabaz/tug-rating-v123` (169,71912 cm) | +0,000197 cm |
| Seed 2 | 169,23400 | `alinalabaz/tug-rating-v66` (169,13251 cm) | +0,101489 cm |
| Seed 3 | 169,62762 | `alinalabaz/tug-rating-v144` (169,62762 cm) | sin cambios |
| Seed 4 | 170,30734 | `alinalabaz/tug-rating-v116` (169,47455 cm) | +0,832790 cm |
| Seed 5 | 169,32175 | `alinalabaz/tug-rating-v142` (169,32175 cm) | mismo score, 47 valores de acción ajustados |
| Media | 169,642003 | — | — |

No se informa de latencia, throughput ni métricas de otro tipo.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 0,0 GB y el reparto de memoria de la política ONNX no se detalla.
- GPU recomendadas: no disponibles en la documentación del autor. La validación oficial se realizó en procesos Linux x86_64 con ONNX Runtime 1.24.4, sin especificar acelerador.
- Ejecución en GPU de consumo: no confirmada. Algunos modelos base de la cadena de fusión incluyen la etiqueta `rocm` (por ejemplo, `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2` y `alexhegit/microduck-tug-rocm`), lo que indica ejecuciones previas en hardware AMD con ROCm, pero el modelo analizado no aclara su configuración.
- Opciones de despliegue: ONNX Runtime como vía documentada; también MuJoCo como simulador. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no resultan aplicables a este tipo de artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Papel | Distancia en rating (cm) | Licencia | Disponibilidad |
|---|---|---|---|---|
| `microduck-tug-r937-4fc0f6cf` | Remix propio sobre veinte base models | Media 169,642003 (Seed 4: 170,30734) | No disponible; hereda Apache-2.0 solo de alexhegit | Repositorio Hugging Face, 0 descargas |
| `alinalabaz/microduck-tug-rating-v116` | Base para Seed 4 | 169,47455 | No declarada | Pública |
| `alinalabaz/microduck-tug-rating-v144` | Base para Seed 3 | 169,62762 | No declarada | Pública |
| `alinalabaz/microduck-tug-rating-v123` | Base para Seed 1 | 169,71912 | No declarada | Pública |
| `jrubiosainz/microduck-tug-cup8-a66-g66-centre` | Red para combates de copa | No disponible en la información | No declarada | Pública |

No se dispone de parámetros ni de longitud de contexto de ninguna de estas políticas, por lo que la comparación se limita a la métrica de distancia y a la procedencia. El tamaño del artefacto (0,0 GB) es el dato de compacidad que se puede contrastar entre entradas.

## Limitaciones y advertencias

- El propio autor advierte: "Simulation only. Not a controller for a real robot". La política no está validada ni pensada para un Microduck físico.
- Especialización estrecha: solo cubre la tarea Tug of War del Microduck Arena; no resuelve otras tareas ni generaliza a entornos distintos.
- Búsqueda local de alcance limitado: los ajustes afectan a pocas acciones situadas al final de cada combate y los 26 primeros valores de acción de cada episodio quedan sin tocar, lo que sugiere poca generalización fuera de las semillas evaluadas.
- Licencias de las fuentes: salvo el trabajo de alexhegit (Apache-2.0), los modelos base no declaran licencia. El autor indica que no ha relicenciado ese contenido y que no contactó con los autores antes de publicar la entrada; cualquier uso comercial debería resolverse antes con cada autor.
- Procedencia de la entrada: no se indica licencia para este repositorio en concreto, ni idioma ni parámetros, lo que limita su reutilización formal en producción.
- Riesgo de sobreajuste a la métrica: las mejoras documentadas oscilan entre 0,000197 cm y 0,832790 cm y se miden sobre cinco semillas; no hay evidencia de mejora en semillas no vistas.
- Trazabilidad: la reproducibilidad depende de fijar versiones concretas de numpy, MuJoCo y ONNX Runtime; otras combinaciones podrían variar los resultados.

## Enlaces

- Repositorio del modelo: https://huggingface.co/jrubiosainz/microduck-tug-r937-4fc0f6cf
- Microduck Arena (espacio de evaluación): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Base para combates de copa: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Bases de la cadena de copa: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own y https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Base con licencia Apache-2.0: https://huggingface.co/alexhegit/microduck-tug-rocm
- Bases de los combates de rating: https://huggingface.co/alinalabaz/microduck-tug-rating-v123, https://huggingface.co/alinalabaz/microduck-tug-rating-v66, https://huggingface.co/alinalabaz/microduck-tug-rating-v144, https://huggingface.co/alinalabaz/microduck-tug-rating-v116, https://huggingface.co/alinalabaz/microduck-tug-rating-v142
