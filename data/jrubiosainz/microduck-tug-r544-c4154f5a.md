# jrubiosainz/microduck-tug-r544-c4154f5a

## Resumen

`microduck-tug-r544-c4154f5a` es una política de control para robótica simulada publicada por el usuario de Hugging Face `jrubiosainz` dentro del ecosistema Microduck. No es un modelo de lenguaje ni un controlador para un robot real: es una política entrenada en simulación para la prueba "Tug of War" de la [Microduck Arena](https://huggingface.co/spaces/pollen-robotics/microduck-arena), una competición de robots simulados en MuJoCo donde la política decide las acciones de tracción del robot.

El modelo es un *remix* construido por fusión (`base_model_relation: merge`) de 19 políticas publicadas por distintos autores (alinalabaz, DenRakEiw, rumezhak, alexhegit y jrubiosainz), y se acompaña de una búsqueda propia que modifica unas pocas acciones al final de cada episodio. El resultado se evalúa por longitud de tracción en centímetros: la media de los cinco *rating bouts* reportados es de 169,085857 cm, con mejoras sobre las políticas de origen que van de 0,000006 cm a 0,085908 cm.

Su relevancia es acotada pero concreta: sirve como referencia reproducible de política para la arena (pesos ONNX, hash SHA-256 documentado y verificación en dos procesos Linux independientes) y como caso de estudio de fusión de políticas y búsqueda local en entornos simulados. El repositorio ocupa 0,0 GB y no declara licencia ni idiomas.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de control exportada a ONNX; no se describe la topología de red) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; actúa sobre observaciones por paso en MuJoCo) |
| Tipos de cuantizacion | no disponible (formato ONNX; no se documentan cuantizaciones) |
| Idiomas soportados | no disponibles (no aplica) |
| Licencia | no disponible (el autor indica que las fuentes no declaran licencia salvo alexhegit, Apache-2.0, cuyo texto se incluye en `NOTICE`) |
| Formato de pesos | ONNX (librería `microduck`; SHA-256 de la política: `c4154f5a9d289f1319acc7be55d2cfa3b2e9d51d07f5b3057642699fcdbfb0b4`) |

Datos adicionales del repositorio: pipeline `robotics`, librería `microduck`, tamaño 0.0 GB, 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el 2026-12-27.

## Arquitectura y entrenamiento

No se publica la arquitectura interna de la red: la model card solo indica que la política se ejecuta con ONNX Runtime 1.24.4 sobre MuJoCo 3.10.0 y numpy 2.4.1. Lo que sí se documenta es el proceso de construcción: el modelo es un *merge* de 19 políticas base, entre ellas `alinalabaz/microduck-tug-rating-v7`, `v19`, `v20`, `v21`, `v22`, `v66`, `v88`, `alinalabaz/microduck-tug-cup8`, `DenRakEiw/microduck-git-pull-force-rating-v2-169002`, `v16-169004`, `v17-169005`, `v17zm-169009`, `v17zt-169011`, `DenRakEiw/microduck-songkran-duck-tug14`, `rumezhak/microduck-tug-cup7-tug14-search-own`, `alexhegit/microduck-tug-rocm` y las propias `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2`, `acf0caaa` y `microduck-tug-cup8-a66-g66-centre`.

La innovación técnica declarada es una búsqueda local sobre acciones: cada *rating bout* parte del mejor episodio publicado para esa semilla y la búsqueda modifica unas pocas acciones cerca del final del episodio; el cambio se reproduce con el código de la arena y se conserva solo si la puntuación mejora. Las 26 primeras acciones de cada episodio no se tocan. Las mejoras marginales son pequeñas (desde 0,000006 cm en la semilla 3 hasta 0,085908 cm en la semilla 2), lo que sugiere un ajuste fino sobre políticas ya convergidas. No se documentan datos de entrenamiento, número de tokens ni uso de RLHF o DPO, por tratarse de un entorno de control y no de texto.

Resultados de los cinco *rating bouts* (longitud en cm y fuente del episodio inicial):

| Rating bout | cm | Fuente del episodio inicial | Mejora de la búsqueda |
|---|---|---|---|
| Seed 1 | 169.24444 | alinalabaz `tug-rating-v88` (169.19082 cm) | 0.053620 cm |
| Seed 2 | 169.21842 | alinalabaz `tug-rating-v66` (169.13251 cm) | 0.085908 cm |
| Seed 3 | 168.93775 | alinalabaz `tug-rating-v88` (168.93774 cm) | 0.000006 cm |
| Seed 4 | 169.47047 | DenRakEiw `git-pull-force-v17zm-169009` (169.46935 cm) | 0.001115 cm |
| Seed 5 | 168.55821 | DenRakEiw `git-pull-force-v17zt-169011` (168.55804 cm) | 0.000167 cm |
| Media | 169.085857 | — | — |

Todos los demás episodios, incluidos los de copa, los juega la red de `microduck-tug-cup8-a66-g66-centre`: un ajuste de alinalabaz sobre `tug-cup7-tug14-search-own` de rumezhak, a su vez basado en `songkran-duck-tug14` de DenRakEiw, con un pequeño ajuste del autor.

## Capacidades

