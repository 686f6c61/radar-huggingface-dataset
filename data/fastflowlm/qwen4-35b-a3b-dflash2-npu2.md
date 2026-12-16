# FastFlowLM/Qwen4-35B-A3B-DFlash2-NPU2

## Resumen

FastFlowLM/Qwen4-35B-A3B-DFlash2-NPU2 es un modelo borrador (draft model) de decodificacion especulativa DFlash 2 para el modelo principal Qwen4-35B-A3B, convertido por FastFlowLM al formato propietario `q4nx` y optimizado para la NPU AMD XDNA 2 (arquitectura Strix Halo / Ryzen AI MAX). No es un modelo autonomo: funciona como segunda mitad del tag `qwen4-dflash2:35b-a3b` de FastFlowLM, cuyos pesos principales son el paquete ya existente `qwen4:35b-a3b` (Qwen4-35B-A3B-NPU2, sin cambios).

El borrador propone 7 tokens por paso en una sola pasada y selecciona una ruta coherente entre sus 16 candidatos principales por posicion; el modelo principal verifica los 7 tokens en una pasada sobre la NPU y conserva el prefijo mas largo con el que coincide, mas un token propio. Segun las mediciones del autor, esto reduce la latencia de decodificacion de 14,8 a 40,0 tokens/s de media (aceleracion de 2,70x) en cinco prompts de referencia, con un rango de 1,14x a 3,7x en un conjunto de 27 prompts.

Es relevante porque demuestra decodificacion especulativa de extremo a extremo sobre NPU (no solo GPU), con verificacion de 8 posiciones mediante un kernel dedicado de 8 filas en la NPU y el borrador ejecutandose en CPU, manteniendo la misma distribucion de salida que la decodificacion plana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador de decodificacion especulativa con 5 capas Qwen3-style de ventana deslizante (window 2048), hidden 2048, FFN 6144, 16 cabezas de query y 2 de key-value de 128, convoluciones dinamicas de dos tomas, selector de candidatos (top 16, rank 256) |
| Parametros totales | No disponible (pesos del borrador: 425 MB en q4nx; el modelo principal Qwen4-35B-A3B tiene 35B totales segun su nombre) |
| Parametros activos | No disponible (el modelo principal es A3B, aproximadamente 3B activos segun su nombre) |
| Longitud de contexto | No disponible de forma explicita; el borrador lee las features de las ultimas 2.048 posiciones del prompt (su ventana de atencion). El contexto del modelo principal es el de `qwen4:35b-a3b` |
| Tipos de cuantizacion | Q4_K para las matrices `fc`, q/k/v/o y MLP; BF16 para normas, tensores de convolucion dinamica, proyeccion del selector y los dos codebooks del selector. Formato propietario `q4nx` |
| Idiomas soportados | No disponibles (heredados del modelo principal Qwen4-35B-A3B) |
| Licencia | Apache-2.0 |
| Formato de pesos | `dflash_weight.q4nx` (formato FLM, no cargable por otros runtimes); el upstream esta en safetensors BF16 |

## Arquitectura y entrenamiento

El borrador consta de 5 capas con atencion de ventana deslizante de 2.048 tokens, dimension oculta de 2.048, FFN de 6.144, 16 cabezas de query y 2 de key-value de 128 dimensiones, bloque de 8 tokens, convoluciones dinamicas de dos tomas y un selector de candidatos con top 16 y rank 256. Lee las features del modelo principal despues de las capas 19, 23, 27, 31 y 35, y comparte con el modelo principal el embedding de tokens y la proyeccion de salida (vocabulario completo).

No se proporcionan datos sobre el entrenamiento del borrador (numero de tokens, composicion del dataset, si hubo RLHF/DPO). El modelo upstream es RadixArk/Qwen4-35B-A3B-Dflash2, fijado en la revision `162f0a55`, en safetensors BF16. La innovacion tecnica destacable es el esquema de verificacion: cada paso propone 7 tokens y verifica 8 posiciones en una sola pasada sobre la NPU con un kernel dedicado de 8 filas; la especulacion opera tambien durante el razonamiento y con sampling, penalizaciones, esquemas JSON y gramaticas de herramientas, de modo que cada posicion verificada se elige con el mismo sampler y restricciones que la decodificacion plana, y un token borrador solo se conserva si coincide con esa eleccion. Un guard adaptativo decodifica de forma plana cuando el borrador predice mal.

