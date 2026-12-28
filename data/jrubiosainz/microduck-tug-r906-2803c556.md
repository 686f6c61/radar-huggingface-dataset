# jrubiosainz/microduck-tug-r906-2803c556

## Resumen

`jrubiosainz/microduck-tug-r906-2803c556` es una política neuronal de simulación presentada como entrada del concurso Tug of War de Microduck Arena. No es un modelo de lenguaje ni un controlador para un robot real: es una red que predice acciones de control dentro de la simulación del remolque ("tug of war") del entorno Microduck, y el propio autor lo etiqueta explícitamente como "simulation only".

El modelo es un remix construido por fusión (`base_model_relation: merge`) de hasta veinte políticas publicadas por distintos autores (alinalabaz, DenRakEiw, rumezhak, alexhegit y el propio jrubiosainz). La contribución diferencial de este repositorio es una búsqueda local sobre los últimos pasos de cada episodio ("bout") de rating: se parte del mejor episodio publicado por semilla, se modifican unos pocos valores de acción cerca del final y se conserva la modificación solo si la puntuación mejora al reproducirla con el código de evaluación de la Arena.

El resultado es una media de 169,641484 cm en los cinco episodios de rating revisados (semillas 1 a 5), con ganancias que van desde 0 cm (semilla 3, misma puntuación tras ajustar 7 valores de acción) hasta +0,830364 cm (semilla 4). El repositorio declara un tamaño de 0,0 GB, un único episodio de uso documentado en el pipeline `robotics` con librería `microduck` y exportación ONNX, y un SHA-256 de política verificable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para control robótico en simulación Microduck (detalles de capas no disponibles) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (no aplica: política de control por episodio) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo lingüístico) |
| Licencia | No disponible en el campo `license`; el repositorio indica que alexhegit aporta trabajo bajo Apache-2.0 y que el resto de fuentes no declara licencia |
| Formato de pesos | ONNX (tag `onnx`; verificación con ONNX Runtime 1.24.4) |

## Arquitectura y entrenamiento

La ficha del repositorio no describe la arquitectura interna de la red: solo indica que es una política (`microduck-policy`) exportada a ONNX y evaluada en la simulación de Microduck con MuJoCo 3.10.0, NumPy 2.4.1 y ONNX Runtime 1.24.4. No hay información sobre número de capas, dimensiones ocultas ni función de salida; los únicos datos operativos son los valores de acción por episodio (por ejemplo, 7 valores ajustados en la semilla 3 y 78 en la semilla 5).

En cuanto al procedimiento de construcción, el repositorio documenta una fusión de veinte modelos base y una búsqueda local posterior: cada episodio de rating arranca del mejor episodio publicado para esa semilla, se reescribe un conjunto reducido de acciones al final del episodio y se revalida con el código propio de la Arena. Las 26 primeras acciones de cada episodio no se tocan. El resto de episodios (los denominados "cup") los ejecuta la red de `microduck-tug-cup8-a66-g66-centre`, un fine-tuning de alinalabaz sobre `rumezhak/microduck-tug-cup7-tug14-search-own`, a su vez construido sobre `DenRakEiw/microduck-songkran-duck-tug14`, con un ajuste menor del autor. La licencia de entrenamiento, el volumen de datos de simulación y la existencia de refuerzo o ajuste por preferencias no están documentados.

## Capacidades

- Generación de acciones de control para el episodio de Tug of War de Microduck Arena, con salida en formato ONNX.
- Ejecución determinista y reproducible: dos procesos separados en Linux x86_64 sobre el runner 5 de la Arena produjeron los mismos cinco resultados y la misma traza.
- Cobertura de los cinco episodios de rating (semillas 1 a 5), y de los episodios "cup" mediante la red de `microduck-tug-cup8-a66-g66-centre`.
- Integración con el conjunto de herramientas de evaluación de la Arena (MuJoCo, NumPy, ONNX Runtime).
- No dispone de soporte de tool calling, agentes, razonamiento multiturno, capacidades multilingües, visión ni audio.
- No se documentan modos especiales (pensamiento, búsqueda en línea, etc.) más allá de la búsqueda local offline descrita para construir la política.

## Casos de uso

- Investigación en síntesis de controladores: usar la política como punto de partida o referencia de rendimiento (media de 169,641484 cm en cinco semillas) antes de entrenar o fusionar variantes propias.
- Participación en competiciones de simulación: entregar el ONNX como entrada al Space de Microduck Arena, donde el pipeline `robotics` y la librería `microduck` ya están soportados.
- Reproducibilidad de resultados: comparar trazas locales con la evidencia del repositorio usando el SHA-256 de la política y las mismas versiones de MuJoCo y ONNX Runtime.
- Evaluación de métodos de fusión de políticas: medir el efecto de combinar veinte checkpoints frente a usar una política individual por semilla.
- Estudio de optimización post-hoc de acciones: reproducir la búsqueda que ajusta los últimos valores de acción (de 0 a 78 cambios por episodio) y evaluar cuánto aporta respecto al episodio base.
- Referencia para auditoría de licencias en pipelines de terceros: el repositorio documenta en `NOTICE` cada fuente con su revisión exacta y el texto Apache-2.0 de alexhegit, útil como plantilla para atribución de modelos fusionados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos cuantitativos son los de los cinco episodios de rating, medidos en centímetros:

