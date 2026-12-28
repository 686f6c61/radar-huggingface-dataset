# jrubiosainz/microduck-tug-r959-f6191dde

## Resumen

`jrubiosainz/microduck-tug-r959-f6191dde` es una política neuronal para la prueba de Tug of War del Microduck Arena, un entorno de simulación de robótica basado en MuJoCo. Lo desarrolla el usuario de Hugging Face jrubiosainz y no es un modelo de lenguaje ni un controlador para un robot físico: su tarjeta indica explícitamente "Simulation only" y "Not a controller for a real robot".

Se trata de un *remix* construido a partir de fusiones y ajustes de políticas publicadas por otros participantes (alinalabaz, DenRakEiw, rumezhak, GinDuck y alexhegit). El autor combina una política base propia, `microduck-tug-cup8-a66-g66-centre`, para las rondas de tipo cup, con cinco políticas de rating derivadas de las mejores publicadas por alinalabaz, sobre las que aplica una búsqueda local que modifica un conjunto reducido de acciones al final de cada combate.

Es relevante ahora por su rendimiento medido en el propio runner del Arena: 169,719656 cm de media en las cinco rondas de rating evaluadas (semillas 1 a 5), con incrementos respecto a las políticas de origen que van de 0,000197 cm a 0,832862 cm según la semilla. El repositorio ocupa 0,0 GB y no registra descargas ni *likes* en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de política (microduck-policy); detalles de capas y operaciones no disponibles |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; actúa sobre observaciones del entorno) |
| Tipos de cuantización | No disponible; los pesos se distribuyen en formato ONNX |
| Idiomas soportados | No disponible |
| Licencia | No disponible (la tarjeta no declara licencia propia; las fuentes de terceros tampoco la declaran, salvo el trabajo de alexhegit, Apache-2.0) |
| Formato de pesos | ONNX (inferencia con ONNX Runtime 1.24.4) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna de la política (número de capas, dimensiones, activaciones ni función de pérdida). Lo que sí indica la tarjeta es el formato de artefacto: un archivo ONNX cuyo SHA-256 es `f6191dde23759b826a9b8e1f47050cc96c4775bbf2df5ab0129df14f475f97b3`, ejecutado con ONNX Runtime 1.24.4 sobre MuJoCo 3.10.0 y numpy 2.4.1.

El proceso de construcción es una fusión (*merge*) de políticas y una búsqueda local posterior. Las rondas 1 a 5 parten, respectivamente, de `alinalabaz/microduck-tug-rating-v123`, `v66`, `v139`, `v116` y `v145`; la búsqueda del autor ajusta únicamente acciones cercanas al final de cada combate, dejando intactas las primeras 26 acciones de todas las rondas. En la semilla 5 el marcador no cambia, aunque se ajustan 21 valores de acción. El resto de combates, incluidos todos los de tipo cup, los juega la red de `microduck-tug-cup8-a66-g66-centre`, un ajuste fino de alinalabaz sobre `rumezhak/microduck-tug-cup7-tug14-search-own`, que a su vez deriva de `DenRakEiw/microduck-songkran-duck-tug14`, con un pequeño ajuste adicional del autor.

La validación se realizó en dos procesos Linux x86_64 independientes en el runner 5 del Arena, que produjeron los mismos cinco resultados y la misma traza; el recibo se distribuye como `x86-replay-receipt.json`.

## Capacidades

- Generar trayectorias de acción (política) para el entorno de simulación Tug of War del Microduck Arena.
- Soportar rondas de rating (semillas 1 a 5) con los resultados declarados en la tarjeta.
- Soportar rondas de tipo cup mediante la red de `microduck-tug-cup8-a66-g66-centre`.
- Ejecutarse como grafo ONNX con ONNX Runtime sobre CPU x86_64.
- Reproducir de forma determinista los cinco resultados y la traza en dos procesos independientes.
- No dispone de generación de texto, código, matemáticas, visión, tool calling, capacidades de agente ni soporte multilingüe, según la información disponible.

## Casos de uso

- Evaluación en el Microduck Arena: la política puede enviarse como entrada a la competición Tug of War del Space `pollen-robotics/microduck-arena`, donde se mide la distancia obtenida con el código oficial del Arena.
- Reproducción de resultados de rating: el recibo `x86-replay-receipt.json` y el SHA-256 de la política permiten verificar en dos procesos que los cinco marcadores (169,71931; 169,23400; 170,01580; 170,30741 y 169,32176 cm) se reproducen de forma idéntica.
- Investigación sobre búsqueda local de acciones: el método empleado (ajustar un número reducido de acciones finales y conservar el cambio solo si mejora el marcador al reproducirlo) sirve como referencia metodológica para experimentos de optimización sobre políticas ya entrenadas.
- Línea base para fusiones de políticas: el repositorio documenta 20 modelos base con relación `merge`, útil para trazar la genealogía de políticas derivadas dentro del ecosistema microduck.
- Auditoría de procedencia: el archivo `NOTICE` lista cada fuente con su revisión exacta, lo que facilita verificar el origen de cada componente en trabajos de trazabilidad de datos y modelos.
- Entornos de simulación robótica 2D con presupuesto de cómputo en CPU: al distribuirse en ONNX y haberse validado con ONNX Runtime sobre Linux x86_64, puede integrarse en pipelines de evaluación automatizados sin GPU.

## Benchmarks y rendimiento

