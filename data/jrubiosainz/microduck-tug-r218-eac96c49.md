# jrubiosainz/microduck-tug-r218-eac96c49

## Resumen

`microduck-tug-r218-eac96c49` es una política de control entrenada para la prueba de "Tug of War" de la Microduck Arena, un entorno de simulación de robótica gestionado en Hugging Face Spaces por Pollen Robotics. El modelo lo publica el usuario jrubiosainz y se distribuye en formato ONNX bajo la etiqueta `microduck` con `pipeline_tag: robotics`. No es un modelo de lenguaje: no genera texto ni razona de forma general, sino que produce acciones de control a partir de observaciones del simulador.

Se trata de un remix construido por fusión (`base_model_relation: merge`) de veinte políticas publicadas por otros participantes (alinalabaz, DenRakEiw, rumezhak, alexhegit y el propio jrubiosainz), sobre las que se ha aplicado una búsqueda local que modifica unas pocas acciones cerca del final de cada combate. El resultado reportado es una media de 169,009936 cm en los cinco combates de la categoría "rating" (semillas 1 a 5), con mejoras marginales de entre 0,000006 y 0,000495 cm respecto a los mejores combates de partida.

Su relevancia es acotada y experimental: sirve como entrada para la clasificación de la arena y como caso de estudio de optimización evolutiva sobre políticas ligeras, no como controlador de un robot físico. El autor lo indica explícitamente: "Simulation only. Not a controller for a real robot".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (política de control exportada a ONNX; no se describe la red interna) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (política de control por observación-acción) |
| Tipos de cuantizacion | No disponible (pesos en ONNX, sin variantes cuantizadas publicadas) |
| Idiomas soportados | No aplica (no es un modelo de lenguaje) |
| Licencia | No disponible para el conjunto; el autor declara que las fuentes no declaran licencia salvo alexhegit (Apache-2.0) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

No se publica información sobre la arquitectura interna de la red (capas, dimensiones, función de activación ni número de parámetros). El repositorio usa la librería `microduck` y exporta la política a ONNX, evaluada con ONNX Runtime 1.24.4 sobre MuJoCo 3.10.0 y numpy 2.4.1 en Linux x86_64.

El entrenamiento es el resultado de una cadena de ajustes y fusiones: la política base de los combates que no son de "rating" es `microduck-tug-cup8-a66-g66-centre`, un fine-tuning de alinalabaz sobre `tug-cup7-tug14-search-own` de rumezhak, construido a su vez sobre `songkran-duck-tug14` de DenRakEiw, con un ajuste adicional del autor. Sobre cada uno de los cinco combates de "rating" se parte del mejor combate publicado para esa semilla y se aplica una búsqueda que altera unas pocas acciones cerca del final; el cambio se conserva si, al reproducirlo con el código de la arena, la puntuación mejora. Las primeras 26 acciones de cada combate quedan sin tocar. No hay datos sobre volumen de datos de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Generación de acciones de control en el entorno simulado MuJoCo de Microduck Arena (prueba Tug of War).
- Ejecución determinista verificada: dos procesos independientes en el runner 5 de la arena produjeron los mismos cinco resultados y la misma traza (`x86-replay-receipt.json`).
- Integridad verificable mediante SHA-256 de la política: `eac96c49d9ffb030f29033fd4a75ca9f93006abea23b119cace91d70bc7045a1`.
- Reproducción fuera de línea con ONNX Runtime 1.24.4, numpy 2.4.1 y MuJoCo 3.10.0.
- No soporta tool calling, ni agentes, ni capacidades multilingües, ni visión o audio.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Clasificación en la Microduck Arena: la política se sube como entrada al Space `pollen-robotics/microduck-arena` para competir en la prueba Tug of War y obtener una puntuación en centímetros comparable con las demás entradas.
- Reproducción y auditoría de resultados: gracias al SHA-256 publicado y a `x86-replay-receipt.json`, un tercero puede ejecutar la política en ONNX Runtime con MuJoCo 3.10.0 y comprobar que los cinco combates dan las mismas puntuaciones.
- Punto de partida para búsqueda local: el método descrito (modificar unas pocas acciones finales y conservar solo las mejoras) se puede replicar como línea base para optimizar otras políticas del mismo entorno.
- Estudio de fusiones de políticas (`base_model_relation: merge`): el repositorio documenta veinte antecesores y la contribución exacta de cada capa de la cadena, lo que permite analizar cómo se acumulan mejoras de entre 0,000006 y 0,000495 cm.
- Benchmark de entornos de simulación ligeros: sirve para medir la reproducibilidad entre procesos y runners distintos del mismo entorno de evaluación (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4).
- Docencia sobre optimización evolutiva en robótica simulada: el caso ilustra de forma concreta cómo una búsqueda acotada en las acciones finales de un episodio mejora una política sin reentrenamiento.

## Benchmarks y rendimiento

El único dato de rendimiento publicado corresponde a los cinco combates de "rating" de la categoría Tug of War, medidos en centímetros:

