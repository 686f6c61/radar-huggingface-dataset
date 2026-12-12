# FastFlowLM/Qwen4-35B-A3B-DFlash2-NPU2

## Resumen

Este repositorio no contiene un modelo generativo autonomo, sino un modelo borrador (draft model) de decodificacion especulativa para Qwen4-35B-A3B, empaquetado por FastFlowLM para ejecutarse en la NPU AMD XDNA 2. Se trata de la segunda mitad del tag `qwen4-dflash2:35b-a3b` de FastFlowLM: los pesos principales siguen siendo el paquete `qwen4:35b-a3b` sin modificar, y este repositorio aporta unicamente el borrador DFlash 2 de RadixArk que acelera la decodificacion.

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture of Experts desarrollado por el equipo Qwen de Alibaba Cloud, con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. El borrador anade una cabeza de 5 capas estilo Qwen3 con ventana deslizante que propone tokens candidatos, que el modelo principal verifica en un solo paso de 8 posiciones sobre la NPU.

Su relevancia es practica: en las mediciones del autor sobre un equipo Ryzen AI MAX+ con XDNA 2, el uso conjunto del borrador multiplica por 2,70 de media la velocidad de decodificacion (de 14,8 a 40,0 tokens/s) en cinco prompts de referencia, con picos de 3,71x en problemas matematicos. No es cargable por otros runtimes: los pesos estan en formato `q4nx` propietario de FLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador de decodificacion especulativa: 5 capas transformer estilo Qwen3 con atencion de ventana deslizante (ventana 2048), convoluciones dinamicas de dos tomas y selector de candidatos; el modelo principal es un MoE Qwen4-35B-A3B |
| Parametros totales | No disponible para el borrador (pesos de 425 MB); modelo principal: 35.000 millones |
| Parametros activos | Modelo principal: aproximadamente 3.000 millones (MoE, segun el nombre A3B) |
| Longitud de contexto | No disponible de forma explicita; el borrador lee las features de las ultimas 2048 posiciones del prompt (su ventana de atencion) |
| Tipos de cuantizacion | Q4_K para matrices fc, q/k/v/o y MLP; BF16 para normas, tensores de convolucion dinamica, proyeccion del selector y los dos codebooks del selector |
| Idiomas soportados | No disponible (la model card menciona prompts de prueba en CJK y traduccion, pero no declara lista de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | `q4nx` (propietario de FastFlowLM), fichero `dflash_weight.q4nx` de 425 MB; el upstream esta en safetensors BF16 |

## Arquitectura y entrenamiento

El borrador DFlash 2, desarrollado por RadixArk, consta de 5 capas con atencion de ventana deslizante de 2048 tokens, dimension oculta 2048, FFN de 6144, 16 cabezas de consulta y 2 de clave-valor de dimension 128. Incorpora convoluciones dinamicas de dos tomas y un selector de candidatos (top 16, rango 256). Lee las features del modelo principal tras las capas 19, 23, 27, 31 y 35, y comparte con el el embedding de tokens y la proyeccion de salida sobre el vocabulario completo. El bloque de especulacion es de 8 tokens.

En cada paso, el borrador propone 7 tokens en una sola pasada y elige una ruta coherente entre sus 16 candidatos por posicion; el modelo principal verifica las 7 posiciones en una pasada sobre la NPU con un conjunto de kernels dedicado de 8 filas y conserva el prefijo mas largo con el que coincide, mas un token propio. La especulacion opera tambien durante el razonamiento y con muestreo, penalizaciones, esquemas JSON y gramaticas de herramientas: cada posicion verificada se elige con el mismo muestreador y restricciones que la decodificacion simple, de modo que la distribucion de salida se mantiene. Un guard adaptativo recurre a decodificacion simple cuando el borrador predice mal, de forma que ninguna peticion baja de la velocidad base.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO, ni para el borrador ni para el modelo principal en la informacion proporcionada.

## Capacidades

- El borrador no genera texto por si mismo: acelera la decodificacion del modelo principal Qwen4-35B-A3B.
- Hereda del modelo principal la generacion de texto, razonamiento (con modo thinking activado por defecto), codigo y matematicas.
- Soporta entrada de imagenes (torre de vision del modelo principal).
- Soporta tool calling y gramaticas de herramientas durante la especulacion.
- Soporta esquemas JSON y restricciones de muestreo sin romper la distribucion de salida.
- Capacidades multilingues heredadas del modelo principal, incluyendo CJK y traduccion segun los prompts de prueba.
- Decodificacion especulativa activa tanto en el razonamiento como en la respuesta final.

## Casos de uso

- Razonamiento matematico interactivo: es el escenario con mayor ganancia (3,71x y 3,33x en las pruebas del autor), adecuado para asistentes de resolucion de problemas paso a paso donde el texto es muy predecible.
- Generacion de codigo en produccion: 1,87x de aceleracion en la prueba de funcion Python, util para autocompletado o generacion en pipelines con tool calling y esquemas JSON.
- Despliegue en equipos con NPU AMD XDNA 2: pensado para ejecutarse via `flm serve` en hardware Strix Halo, con un consumo de memoria adicional de unos 0,5 GB sobre el modelo principal (47,1 GB frente a 46,6 GB residentes).
- Chat corto y correo electronico: 1,56x de mejora, apropiado para asistentes de redaccion en local donde la latencia importa pero el texto es menos predecible.
- Procesamiento de documentos largos: el borrador lee las ultimas 2048 posiciones del prompt, por lo que sirve para resumenes y extraccion sobre documentos extensos, aunque con menor ganancia (1,14x en el peor caso del conjunto de 27 prompts).
- Traduccion y contenido multilingue: los prompts de prueba incluyen CJK y traduccion, con una media de 1,9x sobre 27 prompts.
- Servicio con requisitos estrictos de reproducibilidad: con `FLM_DISABLE_SPECULATION=1` o `FLM_DFLASH=0` la salida es bit a bit la del modelo principal, util para validacion o depuracion.

## Benchmarks y rendimiento

Mediciones del autor en un equipo AMD Ryzen AI MAX+ (XDNA 2) con Linux, XRT, `flm serve`, thinking activado, greedy salvo indicacion, 256 tokens nuevos, con FLM 1.0.16. Se mide en tokens/s de decodificacion:

| Prompt | `qwen4:35b-a3b` | `qwen4-dflash2:35b-a3b` | Aceleracion | Borradores aceptados por paso (de 7) |
|---|--:|--:|--:|--:|
| Chat corto (un correo) | 14,6 | 22,8 | 1,56x | 1,74 |
| Codigo (funcion Python) | 14,8 | 27,6 | 1,87x | 2,34 |
| Problema matematico | 14,9 | 55,2 | 3,71x | 5,92 |
| Problema matematico 2 | 15,2 | 45,7 | 3,02x | 4,69 |
| Matematicas de competicion | 14,7 | 48,8 | 3,33x | 4,54 |
| Media de los cinco | 14,8 | 40,0 | 2,70x | No disponible |
| 27 prompts (matematicas, codigo, chat, redaccion, CJK, traduccion, herramientas, sin thinking, documentos largos) | 14,75 | 28,5 | 1,9x (rango 1,14x a 3,7x) | No disponible |

El prefill es identico en ambos tags: unos 2,2 s para un prompt de 2048 tokens. Un paso completo (borrador mas verificacion) tarda unos 127 ms frente a unos 68 ms de un token de decodificacion simple, por lo que compensa a partir de mantener unos 2 tokens. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU AMD XDNA 2 (AMD Ryzen AI MAX+ / Strix Halo); el borrador se ejecuta en CPU y la verificacion de 8 posiciones en la NPU.
- Memoria: el borrador (425 MB) y sus buffers anaden unos 0,5 GB al modelo principal; memoria residente del servidor de 47,1 GB frente a 46,6 GB del modelo principal tras la misma peticion.
- No cabe en GPU de consumo convencionales por si solo: requiere el modelo principal completo (35.000 millones de parametros) y el runtime FLM.
- Software: FastFlowLM (FLM) version 1.0.16 o superior, con runtime XRT bajo Linux.
- Despliegue: `flm pull qwen4-dflash2:35b-a3b`, `flm run qwen4-dflash2:35b-a3b` o `flm serve qwen4-dflash2:35b-a3b`. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Variables de control: `FLM_DFLASH=0` no carga el borrador; `FLM_DISABLE_SPECULATION=1` lo carga pero decodifica token a token; `FLM_DFLASH_GUARD=0` fuerza especulacion siempre.
- Latencia: unos 127 ms por paso especulativo frente a 68 ms por token simple; throughput de 28,5 a 55,2 tokens/s segun el tipo de texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FastFlowLM/Qwen4-35B-A3B-DFlash2-NPU2 (este) | Borrador de 425 MB sobre MoE de 35.000 millones (3.000 millones activos) | Ventana del borrador de 2048 posiciones | Decodificacion especulativa en NPU XDNA 2 | Apache-2.0 | Hugging Face, runtime FLM |
| FastFlowLM/Qwen4-35B-A3B-NPU2 | MoE de 35.000 millones (3.000 millones activos) | No disponible | Decodificacion simple en NPU XDNA 2 | Apache-2.0 | Hugging Face, runtime FLM |
| RadixArk/Qwen4-35B-A3B-Dflash2 | Borrador sobre MoE de 35.000 millones | No disponible | Borrador DFlash 2 en BF16 safetensors | Apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B | MoE de 35.000 millones (3.000 millones activos) | No disponible | Modelo principal | No disponible en la informacion proporcionada | Hugging Face |

No se dispone de datos de rendimiento de las alternativas mas alla de las mediciones del propio autor frente al tag sin borrador (14,8 frente a 40,0 tokens/s de media).

## Limitaciones y advertencias

- No es un modelo autonomo: sin el paquete `qwen4:35b-a3b` no hace nada, y los pesos en `q4nx` no son cargables por otros runtimes.
- Dependencia de hardware y software muy especifica: NPU AMD XDNA 2, Linux con XRT y FLM 1.0.16 o superior.
- Casi-empates: la verificacion de 8 posiciones redondea de forma ligeramente distinta a la decodificacion token a token (divergencia KL top-100 de 0,016). La salida greedy es identica hasta que los dos tokens mas probables quedan a pocos pasos de redondeo; a partir de ahi los textos toman rutas distintas igualmente probables.
- Prompts largos: el borrador solo lee las features de las ultimas 2048 posiciones, por lo que la aceleracion puede degradarse en contextos muy extensos.
- La ganancia depende de la previsibilidad del texto: maxima en matematicas, codigo y razonamiento; minima en chat abierto y documentos largos.
- El guard adaptativo evita caer por debajo de la velocidad base, pero no garantiza aceleracion en todos los prompts.
- Afinado y medido unicamente en Strix Halo bajo Linux con XRT; no hay datos de rendimiento en otro hardware.
- No se han publicado datos sobre sesgos, tasa de alucinacion ni evaluaciones de seguridad en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero debe verificarse la licencia del modelo principal Qwen4-35B-A3B, no declarada en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FastFlowLM/Qwen4-35B-A3B-DFlash2-NPU2
- Modelo principal empaquetado: https://huggingface.co/FastFlowLM/Qwen4-35B-A3B-NPU2
- Borrador upstream: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de FastFlowLM: https://github.com/FastFlowLM/FastFlowLM
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
