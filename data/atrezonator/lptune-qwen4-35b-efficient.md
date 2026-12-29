# atrezonator/LPTune-Qwen4-35b-Efficient

## Resumen

LPTune-Qwen4-35b-Efficient es un adaptador publicado por atrezonator (con la marca LatentPort/LPTune) sobre el modelo base Qwen/Qwen4-35B-A3B. No modifica los pesos del modelo: en lugar de reentrenar, aplica un ajuste aprendido sobre la memoria recurrente (los 30 bloques Gated DeltaNet del modelo) justo antes de procesar el primer token de salida, de modo que el modelo genera el resto de la respuesta con sus pesos originales.

El objetivo es reducir el consumo de tokens de salida en tareas de agente de código, manteniendo la tasa de éxito. Segun la model card, en 100 evaluaciones emparejadas sobre 28 issues de GitHub distintos, el adaptador uso un 37,0 % menos de tokens de salida y un 42,1 % menos de tiempo que la ejecucion nativa, pasando 64 casos frente a 63 del modelo sin adaptar. En esfuerzo de razonamiento bajo, el ahorro de tokens de salida llego al 63,8 %.

Es relevante para desarrolladores que ejecutan agentes de codigo en local o con coste por token, porque actua a nivel de runtime (llama.cpp, vLLM, Basalt) sin requerir un modelo reempaquetado ni una cuantizacion especifica. El adaptador es compatible con los modos de esfuerzo de razonamiento Off, Low, High y XHigh del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador sobre un modelo base hibrido con memoria recurrente: 30 capas Gated DeltaNet (attention lineal y estado recurrente), segun la descripcion de la model card |
| Parametros totales | No disponible. El ID y el modelo base indican Qwen4-35B-A3B (35B totales, 3B activos por nombre), pero no se confirma en la informacion proporcionada |
| Parametros activos | No disponible (no confirmado en la model card; el nombre del base sugiere 3B activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador funciona independientemente del formato de pesos; los ejemplos citan Q4_K_M en llama.cpp) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria `latentport`); compatible con backends GGUF, vLLM y Basalt |

## Arquitectura y entrenamiento

El adaptador opera sobre la memoria recurrente del modelo base. El flujo descrito es: Qwen4 lee el prompt y muestrea el primer token de salida de forma normal; justo antes de procesar ese primer token, LPTune realizan una unica actualizacion aprendida sobre la memoria recurrente en las 30 capas Gated DeltaNet. A partir de ahi, Qwen4 genera el resto de la respuesta con sus pesos originales y sin mas llamadas al adaptador. El ajuste no toca la cache KV de atencion ni el historial de convolucion.

La model card indica que la funcion de edicion tardo una mediana de 0,255 ms en una NVIDIA L40S, medida sobre 423 llamadas registradas en los dos paneles de evaluacion de codigo mas grandes, excluyendo el procesamiento del prompt y la generacion. El repositorio ocupa 0,1 GB, coherente con un adaptador y no con un modelo completo.

No se especifican datos de entrenamiento (numero de tokens, composicion del dataset, RLHF/DPO) en la informacion disponible. Tampoco se describe el procedimiento de ajuste del adaptador ni la funcion objetivo.

## Capacidades

- Generacion de codigo y resolucion de tareas de agente de codigo (la model card lo etiqueta como `code-generation` y `coding-agent`).
- Razonamiento con niveles de esfuerzo controlables: Off, Low, High y XHigh, heredados de Qwen4-35B-A3B.
- Soporte de tool calling, citado en la model card y en las etiquetas del repositorio.
- Reduccion de tokens de salida y de tiempo de ejecucion manteniendo la tasa de exito (37,0 % menos tokens y 42,1 % menos tiempo en 100 evaluaciones emparejadas).
- Compatibilidad con multiples backends de inferencia: llama.cpp, vLLM y Basalt, y con cualquier cuantizacion que cargue un modelo Qwen4-35B con la arquitectura recurrente.
- Cache de prompt activada por defecto en llama.cpp, vLLM y Basalt con LPTune 1.3.0, reutilizando prefijos exactos de tokens entre turnos.
- Ajuste de intensidad mediante `--lptune-strength` (valor por defecto 1.0; 0 deja el estado sin cambios; 0.5 actua a media intensidad).
- No se documentan capacidades de vision, audio ni multilingues especificas en la informacion disponible.

