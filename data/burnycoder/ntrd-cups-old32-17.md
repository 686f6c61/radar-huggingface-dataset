# BurnyCoder/ntrd-cups-old32-17

## Resumen

ntrd-cups-old32-17 es un checkpoint experimental publicado por el usuario BurnyCoder en Hugging Face. No es un modelo de lenguaje completo, sino un conjunto de adaptadores (filas de tokens aprendidas de forma selectiva y adaptadores de atencion de rango ocho) aplicados sobre el modelo de difusion enmascarada dllm-hub/Qwen3-0.6B-diffusion-mdlm-v0.1, que a su vez deriva de la familia Qwen3 de 0,6 mil millones de parametros. El autor lo enmarca en un estudio sobre razonamiento con tokens novedosos en modelos de difusion para lenguaje, y el artefacto esta pensado para cargarse con un loader propio incluido en su repositorio de investigacion fijado a un commit concreto.

El modelo se evalua exclusivamente en una tarea sintetica de seguimiento de estado tipo "cups" (intercambios de bolas de colores entre cuatro vasos), con particiones de validacion y test de 128 y 4096 problemas respectivamente. Los resultados publicados muestran un rendimiento indistinguible del azar (25,00 % en test-cups, frente a un 24,95 % de la linea base aleatoria y un 25,00 % del modelo donante), con intervalos de confianza que en la mayoria de particiones son exactamente cero, lo que sugiere una ausencia total de senal aprendida en esta tarea.

Por tanto, se trata de un artefacto de investigacion reproducible mas que de un modelo utilizable en produccion: su relevancia es metodologica (documenta un experimento preregistrado con predicciones en bruto publicadas) y no practica. El repositorio ocupa 0,0 GB segun los metadatos, lo que es coherente con un conjunto de adaptadores de bajo rango y no con pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores sobre transformer de difusion enmascarada (base: Qwen3-0.6B-diffusion-mdlm-v0.1); filas de tokens selectivas y adaptadores de atencion de rango 8 |
| Parametros totales | 0,6 mil millones en el modelo base; tamano del adaptador no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (el autor indica un loader de "row-overlay" propio; el repo ocupa 0,0 GB) |

## Arquitectura y entrenamiento

El checkpoint se construye sobre un modelo de difusion enmascarada para lenguaje (masked diffusion language model) derivado de Qwen3-0.6B. En lugar de reentrenar el modelo completo, el autor aplica dos mecanismos: filas de embedding de tokens aprendidas de forma selectiva ("selective learned token rows") y adaptadores de atencion de rango ocho. El artefacto se carga mediante un loader de superposicion de filas especifico del estudio, incluido en el repositorio novel-tokens-reasoning-diffusion-llm fijado al commit 9889d19.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset, el numero de tokens vistos ni si se emplearon tecnicas de RLHF o DPO; la etiqueta "reinforcement-learning" del pipeline en Hugging Face no viene acompanada de detalle metodologico en la model card. El autor menciona un analisis preregistrado y una "decision de fallback registrada" informada por las filas de validacion, lo que apunta a un diseno experimental con criterios fijados de antemano, pero los detalles del procedimiento de entrenamiento no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto: no verificada en la informacion disponible; el checkpoint se evalua unicamente en una tarea de respuesta multiple de cuatro opciones.
- Razonamiento de estado: la tarea objetivo es el seguimiento de intercambios secuenciales entre cuatro contenedores (tipo "cups"), una prueba de razonamiento simbolico multi-paso.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad general; el unico multi-paso evaluado es la secuencia de swaps de la tarea cups.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- El modelo base es un modelo de difusion, por lo que la generacion no es autoregresiva token a token, sino por desenmascaramiento iterativo; no se documentan en la model card las implicaciones practicas de esto.

## Casos de uso

- Reproduccion de experimentos de investigacion: cargar el checkpoint con el loader del repositorio fijado al commit 9889d19 y ejecutar el comando `uv run novel-tokens solve` para replicar las predicciones publicadas en las particiones valid-00000 a valid-01024 y test-cups.
- Auditoria metodologica: comparar las predicciones en bruto del directorio results/cups-old32-17 con el analisis preregistrado de la rama preregistration-v1 para verificar el cumplimiento del protocolo experimental.
- Estudio de adaptadores de bajo rango en modelos de difusion: analizar como afectan las filas de tokens selectivas y los adaptadores de rango ocho al comportamiento de un modelo de difusion enmascarada de 0,6 mil millones de parametros.
- Docencia sobre evaluacion estadistica: usar la tabla de resultados (con intervalos de confianza de 0,00 a 0,00 pp en varias particiones) como ejemplo de resultado nulo y de la importancia de las lineas base aleatorias y de donante.
- Prueba de infraestructura de carga: validar pipelines internos de carga de adaptadores no convencionales (row-overlay) antes de integrar artefactos similares en un entorno de investigacion.
- Referencia negativa en comparativas: emplear el checkpoint como control de "sin senal" al evaluar variantes futuras del mismo estudio sobre la tarea cups.

