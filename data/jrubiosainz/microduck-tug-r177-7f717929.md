# jrubiosainz/microduck-tug-r177-7f717929

## Resumen

`microduck-tug-r177-7f717929` es una política de control para el entorno de simulación Tug of War de la Microduck Arena, un espacio de Hugging Face orientado a robótica educativa y de investigación. Lo publica el usuario `jrubiosainz` y se distribuye en formato ONNX con la librería `microduck` y el pipeline `robotics`, lo que lo sitúa fuera de la categoría de modelos de lenguaje: no genera texto ni razona en lenguaje natural, sino que produce acciones de control para un robot simulado en MuJoCo.

El modelo es un *remix* construido por fusión (`base_model_relation: merge`) de 20 políticas publicadas por otros autores: `alinalabaz`, `DenRakEiw`, `rumezhak`, `jrubiosainz` y `alexhegit`. El autor ajusta un puñado de valores de acción al final de cada combate de clasificación (*rating bout*) y conserva la modificación solo si la puntuación mejora al reproducirla con el código de la Arena. El resultado son cinco combates con una media de 169,009711 cm, siendo 169,12692 cm el mejor.

Su relevancia es acotada pero clara: documenta un método de búsqueda incremental sobre políticas ya existentes, con trazabilidad explícita (hash SHA-256 de la política, recibo de repetición `x86-replay-receipt.json` en dos procesos Linux x86_64 independientes sobre numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4) y una tabla que atribuye cada combate a su fuente original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política (formato ONNX); detalles de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica: política de control con horizonte de acción; no disponible en tokens |
| Tipos de cuantizacion | no disponible (distribución en ONNX) |
| Idiomas soportados | no disponibles (sin capacidad de lenguaje) |
| Licencia | no disponible para el modelo; los orígenes declaran licencias dispares (alexhegit, Apache-2.0; el resto, sin licencia declarada) |
| Formato de pesos | ONNX |
| Libreria | microduck |
| Pipeline | robotics |
| Relacion con modelos base | merge de 20 politicas |
| SHA-256 de la politica | 7f717929166172b78ada043eadd94146639be5658f1537e372e9dfa5e1f758b4 |
| Tamano del repo | 0.0 GB (reportado por Hugging Face) |
| Descargas / likes | 0 / 0 |
| Fecha de creacion | 2026-12-27T05:59:16.000Z |
| Ultima actualizacion | 2026-12-27T05:59:18.000Z |

## Arquitectura y entrenamiento

No se dispone de la arquitectura en detalle. El artefacto se describe como una política de la familia `microduck`, exportada a ONNX y ejecutable con ONNX Runtime 1.24.4 sobre MuJoCo 3.10.0. No hay información sobre número de capas, dimensión de las observaciones, número de acciones ni parámetros totales.

El procedimiento de construcción es un *merge* de 20 políticas base seguido de una búsqueda local. Para cada uno de los cinco *rating bouts* se parte del mejor combate publicado para esa semilla; la búsqueda modifica «unos pocos valores de acción cerca del final de un combate» y se conserva la variante si la repetición con el código de la Arena da una puntuación mayor. Las 26 primeras acciones de cada combate quedan intactas. El resto de combates (incluidos todos los de copa) los juega la red de `microduck-tug-cup8-a66-g66-centre`, un ajuste fino de `alinalabaz` sobre `rumezhak/tug-cup7-tug14-search-own`, construido a su vez sobre `DenRakEiw/songkran-duck-tug14`.

| Rating bout | Resultado (cm) | Punto de partida | Aportacion de la busqueda |
|---|---|---|---|
| Seed 1 | 169,07048 | `alinalabaz/tug-rating-v54` (169,07048 cm) | misma puntuacion; 35 valores de accion ajustados |
| Seed 2 | 169,12692 | `DenRakEiw/git-pull-force-v17zj-169009` (169,12692 cm) | +0,000006 cm |
| Seed 3 | 168,82381 | `alinalabaz/tug-rating-v23` (168,82331 cm) sobre `DenRakEiw/git-pull-force-v16-169004` | +0,000495 cm |
| Seed 4 | 169,46934 | `alinalabaz/tug-rating-v50` (169,46933 cm) | +0,000006 cm |
| Seed 5 | 168,55801 | `alinalabaz/tug-rating-v49` (168,55801 cm) | misma puntuacion; 10 valores de accion ajustados |
| Media | 169,009711 | — | — |