## Capacidades

- Generacion de texto, razonamiento, codigo, matematicas y entrada de imagen, heredadas del modelo principal `qwen4:35b-a3b` (mismo modelo, plantilla de chat, razonamiento, herramientas, imagen y contexto; solo cambia la velocidad de decodificacion).
- Soporte de tool calling y gramaticas de herramientas durante la especulacion.
- Soporte de esquemas JSON y restricciones de salida.
- Capacidades multilingues heredadas del modelo principal; el conjunto de evaluacion de 27 prompts incluye CJK y traduccion.
- Modo de razonamiento (thinking) activado por defecto, con especulacion activa tambien durante el razonamiento.
- No es un modelo autonomo: no funciona sin el paquete `qwen4:35b-a3b`.

## Casos de uso

- Despliegue de Qwen4-35B-A3B en equipos con NPU AMD XDNA 2 (Strix Halo): usar `flm run qwen4-dflash2:35b-a3b` o `flm serve qwen4-dflash2:35b-a3b` para servir el modelo con decodificacion especulativa y obtener hasta 3,7x mas velocidad en tareas predecibles.
- Razonamiento matematico y problemas de palabras: los prompts de matematicas son los que mas se benefician (3,71x y 3,02x en los dos problemas de palabras medidos, 3,33x en matematicas de competicion), porque el borrador acierta 4,5 a 5,9 de los 7 tokens propuestos por paso.
- Generacion de codigo en local: 1,87x de aceleracion en la funcion Python medida, con soporte de tool grammars y esquemas JSON, adecuado para asistentes de codigo en estacion de trabajo con NPU.
- Chat corto y redaccion (correos, textos): 1,56x en el prompt de correo; util en asistentes conversacionales donde la latencia percibida importa.
- Procesamiento de documentos largos y traduccion: el conjunto de 27 prompts incluye documentos largos, CJK y traduccion, donde la ganancia es menor (hasta 1,14x en el extremo inferior) pero nunca inferior a la decodificacion plana gracias al guard adaptativo.
- Integracion en pipelines con salida restringida: al mantener la misma distribucion que la decodificacion plana con sampling, penalizaciones, JSON schemas y tool grammars, es apto para flujos que exigen salidas estructuradas y verificables.
- Servidor local con memoria acotada: el borrador anade solo unos 0,5 GB al modelo principal (47,1 GB residentes frente a 46,6 GB tras la misma peticion), por lo que cabe en el mismo presupuesto de memoria que `qwen4:35b-a3b`.

## Benchmarks y rendimiento

Mediciones del autor en un equipo AMD Ryzen AI MAX+ (XDNA 2), Linux, XRT, `flm serve`, thinking activado (por defecto), greedy salvo indicacion, 256 tokens nuevos, tokens/s de decodificacion, con FLM 1.0.16:

| Prompt | `qwen4:35b-a3b` | `qwen4-dflash2:35b-a3b` | Aceleracion | Borradores conservados por paso (de 7) |
|---|--:|--:|--:|--:|
| Chat corto (un correo) | 14,6 | 22,8 | 1,56x | 1,74 |
| Codigo (una funcion Python) | 14,8 | 27,6 | 1,87x | 2,34 |
| Problema de palabras matematico | 14,9 | 55,2 | 3,71x | 5,92 |
| Problema de palabras matematico 2 | 15,2 | 45,7 | 3,02x | 4,69 |
| Matematicas de competicion | 14,7 | 48,8 | 3,33x | 4,54 |
| Media de los cinco | 14,8 | 40,0 | 2,70x | |
| 27 prompts (matematicas, codigo, chat, escritura, CJK, traduccion, herramientas, thinking off, documentos largos) | 14,75 | 28,5 | 1,9x (1,14x a 3,7x) | |

Otros datos medidos: un paso (borrador mas verificacion) tarda unos 127 ms frente a unos 68 ms de un token de decodificacion plana, por lo que el paso compensa cuando conserva unos 2 tokens. El prefill es identico para ambos tags (un prompt de 2.048 tokens tarda unos 2,5 s con FLM v1.0.17 en los runners CI Strix Halo de FLM, unas 1,5x mas rapido que v1.0.16).

