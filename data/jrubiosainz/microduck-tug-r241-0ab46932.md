# jrubiosainz/microduck-tug-r241-0ab46932

## Resumen

`microduck-tug-r241-0ab46932` es una política neuronal para el escenario Tug of War de Microduck Arena, un entorno de simulación de robótica publicado por Pollen Robotics en Hugging Face Spaces. El modelo pertenece al usuario `jrubiosainz` y se distribuye en formato ONNX con la librería `microduck`, etiquetado con el pipeline `robotics`. No es un modelo de lenguaje: es una política de control que decide acciones de un robot simulado, y su tarjeta advierte explícitamente de que no sirve como controlador para un robot real.

La relevancia de esta entrada es de tipo competitivo y metodológico. Se trata de un remix construido por fusión (`base_model_relation: merge`) de veinte políticas anteriores de distintos autores, sobre el que se aplica una búsqueda local propia de acciones. El autor reporta puntuaciones por semilla en cinco combates de rating (entre 168,55801 cm y 169,46974 cm, con media de 169,010037 cm), con mejoras marginales de entre 0,000006 cm y 0,000495 cm sobre los mejores combates publicados por otros.

El repositorio ocupa 0,0 GB, tiene 0 descargas y 0 «likes» en el momento de la consulta, y se creó y actualizó el 27 de diciembre de 2026. La información disponible no incluye detalles de arquitectura de red, número de parámetros ni datos de entrenamiento más allá de la procedencia de los pesos fusionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (red neuronal de política en formato ONNX; no se detalla la topología) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible (política de control sobre observaciones de simulación, no modelo de contexto) |
| Tipos de cuantizacion | No disponible (pesos en ONNX; no se enumeran variantes cuantizadas) |
| Idiomas soportados | No aplica (modelo de robótica, no de lenguaje); no disponibles |
| Licencia | No disponible en el repositorio; se incluye el texto Apache-2.0 de una de las fuentes (alexhegit) y el resto de fuentes no declara licencia |
| Formato de pesos | ONNX (`library_name: microduck`); SHA-256 de la política: `0ab469323480ee45f5e37420ee629cfb894996c7d8eccf3afe0217fad07693ee` |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna de la red: no se indica número de capas, dimensiones, función de activación ni tamaño de la red. Lo que sí se documenta es el procedimiento de construcción. El modelo es una fusión (`merge`) de veinte políticas base, entre las que figuran `DenRakEiw/microduck-git-pull-force-*` (v16, v17, v17zm, v17zp, v17zs y rating-v2), `alinalabaz/microduck-tug-rating-*` (v7, v19, v20, v21, v22, v23, v49) y `alinalabaz/microduck-tug-cup8`, `jrubiosainz/microduck-tug-cup7-rocm-*`, `rumezhak/microduck-tug-cup7-tug14-search-own` y `alexhegit/microduck-tug-rocm`.

La segunda componente del entrenamiento es una búsqueda local sobre la propia trayectoria. Según la tarjeta, cada combate de rating arranca del mejor combate publicado para esa semilla y la búsqueda modifica «unas pocas acciones cerca del final» del combate; el resultado se reproduce con el código de la Arena y solo se conserva si la puntuación mejora. Las primeras 26 acciones de cada combate quedan intactas. Las ganancias reportadas son del orden de 10⁻⁴ cm (de 0,000006 a 0,000495 cm), lo que indica un ajuste fino de trayectoria más que un cambio de comportamiento global.

Las demás pruebas (todos los combates de copa) se juegan con la red de `jrubiosainz/microduck-tug-cup8-a66-g66-centre`, que a su vez es un ajuste fino de `alinalabaz` sobre `rumezhak/microduck-tug-cup7-tug14-search-own`, construido sobre `DenRakEiw/microduck-songkran-duck-tug14`, con un pequeño ajuste del autor.

## Capacidades

- Generación de acciones de control para el escenario Tug of War de Microduck Arena en simulación (MuJoCo).
- Ejecución de políticas de tracción en combates de rating y de copa.
- Reproducibilidad verificada: dos procesos separados en Linux x86_64 (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) sobre el runner 5 de la Arena produjeron los mismos cinco resultados y la misma traza.
- Inferencia mediante ONNX Runtime con la librería `microduck`.
- No dispone de: generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling, capacidades de agente ni soporte multilingüe, por su naturaleza de política de robótica.

## Casos de uso

- Competición en Microduck Arena Tug of War: la política está diseñada para presentarse a combates de rating y de copa del espacio de Pollen Robotics, y su rendimiento se mide directamente en centímetros de desplazamiento.
- Investigación en búsqueda local sobre políticas de control: el método documentado (modificar las últimas acciones y conservar la mejora tras reproducción) sirve como receta reproducible para refinar políticas existentes en entornos simulados.
- Reproducción de experimentos de fusión de pesos en robótica simulada: el repositorio documenta las veinte fuentes y la relación de merge, lo que facilita reconstruir la ascendencia de cada resultado.
- Verificación de pipelines ONNX en robótica: la tarjeta incluye versiones exactas de MuJoCo y ONNX Runtime y un fichero `x86-replay-receipt.json`, útil como caso de prueba de reproducibilidad en CI sobre Linux x86_64.
- Evaluación comparativa de políticas publicadas: los valores por semilla (169,07156, 169,12706, 168,82381, 169,46974 y 168,55801 cm) permiten situar esta entrada frente a los modelos base de los que parte.
- Estudio de licenciamiento en modelos derivados: el caso ilustra un merge de veinte repositorios con licencias mixtas (solo Apache-2.0 en uno) y puede usarse como ejemplo de gestión de atribución y `NOTICE`.

