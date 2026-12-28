# jrubiosainz/microduck-tug-r770-ddd65b00

## Resumen

`jrubiosainz/microduck-tug-r770-ddd65b00` es una política de control para robótica simulada publicada por el usuario `jrubiosainz` en Hugging Face, etiquetada con las etiquetas `microduck`, `microduck-policy`, `microduck-arena`, `robotics` y `onnx`. Se trata de una entrada para la competición Tug of War de la Microduck Arena, un espacio de simulación de Hugging Face gestionado por Pollen Robotics. El autor indica explícitamente que el modelo es solo de simulación y que no es un controlador para un robot real.

El modelo es un remix construido mediante fusión (`base_model_relation: merge`) a partir de veinte modelos base publicados por distintos autores (alinalabaz, DenRakEiw, jrubiosainz, rumezhak y alexhegit), entre ellos `alinalabaz/microduck-tug-rating-v88`, `alinalabaz/microduck-tug-rating-v122` y `jrubiosainz/microduck-tug-cup8-a66-g66-centre`. La contribución propia del autor consiste en una búsqueda local que modifica unas pocas acciones cerca del final de cada combate de rating y conserva el cambio cuando la puntuación mejora al reproducirlo con el código oficial de la Arena; las primeras 26 acciones de cada combate quedan intactas.

