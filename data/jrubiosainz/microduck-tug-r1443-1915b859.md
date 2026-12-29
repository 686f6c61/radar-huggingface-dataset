# jrubiosainz/microduck-tug-r1443-1915b859

## Resumen

microduck-tug-r1443-1915b859 es una política de control entrenada para la prueba de "tug of war" de la Microduck Arena, un entorno de simulación de robótica publicado por Pollen Robotics en Hugging Face Spaces. Lo desarrolla el usuario jrubiosainz y se distribuye en formato ONNX con la librería `microduck`, con pipeline declarado `robotics` y etiquetas de política y arena. No es un modelo de lenguaje ni un controlador para un robot real: la model card indica explícitamente que su uso es solo en simulación.

El modelo es un "remix" construido sobre una cadena de hasta 20 modelos base de otros autores (alinalabaz, DenRakEiw, rumezhak, alexhegit y el propio jrubiosainz), combinados mediante operaciones de merge (`base_model_relation: merge`). Su aportación propia es una búsqueda local sobre los últimos tramos de cada bout de rating: modifica unas pocas acciones cerca del final de la partida, las reproduce con el código de la Arena y conserva el cambio solo si mejora la puntuación. Las primeras 26 acciones de cada bout no se tocan.

Es relevante como ejemplo de entrenamiento colaborativo y de búsqueda sobre políticas de robótica simulada: el autor documenta las puntuaciones exactas por semilla, el hash SHA-256 de la política y un recibo de reproducción (`x86-replay-receipt.json`) verificado en dos procesos Linux x86_64 separados. La media de distancia obtenida en los cinco bouts de rating es de 169,839902 cm, frente a los 169,71912 cm de los modelos de partida en los seeds donde hubo mejora.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control neuronal exportada a ONNX (arquitectura interna no detallada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos ONNX estándar) |
| Idiomas soportados | no aplica (modelo de robótica, no de lenguaje) |
| Licencia | no disponible (los modelos base no declaran licencia salvo alexhegit, Apache-2.0) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la red. Se sabe que es una política de control para robótica simulada, exportada en ONNX y ejecutada con ONNX Runtime 1.24.4 sobre MuJoCo 3.10.0 y numpy 2.4.1 en el runner 5 de la Arena. El modelo se obtiene por merge de hasta 20 políticas base publicadas por otros autores, formando una cadena que parte de `DenRakEiw/microduck-songkran-duck-tug14`, pasa por `rumezhak/microduck-tug-cup7-tug14-search-own` y por el fine-tuning de alinalabaz `microduck-tug-cup8`, y llega a los aportes propios de jrubiosainz.

El método de entrenamiento propio consiste en búsqueda local sobre las acciones finales de cada bout: se perturban unas pocas acciones cerca del final, se reproduce el episodio con el código oficial de la Arena y se acepta el cambio si la puntuación (distancia en cm) aumenta. Las primeras 26 acciones de cada bout permanecen idénticas. Los bouts de copa, distintos de los cinco de rating, se juegan con la red de `microduck-tug-cup8-a66-g66-centre`. El hash de la política es `1915b8596e667c9a12e35edbf777389dea9d5cb69b7d7359c2be49eb93c4ab06`.

## Capacidades

- Control de políticas en la simulación Tug of War de la Microduck Arena (entorno MuJoCo).
- Ejecución de episodios completos con acciones secuenciales; las primeras 26 acciones de cada bout son fijas y las finales son las ajustadas por la búsqueda.
- Reproducibilidad verificada: dos procesos Linux x86_64 separados producen los mismos cinco resultados y la misma traza.
- Exportación a ONNX para inferencia con ONNX Runtime.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes, capacidades multilingües ni modo "thinking".

## Casos de uso

- Evaluación de políticas en la Microduck Arena: el modelo está pensado para competir en los bouts de rating del entorno de simulación y comparar distancias (cm) frente a otras políticas publicadas.
- Investigación en búsqueda local sobre políticas: sirve como referencia reproducible de cómo perturbar solo las acciones finales y validar mejoras mediante re-ejecución en el código de la Arena.
- Reproducción de resultados: el recibo `x86-replay-receipt.json` y el hash SHA-256 permiten que terceros verifiquen exactamente las cinco puntuaciones obtenidas.
- Punto de partida para nuevos merges: al estar construido sobre 20 modelos base documentados, puede usarse como base para experimentos de combinación de políticas en robótica simulada.
- Benchmarking de infraestructura de inferencia ONNX: los cinco bouts con resultados fijos sirven para validar versiones de ONNX Runtime, MuJoCo y numpy frente a una línea base conocida.
- Estudio de atribución de autoría en modelos merge: la model card documenta qué autor aporta cada bout, útil para analizar créditos y licencias en merges comunitarios.
- No se recomienda su uso como controlador de un robot físico ni en tareas fuera de la simulación de la Arena.

