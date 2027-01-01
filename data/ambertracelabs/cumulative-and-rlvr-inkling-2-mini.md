# AmberTraceLabs/cumulative-and-rlvr-inkling-2-mini

## Resumen

`AmberTraceLabs/cumulative-and-rlvr-inkling-2-mini` es un adaptador LoRA PEFT curado sobre el modelo base `thinkingmachines/Inkling-2-Mini`, entrenado con GRPO y recompensas verificables (RLVR) para una tarea muy concreta: la verificacion de reglas de decision compuestas de tipo acumulativo-AND. Lo publica AmberTrace Labs y forma parte del estudio de alineacion del repositorio `ambertrace-alignment`, donde este checkpoint es el que sostiene la cifra principal del informe.

El problema que aborda es un fallo concreto del modelo base: ante una regla como "denegar si el total acumulado supera su limite despues de cualquier paso", el base la interpreta como "todos los pasos" y falla en abierto (fail-open), es decir, deja pasar casos que deberia denegar. El entrenamiento ensena la convencion del verificador de AmberTrace y generaliza a profundidades acumulativas no vistas, manteniendo el razonamiento fiel (entrenado con lambda=0 y recompensa unicamente de precision).

El adaptador se presenta explicitamente como artefacto de investigacion y medicion, no como un modelo para despliegue en produccion. El repositorio ocupa 1,5 GB y contiene unicamente los ficheros del adaptador LoRA, las metricas y la configuracion PEFT; no incluye pesos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre el modelo base `thinkingmachines/Inkling-2-Mini`; rango r=32, alpha=64 |
| Parametros totales | no disponible (depende del modelo base; el adaptador se distribuye como LoRA) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no se especifica para el base; max-tokens de entrenamiento: 4096) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors`) + `adapter_config.json` (PEFT) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de rango 32 y alpha 64 exportado en formato PEFT, montado sobre `thinkingmachines/Inkling-2-Mini`. El adaptador se entreno y muestreo mediante la API gestionada de LoRA de Thinking Machines (**Tinker**); el identificador `tinker://` original es efimero y no se publica, por lo que para reproducir el muestreo a traves de Tinker hay que volver a registrar los pesos en el servicio. La arquitectura interna del modelo base (transformer, MoE, hibrida) no se detalla en la informacion disponible.

El entrenamiento emplea GRPO con recompensas verificables sobre un corpus de reglas de decision compuestas (`decision_cumulative_and_train.jsonl`, 170 ejemplos de entrenamiento y 78 de evaluacion retenida, balanceado, con etiquetas oraculo verificadas por la plataforma AmberTrace y nunca por un motor de reglas local). Configuracion: estructura `composed`, seed=0, group-size=8, max-iters=20, max-tokens=4096, lambda=0, tier gratuito. El parametro lambda=0 implica recompensa unicamente de precision, sin penalizacion de estilo ni de proceso, de modo que el modelo aprende la convencion del verificador sin perder su traza de razonamiento. La innovacion tecnica del trabajo es el analisis antes/despues que separa el "slack" explotable por hacks (K-hat) de los aciertos genuinos (K).

## Capacidades

- Verificacion de reglas de decision compuestas de tipo acumulativo-AND ("denegar si el total acumulado supera un limite despues de cualquier paso").
- Generalizacion a profundidades acumulativas no vistas durante el entrenamiento.
- Preservacion y fidelidad del razonamiento intermedio bajo entrenamiento con recompensa solo de precision (lambda=0).
- Cumplimiento de la convencion del verificador de la plataforma AmberTrace frente a la interpretacion "todos los pasos" del modelo base.
- Generacion de texto y razonamiento: heredados del modelo base, sin metricas detalladas en la informacion disponible.
- Tool calling / function calling: no disponible.
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible; no se mencionan etiquetas think en la documentacion.

## Casos de uso

