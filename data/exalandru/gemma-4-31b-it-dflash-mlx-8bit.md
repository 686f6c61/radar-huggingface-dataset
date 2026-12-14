# exalandru/Gemma-4-31B-IT-DFlash-MLX-8bit

## Resumen

Gemma-4-31B-IT-DFlash-MLX-8bit es una cuantizacion en 8 bits del drafter DFlash creado por z-lab para el modelo Gemma-4-31B-IT de Google. No es un modelo generativo autonomo, sino un modelo auxiliar de decodificacion especulativa: propone bloques de 16 tokens que el modelo grande (target) verifica en una sola pasada, manteniendo unicamente los que acepta. El resultado es una aceleracion de la inferencia sin alterar la salida final del modelo grande, palabra por palabra.

El checkpoint lo publica el usuario exalandru para su uso con oMLX, un runtime de inferencia para Apple Silicon. La cuantizacion es afín de 8 bits con group size 64, lo que reduce el peso del drafter de 3.072 MB en BF16 a 1.632 MB, manteniendo las normas en BF16. El modelo base es z-lab/gemma-4-31B-it-DFlash (revision eabd6483), un drafter de difusion por bloques de 5 capas y 1.54B parametros.

Su relevancia es practica: permite acelerar entre 2,2x y 2,85x la decodificacion de Gemma-4-31B-IT en hardware Apple Silicon (medido en un M3 Ultra con oMLX 0.8.6rc1), con una penalizacion de rendimiento del 3 al 17% frente al drafter en BF16 a cambio de 1,4 a 2,2 GB menos de memoria. Esta pensado para emparejarse con la familia de cuantizaciones oQe de exa-quants, aunque funciona con cualquier cuantizacion de google/gemma-4-31B-it.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash: drafter de difusion por bloques con 5 capas (4 de ventana deslizante, 1 de atencion completa) |
| Parametros totales | 1,54B (modelo base z-lab); el recuento del checkpoint cuantizado no esta verificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Afín 8-bit, group size 64; normas en BF16; el modelo base tambien existe en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria mlx) |
| Tamano del repo | 1,6 GB |
| Tamano del drafter | 1.632 MB (8-bit) frente a 3.072 MB (BF16) |
| Bloques propuestos | 16 tokens por paso de verificacion |
| Capas del target leidas | 1, 12, 23, 35, 46 y 57 |

## Arquitectura y entrenamiento

El modelo base es un drafter DFlash de difusion por bloques para Gemma-4-31B-IT. Consta de 5 capas (cuatro con atencion de ventana deslizante y una con atencion completa) y 1.54B parametros. En lugar de generar tokens de forma autorregresiva, propone bloques de 16 tokens de golpe; el modelo target verifica esos bloques en una unica pasada y conserva los tokens aceptados. El drafter reutiliza los embeddings, la cabeza de salida y el tokenizador del target, y consume las activaciones de las capas 1, 12, 23, 35, 46 y 57 de Gemma-4-31B-IT.

El entrenamiento se realizo sobre el Gemma-4-31B-IT original, por lo que al emparejarlo con fine-tunes (versiones abliterated o uncensored) la tasa de aceptacion puede ser inferior a la reportada por z-lab. Los detalles del entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. La innovacion tecnica es la decodificacion especulativa por difusion de bloques, que z-lab reporta con una longitud de aceptacion de 4,2 tokens (MT-Bench) a 8,6 tokens (MATH-500) por paso de verificacion y hasta 5,8x de aceleracion con concurrencia 1 en vLLM sobre una NVIDIA B300.

## Capacidades

- Aceleracion de la decodificacion de Gemma-4-31B-IT mediante decodificacion especulativa por bloques de 16 tokens.
- Preservacion exacta de la salida del modelo target: las respuestas son identicas a ejecutar Gemma-4-31B-IT sin especulacion.
- Compatibilidad con cualquier nivel de cuantizacion de google/gemma-4-31B-it y de sus fine-tunes.
- Integracion con oMLX 0.8.6 o superior en Apple Silicon.
- No es un modelo generativo autonomo: no responde prompts por si mismo, solo propone tokens para verificacion.
- No soporta tool calling, agentes ni razonamiento multi-paso de forma nativa; esas capacidades dependen del modelo target.
- Capacidades multilingues y de vision: no disponibles en la informacion proporcionada (el drafter hereda el tokenizador del target).

## Casos de uso

- Aceleracion de inferencia local en Mac: desplegar Gemma-4-31B-IT en oMLX con este drafter permite pasar de 18 a 48 tok/s en el target oQ8e, lo que hace viable la generacion interactiva en un M3 Ultra.
- Generacion de codigo en local: los mayores incrementos de velocidad (hasta 3,6x) se dan en prompts de codigo y matematicas, por lo que es adecuado para asistentes de programacion autoalojados en Apple Silicon.
- Servicio de chat con contexto largo: al mantener la misma salida que el target, se puede usar en produccion sin recalibrar evaluaciones de calidad ni cambiar prompts.
- Reduccion de coste energetico: al decodificar mas tokens por paso de verificacion, se reduce el numero de pasadas del modelo de 31B, lo que baja el consumo por token generado.
- Prototipado con fine-tunes: funciona con versiones abliterated o uncensored de Gemma-4-31B-IT, util para experimentar con variantes del target manteniendo la aceleracion (con posible menor tasa de aceptacion).
- Investigacion en decodificacion especulativa: sirve como referencia para comparar drafters cuantizados a 8, 6 y 4 bits frente al BF16 y al drafter asistente de Google.

