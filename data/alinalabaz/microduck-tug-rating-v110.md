# alinalabaz/microduck-tug-rating-v110

## Resumen

`microduck-tug-rating-v110` es una política de control para robots simulados publicada por alinalabaz en Hugging Face, orientada exclusivamente a la competición Tug of War de la Microduck Arena. No es un modelo de lenguaje: es una red neuronal de cuatro capas exportada en formato ONNX que, dado un vector de observación normalizado, produce las acciones de un robot Microduck en un entorno de simulación. El repositorio no ocupa espacio (0.0 GB) y el modelo se distribuye mediante la librería `microduck` con pipeline `robotics`.

Técnicamente, la ficha corresponde a un "rating refresh" del 28 de diciembre de 2026 del modelo `tug-rating-v109`: mantiene la misma red subyacente, pero cambia las semillas de arranque de los combates de rating (semillas 1, 4 y 5) para partir del remix de búsqueda de jrubiosainz `tug-r654 search remix`. Su rating declarado es de 169.188155 cm, frente a 169.180279 cm del v109 y 169.187154 cm del modelo líder en el momento de la construcción. El modelo acumula una historia de fusión de más de 150 modelos base de los autores DenRakEiw, jrubiosainz y rumezhak.

Su relevancia es acotada pero concreta: sirve como referencia reproducible de cómo se encadenan búsqueda local, refinamiento por refuerzo y remixes sobre políticas robóticas pequeñas en un benchmark abierto y simulado. Cualquier uso fuera de la Microduck Arena (especialmente control de robots físicos) queda explícitamente desaconsejado por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de 4 capas (detalles de capas y dimensiones no disponibles) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (política de control, no modelo de secuencia) |
| Tipos de cuantizacion | No disponible; exportación en ONNX |
| Idiomas soportados | No aplica / no disponibles |
| Licencia | No disponible |
| Formato de pesos | ONNX |
| Libreria | `microduck` |
| Pipeline | `robotics` |
| Tamano del repositorio | 0.0 GB |
| Relacion con modelos base | Merge sobre más de 150 modelos base |
| Rating declarado | 169.188155 cm |

## Arquitectura y entrenamiento

La red tiene cuatro capas y su normalizador de observaciones permanece sin cambios respecto al modelo del que parte. La información disponible indica que el ajuste fino por refuerzo (siete ejecuciones encadenadas) modificó ligeramente las cuatro capas, sin que ningún peso cambiase más de 0.09. El punto de partida del ajuste por refuerzo fue `rumezhak/microduck-tug-cup7-tug14-search-own`, derivado a su vez de `DenRakEiw/microduck-songkran-duck-tug14` con la última capa reajustada. La quinta iteración de la serie (`tug-rating-v7` a `tug-rating-v19`) corresponde a la primera de esas siete ejecuciones; v110 es la séptima.

El entrenamiento combina dos fuentes: por un lado, los combates de rating heredan cintas publicadas de jrubiosainz y DenRakEiw, refinadas alternativamente por búsqueda local de ambos autores; por otro, la parte "cup" es el resultado del ajuste por refuerzo contra el campo de la copa. La ganancia de la búsqueda local declarada sobre cada fuente está entre 0.00000 y 0.0050 cm. No se detallan en la información disponible el número de tokens, el volumen de episodios, la composición del dataset de entrenamiento ni si se aplicaron técnicas como RLHF o DPO (no aplicables a este tipo de política, pero no se documenta el método exacto de RL).

## Capacidades

- Control de un robot Microduck simulado en la prueba Tug of War de la Microduck Arena.
- Inferencia en formato ONNX, integrable en entornos que ejecuten modelos de la librería `microduck`.
- Reproducción exacta del comportamiento de `tug-rating-v109` en combates de copa, al compartir la misma red.
- rating de 169.188155 cm, superior al de su predecesor v109 y al del líder previo `jrubiosainz/tug-r654 search remix`.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes.
- No se documentan capacidades multilingües ni modos especiales (pensamiento, audio, etc.).

## Casos de uso