Su relevancia es acotada: no es un modelo de lenguaje generalista, sino una política de control evaluada en un entorno de simulación concreto. El resultado agregado declarado es una media de 169,323605 cm en cinco combates de rating (semillas 1 a 5), y el repositorio incluye evidencia de reproducibilidad (hash SHA-256 de la política y un recibo de replay en dos procesos Linux x86_64 independientes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (política de control para robótica simulada, empaquetada en ONNX; no se describe la arquitectura interna de la red) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No aplica / no disponible (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | No disponible (formato ONNX; no se documentan cuantizaciones) |
| Idiomas soportados | No disponibles (no es un modelo de lenguaje) |
| Licencia | No disponible (el autor declara que las fuentes distintas de alexhegit no declaran licencia y no se relicencia su trabajo; la parte de alexhegit es Apache-2.0) |
| Formato de pesos | ONNX |
| Libreria | microduck |
| Pipeline | robotics |
| Tamano del repositorio | 0.0 GB (según el dato de Hugging Face) |
| SHA-256 de la politica | `ddd65b00405fcbedd9041bef18a9fb7d222b3f0472fbff2c7aec0635648933fb` |
| Relacion con modelos base | merge (20 modelos base) |
| Fecha de creacion | 2026-12-28T05:58:47Z |
| Fecha de actualizacion | 2026-12-28T05:58:51Z |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

No se documenta la arquitectura interna de la red neuronal de la política. Lo que sí se detalla es el formato de distribución (ONNX, librería `microduck`, pipeline `robotics`) y el procedimiento de construcción: una fusión de veinte modelos base más una búsqueda local de acciones. El autor explica que cada combate de rating parte del mejor combate publicado para esa semilla y que su búsqueda modifica unas pocas acciones cerca del final del combate, reproduciéndolo con el código propio de la Arena y aceptando el cambio solo si la puntuación sube. Las primeras 26 acciones de cada combate no se tocan.

En cuanto a los datos de entrenamiento (número de tokens, composición del dataset, RLHF o DPO), no hay información disponible: no aplica en el sentido habitual, ya que se trata de una política de control entrenada o fusionada por terceros y cuyo linaje se describe únicamente mediante los modelos base. El autor cita a alinalabaz, DenRakEiw, rumezhak, GinDuck y alexhegit como autores de las políticas de origen, y señala que todos los combates de copa los juega la red de `microduck-tug-cup8-a66-g66-centre`, un ajuste fino de alinalabaz sobre `rumezhak/tug-cup7-tug14-search-own`, a su vez construido sobre `DenRakEiw/songkran-duck-tug14`.

La innovación técnica declarada es metodológica, no arquitectónica: la evaluación reproducible con doble ejecución en procesos separados Linux x86_64 sobre el runner 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4), que produjo las mismas cinco puntuaciones y la misma traza en ambos casos, documentada en `x86-replay-receipt.json`.

## Capacidades

- Control de una política robótica simulada en el entorno Tug of War de la Microduck Arena.
- Ejecución como entrada de competición en la categoría de rating y en combates de copa (estos últimos mediante la red de `microduck-tug-cup8-a66-g66-centre`).
- Reproducibilidad verificada: misma traza y mismos resultados en dos procesos independientes bajo MuJoCo 3.10.0 y ONNX Runtime 1.24.4.
- No dispone de generación de texto, razonamiento lingüístico, código, matemáticas, visión, audio, tool calling, agentes ni capacidades multilingües: es una política de control, no un modelo de propósito general.
- No se documentan modos especiales (thinking, visión, audio).

## Casos de uso

- Evaluación comparativa de políticas en la Microduck Arena: el modelo puede registrarse como entrada en los combates de rating de la competición y compararse con otras políticas publicadas usando las mismas semillas y el mismo runner.
- Reproducción de resultados de investigación en simulación: gracias al recibo de replay (`x86-replay-receipt.json`) y al SHA-256 de la política, sirve como caso de estudio de trazabilidad y reproducibilidad en entornos MuJoCo + ONNX Runtime.
- Línea base para experimentos de búsqueda de acciones: el método descrito (modificar las últimas acciones de un combate y conservar la mejora) puede replicarse sobre este modelo como punto de partida para investigar optimización de políticas por búsqueda local.
- Estudio de linaje y fusiones de modelos: al declarar veinte modelos base y su relación de merge, el repositorio es útil para analizar cómo se combinan políticas de distintos autores y qué aporta cada eslabón de la cadena.
- Docencia y divulgación sobre robótica simulada: el modelo ilustra el ciclo completo de publicación, evaluación con semillas fijas y verificación independiente en un entorno de simulación física.
- Experimentación en entornos de CI para simulación: el pipeline de replay con versiones fijadas de numpy, MuJoCo y ONNX Runtime puede integrarse en un flujo de integración continua para detectar regresiones de política entre revisiones.

## Benchmarks y rendimiento

| Combate de rating | Resultado (cm) | Origen declarado | Aportacion de la busqueda |
|---|---|---|---|
| Seed 1 | 169,71911 | `alinalabaz/tug-rating-v88` (169,19082 cm) | +0,528282 cm |
| Seed 2 | 169,23399 | `alinalabaz/tug-rating-v66` (169,13251 cm) | +0,101483 cm |
| Seed 3 | 168,93792 | `jrubiosainz/tug-r613-89c70ab5` (168,93792 cm) | sin cambios |
| Seed 4 | 169,47522 | `alinalabaz/tug-rating-v122` (169,47522 cm) | sin cambios |
| Seed 5 | 169,25179 | `alinalabaz/tug-rating-v94` (168,55829 cm) | +0,693506 cm |
| Media | 169,323605 | — | — |

No se han publicado en la información disponible resultados de benchmarks adicionales (tipo MMLU, HumanEval, GSM8K u otros). Los únicos datos de rendimiento son las puntuaciones de los cinco combates de rating de la Microduck Arena indicados en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio declara 0.0 GB de tamaño, por lo que el artefacto debe ser muy pequeño, pero no se publica el tamaño real de los pesos ni el consumo de memoria.
- GPU recomendadas: no disponibles. El autor documenta ejecuciones en CPU sobre Linux x86_64 (runner de la Arena) con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4, lo que indica que no requiere GPU.
- Compatibilidad con GPU de consumo: previsiblemente sí, dado el formato ONNX y la ausencia de requisitos de GPU documentados; no se especifican modelos concretos.
- Opciones de despliegue: ONNX Runtime (versión de referencia 1.24.4) con MuJoCo 3.10.0 como simulador y numpy 2.4.1; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles. No se publican tiempos de inferencia; solo se indica que dos procesos independientes reprodujeron la misma traza y los mismos resultados.

## Comparativa con modelos similares

| Modelo | Tipo | Resultado en el combate de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r770-ddd65b00` (este modelo) | Política de control simulada, ONNX | 169,71911 cm (seed 1) / 169,323605 cm de media en 5 semillas | No disponible | Repositorio Hugging Face público, 0 descargas |
| `alinalabaz/microduck-tug-rating-v88` | Política de control simulada | 169,19082 cm (seed 1) | No disponible | Público en Hugging Face |
| `alinalabaz/microduck-tug-rating-v122` | Política de control simulada | 169,47522 cm (seed 4) | No disponible | Público en Hugging Face |
| `jrubiosainz/microduck-tug-cup8-a66-g66-centre` | Política de control simulada | No disponible | No disponible | Público en Hugging Face |

Los modelos comparables son, en la práctica, las otras políticas de la misma competición, ya que no existen datos públicos de arquitecturas ni de rendimiento fuera del entorno Tug of War. No se dispone de comparaciones con modelos de propósito general porque la categoría no es equivalente.

## Limitaciones y advertencias

- Es un modelo de simulación: el autor advierte explícitamente de que no es un controlador para un robot real. No debe transferirse a hardware físico sin validación adicional.
- Licencias heterogéneas y en su mayoría ausentes: la model card indica que alexhegit publica su trabajo bajo Apache-2.0, pero las demás fuentes (alinalabaz, DenRakEiw, rumezhak, GinDuck) no declaran licencia. El autor no relicencia ese trabajo y reconoce que no pidió permiso a los autores antes de publicar la entrada; recomienda abrir una discusión en el repositorio en caso de objeción.
- Riesgo de alucinación: no aplica en el sentido habitual por tratarse de una política de control, pero la fiabilidad está limitada al entorno de simulación y a las condiciones de la Microduck Arena.
- Alcance de la contribución: solo cambia unas pocas acciones cerca del final de cada combate (las primeras 26 acciones no se modifican) y en dos de las cinco semillas no aporta mejora alguna; la mejora agregada frente a los mejores combates publicados es pequeña (una media de 169,323605 cm sobre combates de referencia que ya rondan 169 cm).
- Sesgos conocidos: no disponibles; no se documenta ningún análisis de sesgo ni de robustez frente a cambios en el simulador o en las condiciones iniciales.
- Dependencia de versiones muy concretas del entorno (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) para la reproducibilidad de la traza documentada.
- Restricciones de uso comercial: no aclaradas; ante la ausencia de licencia en varias fuentes y la advertencia del autor sobre relicenciamiento, cualquier uso comercial debería consultarse con los autores originales.
- Sin información sobre idiomas, contexto o cuantización porque no son parámetros aplicables a este artefacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r770-ddd65b00
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base principal de copa: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Modelo base de rating (v88): https://huggingface.co/alinalabaz/microduck-tug-rating-v88
- Modelo base de rating (v122): https://huggingface.co/alinalabaz/microduck-tug-rating-v122
- Modelo base de rating (v66): https://huggingface.co/alinalabaz/microduck-tug-rating-v66
- Modelo base de rating (v94): https://huggingface.co/alinalabaz/microduck-tug-rating-v94
- Modelo base (tug-r613): https://huggingface.co/jrubiosainz/microduck-tug-r613-89c70ab5
- Modelo base (rumezhak): https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base (DenRakEiw): https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Modelo base (alexhegit, Apache-2.0): https://huggingface.co/alexhegit/microduck-tug-rocm
