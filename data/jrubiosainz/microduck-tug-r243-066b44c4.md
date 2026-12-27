# jrubiosainz/microduck-tug-r243-066b44c4

## Resumen
`jrubiosainz/microduck-tug-r243-066b44c4` es una política de control para robótica simulado-publicada en Hugging Face bajo el nombre "tug-r243 search remix". Se trata de un modelo neuronal exportado a ONNX, entrenado y evaluado exclusivamente en simulación dentro de la competición Microduck Arena, concretamente en la prueba de "Tug of War" (tirar de la cuerda). El autor advierte explícitamente de que no es un controlador para un robot real.

El modelo es un "remix" que parte de las políticas publicadas por otros autores de la comunidad (DenRakEiw, alinalabaz, rumezhak y alexhegit) y les aplica una búsqueda local sobre las últimas acciones de cada combate. La aportación propia consiste en modificar unas pocas acciones cerca del final de cada "bout" y conservar el cambio si la puntuación es superior en el código de la Arena. Las cinco semillas evaluadas arrojan una media de 169,010048 cm.

Su relevancia es acotada: no es un modelo de propósito general, sino un artefacto especializado de una competición de robótica simulada, con tamaño de repositorio de 0,0 GB y sin descargas ni "likes" en el momento de la consulta. Resulta útil como caso de estudio de entrenamiento evolutivo y de búsqueda sobre políticas agregadas por la comunidad.

