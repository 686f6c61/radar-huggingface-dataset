# jrubiosainz/microduck-tug-r176-b1013582

## Resumen

microduck-tug-r176-b1013582 es una política de control para robótica simulada publicada por el usuario jrubiosainz dentro del ecosistema Microduck y destinada a la competición Tug of War de la Microduck Arena. No es un modelo de lenguaje ni un controlador para un robot físico: el propio autor indica explícitamente que se trata de un modelo solo de simulación ("simulation only"). Su función es generar secuencias de acciones de tracción en un entorno MuJoCo evaluado por la Arena.

El modelo se construye como un *merge* derivado de veinte políticas previas de distintos autores (alinalabaz, DenRakEiw, rumezhak, alexhegit y el propio jrubiosainz), y combina dos componentes: una red de la política `microduck-tug-cup8-a66-g66-centre` para las rondas de copa y una política base de la ronda de rating elegida. Sobre esa base, una búsqueda local del autor ajusta un pequeño número de valores de acción al final de cada combate.

Su relevancia es acotada pero específica: documenta un método reproducible de búsqueda local sobre políticas de control en simulación, con evidencia verificable (hash SHA-256 de la política y reproducción en dos procesos independientes), y obtiene una puntuación media de 169,009678 cm en las cinco rondas de rating evaluadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (política de control neuronal empaquetada en ONNX; no se detalla la topología de la red) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (política de control por pasos de simulación, no modelo de contexto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (no es un modelo de lenguaje) |
| Licencia | No disponible como licencia propia; el autor declara que las fuentes salvo alexhegit (Apache-2.0) no declaran licencia y no se relicencian |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna de la red: se sabe únicamente que la política se distribuye en formato ONNX y se ejecuta con ONNX Runtime 1.24.4 sobre MuJoCo 3.10.0, con numpy 2.4.1, en Linux x86_64. El modelo es un *merge* de veinte políticas base, con relación `merge`, y en cada ronda de rating parte del mejor combate publicado para esa semilla.

El procedimiento de mejora no es un entrenamiento convencional con datos, sino una búsqueda local: el autor modifica unos pocos valores de acción cerca del final de cada ronda, la reproduce con el código de la Arena y conserva el cambio solo si mejora la puntuación. Las primeras 26 acciones de cada ronda quedan intactas. Los ajustes documentados son de magnitud muy pequeña: 98 valores de acción ajustados en la semilla 2 sin cambio de puntuación, 10 valores en la semilla 5 sin cambio, y ganancias de 0,000495 cm en la semilla 3 y 0,000006 cm en la semilla 4.

## Capacidades

- Generación de secuencias de acciones de control para la tarea Tug of War en simulación MuJoCo.
- Ejecución de políticas de la Microduck Arena en rondas de rating y de copa.
- Reproducibilidad verificada: dos procesos Linux x86_64 independientes en el runner 5 de la Arena produjeron los mismos cinco resultados y la misma traza.
- Reproducción del combate mediante el fichero `x86-replay-receipt.json`.
- Integración con el ecosistema de la librería `microduck` y con la pipeline `robotics`.
- No dispone de capacidades de lenguaje, visión, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Evaluación de políticas en la Microduck Arena: la política se carga como entrada en el espacio `pollen-robotics/microduck-arena` para competir en la modalidad Tug of War, gracias a su empaquetado ONNX y a la fidelidad de reproducción verificada.
- Investigación en optimización de políticas por búsqueda local: sirve como caso de estudio reproducible de ajuste de unas pocas acciones terminales sin reentrenar la red, con el código de evaluación de la Arena como referencia.
- Reproducción de resultados en benchmarking de control: el hash SHA-256 de la política y el recibo de repetición permiten a terceros validar los cinco resultados en su propia infraestructura.
- Comparación de estrategias de *merging* de políticas: al documentar exactamente qué política base aporta cada ronda y qué añade la búsqueda propia, facilita analizar el impacto del merge frente al ajuste fino.
- Pruebas de regresión en pipelines de simulación: el recibo de reproducción se puede usar como test de integración para comprobar que versiones de MuJoCo y ONNX Runtime mantienen el comportamiento.
- Docencia y divulgación sobre control en robótica simulada: el modelo y su documentación ilustran el flujo completo de una competición de políticas Open Source, desde las fuentes hasta la evidencia de resultados.

## Benchmarks y rendimiento

| Ronda de rating | Semilla | Resultado (cm) | Origen de la política base |
|---|---|---|---|
| Seed 1 | 1 | 169,07032 | `tug-rating-v53` de alinalabaz, sin cambios |
| Seed 2 | 2 | 169,12692 | `git-pull-force-v17zj-169009` de DenRakEiw; 98 valores de acción ajustados, misma puntuación |
| Seed 3 | 3 | 168,82381 | `tug-rating-v23` de alinalabaz sobre `git-pull-force-v16-169004`; +0,000495 cm por la búsqueda propia |
| Seed 4 | 4 | 169,46934 | `tug-rating-v50` de alinalabaz; +0,000006 cm por la búsqueda propia |
| Seed 5 | 5 | 168,55801 | `tug-rating-v49` de alinalabaz; 10 valores de acción ajustados, misma puntuación |
| Media | - | 169,009678 | - |

No se han publicado resultados de benchmarks de propósito general (tipo MMLU o HumanEval) porque el modelo no es de lenguaje. Para el resto de rondas, incluidas las de copa, se utiliza la red de `microduck-tug-cup8-a66-g66-centre`, sin métricas adicionales publicadas en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio declara un tamaño de 0,0 GB, lo que sugiere un artefacto de peso muy reducido, aunque no se detalla.
- GPU recomendadas: no disponible; el autor no especifica requisitos de aceleración.
- Ejecución en CPU: consta ejecución en Linux x86_64 con ONNX Runtime 1.24.4, numpy 2.4.1 y MuJoCo 3.10.0, sin mención a GPU.
- Despliegue: carga de la política ONNX desde la librería `microduck` y la Microduck Arena; no se documentan opciones tipo vLLM, llama.cpp u Ollama, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Resultado en rating | Licencia | Disponibilidad |
|---|---|---|---|---|
| microduck-tug-r176-b1013582 | Política ONNX de merge con búsqueda local | Media 169,009678 cm | No disponible; fuentes sin licencia salvo Apache-2.0 de alexhegit | Hugging Face (0 descargas, 0 likes) |
| alinalabaz/microduck-tug-rating-v53 | Política base de rating | 169,07032 cm en la semilla 1 | No disponible | Hugging Face |
| alinalabaz/microduck-tug-rating-v50 | Política base de rating | 169,46933 cm en la semilla 4 | No disponible | Hugging Face |
| DenRakEiw/microduck-git-pull-force-v17zj-169009 | Política base de rating | 169,12692 cm en la semilla 2 | No disponible | Hugging Face |

La política publicada reúne en un único artefacto los mejores resultados por semilla de varios autores, sin superar a las bases por un margen apreciable (ganancias máximas de 0,000495 cm).

## Limitaciones y advertencias

- Solo simulación: el autor advierte explícitamente de que no es un controlador para un robot real.
- Licencias: los repositorios fuente, salvo el de alexhegit (Apache-2.0), no declaran licencia; el autor indica que no se relicencia su trabajo y que no se pidió permiso antes de publicar. Riesgo de restricciones de uso comercial no aclarado.
- El modelo es un *merge* de veinte políticas; la trazabilidad de cada fragmento depende de las fichas de las fuentes.
- Las mejoras atribuibles a la búsqueda propia son marginales (décimas de micrómetro en dos semillas y cambios sin efecto en otras dos), por lo que el mérito principal corresponde a las políticas base.
- No hay documentación de sesgos, alucinación ni comportamiento fuera del entorno MuJoCo de la Arena; no se conocen métricas de robustez ante cambios de entorno.
- Sin descargas ni likes en el momento de la consulta; no hay evidencia de uso comunitario fuera del autor.
- Los pesos en formato ONNX dependen de versiones concretas de MuJoCo y ONNX Runtime; otras versiones podrían alterar los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r176-b1013582
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