## Benchmarks y rendimiento

Resultados publicados en la model card para los cinco bouts de rating (distancia en cm; mayor es mejor):

| Seed | Resultado (cm) | Origen | Mejora propia (cm) |
|---|---|---|---|
| Seed 1 | 169,77595 | `alinalabaz/tug-rating-v123` (169,71912 cm) | +0,056833 |
| Seed 2 | 169,23400 | `jrubiosainz/tug-r806-21fea38e` (169,23400 cm) | 0 |
| Seed 3 | 170,02025 | `alinalabaz/tug-rating-v197` (170,02025 cm) | 0 |
| Seed 4 | 170,75918 | `alinalabaz/tug-rating-v157` (170,31189 cm) | +0,447291 |
| Seed 5 | 169,41013 | `alinalabaz/tug-rating-v145` (169,32176 cm) | +0,088376 |

Media: 169,839902 cm. No se han publicado resultados de benchmarks en la información disponible más allá de estos bouts.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio es de 0,0 GB y la política es un modelo ONNX pequeño, ejecutable en CPU.
- GPU recomendadas: no disponible; la verificación del autor se hizo en Linux x86_64 con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4, sin mención de GPU.
- Cabe en consumer GPU y en CPU: sí, al tratarse de una política ONNX de tamaño despreciable según el repositorio.
- Opciones de despliegue: ONNX Runtime (versión verificada 1.24.4) con MuJoCo 3.10.0 y numpy 2.4.1; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

Los modelos comparables son los propios modelos base de la cadena de merge. No hay datos de parámetros, contexto ni licencia para ninguno.

| Modelo | Resultado destacado | Licencia | Disponibilidad |
|---|---|---|---|
| jrubiosainz/microduck-tug-r1443-1915b859 (este) | Media 169,839902 cm en 5 bouts | no disponible | ONNX, Hugging Face |
| alinalabaz/microduck-tug-rating-v157 | 170,31189 cm (seed 4) | no disponible | Hugging Face |
| alinalabaz/microduck-tug-rating-v197 | 170,02025 cm (seed 3) | no disponible | Hugging Face |
| alinalabaz/microduck-tug-rating-v123 | 169,71912 cm (seed 1) | no disponible | Hugging Face |
| rumezhak/microduck-tug-cup7-tug14-search-own | no disponible | no disponible | Hugging Face |
| DenRakEiw/microduck-songkran-duck-tug14 | no disponible | no disponible | Hugging Face |
| alexhegit/microduck-tug-rocm | no disponible | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Solo simulación: la model card declara explícitamente que no es un controlador para un robot real.
- Licencias: los modelos base, salvo alexhegit (Apache-2.0), no declaran licencia; el autor indica que no relicencia el trabajo ajeno y que no pidió permiso previo a los autores. Riesgo de uso comercial si no se aclara la cadena de licencias.
- La mejora sobre los modelos de partida es marginal en dos de los cinco seeds (+0,056833 y +0,088376 cm) y nula en otros dos; solo el seed 4 mejora de forma apreciable (+0,447291 cm).
- Sesgos y riesgo de alucinación: no aplica en el sentido de modelos de lenguaje; no hay evaluación de generalización fuera de los cinco seeds de rating.
- Contexto e idioma: no aplica; el modelo no procesa texto.
- Repositorio de 0,0 GB: conviene verificar que los pesos ONNX estén efectivamente disponibles en el repositorio antes de integrarlo.
- Cualquier uso en producción fuera de la Arena carece de validación y de soporte del autor.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r1443-1915b859
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelos base citados:
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v123
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v197
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v157
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v145
  - https://huggingface.co/jrubiosainz/microduck-tug-r806-21fea38e
  - https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
  - https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
  - https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
  - https://huggingface.co/alexhegit/microduck-tug-rocm
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