## Especificaciones técnicas
| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política neuronal en formato ONNX, librería `microduck`) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (se distribuye como grafo ONNX; no se documentan otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | no disponible para este modelo; los orígenes declaran en su mayoría ninguna licencia y `alexhegit/microduck-tug-rocm` es Apache-2.0 |
| Formato de pesos | ONNX (exportado con ONNX Runtime 1.24.4 en la verificación) |

## Arquitectura y entrenamiento
La model card no describe la arquitectura interna de la red. Se sabe que el artefacto es una política ONNX ejecutable con la librería `microduck` y que se ejecutó contra MuJoCo 3.10.0 y NumPy 2.4.1 en el runner 5 de la Arena. El SHA-256 de la política es `066b44c4e752a3cb56979818ec7ed0d0d1b1e25851130ac1084af5dd17e2f3c2`.

El método de construcción es un "merge" de 20 modelos base combinado con búsqueda local. Cada "rating bout" parte del mejor resultado publicado para esa semilla y el autor añade una mejora mínima: 0,000125 cm en la semilla 1, 0,000113 cm en la semilla 2, 0,000495 cm en la semilla 3, 0,000441 cm en la semilla 4 y 0,000006 cm en la semilla 5. Las primeras 26 acciones de cada combate permanecen intactas. Todos los demás combates, incluidos los de copa, se juegan con la red de `jrubiosainz/microduck-tug-cup8-a66-g66-centre`, una adaptación propia sobre un ajuste fino de alinalabaz a partir de `rumezhak/microduck-tug-cup7-tug14-search-own`, que a su vez deriva de `DenRakEiw/microduck-songkran-duck-tug14`.

No se documentan datos de entrenamiento, número de tokens, composición del dataset ni si se empleó RLHF o DPO; el paradigma aplicable es una búsqueda directa sobre la política con validación por repetición.

## Capacidades
- Control robótico en simulación limitado a la tarea de "Tug of War" de Microduck Arena.
- Ejecución reproducible en Linux x86_64: dos procesos independientes obtuvieron los mismos cinco resultados y la misma traza (evidencia en `x86-replay-receipt.json`).
- Integración con el pipeline `robotics` y la librería `microduck`, pensada para el entorno de la Arena.
- Política optimizada por semilla: mantiene una red base común y solo altera acciones cercanas al final de cada combate.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No es un controlador para hardware real; la model card lo declara explícitamente.

## Casos de uso
- Repetición y auditoría de resultados de competición: el modelo permite reproducir las cinco puntuaciones publicadas (169,07156; 169,12706; 168,82381; 169,46979 y 168,55801 cm) con dos procesos independientes y comparar trazas, lo que sirve para verificar un ranking antes de publicarlo.
- Búsqueda local sobre políticas de terceros: el método de partir del mejor "bout" publicado y modificar solo las últimas acciones es aplicable a la mejora incremental de candidatos sin reentrenar la red.
- Investigación sobre ensamblaje de modelos: los 20 modelos base del campo `base_model` con `base_model_relation: merge` constituyen un ejemplo de arco genealógico auditable para estudiar cómo se combinan políticas de distintos autores.
- Evaluación de robustez ante semillas y condiciones iniciales: con cinco semillas de rating y el modo de copa (ejecutado por la red `cup8-a66-g66-centre`), el artefacto sirve para medir la variabilidad de una política entre condiciones en MuJoCo.
- Referencia para la construcción de herramientas de evaluación: el recibo de repetición y la política con SHA-256 facilitan programar comparadores deterministas en un servidor con ONNX Runtime 1.24.4.
- Docencia sobre simulación robótica y evolución: sirve para ilustrar cómo mejoras del orden de 0,0005 cm pueden volcar un ranking cuando los candidatos parten del mismo punto.

## Benchmarks y rendimiento
Resultados publicados (distancia de "bout" en centímetros, medidos en el runner 5 de la Arena):

| Semilla | Resultado (cm) | Punto de partida | Mejora propia (cm) |
|---|---|---|---|
| Seed 1 | 169,07156 | `DenRakEiw/microduck-git-pull-force-v17zs-169009` (169,07144) | 0,000125 |
| Seed 2 | 169,12706 | `DenRakEiw/microduck-git-pull-force-v17zp-169009` (169,12695) | 0,000113 |
| Seed 3 | 168,82381 | `alinalabaz/microduck-tug-rating-v23` (168,82331) | 0,000495 |
| Seed 4 | 169,46979 | `DenRakEiw/microduck-git-pull-force-v17zm-169009` (169,46935) | 0,000441 |
| Seed 5 | 168,55801 | `alinalabaz/microduck-tug-rating-v49` (168,55801) | 0,000006 |

Media de las cinco semillas: 169,010048 cm. No se publican resultados de MMLU, HumanEval, GSM8K ni de ninguna otra suite estándar de benchmarks; esta ficha no los inventa.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB y no se especifica tamaño de la red ni precisión.
- GPU recomendadas: no disponible. La única evidencia registrada corresponde a CPUs Linux x86_64 (runner 5) con NumPy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4.
- Compatibilidad con GPU de consumo: no se documenta, pero el tamaño de repositorio (0,0 GB) indica que el artefacto es pequeño; no hay confirmación oficial.
- Opciones de despliegue: ONNX Runtime, que es la vía verificada. No se indican datos de integración con vLLM, llama.cpp, Ollama ni TGI, herramientas no aplicables a un archivo ONNX de política robótica.
- Latencia y throughput: no disponibles; no se publican tiempos por episodio.
- Entorno de referencia: MuJoCo 3.10.0 + ONNX Runtime 1.24.4 + NumPy 2.4.1 en Linux x86_64.

## Comparativa con modelos similares
| Modelo | Relación | Resultado medio o dato | Licencia | Disponibilidad |
|---|---|---|---|---|
| `DenRakEiw/microduck-git-pull-force-v17zs-169009` | origen de la semilla 1 | 169,07144 cm | no disponible | pública |
| `DenRakEiw/microduck-git-pull-force-v17zm-169009` | origen de la semilla 4 | 169,46935 cm | no disponible | pública |
| `alinalabaz/microduck-tug-rating-v23` | origen de la semilla 3 | 168,82331 cm | no disponible | pública |
| `alinalabaz/microduck-tug-rating-v49` | origen de la semilla 5 | 168,55801 cm | no disponible | pública |
| `alexhegit/microduck-tug-rocm` | origen declarado | no disponible | Apache-2.0 | pública |

Compara resultados por semilla, no por parámetros ni por contexto, dado que esos datos no están publicados para ninguno de estos artefactos. La ganancia de esta entrada frente a sus orígenes es inferior a 0,0005 cm en todos los casos.

## Limitaciones y advertencias
- Solo simulación: la model card excluye su uso como controlador de un robot real.
- Tarea única: el comportamiento está acotado al "Tug of War" de Microduck Arena y a las cinco semillas de rating documentadas.
- Restricciones de licencia: el modelo no declara licencia propia. Los orígenes del remix no declaran licencia salvo `alexhegit/microduck-tug-rocm` (Apache-2.0). El autor indica que el trabajo de terceros no se relicencia y que no se pidió permiso previo a los autores; recomienda abrir una discusión para objeciones. El uso comercial queda por tanto sin garantías.
- Mejoras marginales: las aportaciones propias oscilan entre 0,000006 cm y 0,000495 cm, cifras que solo resultan significativas en un ranking con puntuaciones casi idénticas y pueden no sobrevivir a cambios de semilla o de versión del entorno.
- Reproducibilidad dependiente del entorno: la verificación se realizó con versiones muy concretas (NuPy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) en un runner específico; otras versiones pueden alterar los resultados.
- Sesgos y alucinación: sin datos. No se aplican métricas de texto, pero la política puede sobreajustar los episodios de las semillas evaluadas y degradarse en condiciones no vistas.
- Sin soporte idiomático, de contexto ni de tool calling; no hay información pública sobre número de parámetros ni arquitectura.
- Uso en producción: no documentado; el aviso de simulación y el embargo de licencias lo desaconsejan para despliegues reales.

## Enlaces
- Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r243-066b44c4
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- `DenRakEiw/microduck-git-pull-force-v17zs-169009`: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zs-169009
- `DenRakEiw/microduck-git-pull-force-v17zp-169009`: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zp-169009
- `DenRakEiw/microduck-git-pull-force-v17zm-169009`: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zm-169009
- `DenRakEiw/microduck-git-pull-force-v17-169005`: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17-169005
- `DenRakEiw/microduck-git-pull-force-v16-169004`: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v16-169004
- `DenRakEiw/microduck-git-pull-force-rating-v2-169002`: https://huggingface.co/DenRakEiw/microduck-git-pull-force-rating-v2-169002
- `DenRakEiw/microduck-songkran-duck-tug14`: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- `alinalabaz/microduck-tug-rating-v23`: https://huggingface.co/alinalabaz/microduck-tug-rating-v23
- `alinalabaz/microduck-tug-rating-v49`: https://huggingface.co/alinalabaz/microduck-tug-rating-v49
- `alinalabaz/microduck-tug-cup8`: https://huggingface.co/alinalabaz/microduck-tug-cup8
- `rumezhak/microduck-tug-cup7-tug14-search-own`: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- `jrubiosainz/microduck-tug-cup8-a66-g66-centre`: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2`: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2
- `jrubiosainz/microduck-tug-cup7-rocm-acf0caaa`: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-acf0caaa
- `alexhegit/microduck-tug-rocm`: https://huggingface.co/alexhegit/microduck-tug-rocm
