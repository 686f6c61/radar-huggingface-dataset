# FastFlowLM/Qwen4-35B-A3B-DFlash2-NPU2

## Resumen

FastFlowLM/Qwen4-35B-A3B-DFlash2-NPU2 es un modelo borrador (draft model) de decodificacion especulativa DFlash 2, derivado de RadixArk/Qwen4-35B-A3B-Dflash2 y empaquetado por FastFlowLM para su ejecucion sobre la NPU AMD XDNA 2 mediante el runtime `flm`. No es un modelo autonomo: funciona como la segunda mitad de la etiqueta `qwen4-dflash2:35b-a3b`, cuyos pesos principales son el paquete `qwen4:35b-a3b` (Qwen4-35B-A3B-NPU2), que se mantiene sin cambios. Su unica funcion es acelerar la decodificacion del modelo principal, no sustituirlo.

El borrador consta de 5 capas estilo Qwen3 con atencion de ventana deslizante de 2048 tokens, dimension oculta 2048, FFN de 6144, 16 cabezas de consulta y 2 de clave-valor de 128 dimensiones, bloque de 8 tokens, convoluciones dinamicas de dos tomas y un selector de candidatos (top 16, rango 256). Lee las caracteristicas del modelo principal tras las capas 19, 23, 27, 31 y 35, y comparte con el el embedding de tokens y la proyeccion de salida (vocabulario completo).

Su relevancia es practica: sobre un equipo AMD Ryzen AI MAX+ con NPU XDNA 2 y Linux con XRT, el uso conjunto con el modelo principal multiplica por 2,10 de media la velocidad de decodificacion (14,9 a 31,2 tokens/s), con picos de 2,68x en problemas matematicos. Los pesos se distribuyen en formato propietario `q4nx` (425 MB) y solo son cargables por FastFlowLM, no por otros runtimes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador de decodificacion especulativa DFlash 2: 5 capas transformer estilo Qwen3 con atencion de ventana deslizante (2048), convoluciones dinamicas de dos tomas y selector de candidatos |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el modelo principal Qwen4-35B-A3B es MoE, pero no se detalla el reparto activo) |
| Longitud de contexto | ventana de atencion del borrador: 2048 posiciones; contexto efectivo del modelo principal: no disponible |
| Tipos de cuantizacion | Q4_K para matrices fc, q/k/v/o y MLP; BF16 para normas, tensores de convolucion dinamica, proyeccion del selector y codebooks |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `q4nx` (propietario de FastFlowLM), 425 MB (`dflash_weight.q4nx`) |

## Arquitectura y entrenamiento

El borrador es un transformer ligero de 5 capas con atencion de ventana deslizante de 2048 tokens, dimension oculta 2048, FFN de 6144 y 16 cabezas de consulta frente a 2 de clave-valor de 128 dimensiones cada una. Incorpora convoluciones dinamicas de dos tomas y un selector de candidatos que trabaja sobre top 16 con rango 256. La innovacion clave es que no opera de forma autonoma: consume las activaciones del modelo principal en las capas 19, 23, 27, 31 y 35, y reutiliza su embedding de tokens y su proyeccion de salida con el vocabulario completo, lo que reduce drasticamente su huella (425 MB).

En cada paso, el borrador propone 7 tokens en una sola pasada y elige una ruta coherente entre sus 16 candidatos por posicion; el modelo principal verifica los 7 en una pasada sobre la NPU con un kernel dedicado de 8 filas y conserva el prefijo mas largo con el que coincide, mas un token propio. La especulacion funciona tambien durante el razonamiento y con muestreo, penalizaciones, esquemas JSON y gramaticas de herramientas: cada posicion verificada se elige con el mismo sampler y las mismas restricciones que la decodificacion normal, de modo que la salida conserva la distribucion de la decodificacion plana. El borrador se ejecuta en CPU (unos 18 ms por paso), mientras que la verificacion corre en la NPU.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada.

## Capacidades

- Aceleracion de decodificacion especulativa: propone 7 tokens por paso y el modelo principal los verifica en una sola pasada.
- Compatibilidad total con el modelo principal: mismo modelo, plantilla de chat, razonamiento, herramientas, entrada de imagen y contexto que `qwen4:35b-a3b`; solo cambia la velocidad de decodificacion.
- Especulacion activa durante el razonamiento y en la respuesta final.
- Compatibilidad con muestreo (temperatura, top-k), penalizaciones, esquemas JSON y gramaticas de tool calling, manteniendo la distribucion de la decodificacion plana.
- Interruptores de control: `FLM_DFLASH=0` evita cargar el borrador y `FLM_DISABLE_SPECULATION=1` lo carga pero decodifica token a token, con salida identica bit a bit a la del modelo principal.
- No tiene capacidades propias de generacion, vision o tool calling: todas las hereda del modelo principal Qwen4-35B-A3B.

## Casos de uso

- Aceleracion de inferencia en equipos con NPU AMD XDNA 2: desplegar `flm run qwen4-dflash2:35b-a3b` reduce el tiempo de respuesta en tareas de razonamiento y matematicas, donde se alcanzan 2,19x a 2,68x de velocidad frente a `qwen4:35b-a3b`.
- Generacion de codigo en produccion local: con un speedup de 1,98x en prompts de codigo (14,8 a 29,3 tokens/s) y 4,20 borradores aceptados por paso, es adecuado para asistentes de programacion en estaciones de trabajo con Ryzen AI MAX+.
- Razonamiento matematico interactivo: los problemas de palabras y la matematica de competicion son los escenarios con mayor ganancia (hasta 40,1 tokens/s), ideales para tutores o herramientas de resolucion paso a paso.
- Servicio de chat con contexto largo: en documentos de 3.500 tokens mantiene 19,8 tokens/s y 2,7 borradores aceptados por paso, util para resumen y analisis documental en local.
- Pipelines con tool calling y JSON estructurado: al respetar el sampler y las gramaticas del modelo principal, se puede usar en flujos de agentes con salidas estructuradas sin romper la distribucion de salida.
- Despliegue con `flm serve` como servidor local: expone el modelo principal acelerado para aplicaciones internas, con la misma API y comportamiento que `qwen4:35b-a3b`.
- Evaluacion de decodificacion especulativa: sirve como referencia para medir la tasa de aceptacion de borradores en funcion de la previsibilidad del texto (matematicas y codigo ganan mas; chat abierto y documentos largos, menos).