| Semilla | Resultado (cm) | Episodio de partida | Ganancia de la búsqueda |
|---|---|---|---|
| 1 | 169,71931 | alinalabaz/tug-rating-v123 (169,71912) | +0,000197 |
| 2 | 169,23400 | alinalabaz/tug-rating-v66 (169,13251) | +0,101489 |
| 3 | 169,62747 | alinalabaz/tug-rating-v139 (169,62747) | 0 (mismo resultado; 7 acciones ajustadas) |
| 4 | 170,30491 | alinalabaz/tug-rating-v116 (169,47455) | +0,830364 |
| 5 | 169,32173 | alinalabaz/tug-rating-v136 (169,32173) | 0 (mismo resultado; 78 acciones ajustadas) |
| **Media** | **169,641484** | — | — |

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio reporta un tamaño total de 0,0 GB, compatible con una política de inferencia ligera en CPU.
- GPU recomendadas: no disponible; la validación documentada se hizo en CPU (Linux x86_64, runner 5 de la Arena) con NumPy 2.4.1.
- GPU de consumo: presumiblemente irrelevante para la carga del modelo; no se dispone de mediciones.
- Opciones de despliegue: ONNX Runtime 1.24.4 para inferencia y MuJoCo 3.10.0 para la simulación del entorno. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, herramientas orientadas a modelos de lenguaje que no aplican a esta política.
- Latencia y throughput: no disponibles. Solo se declara reproducibilidad exacta entre dos procesos separados en el mismo runner.

## Comparativa con modelos similares

| Modelo | Relación con este modelo | Rendimiento documentado | Licencia |
|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v123` | Política de partida de la semilla 1 | 169,71912 cm (semilla 1) | No declarada |
| `alinalabaz/microduck-tug-rating-v116` | Política de partida de la semilla 4 | 169,47455 cm (semilla 4) | No declarada |
| `alinalabaz/microduck-tug-rating-v136` | Política de partida de la semilla 5 | 169,32173 cm (semilla 5) | No declarada |
| `jrubiosainz/microduck-tug-r906-2803c556` | Este modelo (fusión y búsqueda local) | Media de 169,641484 cm en las cinco semillas | No disponible |
| `denrakeiw/microduck-songkran-duck-tug14` | Base de la cadena de la red de los episodios "cup" | No disponible | No declarada |
| `alexhegit/microduck-tug-rocm` | Una de las veinte fuentes de la fusión | No disponible | Apache-2.0 |

## Limitaciones y advertencias

- El propio autor advierte: "Simulation only. Not a controller for a real robot". La política no debe emplearse en hardware físico.
- Los resultados de los episodios "cup" (todos salvo las semillas 1 a 5) no están detallados en la ficha; solo se indica que los ejecuta la red de `microduck-tug-cup8-a66-g66-centre`.
- Las ganancias de la búsqueda son pequeñas y en dos de las cinco semillas nulas (semilla 3 y semilla 5, con 7 y 78 valores de acción ajustados respectivamente). El resultado depende de la reproducibilidad exacta del entorno de simulación.
- El autor reconoce que no pidió permiso a los autores de las fuentes antes de publicar la entrada y que ninguno de esos trabajos se relicencia en el repositorio; salvo alexhegit (Apache-2.0), las fuentes no declaran licencia. Cualquier uso nuevo debe revisar el archivo `NOTICE` y las revisiones exactas listadas.
- No hay información sobre sesgos, alucinación, idiomas ni contexto porque el modelo no es generativo en sentido lingüístico; no se dispone de evaluación robustez (perturbaciones del simulador, generalización entre semillas no vistas).
- El campo de licencia del repositorio está vacío y el tamaño reportado de 0,0 GB impide verificar qué artefactos de pesos están realmente incluidos.
- Es una entrada de concurso con procedencia documentada y supervisión manual limitada; como activo de producción debe tratarse con cautela hasta que exista una licencia clara y evidencia independiente de generalización.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r906-2803c556
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base citado como red de los episodios "cup": https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Fuente de la cadena de la red "cup": https://huggingface.co/alinalabaz/microduck-tug-cup8
- Fuente intermedia de la cadena: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Fuente base de la cadena: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Fuente con licencia Apache-2.0: https://huggingface.co/alexhegit/microduck-tug-rocm
- Política de partida de la semilla 1: https://huggingface.co/alinalabaz/microduck-tug-rating-v123
- Política de partida de la semilla 2: https://huggingface.co/alinalabaz/microduck-tug-rating-v66
- Política de partida de la semilla 3: https://huggingface.co/alinalabaz/microduck-tug-rating-v139
- Política de partida de la semilla 4: https://huggingface.co/alinalabaz/microduck-tug-rating-v116
- Política de partida de la semilla 5: https://huggingface.co/alinalabaz/microduck-tug-rating-v136
