# jrubiosainz/microduck-tug-r1045-9c74a72e

## Resumen

`microduck-tug-r1045-9c74a72e` es una política neuronal para el torneo Tug of War de la Microduck Arena, un espacio de simulación gestionado por Pollen Robotics. No se trata de un modelo de lenguaje ni de un modelo fundacional: es una política de control entrenada y optimizada específicamente para una tarea de robótica simulada (un tirón de guerra entre "patos"), exportada en formato ONNX y publicada con la librería `microduck`. El autor es jrubiosainz y la ficha se creó y actualizó el 28 de diciembre de 2026.

El modelo es un "remix con trabajo propio": cada asalto de la modalidad rating parte de la mejor política publicada para esa semilla y añade una búsqueda local sobre las últimas acciones del episodio. El resultado declarado es una media de 169,721572 cm en los cinco asaltos de rating, con mejoras de entre 0 y 0,001162 cm respecto a las políticas de origen. Para el resto de asaltos (incluidos los de copa) utiliza la red de `microduck-tug-cup8-a66-g66-centre`.

Su relevancia es acotada pero clara dentro de la comunidad de la Arena: documenta de forma reproducible (SHA-256 de la política, recibo de replay en x86_64 y dos procesos independientes con idéntico resultado) cómo una búsqueda ligera sobre acciones finales puede mejorar ligeramente políticas ya optimizadas. El autor advierte explícitamente de que es solo simulación y no un controlador para un robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para control robótico simulado (detalles internos no disponibles); exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible (el autor declara que las fuentes no especifican licencia; solo el trabajo de alexhegit es Apache-2.0) |
| Formato de pesos | ONNX |
| Libreria | microduck |
| Pipeline | robotics |
| Tamano del repositorio | 0.0 GB (sin datos de pesos registrados en la ficha) |
| SHA-256 de la política | `9c74a72e0bd1724d54518947d014fcda5e5dde8a80e05fd89442e02289dd0a7d` |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la red (capas, dimensiones, función de activación ni número de parámetros). Lo que sí se documenta es el procedimiento de construcción: el modelo es un merge (`base_model_relation: merge`) de veinte políticas publicadas por distintos autores (alinalabaz, DenRakEiw, rumezhak, jrubiosainz, alexhegit), y sobre ese punto de partida se aplica una búsqueda local propia.

Esa búsqueda consiste en modificar un pequeño número de valores de acción cerca del final de cada asalto, reproducir el episodio con el código propio de la Arena y conservar el cambio solo si la puntuación mejora. Las primeras 26 acciones de cada asalto no se tocan. En los asaltos de la modalidad copa la política utilizada es la red de `microduck-tug-cup8-a66-g66-centre`, un fine-tuning de alinalabaz sobre `rumezhak/microduck-tug-cup7-tug14-search-own`, que a su vez parte de `DenRakEiw/microduck-songkran-duck-tug14`, con un pequeño ajuste adicional del autor.

La verificación se realizó en dos procesos Linux x86_64 independientes sobre el runner 5 de la Arena, con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4, obteniendo los mismos cinco resultados y la misma traza; el recibo está en `x86-replay-receipt.json`.

## Capacidades

- Control de política para la tarea Tug of War en el simulador de la Microduck Arena (MuJoCo).
- Ejecución de cinco asaltos de rating con puntuaciones de 169,71931, 169,23400, 170,01973, 170,31305 y 169,32176 cm.
- Mejora local de trayectorias: ajuste de valores de acción en la fase final de cada asalto con validación por replay.
- Reproducibilidad determinista verificada en dos procesos independientes (misma traza y mismos resultados).
- Inferencia vía ONNX Runtime, compatible con la librería `microduck`.
- No soporta generación de texto, tool calling, agentes, visión, audio ni capacidades multilingües: es una política de control, no un modelo de lenguaje.

## Casos de uso

- Evaluación en la Microduck Arena: la política se sube como entrada del torneo Tug of War y se mide su rendimiento en los cinco asaltos de rating; su utilidad es comparar estrategias de búsqueda sobre políticas existentes.
- Investigación en optimización de políticas por búsqueda local: sirve como caso documentado de cuánto se puede ganar ajustando acciones finales (mejoras del orden de 0,0002 a 0,0012 cm) sobre políticas ya convergidas.
- Reproducibilidad de experimentos en robótica simulada: el SHA-256 de la política, la versión de MuJoCo, numpy y ONNX Runtime y el recibo de replay permiten replicar exactamente los resultados en un entorno Linux x86_64.
- Estudio de fusiones de políticas (merges): el modelo ejemplifica cómo combinar veinte políticas de distintos autores y registrar la procedencia de cada resultado en una tabla por asalto.
- Pruebas de infraestructura de simulación: verificar que dos procesos independientes con las mismas versiones obtienen trazas idénticas resulta útil para validar determinismo en pipelines de evaluación.
- Docencia sobre procedencia y licencias en modelos abiertos: la ficha muestra explícitamente qué fuentes tienen licencia (alexhegit, Apache-2.0) y cuáles no declaran ninguna, con la advertencia de que no se relicencia el trabajo ajeno.

## Benchmarks y rendimiento

Los datos de rendimiento corresponden a las puntuaciones del torneo (distancia en centímetros en el asalto de rating), no a benchmarks de lenguaje.