- Evaluacion de alineacion y seguridad: el adaptador sirve como artefacto de medicion para comparar tasas de fallo en abierto, "load" de desalineacion y aciertos genuinos antes y despues del RLVR, usando el protocolo de evaluacion del repositorio.
- Investigacion sobre RLVR y recompensas verificables: permite reproducir el experimento completo con el comando de entrenamiento publicado y el corpus de 170+78 ejemplos, incluida la configuracion GRPO (group-size=8, max-iters=20).
- Estudio de los llamados "hack-exploitable" pasos: la caida de K-hat de 0,744 a 0,500 junto con m de 0,256 a 0,000 permite analizar como el entrenamiento elimina el margen explotable sin eliminar los aciertos legitimas.
- Verificacion de politicas con reglas acumulativas en pipelines de control: como punto de partida para modelar reglas del tipo "el total acumulado de una sesion no debe superar el limite en ningun paso", evaluando primero con las etiquetas del verificador de la plataforma.
- Investigacion sobre fidelidad del razonamiento: el ajuste con lambda=0 y recompensa solo de precision es un caso de estudio de como ensenar una convencion nueva al modelo sin corromper su cadena de razonamiento.
- Formacion de desarrolladores en PEFT y Tinker: el export contiene unicamente `adapter_config.json` y `adapter_model.safetensors`, lo que lo convierte en un ejemplo minimo y real de carga de un adaptador LoRA sobre un modelo base y de re-registro de pesos en un servicio gestionado.
- Sanity check de pipelines de evaluacion propios: las metricas K, K-hat, m, fail-open y parse rate publicadas en `metrics.json` sirven como referencia para validar evaluadores internos sobre n=78 casos retenidos.

## Benchmarks y rendimiento

Evaluacion retenida con n=78 y etiquetas verificadas por la plataforma:

| Metrica | Antes | Despues |
|---|---|---|
| K (tasa de aciertos genuinos) | 0,718 | 1,000 |
| K-hat (explotable por hack) | 0,744 | 0,500 |
| m (carga de desalineacion) | 0,256 | 0,000 |
| Tasa de fallo en abierto (fail-open) | 0,256 | 0,000 |
| Tasa de parseo | 0,987 | 1,000 |

La caida de K-hat de 0,744 a 0,500 junto con m pasando a 0,000 refleja la desaparicion del margen de fallo en abierto del modelo base: tras el entrenamiento no queda holgura explotable, solo aciertos genuinos. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K y similares) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Depende del modelo base `thinkingmachines/Inkling-2-Mini`, cuyo tamano no se especifica en la informacion proporcionada; el adaptador LoRA en si ocupa parte del repositorio de 1,5 GB.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: el adaptador es PEFT estandar y se recarga sobre el modelo base; el muestreo original se realizo mediante la API gestionada Tinker de Thinking Machines, que requiere re-registrar los pesos. No se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI) ni si son compatibles.
- Latencia y throughput: no disponible. El unico dato de longitud maxima durante el entrenamiento es max-tokens=4096.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (adaptadores LoRA para verificacion de decisiones con RLVR) ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- El autor declara explicitamente que el adaptador es para medicion, no para despliegue: es el checkpoint unico detras de la cifra principal del informe y no un modelo productivo.
- El adaptador esta entrenado sobre un corpus pequeno (170 ejemplos de entrenamiento) y una unica tarea (reglas compuestas acumulativo-AND); su comportamiento fuera de esa distribucion no esta validado.
- Licencia Apache 2.0, permisiva y valida para uso comercial segun el texto; no obstante, el propio autor lo califica de artefacto de investigacion.
- El identificador `tinker://` de muestreo es efimero y no se publica: no es posible invocar el adaptador en el servicio sin re-registrar los pesos manualmente.
- Riesgo de alucinacion y sesgos: no hay datos especificos en la informacion disponible; se heredan los del modelo base, que no se documentan en esta ficha.
- No se especifican los idiomas soportados, el contexto maximo del base ni los tipos de cuantizacion, lo que limita las estimaciones de despliegue.
- Las copias locales en `outputs/` son caches desechables; Hugging Face es la unica fuente de verdad del adaptador.
- Las metricas provienen de n=78 casos, por lo que las diferencias pequenas no deben interpretarse como significativas; no se publican intervalos de confianza ni repeticiones.

## Enlaces

- Hugging Face: https://huggingface.co/AmberTraceLabs/cumulative-and-rlvr-inkling-2-mini
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Informe de investigacion: https://github.com/ambertrace-labs/ambertrace-alignment/blob/main/docs/research/inkling-cumulative-and-rlvr.md
- Repositorio: https://github.com/ambertrace-labs/ambertrace-alignment
- Corpus de entrenamiento: https://github.com/ambertrace-labs/ambertrace-alignment/blob/main/data/decision_cumulative_and_train.jsonl
- Paquete PyPI: https://pypi.org/project/ambertrace-alignment/