## Benchmarks y rendimiento

Mediciones de FastFlowLM en un equipo AMD Ryzen AI MAX+ (XDNA 2), Linux, XRT, `flm serve`, pensamiento activado, greedy salvo indicacion, 256 tokens nuevos, tokens/s de decodificacion:

| Prompt | `qwen4:35b-a3b` | `qwen4-dflash2:35b-a3b` | Aceleracion | Borradores aceptados por paso (de 7) |
|---|---:|---:|---:|---:|
| Chat corto (un correo) | 14,8 | 17,6 | 1,19x | 2,05 |
| Codigo (una funcion Python) | 14,8 | 29,3 | 1,98x | 4,20 |
| Problema matematico | 15,0 | 40,1 | 2,68x | 6,11 |
| Problema matematico 2 | 14,9 | 36,4 | 2,44x | 5,36 |
| Matematica de competicion | 14,9 | 32,7 | 2,19x | 4,62 |
| Media de los cinco | 14,9 | 31,2 | 2,10x | |
| Problema matematico con muestreo (temperatura 1, top-k 20) | 14,9 | 33 a 35 | 2,2x a 2,3x | |
| Problema matematico sin pensamiento | 14,9 | 34,9 | 2,3x | |
| Documento, prompt de 3.500 tokens | | 19,8 | | 2,7 |

El prefill no cambia: un prompt de 2.060 tokens tarda entre 3,03 y 3,18 s en ambas etiquetas. La ganancia depende de la previsibilidad del texto; en texto que el borrador no puede predecir, la mejora tiende a cero.

## Requisitos de hardware

- NPU AMD XDNA 2 (Ryzen AI MAX / Strix Halo) con el runtime XRT bajo Linux; el borrador se ejecuta en CPU (unos 18 ms por paso) y la verificacion de 8 posiciones en la NPU.
- Requiere FastFlowLM >= v1.0.16 y el paquete principal `qwen4:35b-a3b` (modelo, tokenizer, plantilla de chat, torre de vision y kernels).
- Memoria: el borrador (425 MB) y sus buffers anaden unos 0,5 GB al modelo principal (47,1 GB residentes en servidor frente a 46,6 GB tras la misma peticion).
- No es compatible con GPU convencionales ni con otros runtimes: los ficheros `q4nx` solo los carga FastFlowLM.
- Despliegue mediante `flm pull qwen4-dflash2:35b-a3b`, `flm run` o `flm serve`.
- Latencia: un paso especulativo tarda unos 175 ms (88% verificacion), frente a unos 67 ms por token en decodificacion plana; el paso compensa a partir de 3 tokens aceptados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FastFlowLM/Qwen4-35B-A3B-DFlash2-NPU2 | no disponible (borrador de 425 MB) | ventana de 2048 en el borrador | 31,2 tokens/s de media (2,10x) en Ryzen AI MAX+ | Apache 2.0 | Hugging Face, solo runtime `flm` |
| Qwen4-35B-A3B-NPU2 (`qwen4:35b-a3b`) | 35B totales (MoE, activos no disponibles) | no disponible | 14,9 tokens/s de media sin especulacion | Apache 2.0 | Hugging Face, runtime `flm` |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face, BF16 safetensors |

La comparacion con otros borradores de decodificacion especulativa de la misma categoria (por ejemplo, variantes EAGLE o Medusa) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el paquete `qwen4:35b-a3b` no hace nada y no puede cargarse en otros runtimes distintos de FastFlowLM.
- Casi empates: la verificacion de 8 posiciones en la NPU redondea de forma ligeramente distinta a la decodificacion token a token (divergencia KL top-100 de 0,016 frente a decodificacion de un solo token). La salida greedy es identica hasta que los dos tokens mas probables quedan a unos pocos pasos de redondeo entre si; a partir de ahi los textos toman caminos distintos igualmente probables. Con los interruptores de control la salida es bit a bit la del modelo principal.
- Prompts largos: el borrador solo lee las caracteristicas de las ultimas 2.048 posiciones del prompt (su ventana de atencion).
- La ganancia depende de la previsibilidad del texto: en chat abierto y documentos largos la aceleracion es baja (1,19x en chat corto) y en texto impredecible tiende a cero.
- Solo esta ajustado y medido en Strix Halo (Ryzen AI MAX) bajo Linux con XRT; no hay datos de rendimiento en otro hardware.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion o limitaciones idiomaticas propias; estas dependen del modelo principal Qwen4-35B-A3B.
- La licencia Apache 2.0 permite uso comercial, pero la dependencia del runtime propietario `q4nx` limita la portabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/FastFlowLM/Qwen4-35B-A3B-DFlash2-NPU2
- Modelo principal empaquetado: https://huggingface.co/FastFlowLM/Qwen4-35B-A3B-NPU2
- Borrador upstream: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Modelo base de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de FastFlowLM: https://github.com/FastFlowLM/FastFlowLM
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
