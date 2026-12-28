# jrubiosainz/microduck-tug-r542-8ec3729f

## Resumen

`microduck-tug-r542-8ec3729f` es una política neuronal de control para la prueba de "Tug of War" de la Microduck Arena, un entorno de simulación de robótica publicado por el autor `jrubiosainz`. No es un modelo de lenguaje ni un controlador para un robot real: es un artefacto de inferencia en formato ONNX que, dado el estado de la simulación, emite acciones de control para el robot Microduck con el objetivo de maximizar la distancia recorrida en el tirón (medida en centímetros). El modelo se distribuye bajo la librería `microduck` y el pipeline `robotics`.

Se trata de un remix construido sobre al menos 19 modelos publicados por la comunidad (alinalabaz, DenRakEiw, rumezhak, alexhegit y el propio autor), fusionados mediante la relación `merge`. El autor aplica una búsqueda propia sobre los últimos pasos de cada combate ("bout") y conserva la modificación solo cuando la puntuación evaluada en el código oficial de la Arena mejora. El resultado son cinco combates de rating con distancias entre 168,55 cm y 169,47 cm, con una media de 169,085329 cm.

Su relevancia es acotada pero concreta: es un ejemplo de bucle de mejora iterativa de políticas en un benchmark competitivo comunitario, con trazabilidad de revisiones y recibos de reproducción (`x86-replay-receipt.json`), y sirve como referencia para quienes desarrollan agentes de control en entornos MuJoCo de bajo coste computacional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de política (política para simulación); arquitectura interna no disponible |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica / no disponible (entrada de estado, no secuencia de texto) |
| Tipos de cuantización | No disponible; el artefacto se publica en ONNX |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible en la model card; los orígenes declaran diferentes licencias (alexhegit: Apache-2.0; el resto, ninguna) |
| Formato de pesos | ONNX (inferencia con ONNX Runtime) |
| Pipeline | robotics |
| Librería | microduck |
| Tamaño del repositorio | 0,0 GB |
| Hash SHA-256 de la política | `8ec3729fc1942d989cb03c14fe57b1d326effe868e6904b51091fc5708ea112d` |
| Relación con modelos base | merge (19 modelos base declarados) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna de la red (capas, dimensiones, activaciones) ni el número de parámetros. Lo que sí documenta es el proceso de construcción: el modelo es un merge de 19 políticas publicadas por la comunidad, entre las que se incluyen `microduck-tug-rating-v88`, `microduck-tug-rating-v66`, `microduck-git-pull-force-v17zm-169009`, `microduck-tug-cup8-a66-g66-centre`, `microduck-tug-cup7-tug14-search-own` y `microduck-tug-rocm`, entre otras. No se indica el método exacto de fusión (media de pesos, interpolación, task arithmetic) ni los hiperparámetros del proceso.

El entrenamiento o ajuste propio del autor consiste en una búsqueda local sobre los pasos finales de cada combate: se parte del mejor "bout" publicado para cada semilla, se modifican unas pocas acciones cerca del final, se reproduce el combate con el código de la Arena y se conserva el cambio solo si la distancia obtenida mejora. Las primeras 26 acciones de cada combate quedan intactas. Para el resto de combates (incluidos todos los de copa) se emplea la red de `microduck-tug-cup8-a66-g66-centre`, un fine-tuning de alinalabaz sobre la política de rumezhak, con un pequeño ajuste del autor. No hay información sobre datos de entrenamiento, número de tokens, RLHF/DPO ni innovaciones técnicas como decodificación especulativa o atención lineal, dado que no es un modelo de lenguaje.

## Capacidades

- Generación de acciones de control en el entorno de simulación "Tug of War" de la Microduck Arena.
- Inferencia en ONNX Runtime sobre CPU (x86_64) con resultados reproducibles (dos procesos separados obtuvieron las mismas cinco puntuaciones y la misma traza).
- Optimización de la distancia recorrida en el tirón para cinco semillas de rating, con valores entre 168,55821 cm y 169,47047 cm.
- Reproducción determinista verificada en el runner 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4).
- No dispone de capacidades de visión, audio, lenguaje, razonamiento simbólico ni tool calling: es una política de control pura.
- No es un modelo multilingüe ni un agente conversacional.

## Casos de uso

- Evaluación comparativa de políticas en la Microduck Arena: el modelo se carga como participante de rating en el espacio `pollen-robotics/microduck-arena` para comparar su distancia media (169,085329 cm) frente a otras entradas de la comunidad.
- Reproducción de resultados de investigación: gracias al hash SHA-256 de la política y al recibo `x86-replay-receipt.json`, cualquiera puede verificar que las cinco puntuaciones son deterministas en un entorno x86_64 con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4.
- Punto de partida para búsqueda local de políticas: el método de modificar las últimas acciones de un bout y conservar mejoras se puede extrapolar a otros entornos de control continuo con función de recompensa objetiva.
- Integración en pipelines de CI para robótica simulada: al ser un artefacto ONNX ligero (repositorio de 0,0 GB) con inferencia en CPU, puede usarse como test de regresión de entornos de simulación.
- Estudio de técnicas de merge de políticas: el repositorio declara 19 modelos base y la relación `merge`, lo que permite analizar cómo se combinan políticas de distintos autores en una tarea concreta.
- Docencia y demostración de agentes de control en MuJoCo: el bajo coste computacional y la ausencia de GPU permiten ejecutarlo en portátiles para ilustrar el ciclo simulación-evaluación-mejora.
- Benchmark interno de hardware: sirve para medir el rendimiento de ONNX Runtime 1.24.4 sobre CPU en inferencia de políticas pequeñas.

