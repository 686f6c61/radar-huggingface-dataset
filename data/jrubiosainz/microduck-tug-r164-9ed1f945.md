# jrubiosainz/microduck-tug-r164-9ed1f945

## Resumen

`microduck-tug-r164-9ed1f945` es una política de control entrenada por el usuario jrubiosainz para la prueba de Tug of War del Microduck Arena, un entorno de simulación de robótica publicado por Pollen Robotics. El modelo no es un modelo de lenguaje ni un controlador de robot real: es una política que, dada la observación del entorno simulado, emite una secuencia de acciones (hasta 164 por combate, aunque solo las últimas se han modificado en esta versión) para maximizar la distancia de arrastre en centímetros contra otro agente.

Técnicamente es un modelo de tipo *merge* y *remix*: combina pesos de 19 modelos base publicados por otros autores en la misma arena (alinalabaz, DenRakEiw, rumezhak, alexhegit y el propio jrubiosainz), y añade una búsqueda local propia que solo altera acciones cercanas al final de cada combate. La precisión media declarada en los cinco seeds de rating es de 169,009004 cm, con mejoras marginales de entre 0,000495 y 0,008154 cm respecto a los mejores modelos publicados previamente.

Su relevancia es acotada pero clara para la comunidad de la arena: documenta exactamente de qué modelo base parte cada combate, incluye una huella SHA-256 de la política y un recibo de replay reproducible en dos procesos Linux x86_64 independientes. El repositorio ocupa 0,0 GB (pesos ONNX pequeños) y se distribuye con la librería `microduck` y pipeline `robotics`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política de control en red neuronal exportada a ONNX; arquitectura interna no disponible |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; secuencia de hasta 164 acciones por combate, primeras 26 sin modificar |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponibles (no es un modelo de lenguaje) |
| Licencia | No disponible (los modelos base declaran licencias dispares: Apache-2.0 en alexhegit, sin licencia los demás) |
| Formato de pesos | ONNX |
| Biblioteca | `microduck` |
| Pipeline | `robotics` |
| Relación con modelos base | Merge de 19 modelos publicados en Microduck Arena |
| Tamaño del repositorio | 0,0 GB |
| SHA-256 de la política | `9ed1f945b4b1b26c18475c19c7701c0b4ec587b66cf85bde8699f4efc7ac0eca` |
| Entorno de evaluación | MuJoCo 3.10.0, ONNX Runtime 1.24.4, numpy 2.4.1, Linux x86_64 (runner 5) |

## Arquitectura y entrenamiento

Se trata de un modelo de política neuronal empaquetado en ONNX, construido como *merge* de 19 modelos base procedentes de la Microduck Arena: `tug-rating-v7` a `tug-rating-v49` de alinalabaz, `git-pull-force` v16, v17, v17v y rating v2 de DenRakEiw, `tug-cup7-tug14-search-own` de rumezhak, `songkran-duck-tug14` de DenRakEiw, `tug-cup7-rocm` de alexhegit y las variantes `cup7-rocm` y `cup8-a66-g66-centre` del propio jrubiosainz. La model card indica que la arquitectura interna, el número de parámetros y los datos de entrenamiento no se detallan.

El método de construcción descrito es iterativo y verificable: cada *rating bout* parte del mejor *bout* publicado para ese seed, y la búsqueda propia modifica únicamente acciones cercanas al final del combate, reproduciendo el resultado con el código propio de la Arena y conservando el cambio solo si la puntuación aumenta. Las primeras 26 acciones de cada *bout* están intactas. Para todos los *bout* de copa (cup), la red utilizada es la de `microduck-tug-cup8-a66-g66-centre`, un fine-tuning de alinalabaz sobre `tug-cup7-tug14-search-own` de rumezhak, a su vez basado en `songkran-duck-tug14` de DenRakEiw, con un ajuste menor propio.

## Capacidades

- Control de un agente en la prueba de Tug of War del Microduck Arena (simulación MuJoCo).
- Optimización de la distancia de arrastre en centímetros; media reportada de 169,009004 cm en cinco seeds de rating.
- Modificación local de acciones finales de un combate (posteriores a la acción 26) para mejorar la puntuación.
- Ejecución determinista y reproducible: dos procesos Linux x86_64 independientes devolvieron los mismos cinco resultados y la misma traza.
- Exportación a ONNX compatible con ONNX Runtime 1.24.4.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni uso multilingüe; no es un modelo de lenguaje.
- No es un controlador para un robot real: la simulación es la única aplicación prevista.

## Casos de uso

- Investigación en optimización de políticas de simulación: permite estudiar cómo varía la puntuación de la arena al modificar solo acciones finales mediante búsqueda local, partiendo de políticas publicadas.
- Reproducción de resultados de la Microduck Arena: la huella SHA-256 y el recibo de replay (`x86-replay-receipt.json`) permiten verificar de forma independiente los cinco *bouts* de rating.
- Como punto de partida para nuevos *merges*: otros participantes pueden reutilizar los *bouts* de este modelo como estado inicial de sus propias búsquedas, tal como hacen las políticas que este modelo combina.
- Comparativa de métodos de búsqueda en la arena: sirve como referencia con mejoras cuantificadas y atribuidas (0,008154 cm en seed 1, 0,000495 cm en seed 3, sin cambios en seeds 2, 4 y 5).
- Sesiones de benchmarking competitivo en la arena de Pollen Robotics, evaluando políticas mediante ejecuciones en el runner estándar (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4).
- Base para estudios sobre trazabilidad de procedencia de pesos en modelos de robótica: la model card documenta revisión exacta de cada fuente y la cadena de fine-tuning.