| Ronda | Semilla | Resultado (cm) | Política de origen | Resultado de origen (cm) | Incremento de la búsqueda (cm) |
|---|---|---|---|---|---|
| 1 | Seed 1 | 169,71931 | alinalabaz/microduck-tug-rating-v123 | 169,71912 | 0,000197 |
| 2 | Seed 2 | 169,23400 | alinalabaz/microduck-tug-rating-v66 | 169,13251 | 0,101489 |
| 3 | Seed 3 | 170,01580 | alinalabaz/microduck-tug-rating-v139 | 169,62747 | 0,388330 |
| 4 | Seed 4 | 170,30741 | alinalabaz/microduck-tug-rating-v116 | 169,47455 | 0,832862 |
| 5 | Seed 5 | 169,32176 | alinalabaz/microduck-tug-rating-v145 | 169,32176 | 0,000000 (21 acciones ajustadas sin variación en el marcador) |

Media de las cinco rondas: 169,719656 cm. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible; el único indicador reportado es el marcador de distancia en el Tug of War del Arena.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,0 GB y la inferencia se ha documentado en CPU x86_64 con ONNX Runtime 1.24.4, numpy 2.4.1 y MuJoCo 3.10.0, por lo que no se requiere GPU.
- GPU recomendadas: no disponibles ni declaradas; el autor no especifica aceleración GPU, aunque uno de los modelos base se denomina "rocm", lo que sugiere ejecuciones previas en AMD.
- GPU de consumo: no disponible como requisito, pero al no requerir VRAM en la validación documentada, es compatible con equipos sin GPU.
- Opciones de despliegue: ONNX Runtime 1.24.4 (la única vía documentada en la tarjeta y en el recibo de reproducción); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Resultado declarado | Relación con este repositorio | Licencia |
|---|---|---|---|---|
| jrubiosainz/microduck-tug-r959-f6191dde | Política ONNX (merge + búsqueda) | Media 169,719656 cm (5 rondas) | — | No disponible |
| alinalabaz/microduck-tug-rating-v123 | Política microduck | 169,71912 cm (Seed 1) | Fuente directa de la ronda 1 | No disponible |
| alinalabaz/microduck-tug-rating-v116 | Política microduck | 169,47455 cm (Seed 4) | Fuente directa de la ronda 4 | No disponible |
| alinalabaz/microduck-tug-rating-v139 | Política microduck | 169,62747 cm (Seed 3) | Fuente directa de la ronda 3 | No disponible |
| jrubiosainz/microduck-tug-cup8-a66-g66-centre | Política microduck | No disponible | Base empleada en las rondas cup | No disponible |
| alexhegit/microduck-tug-rocm | Política microduck | No disponible | Base declarada | Apache-2.0 |

No se dispone de datos de parámetros, contexto ni benchmarks de los modelos comparados, por lo que la comparación se limita a resultados de marcador y linaje. No disponible para el resto de ejes.

## Limitaciones y advertencias

- Uso exclusivo en simulación: la tarjeta advierte que no es un controlador para un robot real y que está pensada solo para el Tug of War del Microduck Arena.
- Criterio de entrenamiento: la búsqueda se guía por el marcador de distancia en cinco semillas, con cambios limitados a acciones finales; no hay evidencia de generalización a entornos, tareas o condiciones distintas del Arena.
- Riesgo de sobreajuste a las semillas evaluadas: las mejoras se verifican en las cinco rondas de rating del Arena; el comportamiento en otras semillas no está documentado.
- Licencias: la tarjeta declara que las fuentes de terceros no declaran licencia y que no se les solicitó permiso antes de publicar; solo el trabajo de alexhegit es Apache-2.0 y su texto se incluye. No hay licencia propia declarada, lo que deja el uso comercial en una zona jurídicamente incierta.
- Atribución: el autor pide que cualquier objeción de los autores originales se haga mediante una discusión en el repositorio; en caso de conflicto, la publicación podría retirarse o modificarse.
- Idiomas y sesgos: no disponibles; no aplican en el mismo sentido que en un modelo de lenguaje, pero la tarjeta no documenta ningún análisis de sesgo.
- Falta de información sobre la arquitectura: sin número de parámetros, capas ni datos de entrenamiento, la reproducibilidad completa del entrenamiento no es posible; la determinismo documentado se aplica solo a la inferencia.
- Estadísticas de uso: el repositorio no tiene descargas ni *likes*, por lo que no hay evidencia externa de adopción o validación independiente más allá del recibo del propio autor.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r959-f6191dde
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Base directa para las rondas cup: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Fuente de la ronda 1: https://huggingface.co/alinalabaz/microduck-tug-rating-v123
- Fuente de la ronda 2: https://huggingface.co/alinalabaz/microduck-tug-rating-v66
- Fuente de la ronda 3: https://huggingface.co/alinalabaz/microduck-tug-rating-v139
- Fuente de la ronda 4: https://huggingface.co/alinalabaz/microduck-tug-rating-v116
- Fuente de la ronda 5: https://huggingface.co/alinalabaz/microduck-tug-rating-v145
- Política base de las rondas cup: https://huggingface.co/alinalabaz/microduck-tug-cup8
- Linaje: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Linaje: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Política Apache-2.0: https://huggingface.co/alexhegit/microduck-tug-rocm
- Archivos citados en el repositorio: `NOTICE`, `x86-replay-receipt.json`
