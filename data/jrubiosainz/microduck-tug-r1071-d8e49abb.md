# jrubiosainz/microduck-tug-r1071-d8e49abb

## Resumen

`jrubiosainz/microduck-tug-r1071-d8e49abb` es una política de control para robótica simulada, publicada en Hugging Face dentro del ecosistema Microduck y destinada exclusivamente a la competición Tug of War de la Microduck Arena. No es un modelo de lenguaje ni un controlador para un robot real: la propia model card lo declara explícitamente como "simulation only".

Se trata de un merge (remix) que combina pesos de veinte modelos base publicados por distintos autores (alinalabaz, DenRakEiw, rumezhak, alexhegit y el propio jrubiosainz). La política resultante se distribuye en formato ONNX y se ejecuta con la librería `microduck`, con un pipeline declarado de `robotics`. El interés actual radica en que documenta un método reproducible de mejora iterativa sobre políticas de control en simulación: cada "rating bout" parte de la mejor puntuación publicada para esa semilla y aplica una búsqueda local sobre las acciones finales del episodio, validando el resultado con el código oficial de la Arena.

El modelo es relevante como ejemplo de ingeniería de políticas para entornos físicos simulados (MuJoCo) y de trazabilidad de procedencia en merges comunitarios, aunque su utilidad práctica fuera de la Arena es nula.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de control en formato ONNX; no se detalla la topología de red) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible (los modelos fuente declaran en su mayoría "sin licencia"; el componente de alexhegit es Apache-2.0) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna de la red (capas, dimensiones, tipo de entrada/salida). Lo que sí se documenta es el proceso de construcción: el modelo es un merge de veinte políticas base, con relación `base_model_relation: merge`, y su comportamiento se evalúa mediante "rating bouts" en la Microduck Arena.

El procedimiento de mejora descrito en la model card es de búsqueda local sobre trayectorias: cada bout parte de la mejor puntuación publicada para una semilla concreta, se modifican unas pocas acciones cerca del final del episodio, se reproduce con el código propio de la Arena y se conserva el cambio solo si la puntuación mejora. Las primeras 26 acciones de cada bout permanecen intactas. Para el resto de bouts (incluidos los de copa) se utiliza la red de `microduck-tug-cup8-a66-g66-centre`, un fine-tuning de alinalabaz sobre `rumezhak/microduck-tug-cup7-tug14-search-own`, a su vez construido sobre `DenRakEiw/microduck-songkran-duck-tug14`, con un ajuste menor del autor.

La verificación se realizó con dos procesos independientes en Linux x86_64 sobre el runner 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4), obteniendo los mismos cinco resultados y la misma traza. El hash SHA-256 de la política es `d8e49abb59a4d4658f830cce04199b47560743eb0ff0d4e7944cb65fbda4e721`.

## Capacidades

- Control de políticas en simulación física (MuJoCo) para la tarea Tug of War de la Microduck Arena.
- Ejecución mediante ONNX Runtime y la librería `microduck`.
- Reproducibilidad verificada: cinco bouts con resultados idénticos en dos procesos independientes.
- No soporta generación de texto, razonamiento, código, matemáticas, visión ni audio.
- No dispone de tool calling, function calling ni capacidades de agente.
- No tiene capacidades multilingües: no procesa lenguaje natural.
- No es un controlador para robots reales.

## Casos de uso

- Evaluación de políticas en la Microduck Arena: el modelo se carga como entrada en el espacio de la Arena para competir en la modalidad Tug of War y comparar su puntuación media (169,722641 cm) frente a otras políticas publicadas.
- Reproducción de experimentos de búsqueda local: investigadores pueden replicar el procedimiento de modificación de las últimas acciones de un bout y validar la mejora con el código oficial de la Arena.
- Estudio de merges comunitarios: sirve como caso de análisis de cómo se combinan veinte políticas base y cómo se documenta la procedencia de cada componente mediante el archivo `NOTICE`.
- Benchmarking de políticas de control en simulación: permite comparar el rendimiento por semilla (Seed 1 a Seed 5) con otras entradas del ranking de la Arena.
- Validación de pipelines ONNX en robótica simulada: útil para probar la integración de ONNX Runtime 1.24.4 con MuJoCo 3.10.0 en entornos Linux x86_64.
- Docencia sobre trazabilidad y licencias en modelos derivados: el repositorio ilustra el conflicto entre componentes sin licencia declarada y requisitos de atribución.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados son las puntuaciones por semilla en la Microduck Arena:

