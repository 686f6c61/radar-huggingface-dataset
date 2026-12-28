# jrubiosainz/microduck-tug-r741-12001b86

## Resumen
`microduck-tug-r741-12001b86` es una política de control entrenada para la competición Tug of War de Microduck Arena, un entorno de simulación de robótica gestionado por Pollen Robotics. El modelo lo publica el usuario `jrubiosainz` y pertenece a la familia de modelos `microduck`, orientada a políticas de control que se ejecutan íntegramente en simulación (MuJoCo) y no en un robot físico.

Se trata de un modelo de fusión (`base_model_relation: merge`) construido a partir de dieciocho políticas publicadas por varios autores (alinalabaz, DenRakEiw, rumezhak, alexhegit y el propio jrubiosainz). El autor le añadió una búsqueda propia que modifica únicamente las últimas acciones de cada combate ("bout") y conserva el cambio cuando mejora la puntuación medida en centímetros. El resultado es una media de 169,196200 cm en las cinco semillas de rating de la Arena.

Su relevancia es acotada y muy específica: no es un modelo de lenguaje ni un controlador de robot real, sino una entrada experimental de una competición de simulación. La política se distribuye en formato ONNX y el repositorio de Hugging Face ocupa 0,0 GB, lo que sugiere que los pesos no están publicados o son de tamaño despreciable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de control entrenada; sin detalles de red en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (no es un modelo de lenguaje) |
| Licencia | no disponible para el modelo; alexhegit aporta Apache-2.0, el resto de fuentes no declaran licencia |
| Formato de pesos | ONNX (según tags de la model card) |

## Arquitectura y entrenamiento
La model card no describe la arquitectura de la red (número de capas, tipo de capa, dimensión de observación o de acción). Sí detalla el método de construcción: es un merge de dieciocho políticas base y, sobre el resultado, se aplica una búsqueda local ("search remix") que altera un número reducido de acciones al final de cada combate. Las primeras 26 acciones de cada bout permanecen intactas. Cada cambio se reproduce en el código propio de la Arena y se acepta solo si la puntuación (distancia en cm) aumenta.

El procedimiento se aplica de forma independiente por semilla: cada bout de rating parte del mejor bout publicado para esa semilla y el autor indica explícitamente qué fuente utiliza. La ganancia máxima aportada por la búsqueda es de 0,528175 cm (semilla 1, sobre `tug-rating-v88` de alinalabaz); en las semillas 4 y 5 no hay cambios. El resto de bouts (todos los de "cup") los juega la red de `microduck-tug-cup8-a66-g66-centre`, que es un fine-tuning de alinalabaz sobre `tug-cup7-tug14-search-own` de rumezhak, construido a su vez sobre `songkran-duck-tug14` de DenRakEiw.

El autor proporciona como evidencia el hash SHA-256 de la política (`12001b86c78c4ae8d1315317a6f1ecf3b4c474f8d10c0b9250277faf8f639aa9`) y un fichero `x86-replay-receipt.json` con dos procesos independientes en Linux x86_64 (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) que reproducen los mismos cinco resultados y trazas.

## Capacidades
- Control motor en simulación para la tarea de Tug of War de Microduck Arena.
- Generación de acciones de política a partir del estado del simulador (observaciones propias del entorno MuJoCo de Microduck).
- Ejecución en inferencia con ONNX Runtime, verificada en Linux x86_64.
- Reproducibilidad determinista de los bouts, demostrada mediante replay en dos procesos independientes.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión ni audio.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso
- Reproducción de resultados de la competición: cargar la política ONNX en el runner de Microduck Arena con MuJoCo 3.10.0 y ONNX Runtime 1.24.4 para replicar los cinco bouts de rating y verificar el hash SHA-256 publicado.
- Punto de partida para búsquedas locales ("search remix"): investigadores que quieran aplicar el mismo método de modificación selectiva de acciones finales pueden usar esta política como baseline con score de 169,196200 cm de media.
- Estudio de fusiones de políticas (model merging): el modelo fusiona dieciocho checkpoints de cinco autores distintos, lo que permite analizar qué aporta cada fuente al rendimiento final por semilla.
- Referencia de evaluación en competiciones de robótica simulada: útil para organizadores o participantes de la Microduck Arena que necesiten comparar entradas por semilla en lugar de por una única métrica agregada.
- Banco de pruebas de reproducibilidad en pipelines de simulación: los datos del recibo x86 permiten validar versiones de numpy, MuJoCo y ONNX Runtime en CI.
- Docencia sobre políticas de control entrenadas y evaluación reproducible: el modelo ilustra cómo registrar procedencia de checkpoints, hashes y resultados medida en cm por semilla.

