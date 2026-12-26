# jrubiosainz/microduck-tug-r32-ee4ff315

## Resumen

`microduck-tug-r32-ee4ff315` es una política neuronal entrenada para la prueba de Tug of War de Microduck Arena, un simulador de robótica ligera. Lo publica el usuario jrubiosainz en Hugging Face y se distribuye en formato ONNX bajo la librería `microduck`, con pipeline `robotics`. No es un modelo de lenguaje: es un controlador que genera acciones para un robot simulado en MuJoCo y que se evalúa midiendo la distancia (en centímetros) que logra arrastrar al oponente en cinco semillas de combate.

La ficha es un remix por fusión de veinte políticas publicadas (relación `merge`) de autores como alinalabaz, DenRakEiw, rumezhak, jrubiosainz y alexhegit. Cada combate de clasificación parte del mejor resultado publicado para esa semilla y la búsqueda propia del autor ajusta un número reducido de valores de acción (entre 40 y 104 en algunos casos), manteniendo intactas las primeras 26 acciones. El resultado es un modelo con una media de 169,006689 cm en los cinco combates de rating.

Su relevancia es acotada pero concreta: es una entrada de competición reproducible, con hash SHA-256 de la política y verificación cruzada en dos procesos Linux x86_64 independientes, y sirve como referencia técnica de cómo se construyen y verifican políticas híbridas de búsqueda y fusión en un benchmark de robótica simulado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de política para robótica simulada (no se detalla la arquitectura interna) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de control robótico, no lingüístico) |
| Licencia | no disponible explícitamente; las fuentes se declaran sin licencia salvo `alexhegit/microduck-tug-rocm` (Apache-2.0) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La documentación describe el modelo como una política neuronal que produce un vector de acciones para el simulador. El entrenamiento no sigue un esquema clásico de preentrenamiento y ajuste: es una fusión (`base_model_relation: merge`) de veinte políticas previas, seguida de una búsqueda local sobre los valores de acción de las últimas fases de cada combate. El autor rejuega cada combinación en el código oficial de la Arena y conserva el ajuste únicamente si mejora la puntuación. Las primeras 26 acciones de cada combate quedan sin modificar.

Los combates de rating 1, 2 y 4 parten de políticas de DenRakEiw (`git-pull-force-v17g-169006`, `git-pull-force-v17b-169006` y `git-pull-force-v17c-169006`); el combate 3 parte del resultado de alinalabaz en `tug-rating-v23` (búsqueda sobre `git-pull-force-v16-169004`); y el combate 5 parte de `tug-rating-v30`. El resto de combates, incluidos los de copa, se juegan con la red de `microduck-tug-cup8-a66-g66-centre`, un ajuste de alinalabaz sobre `rumezhak/microduck-tug-cup7-tug14-search-own`, que a su vez se construye sobre `DenRakEiw/microduck-songkran-duck-tug14`. La verificación se realizó en el runner 5 de la Arena con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4, obteniendo los mismos cinco resultados y la misma traza en dos procesos Linux x86_64 independientes.

## Capacidades

- Generación de acciones de control para el robot simulado Microduck en tareas de Tug of War.
- Ejecución determinista verificada: dos procesos independientes reproducen los mismos resultados y la misma traza.
- Combate en cinco semillas de rating con puntuaciones registradas (169,05695 / 169,12675 / 168,82380 / 169,46824 / 168,55770 cm).
- Búsqueda local integrada sobre los valores de acción de las fases finales de cada combate.
- Inferencia en CPU mediante ONNX Runtime, sin requerimientos de GPU documentados.
- No soporta tool calling, function calling, agentes, razonamiento multilingüe ni generación de texto.

## Casos de uso

- Reproducción de resultados de competición: la política incluye hash SHA-256 y recibo de rejuego (`x86-replay-receipt.json`) que permiten verificar de forma determinista los cinco resultados en un entorno con MuJoCo y ONNX Runtime.
- Punto de partida para nuevas búsquedas: el autor documenta qué valores de acción ha ajustado y cuáles ha dejado intactos, por lo que un equipo puede retomar el combate y aplicar una búsqueda complementaria sobre las acciones modificadas.
- Construcción de políticas híbridas por fusión: sirve como referencia metodológica de cómo combinar veinte políticas publicadas en un único ONNX sin reentrenar la red.
- Evaluación de resistencia a cambios en el simulador: al usar MuJoCo 3.10.0 y una versión concreta de ONNX Runtime, permite medir la sensibilidad de la política ante actualizaciones del entorno de simulación.
- Benchmark de reproducibilidad de modelos ONNX: la verificación en procesos separados convierte este modelo en un caso práctico para pruebas de determinismo en pipelines de inferencia.
- Docencia de fusión de modelos en robótica: útil para ilustrar cómo se encadenan políticas derivadas (`tug-cup7-tug14-search-own` → `songkran-duck-tug14`) y cómo se documentan las fuentes y ajustes en un modelo card.
- No es apto como controlador de un robot real, tal como advierte explícitamente el autor.

