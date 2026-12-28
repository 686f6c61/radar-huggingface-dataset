# jrubiosainz/microduck-tug-r980-0c1f17e8

## Resumen

`jrubiosainz/microduck-tug-r980-0c1f17e8` es una política neuronal para la prueba de "tira y afloja" (Tug of War) del entorno de simulación Microduck Arena, publicado por el usuario jrubiosainz el 28 de diciembre de 2026. No es un modelo de lenguaje ni un controlador de robot real: es un artefacto de simulación, etiquetado con el pipeline `robotics` y distribuido en formato ONNX dentro de la librería `microduck`. Su función es seleccionar acciones en cada paso de una simulación física (MuJoCo) para maximizar la distancia recorrida en centímetros en cada combate ("bout").

El modelo se presenta como un *remix* que combina trabajo propio con políticas previamente publicadas por otros autores del ecosistema Microduck (alinalabaz, DenRakEiw, rumezhak, GinDuck y alexhegit). Cada uno de los cinco combates de *rating* parte de la mejor política publicada para esa semilla; la búsqueda propia del autor ajusta unas pocas acciones cerca del final del combate y conserva el cambio solo si la puntuación mejora al reproducirlo con el código de la Arena. El resultado declarado es una media de 169,719948 cm en los cinco combates.

La relevancia actual es acotada pero interesante para investigaciones en optimización de políticas de control en simulación: el modelo documenta con trazabilidad de revisiones cómo una búsqueda local sobre los últimos pasos de una trayectoria puede mejorar ligeramente el rendimiento de una política ya optimizada. El repositorio ocupa 0,0 GB y no registra descargas ni *likes*.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (política neuronal ONNX para control en simulación; no se especifica la topología) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (se describe la ventana de acción como secuencia de pasos; las primeras 26 acciones de cada combate son las de la política fuente) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no aplica a un modelo de control) |
| Licencia | no disponible (los autores de las políticas fuente declaran ausencia de licencia, salvo alexhegit, Apache-2.0) |
| Formato de pesos | ONNX (SHA-256 de la política: `0c1f17e87de71db117b5f4ad281cbc167edd678fe0abb5b133a4a49f581b3569`) |

## Arquitectura y entrenamiento

No se proporciona información sobre la arquitectura de red (capas, dimensiones, tipo de red). Se trata de una política neuronal empaquetada en ONNX que actúa como controlador dentro de la simulación de Microduck Arena. El modelo es un *merge* de múltiples modelos base declarados: `jrubiosainz/microduck-tug-cup8-a66-g66-centre`, la serie `alinalabaz/microduck-tug-rating-*` (v7, v19, v20, v21, v22, v66, v116, v123, v150), `DenRakEiw/microduck-git-pull-force-*` (v16, v17, rating-v2) y `songkran-duck-tug14`, `jrubiosainz/microduck-tug-r967-b7ba011a`, `jrubiosainz/microduck-tug-cup7-rocm-*`, `rumezhak/microduck-tug-cup7-tug14-search-own` y `alexhegit/microduck-tug-rocm`.

El procedimiento de construcción es de búsqueda local (*search remix*): cada combate parte del mejor resultado publicado para esa semilla, se ajustan unas pocas acciones cercanas al final del combate, se reproduce el combate con el código de la Arena y se mantiene el ajuste si la distancia en cm mejora. Se detallan los incrementos por semilla: semilla 1, +0,000197 cm sobre `alinalabaz/tug-rating-v123`; semilla 2, +0,101489 cm sobre `alinalabaz/tug-rating-v66`; semilla 3, sin cambios sobre `jrubiosainz/tug-r967-b7ba011a` (170,01628 cm); semilla 4, +0,833839 cm sobre `alinalabaz/tug-rating-v116`; semilla 5, misma puntuación que `alinalabaz/tug-rating-v150` pero con 75 valores de acción ajustados. El resto de combates (todos los de copa) se juega con la red de `microduck-tug-cup8-a66-g66-centre`.

La verificación se realizó en dos procesos Linux x86_64 independientes sobre el runner 5 de la Arena, con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4, obteniendo las mismas cinco puntuaciones y la misma traza (evidencia en `x86-replay-receipt.json`). No se documenta número de tokens de entrenamiento, composición de datos, RLHF/DPO ni innovaciones de atención; no son aplicables a un artefacto de control.

## Capacidades

- Generación de acciones de control para la tarea de Tug of War en Microduck Arena (simulación MuJoCo).
- Reproducción determinista de combates en Linux x86_64 con las versiones indicadas de numpy, MuJoCo y ONNX Runtime.
- Mejora local de trayectorias: ajuste de las últimas acciones de un combate para incrementar la distancia final en centímetros.
- Integración con el código oficial de la Arena para validar y puntuar cada combate (`replay` sobre el runner).
- No es un modelo de lenguaje: no hay generación de texto, razonamiento, código, matemáticas, visión, *tool calling*, agentes ni capacidades multilingües.

## Casos de uso

