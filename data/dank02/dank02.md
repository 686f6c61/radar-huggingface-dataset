# dank02/dank02

## Resumen

El repositorio `dank02/dank02` no contiene un modelo de lenguaje en sentido estricto. Se trata de la pagina de organizacion o perfil del colectivo Dank AI (Chicago, IL), un grupo que publica recetas de inferencia local de modelos open-weight sobre hardware propio, en concreto NVIDIA DGX Spark. La model card funciona como escaparate de sus publicaciones y metodologia, no como ficha tecnica de un modelo con pesos descargables.

Segun la informacion disponible, Dank AI se centra en la cuantizacion de modelos de gran tamano para ejecutarlos en una sola maquina sin cluster. Entre sus trabajos citados figuran una conversion de GLM-5.3-Flash (321.3B parametros) a EXL3 de 2.66 bits por peso, con contexto completo de 262.144 tokens y 104 GB de pesos en 121 GB de memoria unificada, y una receta para Qwen4-35B-A3B (56.8B totales / 3B activos) en NVFP4 con DFLASH2 y contexto de 65k.

El interes de este repositorio es metodologico y de ingenieria: publican comandos exactos, JSON en bruto de las mediciones y metricas de rendimiento (tok/s de decodificacion y prefill) sobre hardware concreto. No hay pesos, arquitectura propia ni licencia declarada en este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de organizacion, no de modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible para este repositorio; en sus trabajos publicados: EXL3 (2.66 bpw) y NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

No se describe ninguna arquitectura de modelo propia en este repositorio. La model card documenta la actividad de Dank AI como laboratorio de cuantizacion e inferencia local: conversiones de pesos desde fuentes FP8 a formatos de baja precision (EXL3 a 2.66 bits por peso, NVFP4) y su validacion sobre una unica NVIDIA DGX Spark con memoria unificada de 121 GB.

No se aportan datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF o DPO, porque el repositorio no aloja un modelo entrenado. La innovacion tecnica que si se menciona es la metodologia de conversion (24,4 horas de conversion de GLM-5.3-Flash desde FP8 en una sola maquina) y la publicacion de JSON en bruto con las mediciones para verificacion publica.

## Capacidades

- Publicacion de recetas de inferencia local reproducibles sobre DGX Spark.
- Conversiones de cuantizacion a EXL3 (2.66 bpw) y NVFP4.
- Medicion y publicacion de metricas de rendimiento: tok/s de decodificacion, tok/s de prefill y comportamiento bajo concurrencia.
- Documentacion de comandos exactos y hardware nombrado para cada medicion.
- No se declaran capacidades de generacion de texto, codigo, vision, tool calling ni agentes para este repositorio.

## Casos de uso

- Evaluacion de viabilidad de inferencia local de modelos de 300B+ parametros en una sola maquina: las recetas de GLM-5.3-Flash permiten estimar si 121 GB de memoria unificada bastan para un caso concreto.
- Planificacion de capacidad en hardware DGX Spark: los datos de 19 tok/s de decodificacion y 723 tok/s de prefill a 261k de contexto sirven para dimensionar despliegues.
- Seleccion de formato de cuantizacion: comparar EXL3 a 2.66 bpw frente a NVFP4 con las cifras publicadas ayuda a elegir compromiso entre precision y velocidad.
- Reproduccion de benchmarks de inferencia: el JSON en bruto en el repositorio de GitHub permite auditar y replicar las mediciones.
- Despliegue de modelos MoE de gran tamano en entornos sin cluster: la receta de Qwen4-35B-A3B con 56.5 tok/s a concurrencia 1 y 208.7 tok/s a concurrencia 8 es una referencia directa.
- Formacion de equipos de infraestructura: la metodologia de documentar hardware, comandos y resultados en abierto sirve como plantilla para validaciones internas.

## Benchmarks y rendimiento

Datos de rendimiento publicados en la model card para los trabajos de Dank AI (no del repositorio en si):

| Trabajo | Parametros | Contexto | Decodificacion | Prefill | Hardware |
|---|---|---|---|---|---|
| GLM-5.3-Flash EXL3 2.66 bpw | 321.3B | 262.144 tokens | 19 tok/s | 723 tok/s a 261k | 1x DGX Spark (121 GB memoria unificada) |
| Qwen4-35B-A3B NVFP4 + DFLASH2 | 56.8B totales / 3B activos | 65k | 56.5 tok/s (conc. 1); 208.7 tok/s (conc. 8) | no disponible | 1x DGX Spark |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- GLM-5.3-Flash EXL3 2.66 bpw: 104 GB de pesos en 121 GB de memoria unificada; validado en una NVIDIA DGX Spark.
- Qwen4-35B-A3B NVFP4: validado en una DGX Spark; no se detalla el consumo exacto de memoria.
- No hay informacion sobre ejecucion en GPU de consumo (RTX 4090, etc.) para estos trabajos.
- Opciones de despliegue: no se especifican en la model card; las recetas y comandos estan en el repositorio de GitHub spark-quant-lab.
- Latencia y throughput: ver tabla de benchmarks (19 tok/s de decodificacion para GLM-5.3-Flash; 56.5 tok/s a concurrencia 1 y 208.7 tok/s a concurrencia 8 para Qwen4-35B-A3B).

## Comparativa con modelos similares

No disponible. El repositorio no aloja un modelo propio y la informacion proporcionada no incluye comparaciones con otros modelos o repositorios de cuantizacion.

## Limitaciones y advertencias

- El repositorio `dank02/dank02` no contiene pesos ni un modelo ejecutable; es una pagina de organizacion.
- No se declara licencia, lo que impide determinar condiciones de uso comercial de los materiales publicados.
- Las cifras de rendimiento corresponden a hardware especifico (DGX Spark) y no son extrapolables a otras configuraciones sin validacion.
- Las conversiones a 2.66 bpw implican perdida de precision respecto al modelo original en FP8; no se publican evaluaciones de degradacion de calidad.
- No hay informacion sobre sesgos, alucinacion o limitaciones linguisticas porque no se describe un modelo de lenguaje propio.
- Los modelos referenciados (GLM-5.3-Flash, Qwen4-35B-A3B) tienen sus propias licencias y condiciones, que deben consultarse en sus repositorios originales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dank02/dank02
- GLM-5.3-Flash EXL3 2.66 bpw: https://huggingface.co/dank02/GLM-5.3-Flash-EXL3-2.66bpw
- Recetas y JSON en bruto: https://github.com/dank0296/spark-quant-lab
- X: https://x.com/dank0296
