# jrubiosainz/microduck-tug-r175-c9612b45

## Resumen

`microduck-tug-r175-c9612b45` es una política neuronal de control para robots simulados, publicada por el usuario `jrubiosainz` bajo la librería `microduck` y el pipeline `robotics`. Su propósito concreto es competir en el modo Tug of War del Microduck Arena, un entorno de simulación gestionado por Pollen Robotics. No es un modelo de lenguaje ni un controlador para hardware real: la propia model card lo declara explícitamente como "simulation only" y "not a controller for a real robot".

Se trata de un remix construido mediante merge de diecinueve políticas publicadas por otros usuarios (alinalabaz, DenRakEiw, rumezhak, alexhegit y el propio jrubiosainz) y sobre el que el autor aplica una búsqueda local propia que ajusta un número reducido de valores de acción al final de cada combate. El resultado se evalúa en cinco bouts semilla (seed 1 a seed 5) con una media de 169,009650 cm, donde la distancia recorrida mide el rendimiento. El repositorio ocupa 0,0 GB, no tiene descargas ni likes en el momento de la consulta y se distribuye en formato ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal para robótica simulada; arquitectura interna no disponible |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se describe como MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (modelo de control, no de lenguaje) |
| Licencia | No disponible en el repositorio; las fuentes heredadas no declaran licencia salvo alexhegit (Apache-2.0) |
| Formato de pesos | ONNX (inferencia con ONNX Runtime) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la red. Lo que sí documenta la model card es el procedimiento de construcción: la política es un merge de diecinueve repositorios base, con `base_model_relation: merge`, que incluyen series de alinalabaz (`tug-rating-v7` a `v50`, `tug-cup8`), DenRakEiw (`git-pull-force-*`, `songkran-duck-tug14`), rumezhak (`tug-cup7-tug14-search-own`), alexhegit (`tug-rocm`) y dos policy checkpoints propios del autor (`tug-cup7-rocm-2c9884b2` y `tug-cup7-rocm-acf0caaa`).

El autor aplica después una búsqueda local sobre los bouts de rating: cada bout semilla parte de la mejor puntuación publicada para esa semilla y se ajustan pequeños conjuntos de valores de acción (por ejemplo, 88 valores en seed 2, 56 en seed 4, 10 en seed 5). El cambio solo se conserva si, al replicar el bout con el código del Arena, la puntuación mejora. Las primeras 26 acciones de cada bout no se tocan. Para el resto de bouts (incluidos los de copa) se utiliza la red de `microduck-tug-cup8-a66-g66-centre`, un fine-tuning de alinalabaz sobre rumezhak, que a su vez parte de DenRakEiw. No se indica ningún detalle sobre datos de entrenamiento, número de tokens, composición del dataset ni uso de RLHF o DPO, que no resultan aplicables en este dominio.

## Capacidades

- Control policy para el modo Tug of War del Microduck Arena en simulación (MuJoCo).
- Reproducibilidad verificada: dos procesos independientes en Linux x86_64 (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) generaron las mismas cinco puntuaciones y la misma traza (véase `x86-replay-receipt.json`).
- Evaluación en cinco bouts semilla con métricas reproducibles: seed 1 = 169,07018 cm; seed 2 = 169,12692 cm; seed 3 = 168,82381 cm; seed 4 = 169,46933 cm; seed 5 = 168,55801 cm. Media: 169,009650 cm.
- Gestión de la variante "cup": los bouts de copa los juega la red de `microduck-tug-cup8-a66-g66-centre`, permitiendo cubrir dos categorías de competición con un solo repositorio.
- Verificación criptográfica del artefacto: SHA-256 de la política `c9612b451b81c03659756b5fe7e60420d53e3f3084c35c2375af71a8f3d544bd`.
- No se documentan capacidades de generación de texto, visión, audio, tool calling ni razonamiento multi-paso; no son capacidades esperables en este tipo de policy.

## Casos de uso

- Competición en el Microduck Arena: ser usado como policy de Tug of War en el Space oficial del Arena, donde sus bouts semilla compiten contra otras policies publicadas.
- Investigación en búsquedas locales sobre políticas neuronales: el método de ajuste de valores de acción al final de un bout con validación en el código del Arena sirve como caso de estudio reproducible de optimización post-hoc.
- Reproducción de experimentos: el repositorio incluye receipts de replay que permiten verificar las condiciones exactas de evaluación (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) en Linux x86_64.
- Benchmarking comparativo de merges de policies: el modelo es un punto de referencia para medir cuánto aporta un merge de diecinueve checkpoints frente a cada uno por separado en Tug of War.
- Validación de pipelines de ONNX Runtime en robótica simulada: ejecuta una policy ONNX con el pipeline `microduck` y sirve para comprobar integración de versiones de librerías (ONNX Runtime 1.24.4, MuJoCo 3.10.0).
- Docencia sobre trazabilidad de licencias: el `NOTICE` lista cada fuente con su revisión exacta y la model card discute licencias (Apache-2.0 de alexhegit frente a las fuentes sin licencia), lo que lo convierte en un ejemplo realista de reconstrucción de procedencia en modelos derivados.
- Evaluación de robustez por semilla: las cinco semillas documentadas permiten medir varianza de puntuación entre escenarios con un delta de aproximadamente 0,91 cm entre la mejor (seed 4, 169,46933 cm) y la peor (seed 5, 168,55801 cm).