| Combate | Resultado (cm) | Punto de partida | Mejora atribuida al autor |
|---|---|---|---|
| Seed 1 | 169.07143 | DenRakEiw, `git-pull-force-v17zn-169009` (169.07105 cm) | 0.000381 cm |
| Seed 2 | 169.12701 | DenRakEiw, `git-pull-force-v17zp-169009` (169.12695 cm) | 0.000054 cm |
| Seed 3 | 168.82381 | alinalabaz, `tug-rating-v23` (168.82331 cm) | 0.000495 cm |
| Seed 4 | 169.46942 | DenRakEiw, `git-pull-force-v17zm-169009` (169.46935 cm) | 0.000072 cm |
| Seed 5 | 168.55801 | alinalabaz, `tug-rating-v49` (168.55801 cm) | 0.000006 cm |
| Media | 169.009936 | — | — |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) porque el modelo no es de lenguaje. El resto de combates, incluidos los de la copa, se juegan con la red de `microduck-tug-cup8-a66-g66-centre` y no se detallan sus puntuaciones.

## Requisitos de hardware

- VRAM: no disponible. El repositorio ocupa 0,0 GB según Hugging Face; el tamaño real de los pesos ONNX no se informa.
- GPU recomendadas: no disponible. No se especifica ningún requisito de aceleración.
- GPU de consumo: no hay datos que permitan confirmar compatibilidad con tarjetas RTX u similares; por el entorno declarado y el tamaño reportado del repositorio, cabe esperar ejecución en CPU, pero es una inferencia no confirmada.
- Opciones de despliegue: ONNX Runtime 1.24.4 con MuJoCo 3.10.0 y numpy 2.4.1 en Linux x86_64; ejecución en el runner 5 de la arena. No se documenta vLLM, llama.cpp, Ollama ni TGI, que no aplican a una política de control.
- Latencia y throughput: no disponibles. Se reporta reproducibilidad entre dos procesos independientes, pero no tiempos de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Resultado de referencia | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r218-eac96c49` | Política ONNX (remix) | Media 169.009936 cm en 5 semillas | No aplica | No disponible | Hugging Face |
| `jrubiosainz/microduck-tug-cup8-a66-g66-centre` | Política base del autor | No disponible | No aplica | No disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v23` | Política de partida del seed 3 | 168.82331 cm | No aplica | No disponible | Hugging Face |
| `DenRakEiw/microduck-git-pull-force-v17zm-169009` | Política de partida del seed 4 | 169.46935 cm | No aplica | No disponible | Hugging Face |

La comparación directa en parámetros y contexto no procede: todas son políticas de control del mismo entorno y ninguna publica tamaño de red. Las diferencias de puntuación entre entradas son de milésimas de centímetro.

## Limitaciones y advertencias

- Alcance exclusivamente de simulación: el autor declara explícitamente que no es un controlador para un robot real.
- Sobreajuste al entorno concreto: las mejoras se validan sobre el código de la arena y MuJoCo 3.10.0 con ONNX Runtime 1.24.4; cualquier cambio de versión o del entorno de evaluación puede invalidar los resultados.
- Mejoras marginales: la contribución propia va de 0,000006 a 0,000495 cm, del orden de micrómetros en la simulación; no debe leerse como avance sustancial de la política.
- Licencias sin aclarar: el autor indica que la mayoría de las fuentes no declaran licencia (solo alexhegit es Apache-2.0) y que no se relicalizan, ni se pidió permiso a los autores antes de publicar la entrada.
- Riesgo de alucinación: no aplica en sentido estricto por no ser un modelo de lenguaje, pero el riesgo análogo es que la política produzca acciones fuera de distribución si cambian las condiciones de la simulación.
- Sesgos conocidos: no disponibles.
- Contexto e idioma: no aplican a una política de control observación-acción.
- Uso comercial: restringido en la práctica por la ausencia de licencia clara sobre el conjunto y sobre las políticas de origen.
- Sin datos de parámetros ni de arquitectura: impide estimar coste de inferencia o viabilidad de despliegue en producción real.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r218-eac96c49
- Microduck Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena
- `alinalabaz/microduck-tug-rating-v23`: https://huggingface.co/alinalabaz/microduck-tug-rating-v23
- `alinalabaz/microduck-tug-rating-v49`: https://huggingface.co/alinalabaz/microduck-tug-rating-v49
- `DenRakEiw/microduck-git-pull-force-v17zn-169009`: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zn-169009
- `DenRakEiw/microduck-git-pull-force-v17zp-169009`: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zp-169009
- `DenRakEiw/microduck-git-pull-force-v17zm-169009`: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zm-169009
- `rumezhak/microduck-tug-cup7-tug14-search-own`: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- `alexhegit/microduck-tug-rocm`: https://huggingface.co/alexhegit/microduck-tug-rocm
- `jrubiosainz/microduck-tug-cup8-a66-g66-centre`: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