- **Validación de récords en la Microduck Arena**: se puede ejecutar la política bajo el runner de la Arena (MuJoCo 3.10.0, ONNX Runtime 1.24.4) para comprobar las puntuaciones declaradas y la traza, gracias al SHA-256 del modelo y al informe de reproducción en dos procesos independientes.
- **Investigación en optimización local de políticas de control**: sirve como caso de estudio para medir cuánto se gana ajustando solo las acciones finales de una trayectoria (incrementos de entre 0,000197 cm y 0,833839 cm en las cinco semillas documentadas).
- **Comparación de políticas base en entornos de simulación**: permite contrastar el rendimiento de políticas de distintos autores (alinalabaz, DenRakEiw, rumezhak, GinDuck, alexhegit) sobre las mismas semillas y con el mismo procedimiento de evaluación.
- **Benchmarking de infraestructura de simulación**: sirve para verificar reproducibilidad de un flujo ONNX + MuJoCo entre entornos x86_64, útil para detectar diferencias de versión que alteren la traza.
- **Desarrollo de pipelines de *merge* de políticas**: el repositorio documenta revisiones exactas de cada modelo base en `NOTICE`, por lo que puede usarse como plantilla de trazabilidad para agregados de modelos en entornos de robótica simulada.
- **Docencia o práctica de ingeniería de evaluación**: ilustra un método de búsqueda con criterio de aceptación (*score* solo empeora/mejora con replay) y con registro de evidencia reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible en formato estándar (MMLU, HumanEval, GSM8K, etc.), al no tratarse de un modelo de lenguaje. La información de evaluación propia del repositorio es la siguiente:

| Combate | Resultado (cm) | Política de partida | Incremento del autor |
|---|---|---|---|
| Semilla 1 | 169,71931 | `alinalabaz/tug-rating-v123` (169,71912 cm) | +0,000197 cm |
| Semilla 2 | 169,23400 | `alinalabaz/tug-rating-v66` (169,13251 cm) | +0,101489 cm |
| Semilla 3 | 170,01628 | `jrubiosainz/tug-r967-b7ba011a` (170,01628 cm) | sin cambios |
| Semilla 4 | 170,30839 | `alinalabaz/tug-rating-v116` (169,47455 cm) | +0,833839 cm |
| Semilla 5 | 169,32176 | `alinalabaz/tug-rating-v150` (169,32176 cm) | misma puntuación, 75 valores de acción ajustados |
| Media | 169,719948 | — | — |

No hay datos de latencia ni de *throughput* en la información proporcionada.

## Requisitos de hardware

- No se especifican requisitos de VRAM. El artefacto es una política ONNX para simulación; el coste computacional se asocia a la ejecución del entorno MuJoCo y del ONNX Runtime, no a un LLM.
- Versiones de referencia documentadas: Linux x86_64, numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4 (runner 5 de la Arena).
- No hay información sobre GPU recomendadas (A100, H100, RTX 4090) ni sobre si cabe en GPU de consumo; el elevado número de modelos base con sufijo ROCm sugiere compatibilidad con entornos AMD ROCm en la cadena de origen, pero el repositorio no lo detalla.
- Opciones de despliegue: ejecución con ONNX Runtime (descrita),o integración en el código de la Arena; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables).
- Latencia y *throughput*: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Resultado (media cm) | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r980-0c1f17e8` | Política ONNX para Tug of War (remix) | 169,719948 | no disponible | Pública en HF (0 descargas, 0 likes) |
| `alinalabaz/microduck-tug-rating-v123` | Política de rating | 169,71912 (semilla 1) | no disponible | Pública en HF |
| `alinalabaz/microduck-tug-rating-v116` | Política de rating | 169,47455 (semilla 4) | no disponible | Pública en HF |
| `jrubiosainz/microduck-tug-r967-b7ba011a` | Política de rating | 170,01628 (semilla 3) | no disponible | Pública en HF |
| `alexhegit/microduck-tug-rocm` | Política ROCm | no disponible | Apache-2.0 | Pública en HF |

No hay datos de parámetros, contexto ni benchmarks estándar para ninguno de los comparables en la información proporcionada.

## Limitaciones y advertencias

- El propio autor advierte: **"Simulation only. Not a controller for a real robot."** No debe usarse en robótica física.
- El modelo es un *remix* de 20 modelos base; la mayor parte del rendimiento proviene de políticas ajenas, no de esta aportación (incrementos de hasta 0,83 cm).
- Licencias: los modelos base de alinalabaz, DenRakEiw, rumezhak y GinDuck no declaran licencia; solo alexhegit publica Apache-2.0. El autor indica que no ha relicenciado el trabajo ajeno y que no pidió permiso previo a los autores (se ofrece abrir una discusión si alguien objeta). Esto implica riesgo legal si se intenta reutilizar comercialmente.
- Riesgo de sobreajuste a las cinco semillas del *rating* y a la versión exacta del entorno (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4); cambios de versión podrían invalidar las puntuaciones y la traza reproducida.
- Sin datos de arquitectura, parámetros ni cuantización: es difícil estimar coste, portabilidad y comportamiento fuera de este entorno.
- El repositorio es de 0,0 GB según la ficha de HF, lo que puede indicar que los pesos no están presentes o se almacenan de forma distinta; la evidencia se apoya en el SHA-256 de la política, que conviene verificar.
- Sin datos de sesgo, alucinación ni cobertura idiomática porque no es un modelo de lenguaje; estas categorías no son aplicables.
- Advertencia general del autor: si algún autor de las políticas base objeta, el procedimiento previsto es abrir una discusión en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r980-0c1f17e8
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base principal de la cadena de copa: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Modelos base de *rating* citados: https://huggingface.co/alinalabaz/microduck-tug-rating-v123 · https://huggingface.co/alinalabaz/microduck-tug-rating-v66 · https://huggingface.co/alinalabaz/microduck-tug-rating-v116 · https://huggingface.co/alinalabaz/microduck-tug-rating-v150 · https://huggingface.co/jrubiosainz/microduck-tug-r967-b7ba011a
- Modelos base adicionales: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own · https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14 · https://huggingface.co/alexhegit/microduck-tug-rocm
- Evidencia de reproducción en el repositorio: `x86-replay-receipt.json` y `NOTICE` (incorporados en el repo del modelo)
