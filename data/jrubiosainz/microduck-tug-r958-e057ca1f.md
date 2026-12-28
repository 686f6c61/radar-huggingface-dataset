# jrubiosainz/microduck-tug-r958-e057ca1f

## Resumen

`microduck-tug-r958-e057ca1f` es una política de control para robótica publicada por el usuario jrubiosainz en Hugging Face, etiquetada con el pipeline `robotics` y la librería `microduck`. No es un modelo de lenguaje: es una red neuronal de política exportada en ONNX que controla un agente en la prueba de "Tug of War" de la [Microduck Arena](https://huggingface.co/spaces/pollen-robotics/microduck-arena). El autor advierte explícitamente que es de simulación y que no sirve como controlador de un robot real.

El modelo es un "remix" construido mediante fusión (`base_model_relation: merge`) de veinte políticas previas publicadas por otros usuarios (alinalabaz, DenRakEiw, rumezhak, alexhegit y el propio jrubiosainz). Sobre esa base, el autor aplica una búsqueda local que modifica unas pocas acciones al final de cada combate de puntuación (rating bout) y las conserva solo si mejoran la puntuación al reproducirlas con el código de la Arena. Las primeras 26 acciones de cada combate permanecen intactas.

Su relevancia es acotada: se trata de una entrada de competición (hasta la fecha con 0 descargas y 0 "likes") que documenta de forma trazable su procedencia, sus puntuaciones por semilla y una huella SHA-256 de la política (`e057ca1f...f9308`), verificada en dos procesos Linux x86_64 independientes sobre el runner 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4). No hay información sobre arquitectura interna, número de parámetros ni contexto, por lo que esos datos figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (red de politica exportada en ONNX; arquitectura interna no documentada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (politica de control por acciones, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica / no disponible (modelo de robotica, no de texto) |
| Licencia | no disponible para este repositorio; los pesos base de alexhegit son Apache-2.0, el resto de fuentes no declaran licencia |
| Formato de pesos | ONNX |
| Pipeline | robotics |
| Libreria | microduck |
| Tamano del repositorio | 0.0 GB reportados en Hugging Face |
| Relacion con modelos base | merge de 20 politicas previas |
| SHA-256 de la politica | `e057ca1fbd76cfc5faf93d79662f93f00d0c9c4098180e1ee04f9e445d7f9308` |
| Entorno de verificacion | Linux x86_64, numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4 (Arena runner 5) |

## Arquitectura y entrenamiento

No se documenta la arquitectura de la red (capas, tipo de red, entradas y salidas). Lo que sí se detalla es el procedimiento de construcción: el modelo parte de la fusión de veinte checkpoints publicados (`base_model` con relación `merge`). Para los combates de puntuación (`rating bouts`) con semillas 1 a 5, cada uno arranca de la mejor política publicada para esa semilla, y la búsqueda propia del autor ajusta unas pocas acciones cercanas al final del combate, dejando intactas las primeras 26 acciones de cada uno. El resto de combates (todos los de copa, `cup bouts`) se juegan con la red de `microduck-tug-cup8-a66-g66-centre`, que es un ajuste fino de alinalabaz sobre `rumezhak/microduck-tug-cup7-tug14-search-own`, a su vez construido sobre `DenRakEiw/microduck-songkran-duck-tug14`, con un pequeño ajuste adicional del autor.

El entrenamiento no se describe en términos de tokens, dataset ni técnicas de alineación (RLHF/DPO), algo esperable al tratarse de una política de control. La validación se apoya en la repetición determinista de los cinco combates de puntuación en dos procesos independientes, con resultados y traza idénticos, lo que sugiere un uso cuidadoso de semillas y del entorno MuJoCo para garantizar reproducibilidad. No se mencionan innovaciones técnicas como decodificación especulativa ni atención lineal.

## Capacidades

- Control de política para la prueba de "Tug of War" en la Microduck Arena (entorno de simulación MuJoCo).
- Ejecución reproducible de combates de puntuación para las semillas 1 a 5 y de combates de copa.
- Exportación en ONNX, ejecutable con ONNX Runtime (versión verificada 1.24.4).
- Determinismo comprobado en dos procesos separados sobre el runner de la Arena.
- No es un modelo de texto: no hay generación de lenguaje, razonamiento, código, matemáticas ni visión.
- No aplica tool calling, function calling, agentes ni razonamiento multi-paso en el sentido de un LLM.
- No aplica capacidades multilingües, modo "thinking", audio ni cualquier modalidad de texto.
- Restricción explícita del autor: apto solo para simulación, no para controlar un robot real.

## Casos de uso

- Participación en la Microduck Arena: entregar esta política como participación en el "Tug of War" y comparar sus puntuaciones por semilla con otras entradas publicadas.
- Reproducción de resultados de competición: ejecutar el repositorio con ONNX Runtime y MuJoCo (versiones documentadas) para verificar el SHA-256 de la política y reproducir las cinco puntuaciones registradas.
- Investigación sobre mezcla de políticas (model merging) en robótica: usar el árbol de modelos base como ejemplo reproducible de fusión de veinte checkpoints con trazabilidad completa de revisiones en `NOTICE`.
- Búsqueda local de acciones en políticas existentes: emplear la metodología descrita (ajuste de acciones finales, reejecución y conservación solo si mejora) como plantilla para optimizar políticas propias en el simulador.
- Referencia de verificabilidad en competiciones de robótica: consultar el fichero `x86-replay-receipt.json` como ejemplo de acta de reproducción con hashes y versiones de entorno para auditar resultados.
- Estudio de licenciamiento en agregados comunitarios: analizar cómo un remix combina fuentes con licencia Apache-2.0 y otras sin licencia declarada, con aviso explícito del autor y apertura de discusión ante posibles objeciones.
- Docencia sobre reproducibilidad en entornos simulados: usar el caso PINNED con un entorno controlado (MuJoCo 3.10.0) como ejemplo de evaluación determinista de políticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en el formato habitual (MMLU, HumanEval, GSM8K, etc.), por ser un modelo de política. Se incluyen a continuación las puntuaciones del propio repositorio para los combates de puntuación:

| Combate | Semilla | Resultado (cm) | Fuente de partida | Aportación de la búsqueda |
|---|---|---|---|---|
| Rating bout | Seed 1 | 169,71931 | `alinalabaz/microduck-tug-rating-v123` (169,71912 cm) | +0,000197 cm |
| Rating bout | Seed 2 | 169,23400 | `alinalabaz/microduck-tug-rating-v66` (169,13251 cm) | +0,101489 cm |
| Rating bout | Seed 3 | 170,00180 | `alinalabaz/microduck-tug-rating-v147` (170,00180 cm) | Sin cambios |
| Rating bout | Seed 4 | 170,30741 | `alinalabaz/microduck-tug-rating-v116` (169,47455 cm) | +0,832862 cm |
| Rating bout | Seed 5 | 169,32176 | `alinalabaz/microduck-tug-rating-v145` (169,32176 cm) | Mismo resultado; 21 valores de acción ajustados |
| Media | — | 169,716855 | — | — |

No se aportan métricas para los combates de copa más allá de indicar que los juega la red de `microduck-tug-cup8-a66-g66-centre`.

## Requisitos de hardware

- No se publican requisitos de VRAM ni de memoria. El tamaño del repositorio se reporta como 0.0 GB, coherente con una política ONNX muy pequeña (no hay parámetros documentados que permitan calcularlo).
- Al ser una política de control en formato ONNX, la inferencia se ha verificado en CPU sobre Linux x86_64 (runner 5 de la Arena) con ONNX Runtime 1.24.4 y MuJoCo 3.10.0.
- No hay GPU recomendada indicada; el uso de GPU no se menciona en la información disponible.
- Opciones de despliegue: ejecución con microduck/ONNX Runtime y el simulador MuJoCo de la Microduck Arena. No se documenta compatibilidad con vLLM, TGI, llama.cpp ni Ollama (no aplican a un modelo de política).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Resultado/score | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r958-e057ca1f` (este) | Política robótica ONNX (Tug of War) | Media 169,716855 cm en 5 semillas | no disponible | no disponible (base Apache-2.0 parcial) | Público en HF, 0 descargas |
| `alinalabaz/microduck-tug-rating-v123` | Política robótica, base de Seed 1 | 169,71912 cm (superada ligeramente por este en Seed 1) | no disponible | no disponible | Público en HF |
| `alinalabaz/microduck-tug-rating-v147` | Política robótica, base de Seed 3 | 170,00180 cm (idéntica en Seed 3) | no disponible | no disponible | Público en HF |
| `jrubiosainz/microduck-tug-cup8-a66-g66-centre` | Política robótica, usada para combates de copa | No se reporta score propio | no disponible | no disponible | Público en HF |
| `alexhegit/microduck-tug-rocm` | Política robótica (una de las fuentes) | No se reporta score propio | no disponible | Apache-2.0 | Público en HF |

Los cuatro modelos base son de la misma familia (`microduck`) y resuelven la misma tarea; las diferencias se limitan a los resultados por semilla, la procedencia de la fusión y el estado de licencia.

## Limitaciones y advertencias

- Aviso explícito del autor: solo simulación, no es un controlador para un robot real.
- Licencias: los pesos de `alexhegit` son Apache-2.0, pero el resto de fuentes no declaran licencia. El autor indica que no relicencia esos trabajos y que no pidió permiso a los autores antes de publicar; pide abrir una discusión si algún autor se opone. El uso comercial de este agregado es, por tanto, incierto y requiere revisión jurídica.
- No hay documentación de sesgos porque el modelo no trata datos sociales ni lingüísticos; el riesgo relevante es de generalización fuera de las condiciones del simulador.
- Riesgo de alucinación: no aplica en sentido de LLM; el riesgo análogo es que la política explote condiciones específicas del entorno MuJoCo y no transfiera fuera de él.
- Contexto e idioma: no aplica; no es un modelo de texto.
- Resultados estrechos: la búsqueda del autor solo modifica acciones al final de los combates y deja intactas las primeras 26; las mejoras son en general muy pequeñas (desde 0 cm hasta 0,83 cm) y dependen de la reproducibilidad exacta del entorno.
- Determinismo dependiente de versiones: la reproducibilidad se verificó con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4; otras versiones pueden alterar los resultados.
- Trazabilidad: el modelo depende de veinte checkpoints base con revisiones exactas listadas en `NOTICE`; el uso sin esas revisiones puede variar el comportamiento.
- Popularidad nula (0 descargas, 0 "likes", creado el 2026-12-28): sin validación externa de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r958-e057ca1f
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base principal (cup8): https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Fuente de alexhegit (Apache-2.0): https://huggingface.co/alexhegit/microduck-tug-rocm
- Fuente de rumezhak (tug14): https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Fuente de DenRakEiw (songkran): https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Fuente de alinalabaz (rating v123): https://huggingface.co/alinalabaz/microduck-tug-rating-v123
- Fichero de verificación: `x86-replay-receipt.json` (incluido en el repositorio)
- Fichero de créditos y licencias: `NOTICE` (incluido en el repositorio)