## Benchmarks y rendimiento

| Combate de rating | Resultado (cm) | Punto de partida | Mejora de la búsqueda propia (cm) |
|---|---|---|---|
| Seed 1 | 169,07156 | `DenRakEiw/git-pull-force-v17zs-169009` (169,07144) | 0,000125 |
| Seed 2 | 169,12706 | `DenRakEiw/git-pull-force-v17zp-169009` (169,12695) | 0,000113 |
| Seed 3 | 168,82381 | `alinalabaz/tug-rating-v23` (168,82331) | 0,000495 |
| Seed 4 | 169,46974 | `DenRakEiw/git-pull-force-v17zm-169009` (169,46935) | 0,000387 |
| Seed 5 | 168,55801 | `alinalabaz/tug-rating-v49` (168,55801) | 0,000006 |
| Media | 169,010037 | — | — |

No se han publicado resultados de benchmarks en la información disponible para métricas distintas de los combates de la Arena (MMLU, HumanEval, GSM8K y similares no aplican a esta categoría de modelo).

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,0 GB y no se detalla el tamaño de los pesos ONNX.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: ONNX Runtime; la evaluación documentada se ejecutó en Linux x86_64 con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4 sobre el runner 5 de la Arena.
- Otros despliegues (vLLM, llama.cpp, Ollama, TGI): no aplicables, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r241-0ab46932` | Política ONNX para Microduck Arena (merge de 20 fuentes) | No disponible | Media de 169,010037 cm en 5 combates de rating | No disponible (incluye Apache-2.0 de alexhegit) | Hugging Face, 0 descargas, 0 likes |
| `jrubiosainz/microduck-tug-cup8-a66-g66-centre` | Política ONNX (fuente directa del modelo) | No disponible | No disponible | No disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v49` | Política ONNX (fuente) | No disponible | 168,55801 cm en Seed 5 | No disponible | Hugging Face |
| `DenRakEiw/microduck-git-pull-force-v17zm-169009` | Política ONNX (fuente) | No disponible | 169,46935 cm en Seed 4 | No disponible | Hugging Face |

No se dispone de datos de parámetros comparables ni de resultados de modelos de otras categorías, por lo que la comparativa se limita a las fuentes documentadas en la propia tarjeta.

## Limitaciones y advertencias

- Solo simulación: la tarjeta indica explícitamente «Not a controller for a real robot»; no debe emplearse en robótica física.
- Licencias ambiguas: de las fuentes solo `alexhegit` declara Apache-2.0; las demás no declaran licencia y el autor indica que no solicitó permiso previo. No se relicencia el trabajo de terceros.
- Restricciones de comercialización: la ausencia de licencia explícita en las fuentes impide asumir derechos de uso comercial del modelo derivado.
- Rendimiento marginal: las mejoras de la búsqueda propia son del orden de 10⁻⁴ cm, dentro del ruido o muy cerca de él en varios casos (0,000006 cm en Seed 5); no debe interpretarse como una superioridad significativa frente a las políticas base.
- Dependencia del entorno: los resultados están ligados a versiones concretas de MuJoCo, ONNX Runtime y numpy, y al runner 5 de la Arena; cambios de versión o de semilla pueden variar los resultados.
- Sobreajuste a semillas específicas: el ajuste se realiza sobre las últimas acciones de cada trayectoria de rating, lo que puede no generalizar a otras condiciones de la Arena.
- Reproducibilidad condicionada al código de la Arena: la validación se declara mediante `x86-replay-receipt.json` y dos procesos x86_64; no se documentan pruebas en ARM ni en otras plataformas.
- Sesgos: no se han evaluado; al ser un entorno de simulación competitivo no hay estudios de sesgo disponibles.
- Riesgo de alucinación: no aplica a un modelo de control, pero sí existe riesgo de comportamientos inesperados fuera de las condiciones simuladas.
- Idiomas: no aplica; el modelo no procesa lenguaje natural.
- Metadatos incompletos: no hay arquitectura, número de parámetros, datos de entrenamiento ni tamaños de fichero publicados; el repositorio figura con tamaño 0,0 GB.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r241-0ab46932
- Microduck Arena (space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Fuentes citadas en la tarjeta:
  - https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
  - https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zs-169009
  - https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zp-169009
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v23
  - https://huggingface.co/DenRakEiw/microduck-git-pull-force-v16-169004
  - https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zm-169009
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v49
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v22
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v21
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v20
  - https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17-169005
  - https://huggingface.co/alinalabaz/microduck-tug-cup8
  - https://huggingface.co/DenRakEiw/microduck-git-pull-force-rating-v2-169002
  - https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v19
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v7
  - https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
  - https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
  - https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-acf0caaa
  - https://huggingface.co/alexhegit/microduck-tug-rocm
- Ficheros auxiliares citados en la tarjeta: `x86-replay-receipt.json` y `NOTICE` (en el propio repositorio).