- Evaluación de políticas en la Microduck Arena: usar el modelo como participante en combates de Tug of War para obtener una métrica de rating reproducible y comparar frente a otros remixes publicados.
- Referencia base para búsqueda local: partir de esta política y aplicar refinamiento adicional para medir cuánto se gana respecto al punto de partida declarado (169.188155 cm).
- Estudio de cadenas de merge y fine-tuning: reproducir la cadena de modelos base documentada (más de 150 entradas) para analizar cómo evoluciona el rendimiento con cada fusión.
- Comparación de métodos de RL en políticas pequeñas: usar los siete ciclos de ajuste por refuerzo como serie histórica para estudiar la sensibilidad del rendimiento a ajustes pequeños de pesos (menos de 0.09).
- Integración en pipelines de simulación con ONNX: desplegar la política en entornos de inferencia que ya sirvan modelos ONNX para robots simulados, sin dependencias de PyTorch.
- Investigación de robustness frente a cambios de semilla: aprovechar el cambio de semillas de rating (1, 4 y 5) para analizar variabilidad del rating ante distintas condiciones iniciales.
- Prototipado de competidores en el espacio de la Microduck Arena: usar v110 como referencia de "estado del arte" local al que batir al desarrollar nuevos candidatos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La única métrica reportada explícitamente es el rating de la competición:

| Modelo | Rating (cm) |
|---|---|
| microduck-tug-rating-v110 (este modelo) | 169.188155 |
| microduck-tug-rating-v109 | 169.180279 |
| jrubiosainz/tug-r654 search remix | 169.187154 |

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 0.0 GB según Hugging Face, aunque no consta el tamaño real de los archivos ONNX; probablemente sea una red muy pequeña (cuatro capas), pero no hay dato confirmado.
- GPU recomendadas: no disponible. Al ser una política de control de cuatro capas exportada a ONNX, es esperable que funciones en CPU y en GPUs de consumo, aunque no está confirmado en la información disponible.
- Compatibilidad con GPU de consumo: no disponible; por tamaño aparente cabría esperar compatibilidad amplia, pero no se documenta.
- Opciones de despliegue: librería `microduck` (la declarada en el modelo) con modelos ONNX. No se documentan soportes de vLLM, llama.cpp, Ollama ni TGI (no aplicables a una política de control).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Rating (cm) | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alinalabaz/microduck-tug-rating-v110 | Política Microduck (Tug of War) | 169.188155 | ONNX | no disponible | HF, librería `microduck` |
| alinalabaz/microduck-tug-rating-v109 | Política Microduck (predecesor directo) | 169.180279 | ONNX | no disponible | HF |
| jrubiosainz/tug-r654 search remix | Política Microduck (líder previo citado) | 169.187154 | no disponible | no disponible | HF |

## Limitaciones y advertencias

- Uso exclusivamente en simulación: el autor declara explícitamente "Not a controller for a real robot" y "Simulation only". No debe emplearse como controlador de robots físicos.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling, ni agentes, ni razonamiento multi-paso en el sentido habitual de LLM. Cualquier expectativa de esas capacidades es fuera de su dominio.
- Licencia no disponible: no se puede confirmar la legalidad de uso comercial ni la obligatoriedad de atribución. Riesgo legal si se integra en productos sin aclarar términos.
- Idiomas no aplicables: el modelo no procesa texto, por lo que la ficha no reporta ningún idioma soportado.
- Dependencia fuerte del entorno: el rendimiento se mide en la Microduck Arena; el rating de 169.188155 cm no es transferible a otras tareas ni a otros simuladores.
- Dependencia de cadenas de modelos base: la trazabilidad pasa por más de 150 modelos de tres autores (`DenRakEiw`, `jrubiosainz`, `rumezhak`), lo que dificulta auditar cada contribución.
- Ausencia de benchmarks estándar: no hay MMLU, HumanEval, GSM8K ni métricas comparables publicadas; solo el rating de competición.
- Variabilidad por semilla: parte de la mejora declarada frente a v109 proviene de cambiar las semillas de arranque (1, 4 y 5) y no de la red, ya que la red es la misma. Conviene leer el rating con esa cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v110
- Microduck Arena (Space de referencia): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base: https://huggingface.co/jrubiosainz/microduck-tug-r654-356bfb64
- Modelo base: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Modelo base: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2
- Modelo base: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd
- Modelo base: https://huggingface.co/DenRakEiw/microduck-git-pull-force-rating-v2-169002
- Modelo base: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zf-169007
