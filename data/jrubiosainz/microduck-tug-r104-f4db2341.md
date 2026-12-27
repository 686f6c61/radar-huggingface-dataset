# jrubiosainz/microduck-tug-r104-f4db2341

## Resumen

`microduck-tug-r104-f4db2341` es una política de control entrenada para la tarea de "Tug of War" del Microduck Arena, un entorno de simulación robótica (MuJoCo) donde un robot Microduck compite tirando de un cable. Lo publica el usuario jrubiosainz y se distribuye en formato ONNX bajo la librería `microduck`, con pipeline declarado `robotics`.

El modelo es el resultado de un remix iterativo sobre al menos 20 checkpoints previos de la comunidad (alinalabaz, DenRakEiw, rumezhak, alexhegit y el propio jrubiosainz). No es un LLM ni un modelo de visión-lenguaje: es una policy de acciones de baja dimensionalidad que produce secuencias de acciones para el simulador. Su relevancia radica en que documenta públicamente sus resultados por semilla y su trazabilidad (hash SHA-256 de la política y recibo de replay reproducible).

El autor declara explícitamente que el modelo es solo para simulación y no sirve como controlador de un robot real. El repo ocupa 0,0 GB en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (policy de control para simulación; formato ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; policy por episodio de acciones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible en el repo; fuentes declaradas: Apache-2.0 solo para alexhegit, resto sin licencia |
| Formato de pesos | ONNX (policy inferida con ONNX Runtime 1.24.4) |

## Arquitectura y entrenamiento

La arquitectura concreta de la policy no se detalla en la información proporcionada; se sabe que el artefacto es un modelo ONNX ejecutado con ONNX Runtime 1.24.4 sobre numpy 2.4.1 y MuJoCo 3.10.0, en un runner Linux x86_64 identificado como "Arena's runner 5".

El entrenamiento combina fusiones (merges) de al menos 20 modelos base y una búsqueda local del autor sobre pequeños conjuntos de acciones. El procedimiento de búsqueda descrito es: partir del mejor "bout" publicado para cada semilla, ajustar unas pocas acciones cerca del final del episodio, reejecutar sobre el código del Arena y conservar el cambio solo si mejora la puntuación. En todos los bouts las primeras 26 acciones quedan intactas. Los cinco bouts de rating arrancan de bouts de DenRakEiw, alinalabaz y el propio jrubiosainz; el resto de bouts (incluidos los de copa) usan la red de `microduck-tug-cup8-a66-g66-centre`.

## Capacidades

- Generación de secuencias de acciones de bajo nivel para el simulador MuJoCo del Microduck Arena (tarea Tug of War).
- Ejecución determinista y reproducible: dos procesos Linux x86_64 separados obtuvieron los mismos cinco resultados y la misma traza (`x86-replay-receipt.json`).
- Política específica por semilla con puntuaciones documentadas (bouts de rating 1 a 5).
- No es un modelo de lenguaje: no tiene capacidades de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes.
- No tiene soporte multilingüe ni modos especiales (thinking, visión, audio).

## Casos de uso

- Competición en Microduck Arena (Tug of War): enviar la policy como entrada al espacio `microduck-arena` para obtener puntuación en los cinco bouts de rating con semillas 1 a 5.
- Investigación de optimización por búsqueda local: usar el procedimiento documentado (modificar acciones al final del episodio y validar replay) como referencia para experimentos de refinamiento de policies.
- Evaluación reproducible de policies ONNX en MuJoCo: encajar esta policy en un pipeline de inferencia con ONNX Runtime 1.24.4 y numpy 2.4.1 para verificar la traza declarada.
- Estudio de técnicas de merge de checkpoints en robótica simulada: el repo documenta el linaje y las fuentes de cada bout, útil para analizar cómo se propagan mejoras entre merges.
- Benchmarking de políticas de control en entornos de simulación de bajo coste: sirve como línea base (media de 169,007 cm) frente a nuevas propuestas para la misma tarea.
- Análisis de trazabilidad y atribución en modelos comunitarios: el SHA-256 de la policy y el recibo de replay permiten auditar el origen de cada mejora.

## Benchmarks y rendimiento

Resultados declarados por el autor en los bouts de rating del Microduck Arena:

| Rating bout | Resultado (cm) | Punto de partida | Mejora añadida |
|---|---|---|---|
| Seed 1 | 169,05843 | DenRakEiw `git-pull-force-v17t-169007` (169,05842 cm) | 0,000006 cm |
| Seed 2 | 169,12681 | DenRakEiw `git-pull-force-v17v-169007` (169,12681 cm) | mismo score; 9 acciones ajustadas |
| Seed 3 | 168,82380 | alinalabaz `tug-rating-v23` (168,82331 cm) | 0,000489 cm |
| Seed 4 | 169,46883 | DenRakEiw `git-pull-force-v17i-169006` (169,46826 cm) | 0,000566 cm |
| Seed 5 | 168,55797 | DenRakEiw `git-pull-force-v17r-169007` (168,55797 cm) | 0,000006 cm |
| Media | 169,007169 | — | — |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible (el repo ocupa 0,0 GB y es una policy ONNX de control de baja dimensionalidad; previsiblemente muy pequeño, aunque no hay cifra en la información).
- GPU recomendadas: no disponibles; la evidencia publicada se generó en CPU (Linux x86_64) con ONNX Runtime 1.24.4.
- Cabida en GPU de consumo: no disponible; los requisitos del autor no la mencionan.
- Opciones de despliegue: ONNX Runtime 1.24.4 + numpy 2.4.1 + MuJoCo 3.10.0 en Linux x86_64, según el runner del Arena.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

Comparativa con las policies base inmediatas citadas en el repo:

| Modelo | Resultado de referencia | Linaje | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r104-f4db2341` | Media 169,007169 cm en 5 bouts | Merge de 20+ policies + búsqueda local | No disponible (fuentes sin licencia excepto alexhegit Apache-2.0) | Hugging Face, 0 descargas |
| `DenRakEiw/microduck-git-pull-force-v17t-169007` | 169,05842 cm (seed 1) | Base del bout seed 1 | No disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v23` | 168,82331 cm (seed 3) | Base del bout seed 3 | No disponible | Hugging Face |
| `jrubiosainz/microduck-tug-cup8-a66-g66-centre` | Usado para bouts de copa | Base propio | No disponible | Hugging Face |

## Limitaciones y advertencias

- Solo simulación: el autor advierte explícitamente de que no es un controlador para un robot real.
- Licencias: las fuentes declaradas (excepto alexhegit, Apache-2.0) no tienen licencia; el autor indica que no las relicencia y que no pidió permiso previo a los autores. Uso comercial: no disponible / a verificar con cada autor.
- Trazabilidad parcial: algunos bouts son fusiones de trabajos de terceros; el autor remite a las cards de origen para conocer sus fuentes completas.
- Mejoras marginales: las mejoras del remix son del orden de 0,000006 a 0,000566 cm sobre los mejores bouts previos, es decir, del orden de micras en la métrica del Arena.
- Determinismo dependiente de entorno: la evidencia se valida solo en Linux x86_64 con versiones concretas de numpy, MuJoCo y ONNX Runtime; no se garantiza paridad en otras plataformas.
- No se documentan arquitectura, número de parámetros, ni requisitos de recursos; el tamaño del repo es 0,0 GB.
- Descargas y likes nulos en el momento de la consulta; nula adopción pública.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r104-f4db2341
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