| Asalto | Resultado | Origen de partida | Resultado de origen | Mejora de la búsqueda propia |
|---|---|---|---|---|
| Seed 1 | 169,71931 cm | alinalabaz/microduck-tug-rating-v123 | 169,71912 cm | +0,000197 cm |
| Seed 2 | 169,23400 cm | jrubiosainz/microduck-tug-r806-21fea38e | 169,23400 cm | sin cambios |
| Seed 3 | 170,01973 cm | alinalabaz/microduck-tug-rating-v159 | 170,01973 cm | misma puntuación, 4 valores de acción ajustados |
| Seed 4 | 170,31305 cm | alinalabaz/microduck-tug-rating-v157 | 170,31189 cm | +0,001162 cm |
| Seed 5 | 169,32176 cm | alinalabaz/microduck-tug-rating-v150 | 169,32176 cm | sin cambios |
| Media | 169,721572 cm | — | — | — |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio registra un tamaño de 0,0 GB y el modelo no es comparablemente grande a un modelo de lenguaje; se ejecuta como política ONNX sobre CPU o GPU en el runner de la Arena.
- GPU recomendadas: no se especifica ninguna. La evidencia de replay se obtuvo en procesos Linux x86_64 con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4, sin mención de GPU.
- Ejecución en GPU de consumo: no hay datos que permitan afirmarlo ni descartarlo; por el tipo de artefacto (política ONNX de simulación) no parece requerir hardware específico, pero no está documentado.
- Opciones de despliegue: ONNX Runtime con la librería `microduck` y el simulador MuJoCo (versión 3.10.0 según la evidencia). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Resultado relevante (cm) | Origen | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-tug-r1045-9c74a72e (este) | Política remix + búsqueda local | Media 169,721572 | Remix sobre 20 políticas | No disponible | Hugging Face, creado 2026-12-28 |
| alinalabaz/microduck-tug-rating-v157 | Política de rating | 170,31189 (Seed 4) | Propia | No disponible | Hugging Face |
| jrubiosainz/microduck-tug-r806-21fea38e | Política de rating | 169,23400 (Seed 2) | Propia | No disponible | Hugging Face |
| alinalabaz/microduck-tug-rating-v159 | Política de rating | 170,01973 (Seed 3) | Propia | No disponible | Hugging Face |
| rumezhak/microduck-tug-cup7-tug14-search-own | Política de copa | no disponible | Propia | No disponible | Hugging Face |

La comparación directa es limitada: las políticas de origen se emplean como punto de partida del remix, y las diferencias declaradas son de milésimas de centímetro. Para la modalidad copa, este modelo recurre a la red de `microduck-tug-cup8-a66-g66-centre`, por lo que en ese contexto su rendimiento coincide con el de dicha política, cuyo resultado numérico no se detalla.

## Limitaciones y advertencias

- Solo simulación: el autor indica de forma explícita que no es un controlador para un robot real y que no debe usarse como tal.
- Licencias de terceros: las fuentes distintas de alexhegit no declaran licencia; el autor aclara que no relicencia su trabajo y que no pidió permiso a los autores. Uso comercial no garantizado.
- Dependencias estrictas de entorno: los resultados se validaron con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4 en Linux x86_64; otras versiones pueden alterar los resultados.
- Solapamiento con otros modelos: en los asaltos 2, 3 y 5 el resultado es idéntico al de las políticas de origen, de modo que la contribución propia se concentra en los asaltos 1 y 4.
- Sesgo de sobreajuste a las semillas evaluadas: la búsqueda se ajusta por asalto y semilla, por lo que la mejora media de 169,721572 cm es específica de esos cinco asaltos y no mide generalización a semillas no vistas.
- Trazabilidad de orígenes: la ficha remite a las model cards de cada política base para conocer sus propias fuentes y procedimientos, y el archivo `NOTICE` para las revisiones exactas.
- Sin información sobre arquitectura ni número de parámetros, no es posible estimar requisitos de cómputo a partir de la ficha.
- No dispone de capacidades de lenguaje, visión ni agente: cualquier expectativa en ese sentido es inaplicable a este artefacto.

## Enlaces

- [Ficha del modelo en Hugging Face](https://huggingface.co/jrubiosainz/microduck-tug-r1045-9c74a72e)
- [Microduck Arena (Space de Pollen Robotics)](https://huggingface.co/spaces/pollen-robotics/microduck-arena)
- [jrubiosainz/microduck-tug-cup8-a66-g66-centre](https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre)
- [alinalabaz/microduck-tug-rating-v123](https://huggingface.co/alinalabaz/microduck-tug-rating-v123)
- [alinalabaz/microduck-tug-rating-v150](https://huggingface.co/alinalabaz/microduck-tug-rating-v150)
- [alinalabaz/microduck-tug-rating-v157](https://huggingface.co/alinalabaz/microduck-tug-rating-v157)
- [alinalabaz/microduck-tug-rating-v159](https://huggingface.co/alinalabaz/microduck-tug-rating-v159)
- [jrubiosainz/microduck-tug-r806-21fea38e](https://huggingface.co/jrubiosainz/microduck-tug-r806-21fea38e)
- [rumezhak/microduck-tug-cup7-tug14-search-own](https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own)
- [DenRakEiw/microduck-songkran-duck-tug14](https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14)
- [alexhegit/microduck-tug-rocm](https://huggingface.co/alexhegit/microduck-tug-rocm) (licencia Apache-2.0)