## Benchmarks y rendimiento

| Combate | Resultado (cm) | Origen | Aporte de la búsqueda |
|---|---|---|---|
| Seed 1 | 169,05695 | `DenRakEiw/git-pull-force-v17g-169006` | mismo resultado, 40 valores de acción ajustados |
| Seed 2 | 169,12675 | `DenRakEiw/git-pull-force-v17b-169006` | mismo resultado, 104 valores de acción ajustados |
| Seed 3 | 168,82380 | `alinalabaz/tug-rating-v23` sobre `git-pull-force-v16-169004` | +0,000489 cm |
| Seed 4 | 169,46824 | `DenRakEiw/git-pull-force-v17c-169006` | +0,000322 cm |
| Seed 5 | 168,55770 | `alinalabaz/tug-rating-v30` | +0,000006 cm |
| Media | 169,006689 | — | — |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo se distribuye como ONNX y se ejecuta en CPU con ONNX Runtime, por lo que no requiere VRAM.
- GPU recomendadas: no disponible; la documentación solo menciona ejecución en Linux x86_64 con CPU.
- ¿Cabe en GPU de consumo? No aplica como requisito; puede ejecutarse en CPU.
- Opciones de despliegue: ONNX Runtime 1.24.4 con numpy 2.4.1 y MuJoCo 3.10.0, según el entorno de verificación del autor. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Esquema | Resultado rating (media o referencia) | Licencia | Notas |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r32-ee4ff315` (este) | Fusión de 20 políticas + búsqueda local | 169,006689 cm (media de 5 combates) | no disponible (fuentes sin licencia salvo Apache-2.0 puntual) | Verificada en dos procesos x86_64 |
| `alinalabaz/microduck-tug-rating-v30` | Búsqueda sobre políticas previas | 168,55769 cm en un combate | no disponible | Fuente directa del combate 5 |
| `DenRakEiw/microduck-git-pull-force-v17g-169006` | Búsqueda sobre políticas previas | 169,05695 cm en un combate | no disponible | Fuente directa del combate 1 |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Búsqueda sobre `songkran-duck-tug14` | no disponible en esta ficha | no disponible | Base de la red usada en los combates de copa |

No se dispone de datos detallados de arquitectura ni de parámetros de los modelos de comparación en la información proporcionada.

## Limitaciones y advertencias

- Modelo estrictamente de simulación: el autor indica explícitamente que no es un controlador para un robot real.
- Licencias: las fuentes declaran mayoritariamente que no tienen licencia (`alexhegit/microduck-tug-rocm` es la excepción con Apache-2.0). El autor no relicencia esos trabajos y no consultó a los mismos antes de publicar. Cualquier uso comercial debe revisarse con los autores originales.
- Tamaño del repositorio de 0,0 GB: no se detalla el contenido de los archivos de pesos ni su tamaño real, por lo que no se puede estimar la huella de despliegue a partir de esta ficha.
- Los resultados dependen de versiones concretas del entorno (MuJoCo 3.10.0, ONNX Runtime 1.24.4, numpy 2.4.1) y del runner 5 de la Arena; no es seguro que se reproduzcan en otros entornos.
- Riesgo de sobreajuste a las cinco semillas de rating: los ajustes se evalúan únicamente sobre las semillas del benchmark.
- No soporta tareas de lenguaje, visión ni audio; no tiene idiomas soportados.
- La documentación no describe sesgos, alucinación ni limitaciones de contexto porque no son categorías aplicables a este tipo de política.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r32-ee4ff315
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base de la red de combates de copa: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Modelo base de búsqueda de copa 7: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base de `songkran`: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Modelo base con licencia Apache-2.0: https://huggingface.co/alexhegit/microduck-tug-rocm
- Modelo base de rating v30: https://huggingface.co/alinalabaz/microduck-tug-rating-v30
- Modelo base de rating v23: https://huggingface.co/alinalabaz/microduck-tug-rating-v23
- Modelo base de `git-pull-force-v17g`: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17g-169006
- Modelo base de `git-pull-force-v17b`: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17b-169006
- Modelo base de `git-pull-force-v17c`: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17c-169006
