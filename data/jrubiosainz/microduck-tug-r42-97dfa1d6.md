# jrubiosainz/microduck-tug-r42-97dfa1d6

## Resumen
`microduck-tug-r42-97dfa1d6` es una política de control entrenada para la tarea de "Tug of War" dentro de Microduck Arena, un entorno de simulación de robótica impulsado por MuJoCo y gestionado por Pollen Robotics. El modelo lo publica el usuario `jrubiosainz` y se enmarca en la librería `microduck`, con pipeline declarado `robotics` y formato de exportación ONNX.

Se trata de un remix construido por fusión de veinte políticas publicadas por la comunidad (alinalabaz, DenRakEiw, rumezhak, alexhegit y el propio autor). La contribución propia es una búsqueda local que ajusta un conjunto reducido de valores de acción al final de cada combate de rating y conserva el cambio solo si la puntuación en el simulador oficial mejora. El resultado son cinco combates de rating con una media de 169,006956 cm, partiendo de las mejores puntuaciones publicadas para cada semilla.

Su relevancia es acotada pero clara para quien trabaja en robótica simulada: documenta de forma transparente el linaje exacto de cada combinación, la reproducibilidad bit a bit de los resultados en dos procesos independientes (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) y los créditos de cada fuente. No es un modelo de lenguaje ni un controlador para un robot real: el propio autor lo advierte explícitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política exportada a ONNX (no disponible la topología concreta: capas, dimensiones o tipo de red) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de control episódica; se mencionan "combates" con al menos 142 y 26 acciones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible; el modelo es un merge de fuentes de las que solo `alexhegit/microduck-tug-rocm` declara Apache-2.0, el resto no declara licencia |
| Formato de pesos | ONNX (SHA-256 de la política: `97dfa1d6795799ab3e1e6b5d1d6217c4361b8bcd9e2b5df4926fc0c1679e690f`) |
| Libreria / framework | `microduck` (ONNX Runtime 1.24.4 en el runner de la Arena) |
| Pipeline declarado | `robotics` |
| Tarea | Tug of War (Microduck Arena) |

## Arquitectura y entrenamiento
La arquitectura interna de la política no se detalla en la información disponible más allá de indicar que se distribuye como fichero ONNX y que se ejecuta con ONNX Runtime sobre el runner de Microduck Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4). Los tags incluyen `microduck`, `microduck-policy`, `microduck-arena`, `robotics` y `onnx`, lo que confirma que es una política de agente para un entorno simulado, no una red generativa.

El entrenamiento combina dos procedimientos. Por un lado, el modelo es un merge de veinte políticas (relación `merge` declarada en `base_model_relation`), que a su vez encadenan linajes comunitarios: `songkran-duck-tug14` de DenRakEiw, `tug-cup7-tug14-search-own` de rumezhak, `tug-cup8-a66-g66-centre` y variantes ROCm de jrubiosainz, y las series `tug-rating-v7` a `v38` de alinalabaz. Por otro lado, el autor aplica una búsqueda local sobre los combates de rating: modifica unos pocos valores de acción cerca del final de cada combate, lo reproduce con el código de la Arena y conserva el cambio únicamente si la puntuación mejora. Las primeras 26 acciones de cada combate no se tocan. Las ganancias reportadas son muy heterogéneas: 0,000006 cm en la semilla 5 frente a 142 valores de acción ajustados en la semilla 2 manteniendo el mismo score.

## Capacidades
- Control de política para la tarea Tug of War en el simulador Microduck Arena.
- Salida de acciones sobre un horizonte episódico; la documentación menciona ajustes sobre posiciones concretas del vector de acción (por ejemplo, 15 y 142 valores ajustados en distintas semillas).
- Combinación de múltiples políticas fuente mediante fusión (`merge`) de veinte modelos base.
- Ejecución en CPU sobre ONNX Runtime, sin necesidad de GPU dedicada.
- Simulación mediante MuJoCo 3.10.0 con numpy 2.4.1 en el runner oficial.
- Determinismo verificado: dos procesos Linux x86_64 separados produjeron los mismos cinco resultados y la misma traza.
- No dispone de generación de texto, visión, audio, tool calling, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso
- Evaluación de políticas en Microduck Arena: ejecutar el modelo contra los combates de rating de las cinco semillas para reproducir la media de 169,006956 cm y comprobar el determinismo sobre ONNX Runtime con el runner oficial.
- Reinicio de experimentos de búsqueda local sobre combates: el autor deja explícito qué valores se han modificado y cuál es el estado previo, de modo que un investigador puede revertir los ajustes o continuarlos a partir de los primeros 26 pasos intactos.
- Punto de partida para nuevas fusiones de políticas: al ser un merge de veinte modelos, sirve como nodo central de linaje al que contribuyen variantes de alinalabaz, DenRakEiw, rumezhak y jrubiosainz.
- Análisis de mejora marginal en optimización de control: las ganancias documentadas (0,000006 a 0,000489 cm en tres de las semillas) permiten estudiar el coste computacional de la búsqueda local frente a su retorno en métrica final.
- Auditoría de trazabilidad de modelos comunitarios: el fichero `NOTICE` y el `x86-replay-receipt.json` aportan revisión exacta de cada fuente y evidencia reproducible de los cinco combates.
- Entrada de referencia para la categoría "rating" en la Arena: las puntuaciones reportadas (169,05816; 169,12675; 168,82380; 169,46830; 168,55777) definen un listón cuantitativo frente al que medir nuevas políticas.

## Benchmarks y rendimiento