## Benchmarks y rendimiento

El autor publica las distancias obtenidas por semilla en la prueba de rating de la Arena (unidades en centímetros):

| Semilla | Distancia (cm) | Origen del bout inicial | Mejora aportada por este modelo (cm) |
|---|---|---|---|
| Seed 1 | 169,24180 | `alinalabaz/microduck-tug-rating-v88` (169,19082 cm) | +0,050980 |
| Seed 2 | 169,21842 | `alinalabaz/microduck-tug-rating-v66` (169,13251 cm) | +0,085908 |
| Seed 3 | 168,93775 | `alinalabaz/microduck-tug-rating-v88` (168,93774 cm) | +0,000006 |
| Seed 4 | 169,47047 | `DenRakEiw/microduck-git-pull-force-v17zm-169009` (169,46935 cm) | +0,001115 |
| Seed 5 | 168,55821 | `DenRakEiw/microduck-git-pull-force-v17zt-169011` (168,55804 cm) | +0,000167 |
| **Media** | **169,085329** | — | — |

No se han publicado resultados en benchmarks estándar de IA (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es de propósito general.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio es 0,0 GB y la inferencia se ejecuta en CPU con ONNX Runtime 1.24.4, por lo que no requiere GPU.
- GPU recomendadas: no aplica; el autor reporta ejecución en Linux x86_64 sobre CPU (runner 5 de la Arena). No se mencionan GPU en la documentación.
- Compatibilidad con GPU de consumo: innecesaria, el modelo cabe y se ejecuta en CPU.
- Opciones de despliegue: ONNX Runtime (versión validada 1.24.4), integrado en el espacio `pollen-robotics/microduck-arena`; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este tipo de artefacto).
- Latencia y throughput: no disponibles. El autor indica que dos procesos separados produjeron los mismos resultados y la misma traza, pero no publica tiempos de ejecución.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / tarea | Rendimiento en Tug of War | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r542-8ec3729f` (este) | Política ONNX para Microduck Arena | Tug of War, 5 semillas de rating | Media 169,085329 cm | No disponible en la card; orígenes con licencias mixtas (alexhegit Apache-2.0, resto sin licencia) | Hugging Face, repositorio de 0,0 GB |
| `alinalabaz/microduck-tug-rating-v88` | Política ONNX para Microduck Arena | Tug of War | 169,19082 cm (Seed 1) y 168,93774 cm (Seed 3) según la card de este modelo | No disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v66` | Política ONNX para Microduck Arena | Tug of War | 169,13251 cm (Seed 2) | No disponible | Hugging Face |
| `DenRakEiw/microduck-git-pull-force-v17zm-169009` | Política ONNX para Microduck Arena | Tug of War | 169,46935 cm (Seed 4) | No disponible | Hugging Face |

La comparación de parámetros, arquitectura interna y contexto no es posible porque ninguno de los modelos comparados publica esos datos en la información disponible. La diferencia entre este modelo y sus orígenes es pequeña en términos absolutos (mejoras de entre 0,000006 cm y 0,085908 cm) pero consistente en las cinco semillas.

## Limitaciones y advertencias

- Uso exclusivamente en simulación: la model card advierte explícitamente que "no es un controlador para un robot real".
- Licencias no claras: el autor reconoce que los orígenes no declararon licencia, salvo alexhegit (Apache-2.0), y que no solicitó permiso antes de publicar la entrada. El propio modelo no declara licencia en la ficha. Esto supone un riesgo legal para uso comercial o redistribución.
- Mejoras marginales: algunas contribuciones del autor son de 0,000006 cm (Seed 3) y 0,000167 cm (Seed 5), lo que puede estar dentro del ruido de la simulación o de la precisión numérica; conviene no sobreinterpretar dichas mejoras.
- Dependencia de una versión concreta del entorno: los resultados reproducidos corresponden a numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4 en Linux x86_64; otras versiones o plataformas pueden alterar las distancias.
- Solo cubre la tarea de Tug of War y las cinco semillas de rating; las demás pruebas (copas) las juega una red distinta (`microduck-tug-cup8-a66-g66-centre`), por lo que no debe asumirse generalización a otros modos de la Arena.
- No se especifican sesgos, riesgo de alucinación ni limitaciones de idioma porque el modelo no es de lenguaje; estas categorías no son aplicables.
- No hay información sobre la arquitectura interna ni los parámetros, lo que dificulta auditar el comportamiento de la política más allá de la evaluación black-box en la Arena.
- La reproducibilidad está verificada solo en dos procesos del mismo entorno; no hay prueba de reproducibilidad bit a bit en hardware diferente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r542-8ec3729f
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base principal (cup8): https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Modelo base (rating v88): https://huggingface.co/alinalabaz/microduck-tug-rating-v88
- Modelo base (rating v66): https://huggingface.co/alinalabaz/microduck-tug-rating-v66
- Modelo base (git-pull-force-v17zm): https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zm-169009
- Modelo base (git-pull-force-v17zt): https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zt-169011
- Otros modelos base declarados: `alinalabaz/microduck-tug-rating-v7`, `v19`, `v20`, `v21`, `v22`, `alinalabaz/microduck-tug-cup8`, `rumezhak/microduck-tug-cup7-tug14-search-own`, `DenRakEiw/microduck-songkran-duck-tug14`, `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2`, `jrubiosainz/microduck-tug-cup7-rocm-acf0caaa`, `alexhegit/microduck-tug-rocm`
- No se han encontrado papers, blogs ni demos adicionales en la información proporcionada.