## Casos de uso

- Agentes de codigo en tareas de resolucion de issues: el adaptador reduce los tokens de salida generados por el agente en tareas con pruebas automatizadas, lo que se traduce en menor coste por token y menos tiempo de espera por iteracion. Es idoneo porque la evaluacion del autor se realizo con este escenario exacto (28 issues de GitHub, 100 evaluaciones emparejadas).
- Integracion en flujos CI/CD con presupuesto de tokens: al no modificar los pesos y funcionar con llama.cpp o vLLM, se puede activar o desactivar por configuracion del servidor sin reempaquetar el modelo base.
- Iteracion rapida de agentes con esfuerzo de razonamiento bajo: en modo Low, la model card reporta un 63,8 % menos de tokens de salida, lo que resulta util en tareas sencillas donde el coste de razonamiento extendido no aporta.
- Servidores de inferencia locales con cache de prompt: la activacion por defecto del cache de prompt en llama.cpp, vLLM y Basalt permite reutilizar prefijos de conversacion entre turnos, reduciendo el coste de prefill en conversaciones multi-turno con historial largo.
- Herramientas de asistencia de codigo conectadas a clientes compatibles con OpenAI: el servidor expone `http://127.0.0.1:8000/v1` con el nombre de modelo `qwen4`, de modo que clientes existentes se conectan sin cambios de protocolo.
- Integracion con OpenCode: el arranque `lptune serve qwen4 --opencode` habilita un flujo de agente de codigo sobre el modelo adaptado.
- Evaluacion comparativa de eficiencia en investigacion: el CSV de evaluacion publicado permite reproducir la comparacion entre ejecucion nativa y con adaptador por nivel de esfuerzo.

## Benchmarks y rendimiento

La model card publica resultados de tareas de agentes de codigo (issues de GitHub con pruebas automatizadas), no benchmarks estandar como MMLU, HumanEval o GSM8K. Los datos disponibles son:

| Thinking | Modelo | Aprobados | Exito | Tokens totales | Tokens/exito | Llamadas a herramientas | Tiempo total | Ahorro de tokens |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Off | Native | 8/16 | 50,0 % | 57.857 | 7.232 | 132 | 37m 40s | — |
| Off | LPTune | 9/16 | 56,3 % | 38.139 | 4.238 | 119 | 11m 10s | 34,1 % |
| Low | Native | 18/28 | 64,3 % | 152.239 | 8.458 | 106 | 28m 17s | — |
| Low | LPTune | 18/28 | 64,3 % | 55.144 | 3.064 | 76 | 11m 07s | 63,8 % |
| High | Native | 19/28 | 67,9 % | 315.187 | 16.589 | 99 | 53m 46s | — |
| High | LPTune | 18/28 | 64,3 % | 192.248 | 10.680 | 97 | 33m 56s | 39,0 % |
| XHigh | Native | 18/28 | 64,3 % | 712.185 | 39.566 | 149 | 2h 03m 11s | — |
| XHigh | LPTune | 19/28 | 67,9 % | 493.489 | 25.973 | 130 | 1h 24m 32s | 30,7 % |
| Todos | Native | 63/100 | 63,0 % | 1.237.468 | 19.642 | 486 | 4h 02m 53s | — |
| Todos | LPTune | 64/100 | 64,0 % | 779.020 | 12.172 | 422 | 2h 20m 45s | 37,0 % |

Condiciones declaradas: Qwen4-35B-A3B en cuantizacion Q4_K_M con llama.cpp sobre NVIDIA L40S, strength 1.0, un intento por issue y nivel de esfuerzo, con los tokens incluyendo razonamiento y llamadas a herramientas de todos los intentos (incluidos los fallidos). El tiempo incluye el procesamiento del prompt y la generacion.

## Requisitos de hardware