## Benchmarks y rendimiento

Los únicos resultados publicados son las puntuaciones de los cinco *bouts* de rating del Microduck Arena:

| Bout | Distancia (cm) | Modelo de partida | Aportación de la búsqueda propia |
|---|---|---|---|
| Seed 1 | 169,06707 | `alinalabaz/microduck-tug-rating-v47` (169,05892 cm) | +0,008154 cm |
| Seed 2 | 169,12681 | `DenRakEiw/microduck-git-pull-force-v17v-169007` (169,12681 cm) | sin cambios |
| Seed 3 | 168,82381 | `alinalabaz/microduck-tug-rating-v23` (168,82331 cm), sobre `git-pull-force-v16-169004` | +0,000495 cm |
| Seed 4 | 169,46931 | `alinalabaz/microduck-tug-rating-v49` (169,46931 cm) | sin cambios |
| Seed 5 | 168,55801 | `alinalabaz/microduck-tug-rating-v49` (168,55801 cm) | sin cambios |
| **Media** | **169,009004** | — | — |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) porque el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,0 GB y la política es de tipo ONNX de pequeño tamaño, por lo que la inferencia cabe con holgura en CPU.
- GPU recomendadas: no disponibles; la evaluación de referencia se ejecutó en Linux x86_64 con ONNX Runtime 1.24.4, sin mención de GPU.
- Cabida en GPU de consumo: previsiblemente sí en cualquier GPU con soporte ONNX Runtime, dado el tamaño del repositorio, aunque no se aportan mediciones.
- Opciones de despliegue: ONNX Runtime 1.24.4 con MuJoCo 3.10.0 y numpy 2.4.1, que es la pila usada en el runner de la arena. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Media o mejor resultado en rating | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r164-9ed1f945` | Merge + búsqueda local (ONNX) | 169,009004 cm (media de 5 seeds) | No disponible | Hugging Face, 0 descargas, 0 likes en el momento de la ficha |
| `alinalabaz/microduck-tug-rating-v47` | Política base de rating | 169,05892 cm (seed 1, según esta card) | No disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v49` | Política base de rating | 169,46931 cm (seed 4) y 168,55801 cm (seed 5) | No disponible | Hugging Face |
| `DenRakEiw/microduck-git-pull-force-v17v-169007` | Política de pull-force | 169,12681 cm (seed 2) | No disponible | Hugging Face |

La diferencia media frente a las políticas base citadas es inferior a 0,01 cm en los seeds 1 y 3, y nula en los seeds 2, 4 y 5, por lo que las mejoras son marginales y heredadas del *merge*.

## Limitaciones y advertencias

- Ámbito estrictamente de simulación: no es un controlador utilizable en un robot real.
- Las mejoras propias sobre los modelos base son mínimas (hasta 0,008154 cm) y proceden únicamente de acciones finales del combate.
- Sesgos, alucinación y limitaciones de idioma no aplican, pero tampoco se documenta nada sobre ellos.
- Licencias no claras: solo la obra de alexhegit declara Apache-2.0; el resto de fuentes no declara licencia y no se relicencia su trabajo. El propio autor indica que no solicitó permiso previo a los demás autores y que atenderá objeciones mediante una discusión en el repositorio. Para uso comercial, este punto es un riesgo relevante.
- La licencia de este repositorio figura como no disponible, lo que impide determinar condiciones de redistribución o producción.
- No se detallan arquitectura interna, número de parámetros, cuantizaciones ni datos de entrenamiento, lo que limita la auditoría técnica más allá de la procedencia de los pesos.
- El modelo tiene 0 descargas y 0 likes en el momento de redactar la ficha; no hay evidencia de terceros sobre su reproducibilidad al margen del propio autor.

## Enlaces

- [Hugging Face: jrubiosainz/microduck-tug-r164-9ed1f945](https://huggingface.co/jrubiosainz/microduck-tug-r164-9ed1f945)
- [Microduck Arena (Hugging Face Space, Pollen Robotics)](https://huggingface.co/spaces/pollen-robotics/microduck-arena)
- Recibo de replay: `x86-replay-receipt.json` y archivo `NOTICE` en el propio repositorio de Hugging Face
- Modelos base citados en la card: `alinalabaz/microduck-tug-rating-v47`, `alinalabaz/microduck-tug-rating-v49`, `alinalabaz/microduck-tug-rating-v23`, `DenRakEiw/microduck-git-pull-force-v17v-169007`, `DenRakEiw/microduck-git-pull-force-v16-169004`, `rumezhak/microduck-tug-cup7-tug14-search-own`, `DenRakEiw/microduck-songkran-duck-tug14`, `alexhegit/microduck-tug-rocm`, `jrubiosainz/microduck-tug-cup8-a66-g66-centre`