## Benchmarks y rendimiento

| Run | Evaluacion | Problemas | Propio % | Donante % | Aleatorio % | Directo % | Diferencia pp | IC 95 % pp |
|---|---|---:|---:|---:|---:|---:|---:|---|
| cups-old32-17 | test-cups | 4096 | 25,00 | 25,00 | 24,95 | 25,00 | 0,00 | 0,00 a 0,00 |
| cups-old32-17 | valid-00000 | 128 | 25,78 | 27,34 | — | — | -1,56 | -7,81 a 5,47 |
| cups-old32-17 | valid-00512 | 128 | 25,00 | 25,00 | — | — | 0,00 | 0,00 a 0,00 |
| cups-old32-17 | valid-00768 | 128 | 25,00 | 25,00 | — | — | 0,00 | 0,00 a 0,00 |
| cups-old32-17 | valid-01024 | 128 | 25,00 | 25,00 | — | — | 0,00 | 0,00 a 0,00 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos son los de la tarea cups descritos arriba, donde el rendimiento coincide con el azar (25 % en una tarea de cuatro opciones).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El modelo base tiene 0,6 mil millones de parametros, lo que en fp16 requeriria aproximadamente 1,2 GB solo para pesos, pero el adaptador usa un loader propio no estandar y no se documentan requisitos.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del modelo base, pero no confirmado por el autor.
- Opciones de despliegue: no se soportan vLLM, llama.cpp, Ollama ni TGI de forma documentada; el unico metodo indicado es el comando `uv run novel-tokens solve` del repositorio de investigacion fijado al commit 9889d19.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en cups | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ntrd-cups-old32-17 | 0,6 mil millones (base) + adaptador | no disponible | 25,00 % en test-cups (nivel azar) | Apache 2.0 | Hugging Face, carga solo con loader propio |
| dllm-hub/Qwen3-0.6B-diffusion-mdlm-v0.1 (donante) | 0,6 mil millones | no disponible | 25,00 % en test-cups | no disponible en esta ficha | Hugging Face |
| Qwen3-0.6B (base autoregresiva) | 0,6 mil millones | no disponible en esta ficha | no evaluado en cups | Apache 2.0 (familia Qwen3) | Hugging Face |

La comparativa se limita al modelo donante y al Qwen3-0.6B original porque no se dispone de datos de otros adaptadores del mismo estudio ni de modelos de difusion de tamano comparable evaluados en la tarea cups.

## Limitaciones y advertencias

- Rendimiento al nivel del azar: 25,00 % en test-cups con 4096 problemas e intervalos de confianza de 0,00 pp en varias particiones; no hay evidencia de que el adaptador aporte capacidad alguna en la tarea evaluada.
- Resultado nulo en validacion: en valid-00000 el modelo propio obtiene 25,78 % frente al 27,34 % del donante (-1,56 pp, IC -7,81 a 5,47), es decir, sin mejora demostrable.
- Loader no estandar: requiere el codigo de investigacion fijado a un commit concreto; no es compatible con ecosistemas de inferencia habituales (vLLM, llama.cpp, TGI, Ollama).
- Ambito muy restringido: la unica evaluacion es una tarea sintetica de cuatro opciones; no hay evidencia de capacidades generales de lenguaje, codigo, matematicas o vision.
- Idiomas no documentados: no se puede asumir soporte multilingue ni siquiera monolingue mas alla de lo que haga el modelo base.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial del artefacto, pero al derivar de Qwen3-0.6B conviene verificar las condiciones del modelo base y del modelo de difusion intermedio antes de un uso productivo.
- Repositorio de 0,0 GB: sugiere que el artefacto es un adaptador pequeno; no debe tratarse como un modelo desplegable autonomo.
- Fechas de creacion y actualizacion (2026-12-01) y cero descargas: senales de un artefacto reciente y sin validacion externa por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BurnyCoder/ntrd-cups-old32-17
- Codigo de investigacion (commit fijado): https://github.com/BurnyCoder/novel-tokens-reasoning-diffusion-llm/tree/9889d19c89b75a76a5388f359d56a3913f2e3923
- Registro del experimento (predicciones en bruto): https://github.com/BurnyCoder/novel-tokens-reasoning-diffusion-llm/tree/main/results/cups-old32-17
- Analisis preregistrado: https://github.com/BurnyCoder/novel-tokens-reasoning-diffusion-llm/tree/preregistration-v1/reports
- Modelo base: https://huggingface.co/dllm-hub/Qwen3-0.6B-diffusion-mdlm-v0.1