- Control de tracción en la prueba Tug of War de la Microduck Arena, en simulación MuJoCo.
- Ejecución de políticas exportadas a ONNX mediante la librería `microduck`.
- Reproducibilidad verificada: dos procesos Linux x86_64 independientes en el runner 5 de la arena produjeron los mismos cinco resultados y la misma traza, con recibo en `x86-replay-receipt.json`.
- Búsqueda local de acciones acotada a las acciones finales del episodio (las 26 primeras quedan intactas).
- Fusión de políticas de terceros como mecanismo de construcción del modelo.
- No dispone de generación de texto, razonamiento simbólico, código, matemáticas, visión, audio, tool calling, capacidades de agente ni multilingüismo.

## Casos de uso

- Evaluación de políticas de la Microduck Arena: se carga el ONNX y se ejecuta contra el código de la arena para comparar la media de 169,085857 cm con otras entradas del ranking de Tug of War.
- Reproducción de resultados de investigación en robótica simulada: el hash SHA-256 de la política y el recibo `x86-replay-receipt.json` permiten auditar que una ejecución corresponde exactamente a esta versión.
- Línea base para búsqueda local de acciones: sirve como punto de partida para experimentar con modificaciones de las acciones finales del episodio y medir si la puntuación mejora al reproducir con el código de la arena.
- Estudio de fusiones de políticas: los 19 modelos base documentados permiten analizar cómo se combinan políticas de distintos autores y qué aporta cada rama al resultado final.
- Integración en pipelines de CI de simulación: el ONNX se ejecuta con ONNX Runtime 1.24.4 y numpy 2.4.1, de modo que puede incluirse en un job que valide puntuaciones antes de publicar una nueva entrada.
- Comparación entre entornos de ejecución (por ejemplo, CPU x86_64 frente a ROCm): dado que existen variantes `rocm` en la cadena de modelos base, la política puede usarse para contrastar resultados entre backends.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos cuantitativos son las longitudes de tracción de los cinco *rating bouts* recogidos en la tabla de la sección de arquitectura (media 169,085857 cm), que corresponden a la métrica propia de la Microduck Arena y no a benchmarks estándar de modelos de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio es de 0,0 GB y es una política de control en ONNX, no un modelo de lenguaje de gran tamaño.
- GPU recomendadas: no se indica ninguna. La verificación del autor se hizo en CPU con Linux x86_64 (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4).
- Cabe en GPU de consumo: previsiblemente sí, al ser un ONNX pequeño, pero el dato exacto no está publicado.
- Opciones de despliegue: ONNX Runtime con la librería `microduck` y el simulador MuJoCo; no hay indicios de soporte para vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles. La única traza publicada es la del recibo de reproducción en dos procesos del runner 5 de la arena, sin cifras de rendimiento temporal.

## Comparativa con modelos similares

| Modelo | Tipo | Métrica en la arena | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r544-c4154f5a` (este) | Política ONNX para Tug of War | Media 169.085857 cm en cinco *rating bouts* | No disponible | Hugging Face, repo de 0,0 GB |
| `alinalabaz/microduck-tug-rating-v88` | Política base de la fusión | 169.19082 cm (seed 1) y 168.93774 cm (seed 3) antes de la búsqueda | No disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v66` | Política base de la fusión | 169.13251 cm (seed 2) antes de la búsqueda | No disponible | Hugging Face |
| `DenRakEiw/microduck-git-pull-force-v17zm-169009` | Política base de la fusión | 169.46935 cm (seed 4) antes de la búsqueda | No disponible | Hugging Face |
| `DenRakEiw/microduck-git-pull-force-v17zt-169011` | Política base de la fusión | 168.55804 cm (seed 5) antes de la búsqueda | No disponible | Hugging Face |

La comparación se limita a las políticas de las que procede este modelo, porque no se han encontrado en la información proporcionada otros modelos de la misma categoría con métricas publicadas.

## Limitaciones y advertencias

- Solo simulación: la model card advierte explícitamente de que no es un controlador para un robot real.
- Licencia sin declarar: las fuentes mezcladas no declaran licencia salvo alexhegit (Apache-2.0, texto incluido en `NOTICE`); el autor indica que no se relicencia el trabajo de terceros y que no pidió permiso previo a sus autores, ofreciendo abrir una discusión si alguno objeta.
- Uso comercial no garantizado: al no haber licencia declarada, no puede asumirse permiso de uso comercial de la política ni de sus componentes.
- Alcance muy reducido: la única tarea documentada es Tug of War en la Microduck Arena; no hay capacidades fuera de ese entorno.
- Repositorio vacío en tamaño: 0,0 GB y 0 descargas en el momento del registro, por lo que la disponibilidad de los ficheros de pesos y del `NOTICE` no está verificada más allá de lo que afirma la model card.
- Mejoras marginales: la búsqueda local añade entre 0,000006 cm y 0,085908 cm, por lo que parte del resultado depende de las políticas base de otros autores (la comparación entre semillas no es homogénea en cuanto a fuente).
- Dependencia de versiones concretas: la reproducibilidad se documenta con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4; otras versiones pueden alterar los resultados.
- Sesgos, riesgo de alucinación y limitaciones de idioma: no aplican como tales en una política de control, pero no se han publicado análisis de sesgo ni de robustez frente a perturbaciones del entorno.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r544-c4154f5a
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base principal: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Fuentes relevantes de la fusión:
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v88
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v66
  - https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zm-169009
  - https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zt-169011
  - https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
  - https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
  - https://huggingface.co/alexhegit/microduck-tug-rocm
- Ficheros citados en la model card: `NOTICE`, `x86-replay-receipt.json` (en el propio repositorio; no se dispone de URL directa en la información proporcionada)