## Benchmarks y rendimiento

Datos de velocidad medidos en oMLX 0.8.6rc1 sobre un M3 Ultra, peticion unica, greedy, 3 prompts (codigo, explicacion, matematicas), media de tok/s de decodificacion sobre 448 tokens, una ejecucion por configuracion. Target: Gemma-4-31B-IT-Heretic-ARA en cuantizaciones oQe.

| Configuracion | oQ8e | oQ6e | oQ4e |
|---|---:|---:|---:|
| Sin especulacion | 18 (1,0x) | 21 (1,0x) | 26 (1,0x) |
| Sin especulacion, KV cache sin comprimir | 19 | 23 | 29 |
| Drafter asistente de Google (VLM MTP) | 45 (2,35x) | 50 (2,2x) | 53 (1,8x) |
| DFlash, drafter BF16 | 50 (2,85x) | 57 (2,7x) | 62 (2,4x) |
| DFlash, drafter 8-bit | 48 (2,75x) | 51 (2,4x) | 57 (2,2x) |
| DFlash, drafter 6-bit | 49 (2,75x) | 48 (2,25x) | 56 (2,15x) |
| DFlash, drafter 4-bit | 48 (2,7x) | 49 (2,35x) | 54 (2,1x) |

Segun z-lab, la longitud de aceptacion del drafter original es de 4,2 tokens (MT-Bench) a 8,6 tokens (MATH-500) por paso de verificacion, con hasta 5,8x de aceleracion con concurrencia 1 en vLLM sobre una NVIDIA B300. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el drafter no altera la salida del target.

## Requisitos de hardware

- VRAM/memoria unificada: el drafter cuantizado ocupa 1.632 MB (frente a 3.072 MB en BF16); se suma al peso del target Gemma-4-31B-IT.
- GPU recomendadas: Apple Silicon con oMLX 0.8.6 o superior; las mediciones se hicieron en un M3 Ultra.
- Cabe en consumer GPU: si, en equipos Apple Silicon con memoria unificada suficiente para alojar el target de 31B junto al drafter.
- Opciones de despliegue: oMLX (runtime principal); el modelo base z-lab se midio en vLLM sobre NVIDIA B300, pero esta cuantizacion MLX esta pensada para oMLX.
- Latencia y throughput: 48 tok/s con target oQ8e, 51 tok/s con oQ6e y 57 tok/s con oQ4e usando el drafter 8-bit; el BF16 alcanza 50, 57 y 62 tok/s respectivamente.
- Configuracion: desactivar VLM MTP en el target, activar DFlash, apuntar el drafter a esta carpeta y dejar la cuantizacion del drafter desactivada (ya viene cuantizado).

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Cuantizacion | Licencia | Aceleracion (oQ8e) |
|---|---|---|---|---|---|
| Este modelo (DFlash MLX 8-bit) | 1,54B | Drafter DFlash | Afín 8-bit, group 64 | Apache 2.0 | 2,75x |
| z-lab/gemma-4-31B-it-DFlash | 1,54B | Drafter DFlash | BF16 | no disponible | 2,85x |
| Drafter asistente de Google (VLM MTP) | no disponible | Drafter MTP | no disponible | no disponible | 2,35x |
| Drafter DFlash 4-bit (misma familia) | 1,54B | Drafter DFlash | Afín 4-bit | Apache 2.0 | 2,7x |

El drafter BF16 supera al asistente de Google entre un 13 y un 19% en todos los targets; las versiones cuantizadas lo igualan aproximadamente. Frente al BF16, el 8-bit decodifica entre un 3 y un 17% mas lento a cambio de 1,4 a 2,2 GB menos de memoria.

## Limitaciones y advertencias

- No es un modelo generativo: no puede usarse de forma autonoma, requiere siempre un target Gemma-4-31B-IT.
- La tasa de aceptacion puede bajar al emparejarlo con fine-tunes (abliterated, uncensored) distintos del Gemma-4-31B-IT original.
- Las ganancias dependen del prompt: aproximadamente 1,5x a 2x en prosa y hasta 3,6x en codigo y matematicas.
- La cuantizacion 8-bit es entre un 3 y un 17% mas lenta que el BF16, con una sola ejecucion por configuracion en las mediciones, por lo que la variabilidad no esta caracterizada.
- Requiere oMLX 0.8.6 o superior; no es compatible con otros runtimes sin conversion.
- No se puede combinar con VLM MTP en oMLX: hay que elegir un unico metodo de especulacion.
- Idiomas soportados y sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero el modelo target Gemma-4-31B-IT tiene su propia licencia que debe respetarse.

## Enlaces

- Hugging Face: https://huggingface.co/exalandru/Gemma-4-31B-IT-DFlash-MLX-8bit
- Modelo base: https://huggingface.co/z-lab/gemma-4-31B-it-DFlash
- Modelo target recomendado: https://huggingface.co/exa-quants/Gemma-4-31B-IT-Heretic-ARA-oQ8e
- Variante oQ6e: https://huggingface.co/exa-quants/Gemma-4-31B-IT-Heretic-ARA-oQ6e
- Variante oQ4e: https://huggingface.co/exa-quants/Gemma-4-31B-IT-Heretic-ARA-oQ4e
- Gemma-4-31B-IT original: https://huggingface.co/google/gemma-4-31B-it
- oMLX: https://github.com/jundot/omlx
- Paper DFlash: https://arxiv.org/abs/2602.06036