| Semilla | Puntuacion (cm) | Fuente de partida | Diferencia aportada |
|---|---|---|---|
| Seed 1 | 169,05816 | `alinalabaz/microduck-tug-rating-v35` (169,05816 cm) | mismo score; 15 valores de acción ajustados |
| Seed 2 | 169,12675 | `DenRakEiw/microduck-git-pull-force-v17b-169006` (169,12675 cm) | mismo score; 142 valores de acción ajustados |
| Seed 3 | 168,82380 | `alinalabaz/microduck-tug-rating-v23` (168,82331 cm) | +0,000489 cm |
| Seed 4 | 169,46830 | `DenRakEiw/microduck-git-pull-force-v17i-169006` (169,46826 cm) | +0,000036 cm |
| Seed 5 | 168,55777 | `alinalabaz/microduck-tug-rating-v38` (168,55776 cm) | +0,000006 cm |
| Media | 169,006956 | — | — |

Verificación: dos procesos Linux x86_64 independientes en el runner 5 de la Arena con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4 obtuvieron los mismos cinco resultados y la misma traza. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K y similares) en la información disponible, y no resultan aplicables al tratarse de una política de control.

## Requisitos de hardware
- VRAM estimada: no disponible; la política no requiere aceleración gráfica específica y el autor reporta ejecución en un runner Linux x86_64 con ONNX Runtime.
- GPU recomendadas: no disponibles; el entorno de referencia documentado es CPU con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4.
- Encaje en GPU de consumo: no se determina en la información disponible; al ejecutarse sobre ONNX Runtime y con simulación MuJoCo, la carga dominante cabe esperar que recaiga en el simulador, pero no se aportan cifras.
- Opciones de despliegue: ONNX Runtime 1.24.4 sobre la librería `microduck`; la exportación en ONNX permite otros runtimes compatibles, aunque no se ha verificado en ellos.
- Latencia y throughput: no disponibles. El único dato operativo es que la traza de la política es determinista entre ejecuciones en el runner 5 de la Arena.
- Tamaño del repositorio: 0,0 GB reportado en Hugging Face, coherente con un artefacto ONNX pequeño cuya memoria exacta no se detalla.

## Comparativa con modelos similares

| Modelo | Tipo | Fuente | Relacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r42-97dfa1d6` | Política Tug of War (ONNX) | Este repositorio | Fusion de 20 modelos | No disponible (solo `alexhegit/microduck-tug-rocm` declara Apache-2.0) | Publicado en Hugging Face (0 descargas, 0 likes) |
| `alinalabaz/microduck-tug-rating-v35` | Política Tug of War | Autor comunitario | Modelo base (Seed 1) | No declarada | Publicado en Hugging Face |
| `DenRakEiw/microduck-git-pull-force-v17b-169006` | Política Tug of War | Autor comunitario | Modelo base (Seed 2) | No declarada | Publicado en Hugging Face |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Política Tug of War | Autor comunitario | Ancestro del linaje de "cup" | No declarada | Publicado en Hugging Face |
| `alexhegit/microduck-tug-rocm` | Política Tug of War | Autor comunitario | Modelo base | Apache-2.0 | Publicado en Hugging Face |

Todos los modelos comparables operan sobre la misma Arena y no exponen arquitecturas ni resultados de benchmark adicionales en la información disponible. La ventaja cuantitativa de esta variante frente a las fuentes inmediatas de cada semilla es pequeña y está documentada semilla a semilla en la tabla de benchmarks.

## Limitaciones y advertencias
- Aviso explícito del autor: "Simulation only", "Not a controller for a real robot". No debe utilizarse como controlador físico.
- Licencia no disponible: el propio autor declara que las fuentes no declaran licencia y que solo `alexhegit/microduck-tug-rocm` es Apache-2.0. El resto del trabajo no se relicencia; antes de usar en producción o redistribuir conviene acudir a los repositorios de origen y al fichero `NOTICE`.
- El autor reconoce que no contactó previamente con los autores de los modelos base y ofrece abrir discusión en el repositorio si alguno manifiesta objeción.
- Las ganancias de la búsqueda local son marginales en varias semillas (0,000006 cm, 0,000036 cm, 0,000489 cm) y nulas en las semillas 1 y 2, donde se ajustaron valores de acción sin mejorar la puntuación.
- Las primeras 26 acciones de cada combate no se han optimizado, por lo que los cambios se concentran al final del episodio.
- Reproducibilidad verificada únicamente en el entorno declarado (Linux x86_64, numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4, runner 5); otros runtimes o versiones no se documentan.
- Sin estadísticas de uso ni resultados de benchmark más allá de los cinco combates de rating; repositorio con 0 descargas y 0 likes en Hugging Face.
- No existe información sobre sesgos, capacidades lingüísticas ni riesgos de alucinación, porque el modelo no es de texto ni generativo: no consta información al respecto, no aplica.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r42-97dfa1d6
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelos base citados:
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v35
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v23
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v38
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v7
  - https://huggingface.co/alinalabaz/microduck-tug-cup8
  - https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17b-169006
  - https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17i-169006
  - https://huggingface.co/DenRakEiw/microduck-git-pull-force-v16-169004
  - https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17-169005
  - https://huggingface.co/DenRakEiw/microduck-git-pull-force-rating-v2-169002
  - https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
  - https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
  - https://huggingface.co/alexhegit/microduck-tug-rocm
  - https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
  - https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2
  - https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-acf0caaa
- No se han encontrado en la información disponible papers, blogs, demos ni repositorios adicionales.