No consta en la información disponible ningún entrenamiento con refuerzo, DPO ni ingesta de datos externos: se trata de fusión y búsqueda sobre políticas ya existentes.

## Capacidades

- Generación de acciones de control para el robot simulado de la Microduck Arena en la tarea Tug of War.
- Ejecución reproducible en inferencia ONNX Runtime sobre MuJoCo; resultados idénticos en dos procesos x86_64 independientes.
- Combate de clasificación (*rating*) en cinco semillas, con una media de 169,009711 cm.
- Combates de copa cubiertos por la red de `microduck-tug-cup8-a66-g66-centre`.
- No realiza generación de texto, razonamiento simbólico, código, matemáticas, visión, audio, tool calling, agentes ni capacidades multilingües.
- Ámbito explícitamente limitado a simulación: el autor declara que no es un controlador para un robot real.

## Casos de uso

- Evaluación comparativa de políticas en la Microduck Arena: sirve como entrada de referencia con cinco *rating bouts* publicados y trazables, para contrastar el rendimiento de políticas propias contra una línea base conocida (media de 169,009711 cm).
- Investigación en búsqueda local sobre políticas: el método descrito (modificar valores de acción al final del episodio, reproducir y conservar solo si mejora) se puede replicar como experimento de optimización sin gradiente sobre episodios simulados.
- Reproducción de resultados en simulación: el `x86-replay-receipt.json` y el hash SHA-256 de la política permiten verificar de forma independiente que las cinco puntuaciones se reproducen en entorno Linux x86_64 con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4.
- Docencia y formación en robótica: como ejemplo de política ONNX de tamaño reducido, ejecutable en CPU, para mostrar el bucle observación-acción en MuJoCo sin requerir GPUs.
- Integración en *pipelines* de inferencia ONNX: al distribuirse en ONNX, se puede cargar con ONNX Runtime en servicios de simulación por lotes para ejecutar múltiples episodios de forma paralela en CPU.
- Auditoría de licencias y atribución en modelos derivados: la tabla de *bouts*, el archivo `NOTICE` con revisión exacta de cada fuente y la separación de la licencia Apache-2.0 de `alexhegit` sirven como caso de estudio de trazabilidad en *merges* de políticas publicadas sin licencia declarada.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Seed 1 (Tug of War, rating bout) | 169,07048 cm |
| Seed 2 (Tug of War, rating bout) | 169,12692 cm |
| Seed 3 (Tug of War, rating bout) | 168,82381 cm |
| Seed 4 (Tug of War, rating bout) | 169,46934 cm |
| Seed 5 (Tug of War, rating bout) | 168,55801 cm |
| Media de los cinco bouts | 169,009711 cm |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la información disponible; los únicos datos de rendimiento son las puntuaciones de la Arena indicadas arriba.

## Requisitos de hardware

- VRAM estimada: no aplica ni se dispone de datos; la política se ejecuta con ONNX Runtime en CPU (los resultados de referencia se obtuvieron en procesos Linux x86_64).
- GPU recomendadas: no disponibles; no consta que se requiera GPU. La ejecución de referencia es en CPU x86_64 con MuJoCo 3.10.0.
- GPU de consumo: no se especifica compatibilidad ni requisitos de memoria; el tamaño del repositorio reportado es 0.0 GB, coherente con una política pequeña.
- Opciones de despliegue: ONNX Runtime 1.24.4 (entorno de referencia) junto con MuJoCo 3.10.0, numpy 2.4.1 y el código de la Microduck Arena; no consta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles. Solo se indica que dos procesos independientes reprodujeron los mismos cinco resultados y la misma traza.

## Comparativa con modelos similares