| Bout | Puntuación (cm) | Origen | Mejora aportada |
|---|---|---|---|
| Seed 1 | 169,71931 | `alinalabaz/tug-rating-v123` (169,71912 cm) | +0,000197 cm |
| Seed 2 | 169,23400 | `jrubiosainz/tug-r806-21fea38e` (169,23400 cm) | sin cambios |
| Seed 3 | 170,01987 | `alinalabaz/tug-rating-v161` (170,01987 cm) | sin cambios |
| Seed 4 | 170,31826 | `alinalabaz/tug-rating-v157` (170,31189 cm) | +0,006372 cm |
| Seed 5 | 169,32176 | `alinalabaz/tug-rating-v150` (169,32176 cm) | sin cambios |
| Media | 169,722641 | — | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamaño del repositorio es de 0,0 GB y no se detallan dimensiones de la red).
- GPU recomendadas: no disponible; la verificación se realizó en CPU con ONNX Runtime 1.24.4 sobre Linux x86_64.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ONNX Runtime con la librería `microduck`; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de política).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Puntuación media | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r1071-d8e49abb` | Política ONNX (merge) | 169,722641 cm | no disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v161` | Política ONNX | 170,01987 cm (Seed 3) | no disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v157` | Política ONNX | 170,31189 cm (Seed 4) | no disponible | Hugging Face |
| `jrubiosainz/microduck-tug-cup8-a66-g66-centre` | Política ONNX | no disponible | no disponible | Hugging Face |

No se dispone de datos comparativos de parámetros, contexto ni rendimiento más allá de las puntuaciones por semilla citadas.

## Limitaciones y advertencias

- Uso exclusivamente en simulación: la model card indica explícitamente que no es un controlador para un robot real.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no aplica (no es un modelo generativo de lenguaje).
- Limitaciones de contexto o idioma: no aplica.
- Restricciones de licencia: la mayoría de los modelos fuente no declaran licencia; solo el componente de alexhegit es Apache-2.0. El autor indica que no se relicencia nada y que no se pidió permiso a los autores originales antes de publicar; si algún autor objeta, solicita abrir una discusión en el repositorio. Esto supone un riesgo legal para uso comercial o redistribución.
- Caveat para producción: las mejoras aportadas por la búsqueda local son marginales (del orden de 0,0002 a 0,006 cm) y solo afectan a las acciones finales de cada bout; las primeras 26 acciones no se modifican.
- Dependencia de versiones concretas: los resultados se validaron con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4; otras versiones pueden alterar la reproducibilidad.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, lo que limita la evidencia externa de uso.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r1071-d8e49abb
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base principal: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Modelo base: https://huggingface.co/alinalabaz/microduck-tug-rating-v123
- Modelo base: https://huggingface.co/jrubiosainz/microduck-tug-r806-21fea38e
- Modelo base: https://huggingface.co/alinalabaz/microduck-tug-rating-v161
- Modelo base: https://huggingface.co/alinalabaz/microduck-tug-rating-v157
- Modelo base: https://huggingface.co/alinalabaz/microduck-tug-rating-v150
- Modelo base: https://huggingface.co/alinalabaz/microduck-tug-rating-v22
- Modelo base: https://huggingface.co/alinalabaz/microduck-tug-rating-v21
- Modelo base: https://huggingface.co/alinalabaz/microduck-tug-rating-v20
- Modelo base: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17-169005
- Modelo base: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v16-169004
- Modelo base: https://huggingface.co/alinalabaz/microduck-tug-cup8
- Modelo base: https://huggingface.co/DenRakEiw/microduck-git-pull-force-rating-v2-169002
- Modelo base: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2
- Modelo base: https://huggingface.co/alinalabaz/microduck-tug-rating-v19
- Modelo base: https://huggingface.co/alinalabaz/microduck-tug-rating-v7
- Modelo base: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Modelo base: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-acf0caaa
- Modelo base: https://huggingface.co/alexhegit/microduck-tug-rocm