## Requisitos de hardware

- Hardware objetivo: NPU AMD XDNA 2 (Ryzen AI MAX / Strix Halo) bajo Linux con el runtime XRT; el borrador corre en CPU y la verificacion de 8 posiciones en la NPU.
- Memoria: el borrador (425 MB) y sus buffers anaden unos 0,5 GB al modelo principal `qwen4:35b-a3b` (47,1 GB residentes frente a 46,6 GB tras la misma peticion).
- GPU recomendadas: no aplica; el paquete esta orientado a NPU XDNA 2. No hay datos de VRAM para GPU.
- Cabe en GPU consumer: no disponible; los pesos estan en formato `q4nx` y no son cargables por otros runtimes.
- Despliegue: FastFlowLM (`flm`) >= v1.0.16, con `flm pull qwen4-dflash2:35b-a3b` (descarga ambos paquetes), `flm run` y `flm serve`. Variables de control: `FLM_DFLASH=0` no carga el borrador; `FLM_DISABLE_SPECULATION=1` lo carga pero decodifica token a token; `FLM_DFLASH_GUARD=0` fuerza especulacion siempre.
- Latencia y throughput: ver la tabla de benchmarks (14,75 a 28,5 tokens/s de media en 27 prompts; 127 ms por paso especulativo frente a 68 ms por token plano).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FastFlowLM/Qwen4-35B-A3B-DFlash2-NPU2 (este) | Borrador de 425 MB; principal 35B-A3B | Ventana del borrador 2.048; contexto del principal no disponible | 28,5 tokens/s de media en 27 prompts (1,9x sobre plano) en Strix Halo | Apache-2.0 | Solo FastFlowLM / NPU XDNA 2 |
| FastFlowLM/Qwen4-35B-A3B-NPU2 (`qwen4:35b-a3b`) | Principal 35B-A3B | No disponible | 14,75 tokens/s de media en 27 prompts | Apache-2.0 | Solo FastFlowLM / NPU XDNA 2 |
| RadixArk/Qwen4-35B-A3B-Dflash2 | Borrador upstream en BF16 safetensors | Ventana 2.048 | No disponible | Apache-2.0 | Hugging Face, safetensors BF16 |
| Qwen/Qwen4-35B-A3B | 35B totales, ~3B activos | No disponible | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el paquete `qwen4:35b-a3b` (modelo principal, tokenizer, plantilla de chat, torre de vision y kernels) y FLM >= v1.0.16.
- Los pesos estan en formato propietario `q4nx` y no son cargables por otros runtimes (vLLM, llama.cpp, Ollama, TGI, etc.).
- Empates cercanos: la verificacion de 8 posiciones en una pasada sobre la NPU redondea de forma ligeramente distinta a la decodificacion token a token (divergencia KL top-100 de 0,016 frente a decodificacion de un token, la misma que la ruta del prompt). La salida greedy es identica a `qwen4:35b-a3b` hasta que los dos tokens mas probables estan a unos pasos de redondeo entre si; a partir de ese empate los textos toman rutas distintas igualmente probables. Con los interruptores de desactivacion la salida es bit a bit la de `qwen4:35b-a3b`.
- Prompts largos: el borrador solo lee las features de las ultimas 2.048 posiciones del prompt (su ventana de atencion).
- La ganancia depende de la predecibilidad del texto: matematicas, codigo y razonamiento ganan mas; chat abierto y documentos largos, menos (hasta 1,14x).
- Ajustado y medido en Strix Halo (Ryzen AI MAX) bajo Linux con XRT; no hay datos de rendimiento en otras plataformas.
- No hay informacion sobre sesgos, riesgo de alucinacion ni idiomas del modelo principal en la informacion proporcionada; se heredan los del modelo base Qwen4-35B-A3B.

## Enlaces

- Hugging Face: https://huggingface.co/FastFlowLM/Qwen4-35B-A3B-DFlash2-NPU2
- Upstream del borrador: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Modelo principal (Qwen): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paquete principal en FastFlowLM: https://huggingface.co/FastFlowLM/Qwen4-35B-A3B-NPU2
- Repositorio FastFlowLM: https://github.com/FastFlowLM/FastFlowLM
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
