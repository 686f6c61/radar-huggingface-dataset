# fakehec/deepseek-v4.1-flash-4x-dgx-spark-ring

## Resumen

`fakehec/deepseek-v4.1-flash-4x-dgx-spark-ring` es un repositorio de Hugging Face que **no contiene pesos ni codigo**, sino la documentacion y los resultados de benchmarks de servicio de `deepseek-ai/DeepSeek-V4.1-Flash-1214` desplegado sobre un anillo sin conmutador de cuatro cajas NVIDIA DGX Spark (SoC GB10), conectadas mediante cuatro cables de 200 Gbps (puerto f0 de cada nodo al f1 del siguiente). Lo publica el usuario `fakehec`, identificado en la model card como Hugo L. Espuny.

El interes del artefacto es practico: demuestra que un modelo DeepSeek de gran tamano puede servirse con paralelismo tensorial sobre cuatro equipos de escritorio GB10 interconectados en anillo, sin switch de red dedicado, y documenta el rendimiento obtenido en generacion concurrente y en lectura de prompts largos de hasta 160K tokens. El motor de inferencia no es propio del autor: es `blaesus/dsgb10`, continuado por Picom-code y MiaAI-Lab (version v1.9 ejecutada sin modificar).

El repositorio resultara relevante para equipos que evaluen despliegues on-premise de bajo presupuesto de red frente a clusters con NVLink o InfiniBand, y como referencia reproducible de ajuste de parametros (`--weave-rows`) en cargas de conversacion larga con tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (modelo servido: DeepSeek-V4.1-Flash-1214) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible como cifra oficial; se reportan pruebas con prompts de 160K tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no contiene pesos (repositorio de benchmarks y documentacion) |

Specs del entorno de despliegue documentado:

| Parametro | Valor |
|---|---|
| Hardware | 4 x NVIDIA DGX Spark (SoC GB10) |
| Interconexion | Anillo sin switch, 4 cables de 200 Gbps (f0 -> f1 del nodo siguiente) |
| Paralelismo | Tensor parallel sobre 4 nodos |
| Motor de inferencia | `blaesus/dsgb10` v1.9 (sin modificar) |
| Parametro clave de ajuste | `--weave-rows` (512 por defecto; 4096 recomendado por el autor) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura del modelo servido (`deepseek-ai/DeepSeek-V4.1-Flash-1214`), ni su numero de parametros, datos de entrenamiento o tecnicas de alineamiento. Este repositorio documenta exclusivamente la topologia de servicio: cuatro nodos GB10 formando un anillo cerrado con enlaces de 200 Gbps y paralelismo tensorial entre ellos, ejecutando el motor dsgb10 en su version 1.9.

La innovacion tecnica destacada es la viabilidad de esa topologia sin conmutador y el efecto del parametro `--weave-rows` en cargas de conversacion larga. Con ocho conversaciones creciendo simultaneamente durante 7 minutos y un benchmark de tool calling en paralelo, el autor reporta 47 turnos completados con el valor por defecto (512), 125 turnos con 2048 y 143 turnos con 4096, reduciendo el peor tiempo hasta el primer token de 380 s a 44 s, sin respuestas erroneas en ninguno de los tres casos.

## Capacidades

- Generacion de texto conversacional multi-turno, evaluada con respuestas de 400 tokens a temperatura 1.
- Soporte de tool calling: se ejecuta un benchmark especifico de llamadas a herramientas en paralelo a las conversaciones largas.
- Atencion a prompts largos: lectura de prompts de hasta 160K tokens con cache de prefijo.
- Servicio concurrente de hasta 16 usuarios simultaneos en las pruebas publicadas.
- Capacidades de razonamiento, codigo, matematicas, vision o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Servicio on-premise de un modelo DeepSeek grande sin switch de red: el anillo de cuatro GB10 con cables de 200 Gbps permite montar un cluster de inferencia con paralelismo tensorial usando unicamente enlaces punto a punto, util en entornos donde no hay presupuesto para InfiniBand o NVLink.
- Asistentes conversacionales multi-turno de larga duracion: el ajuste de `--weave-rows` a 4096 sostiene ocho conversaciones creciendo en paralelo durante 7 minutos con 143 turnos completados y un peor TTFT de 44 s, adecuado para sesiones de chat extensas.
- Agentes con tool calling sobre documentos largos: la combinacion de lectura de prompts de 160K tokens a 13.700 tok/s de mediana y soporte de llamadas a herramientas permite flujos de analisis documental con invocacion de funciones.
- Analisis de repositorios o expedientes extensos: la velocidad de lectura de prompts (hasta 14.200 tok/s sin cache de prefijo) reduce el coste de preprocesado en tareas de resumen y extraccion sobre entradas muy largas.
- Despliegue de bajo coste para prototipado de producto: con 80 tok/s para un usuario y 0,14 s de primer token, el cluster sirve para demos internas y validacion de ideas antes de escalar a GPUs de datacenter.
- Servicio por lotes con concurrencia moderada: con 16 usuarios simultaneos el sistema entrega 270 tok/s agregados (19 tok/s por usuario), suficiente para cargas de fondo como generacion de borradores o clasificacion asistida.
- Referencia de ingenieria para reproducir el despliegue: el repositorio enlaza receta paso a paso, ficheros de configuracion, watchdog, pruebas de carga y resultados en crudo, util para equipos que quieran replicar o auditar el montaje.