## Benchmarks y rendimiento

| Bout | Distancia (cm) | Punto de partida | Mejora de la búsqueda del autor |
|---|---|---|---|
| Seed 1 | 169,07018 | `DenRakEiw/git-pull-force-v17zj-169009` (169,07018 cm) | +0,000006 cm |
| Seed 2 | 169,12692 | `DenRakEiw/git-pull-force-v17zj-169009` (169,12692 cm) | Sin cambio de puntuación; 88 valores de acción ajustados |
| Seed 3 | 168,82381 | `alinalabaz/tug-rating-v23` (168,82331 cm) | +0,000495 cm |
| Seed 4 | 169,46933 | `alinalabaz/tug-rating-v50` (169,46933 cm) | Sin cambio de puntuación; 56 valores de acción ajustados |
| Seed 5 | 168,55801 | `alinalabaz/tug-rating-v49` (168,55801 cm) | Sin cambio de puntuación; 10 valores de acción ajustados |
| Media | 169,009650 | — | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K ni equivalentes) en la información disponible; las métricas anteriores son específicas del entorno Tug of War.

## Requisitos de hardware

- VRAM estimada: no disponible (el repositorio ocupa 0,0 GB y no especifica número de parámetros).
- GPU recomendadas: no disponibles; el autor solo documenta evaluación en Linux x86_64 con ONNX Runtime 1.24.4, sin detallar aceleración hardware.
- Encaje en GPU de consumo: no disponible; por el tamaño declarado del repositorio, es probable que se ejecute en CPU, pero no hay confirmación explícita.
- Opciones de despliegue: pipeline `microduck` con ONNX Runtime 1.24.4 y MuJoCo 3.10.0; el Space del Microduck Arena ejecuta la policy en su propio runner. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento en Tug of War | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r175-c9612b45` | Policy ONNX merge | No disponible | No disponible | Media 169,009650 cm en 5 seeds | Fuentes: sin licencia salvo Apache-2.0 (alexhegit) | Hugging Face, 0 descargas |
| `DenRakEiw/microduck-git-pull-force-v17zj-169009` | Policy base | No disponible | No disponible | 169,07018 cm (seed 1) y 169,12692 cm (seed 2) según bouts citados | No declarada | Hugging Face |
| `alinalabaz/microduck-tug-rating-v50` | Policy base | No disponible | No disponible | 169,46933 cm (seed 4) | No declarada | Hugging Face |
| `alinalabaz/microduck-tug-rating-v49` | Policy base | No disponible | No disponible | 168,55801 cm (seed 5) | No declarada | Hugging Face |
| `jrubiosainz/microduck-tug-cup8-a66-g66-centre` | Policy base (usada en bouts de copa) | No disponible | No disponible | No disponible en la información proporcionada | No declarada | Hugging Face |

Comparativa adicional (parámetros, contexto y rendimiento) de modelos fuera de la familia Microduck: no disponible.

## Limitaciones y advertencias

- Solo simulación: la model card indica explícitamente "Simulation only" y "Not a controller for a real robot"; usarlo en hardware real no es un caso contemplado.
- Licencias: las fuentes heredadas (alinalabaz, DenRakEiw, rumezhak, GinDuck) no declaran licencia. El autor no las relicencia; solo alexhegit aporta texto Apache-2.0 incluido en el repositorio. El uso comercial y la redistribución pueden ser problemáticos hasta que se aclare la autoría.
- Procedencia: es un merge de diecinueve repositorios sin consentimiento explícito de los autores; el propio autor invita a abrir discusiones si hay objeciones.
- Mejora marginal: las aportaciones propias de la búsqueda son muy pequeñas (+0,000006 cm en seed 1, +0,000495 cm en seed 3) y en tres de las cinco semillas la puntuación no cambia, solo los valores de acción ajustados.
- Reproducibilidad dependiente de versión: los resultados se verificaron con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4 en Linux x86_64; otras versiones pueden alterar la ejecución.
- Instalaciones incompletas del repositorio: el repositorio ocupa 0,0 GB y no consta licencia; no se documentan parámetros, contexto, idiomas ni cuantizaciones, lo que dificulta su auditoría técnica.
- Riesgos de alucinación y sesgos de lenguaje: no aplican en el sentido habitual, al no ser un modelo generativo de texto; no obstante, no hay información disponible sobre sesgos en la política.
- Advertencia sobre uso en producción: no se ha validado fuera del entorno del Arena ni se ha publicado análisis de robustez más allá de las cinco semillas.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r175-c9612b45
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Repositorios base citados en la model card (en Hugging Face, bajo los autores `DenRakEiw`, `alinalabaz`, `rumezhak`, `alexhegit` y `jrubiosainz`): disponibles en sus perfiles de Hugging Face, con revisiones exactas listadas en `NOTICE`.
- Artefacto de verificación mencionado en la model card: `x86-replay-receipt.json` (incluido en el repositorio).