## Benchmarks y rendimiento
La model card solo publica resultados de Tug of War en Microduck Arena, expresados en centímetros por semilla. No hay benchmarks estándar de ML (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Valor |
|---|---|
| Seed 1 | 169,71900 cm |
| Seed 2 | 169,23399 cm |
| Seed 3 | 168,93792 cm |
| Seed 4 | 169,47455 cm |
| Seed 5 | 168,61554 cm |
| Media | 169,196200 cm |

Ganancias declaradas frente a la política de origen: +0,528175 cm (semilla 1), +0,101483 cm (semilla 2), +0,000179 cm (semilla 3); sin cambios en semillas 4 y 5.

## Requisitos de hardware
- Al ser una política ONNX de tamaño no especificado y un repositorio de 0,0 GB, la inferencia no requiere GPU en el entorno de la Arena (ejecutada en procesos Linux x86_64 con numpy y ONNX Runtime sobre CPU).
- GPU recomendadas: no disponible; no hay datos de requisitos de VRAM.
- Cabe en cualquier equipo consumer que pueda ejecutar MuJoCo, numpy y ONNX Runtime; no hay información sobre requisitos mínimos de CPU.
- Opciones de despliegue: ONNX Runtime 1.24.4, MuJoCo 3.10.0, numpy 2.4.1 y el runner de la Microduck Arena. No hay soporte documentado de vLLM, llama.cpp, Ollama ni TGI (no aplicables).
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Tipo | Resultado por semilla | Licencia | Disponibilidad |
|---|---|---|---|---|
| `microduck-tug-r741-12001b86` (jrubiosainz) | Política ONNX fusionada + búsqueda | Media 169,196200 cm; Seed 1: 169,71900 cm | no disponible | HF, sin descargas |
| `alinalabaz/microduck-tug-rating-v88` | Política base | Seed 1: 169,19082 cm (según card citada); Seed 3: 168,93774 cm | no disponible | HF |
| `alinalabaz/microduck-tug-rating-v66` | Política base | Seed 2: 169,13251 cm | no disponible | HF |
| `alinalabaz/microduck-tug-rating-v116` | Política base | Seed 4: 169,47455 cm; Seed 5: 168,61554 cm | no disponible | HF |
| `jrubiosainz/microduck-tug-cup8-a66-g66-centre` | Política para bouts de "cup" | no disponible | no disponible | HF |

No hay otros modelos de la familia con licencia declarada ni resultados publicados fuera de la Arena.

## Limitaciones y advertencias
- La model card advierte explícitamente: "Simulation only" y "Not a controller for a real robot". No debe usarse en hardware físico.
- El autor declara que no es un modelo de lenguaje ni tiene capacidades de razonamiento, visión, código o tool calling.
- Procedencia y licencia: el modelo fusiona dieciocho políticas de cinco autores. Salvo alexhegit (Apache-2.0), el resto no declara licencia, y el autor indica que no ha pedido permiso a los autores antes de publicar. Existe riesgo de objeción por parte de los autores originales.
- El repositorio ocupa 0,0 GB pese a ser un modelo ONNX; los pesos pueden no estar disponibles o ser de tamaño despreciable, lo que impide verificar la política sin el fichero correspondiente.
- La mejora sobre las políticas de referencia es muy pequeña en varios casos (0,000179 cm en la semilla 3), lo que limita su valor práctico como mejora significativa.
- La búsqueda solo actúa sobre las últimas acciones del bout; las primeras 26 acciones las hereda de otro autor, con lo que el modelo no es una política entrenada de extremo a extremo por el autor.
- No hay datos sobre sesgos, alucinación ni comportamiento fuera del entorno de la Arena.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r741-12001b86
- Microduck Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base (cup): https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Modelo base (rating v88): https://huggingface.co/alinalabaz/microduck-tug-rating-v88
- Modelo base (rating v66): https://huggingface.co/alinalabaz/microduck-tug-rating-v66
- Modelo base (rating v116): https://huggingface.co/alinalabaz/microduck-tug-rating-v116
- Modelo base (rating v22): https://huggingface.co/alinalabaz/microduck-tug-rating-v22
- Modelo base (rating v21): https://huggingface.co/alinalabaz/microduck-tug-rating-v21
- Modelo base (rating v20): https://huggingface.co/alinalabaz/microduck-tug-rating-v20
- Modelo base (rating v19): https://huggingface.co/alinalabaz/microduck-tug-rating-v19
- Modelo base (rating v7): https://huggingface.co/alinalabaz/microduck-tug-rating-v7
- Modelo base (cup8): https://huggingface.co/alinalabaz/microduck-tug-cup8
- Modelo base (git-pull-force v17): https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17-169005
- Modelo base (git-pull-force v16): https://huggingface.co/DenRakEiw/microduck-git-pull-force-v16-169004
- Modelo base (git-pull-force rating v2): https://huggingface.co/DenRakEiw/microduck-git-pull-force-rating-v2-169002
- Modelo base (songkran-duck-tug14): https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Modelo base (cup7-rocm): https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2
- Modelo base (cup7-rocm alt): https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-acf0caaa
- Modelo base (cup7-tug14-search-own): https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base (tug-rocm): https://huggingface.co/alexhegit/microduck-tug-rocm