## Benchmarks y rendimiento

Rendimiento de generacion (historias cortas nuevas, respuestas de 400 tokens, temperatura 1; mediana de dos o tres ejecuciones, 2026-12-23):

| Usuarios simultaneos | Tok/s totales | Tok/s por usuario | Primer token |
|---|---|---|---|
| 1 | 80 | 79 | 0.14 s |
| 2 | 118 | 61 | 0.19 s |
| 4 | 159 | 42 | 0.36 s |
| 8 | 215 | 29 | 0.77 s |
| 16 | 270 | 19 | 1.72 s |

Efecto de `--weave-rows` con ocho conversaciones creciendo en paralelo durante 7 minutos mas un benchmark de tool calling (una ejecucion por fila):

| `--weave-rows` | Turnos completados | Peor primer token | Respuestas erroneas |
|---|---|---|---|
| 512 (por defecto) | 47 | 380 s | 0 |
| 2048 | 125 | 131 s | 0 |
| 4096 (configuracion del autor) | 143 | 44 s | 0 |

Lectura de prompts: hasta 14.200 tok/s sin cache de prefijo; mediana de 13.700 tok/s en ocho prompts de mas de 160K tokens en produccion. El autor indica que el texto no visto previamente por el motor se lee mas despacio y remite al repositorio para la tabla completa.

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El despliegue documentado ocupa cuatro nodos DGX Spark con SoC GB10; no se detalla el reparto de memoria por nodo.
- GPU recomendadas: el montaje validado son 4 x DGX Spark (GB10) en anillo con enlaces de 200 Gbps. No hay datos para A100, H100 u otras GPU.
- GPU de consumo: el montaje no emplea GPUs de consumo; no hay informacion sobre si el modelo cabe en una RTX 4090 u otra consumer.
- Opciones de despliegue: motor `blaesus/dsgb10` (v1.9) con paralelismo tensorial sobre 4 nodos. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Red: cuatro cables de 200 Gbps en topologia de anillo, sin switch.
- Latencia y throughput: 0,14 s de primer token y 80 tok/s con un usuario; 1,72 s y 270 tok/s agregados con 16 usuarios; hasta 14.200 tok/s de lectura de prompt sin cache de prefijo.

## Comparativa con modelos similares

No hay datos en la informacion proporcionada sobre modelos comparables ni sobre las especificaciones del propio DeepSeek-V4.1-Flash-1214, por lo que no es posible construir una comparativa cuantitativa.

| Alternativa | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | no disponible (se prueban prompts de 160K) | no disponible | no disponible en esta ficha (modelo servido) | Hugging Face |
| Motor blaesus/dsgb10 | no aplica (software) | no disponible | ejecuta el modelo en 4 GB10 en anillo | no disponible | GitHub |
| Otras variantes del mismo despliegue (Picom-code/pico-dgx-ds4, MiaAI-Lab/DeepSeek-V4.1-Flash-1214-4x-DGX-Sparks) | no aplica (software) | no disponible | base del motor v1.9 usado | no disponible | GitHub |

## Limitaciones y advertencias

- El repositorio no contiene pesos ni codigo: es documentacion de benchmarks. No puede usarse directamente para inferencia.
- Los resultados provienen de dos o tres ejecuciones por punto (mediana) en un entorno concreto; no hay intervalos de confianza ni repeticiones amplias.
- El rendimiento en lectura de prompts cae cuando el texto no ha sido visto previamente por el motor; el autor no da cifras en esta pagina y remite al repositorio.
- La configuracion de `--weave-rows` a 4096 multiplica el numero de turnos y reduce drasticamente el peor TTFT, pero el coste en memoria de esa configuracion no se detalla.
- La topologia en anillo sin switch es un punto unico de fallo por enlace y por nodo; no se describen mecanismos de recuperacion salvo el watchdog mencionado.
- El benchmark de tool calling se reporta como "0 respuestas erroneas" en las tres configuraciones, sin detalle del conjunto de pruebas.
- Sesgos, riesgo de alucinacion y limitaciones idiomaticas del modelo servido: no disponible en la informacion proporcionada.
- Licencia MIT para el repositorio; la licencia del modelo DeepSeek-V4.1-Flash-1214 no se indica en esta ficha y debe consultarse en su propio repositorio antes de uso comercial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fakehec/deepseek-v4.1-flash-4x-dgx-spark-ring
- Modelo servido: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Receta, configuracion y resultados en crudo: https://github.com/fakehec/dgx-spark-ring-ops
- Motor original: https://github.com/blaesus/dsgb10
- Continuacion del motor: https://github.com/Picom-code/pico-dgx-ds4
- Continuacion del motor (v1.9): https://github.com/MiaAI-Lab/DeepSeek-V4.1-Flash-1214-4x-DGX-Sparks