| Modelo | Rol | Resultado en la Arena | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r177-7f717929` | Merge y búsqueda local sobre 20 políticas | Media de 169,009711 cm en 5 rating bouts | No disponible (orígenes con licencias dispares) | Publicado en Hugging Face, 0 descargas |
| `alinalabaz/microduck-tug-rating-v54` | Punto de partida del Seed 1 | 169,07048 cm | No disponible | Publicado en Hugging Face |
| `DenRakEiw/microduck-git-pull-force-v17zj-169009` | Punto de partida del Seed 2 | 169,12692 cm | No disponible | Publicado en Hugging Face |
| `alinalabaz/microduck-tug-rating-v50` | Punto de partida del Seed 4 | 169,46933 cm | No disponible | Publicado en Hugging Face |
| `jrubiosainz/microduck-tug-cup8-a66-g66-centre` | Red usada en el resto de combates (copas) | No disponible | No disponible | Publicado en Hugging Face |

La aportación diferencial frente a sus orígenes es mínima en puntuación (del orden de 0,000006 a 0,000495 cm en tres semillas e idéntica puntuación con acciones ajustadas en dos), por lo que la comparativa relevante se reduce a esos cuatro modelos base y al de copa.

## Limitaciones y advertencias

- Simulación únicamente: el autor advierte explícitamente de que no es un controlador para un robot real; su uso en hardware físico no está validado.
- Licencias sin resolver: los orígenes de `alexhegit` son Apache-2.0 (texto incluido), pero el resto de fuentes no declara licencia. El autor no las relicencia y no pidió permiso antes de publicar el *merge*; recomienda abrir una discusión en el repositorio si algún autor objeta. Cualquier uso comercial queda sujeto a esta incertidumbre.
- Mejora marginal: en dos de cinco semillas la puntuación es idéntica al origen y en dos la ganancia es de 0,000006 cm; no hay evidencia de mejora sistemática atribuible a la búsqueda.
- Cambio de red en combates de copa: los *rating bouts* se juegan con la red propia, pero todos los combates de copa usan la red de `microduck-tug-cup8-a66-g66-centre`, cuyas métricas no se detallan en la información disponible.
- Ausencia de documentación: no hay datos de arquitectura, número de parámetros, observaciones de entrada, ni latencia; publicada el 2026-12-27 y actualizada el mismo día, con 0 descargas y 0 likes, sin retroalimentación de la comunidad.
- Reproducibilidad dependiente del entorno: los resultados verificados corresponden a una configuración concreta (Linux x86_64, numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4); otras versiones o plataformas no están comprobadas.
- Alucinación y sesgos: no aplican en el sentido de modelos de lenguaje, al no haber salida en lenguaje natural; no hay información sobre sesgos de comportamiento en la política.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r177-7f717929
- Microduck Arena (space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Modelo base: https://huggingface.co/alinalabaz/microduck-tug-rating-v54
- Modelo base: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zj-169009
- Modelo base: https://huggingface.co/alinalabaz/microduck-tug-rating-v23
- Modelo base: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v16-169004
- Modelo base: https://huggingface.co/alinalabaz/microduck-tug-rating-v50
- Modelo base: https://huggingface.co/alinalabaz/microduck-tug-rating-v49
- Modelo base: https://huggingface.co/alinalabaz/microduck-tug-rating-v22
- Modelo base: https://huggingface.co/alinalabaz/microduck-tug-rating-v21
- Modelo base: https://huggingface.co/alinalabaz/microduck-tug-rating-v20
- Modelo base: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17-169005
- Modelo base: https://huggingface.co/alinalabaz/microduck-tug-cup8
- Modelo base: https://huggingface.co/DenRakEiw/microduck-git-pull-force-rating-v2-169002
- Modelo base: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2
- Modelo base: https://huggingface.co/alinalabaz/microduck-tug-rating-v19
- Modelo base: https://huggingface.co/alinalabaz/microduck-tug-rating-v7
- Modelo base: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Modelo base: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-acf0caaa
- Modelo base: https://huggingface.co/alexhegit/microduck-tug-rocm
- Recibo de repeticion citado por el autor: archivo `x86-replay-receipt.json` en el repositorio del modelo (no se proporciona URL directa).