- VRAM: no disponible de forma especifica para el adaptador. La model card remite a la guia de instalacion para los requisitos de hardware; las evaluaciones se hicieron en una NVIDIA L40S con Qwen4-35B-A3B en Q4_K_M.
- GPU: la model card cita una NVIDIA L40S para la evaluacion y una NVIDIA SM120 para Basalt (una sola GPU). No se especifican otras GPU recomendadas.
- Adaptador en si: ocupa 0,1 GB de repositorio y anade una edicion de memoria recurrente con mediana de 0,255 ms en L40S, por lo que la carga de VRAM recae en el modelo base, no en el adaptador.
- Despliegue: llama.cpp (con GGUF propio), vLLM, Basalt y OpenCode. El arranque es `pip install -U lptune` seguido de `lptune serve qwen4` (o `lptune serve vllm`, `lptune serve basalt`).
- Requisitos de software: Python 3.11+ y una GPU NVIDIA con espacio para el modelo, el contexto y el espacio de trabajo.
- Latencia y throughput: no hay cifras de throughput. Si hay un dato de latencia parcial del adaptador (0,255 ms de mediana por edicion) y tiempos totales de evaluacion reducidos un 42,1 %.
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento en tareas de agente de codigo | Disponibilidad |
|---|---|---|---|---|---|
| LPTune-Qwen4-35b-Efficient (adaptador) | No disponible explicitamente; base Qwen4-35B-A3B | No disponible | Apache 2.0 | 64/100 con 779.020 tokens y 2h 20m 45s | Hugging Face y runtime LPTune |
| Qwen4-35B-A3B (nativo, sin adaptador) | 35B totales / 3B activos por el nombre del base (no confirmado en la ficha) | No disponible | No disponible en esta busqueda | 63/100 con 1.237.468 tokens y 4h 02m 53s | Hugging Face |
| Otros adaptadores o metodos de eficiencia de tokens para agentes de codigo | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparacion directa relevante es la del apartado de benchmarks frente a la misma ejecucion sin adaptador. No se han encontrado en la informacion proporcionada otros modelos comparables en la misma categoria.

## Limitaciones y advertencias

- El adaptador actua sobre la memoria recurrente de 30 capas Gated DeltaNet; la model card lo limita a modelos Qwen4-35B con esa arquitectura recurrente, por lo que no es aplicable a arquitecturas sin ese estado.
- La funcionalidad de cache de prompt depende de prefijos de tokens exactos; un prefijo modificado, un prompt corto o un checkpoint expulsado pueden obligar a un prefill completo.
- En modo High, el numero de casos aprobados baja de 19/28 (nativo) a 18/28 (LPTune), segun la propia tabla del autor: el ahorro de tokens puede acompasarse de una ligera perdida de exito en algunos niveles de esfuerzo.
- Los resultados publicados provienen de una unica configuracion de evaluacion (Q4_K_M, llama.cpp, L40S, un intento por caso, 28 issues distintos) y no de un conjunto estandar de benchmarks como HumanEval o MMLU, lo que limita la comparacion con otros modelos.
- No constan resultados de MMLU, HumanEval, GSM8K ni benchmarks multilingues para este adaptador.
- Riesgo de sesgos y alucinaciones: no disponible en la informacion proporcionada; al no modificar los pesos, el comportamiento en estos aspectos hereda el del modelo base.
- Idiomas: no disponibles; no se documenta soporte multilingue especifico del adaptador.
- Licencia: Apache 2.0 para el adaptador; el uso comercial del modelo base depende de la licencia de Qwen/Qwen4-35B-A3B, no disponible en esta ficha.
- Requiere Python 3.11+ y una GPU NVIDIA; no se documenta soporte para CPU ni para otras aceleradoras.

## Enlaces

- Hugging Face: https://huggingface.co/atrezonator/LPTune-Qwen4-35b-Efficient
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pagina del proyecto LPTune: https://latentport.com/lptune
- Sitio de LatentPort: https://latentport.com
- Repositorio y runtime (release lptune-v1.3.0): https://github.com/LatentPort/latentport/releases/tag/lptune-v1.3.0
- Guia de instalacion: https://github.com/LatentPort/latentport/blob/lptune-v1.3.0/docs/lptune/README.md
- Guia de instalacion (rama principal): https://github.com/LatentPort/latentport/blob/main/docs/lptune/README.md
- Datos de evaluacion (CSV): https://huggingface.co/latentport/LPTune-Qwen4-35b-Efficient/blob/main/evaluation.csv
- Integracion con Basalt: https://github.com/LatentPort/latentport/tree/lptune-v1.3.0/integrations/basalt
- Contacto del autor: simon@latentport.com
