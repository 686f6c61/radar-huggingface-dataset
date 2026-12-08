# exalandru/Gemma-4-31B-IT-DFlash-MLX-8bit

## Resumen

Gemma-4-31B-IT-DFlash-MLX-8bit es una cuantizacion en 8 bits del drafter DFlash de z-lab para el modelo Gemma-4-31B-IT de Google, publicada por el usuario exalandru en formato MLX. No se trata de un modelo generativo autonomo, sino de un modelo auxiliar de decodificacion especulativa (speculative decoding) que acelera la inferencia del modelo objetivo Gemma-4-31B-IT sin alterar sus respuestas. El drafter propone bloques de 16 tokens que el modelo grande verifica en una sola pasada, conservando unicamente los que acepta.

El checkpoint pesa 1.632 MB en cuantizacion afina de 8 bits con group size 64, frente a los 3.072 MB del original en BF16, y contiene 1.535.967.488 parametros. Esta disenado para ejecutarse dentro de oMLX (version 0.8.6 o superior) en hardware Apple Silicon, y se empareja con cualquier cuantizacion de google/gemma-4-31B-it o de sus fine-tunes, aunque esta dimensionado especificamente para Gemma-4-31B-IT-Heretic-ARA-oQ8e.

Su relevancia practica reside en el ahorro de latencia: en las mediciones del autor sobre un M3 Ultra, la decodificacion pasa de 18 tok/s sin especulacion a 48 tok/s con este drafter en 8 bits sobre el objetivo oQ8e, lo que supone una aceleracion de 2,75x manteniendo respuestas identicas palabra por palabra. Es, por tanto, una pieza de infraestructura de inferencia mas que un modelo para uso directo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash block-diffusion drafter (5 capas: 4 de sliding-window y 1 de atencion completa) sobre Gemma-4-31B-IT |
| Parametros totales | 1.535.967.488 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo objetivo) |
| Tipos de cuantizacion | Afina 8 bits, group size 64 (repo publicado); el autor referencia variantes de 4 y 6 bits del drafter en sus mediciones |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria MLX) |

## Arquitectura y entrenamiento

El drafter original de z-lab es un modelo de difusion por bloques (block-diffusion) de 5 capas, cuatro de ellas con atencion de ventana deslizante y una con atencion completa. Lee las activaciones de las capas 1, 12, 23, 35, 46 y 57 del modelo objetivo y propone bloques de 16 tokens de forma paralela, en lugar de token a token. Reutiliza los embeddings, la cabeza de salida y el tokenizador de Gemma-4-31B-IT, de modo que su huella de parametros se concentra en las capas lineales.

La cuantizacion aplicada en este repositorio afecta a las 36 capas lineales (fc, atencion q/k/v/o y MLP gate/up/down) en formato afino de 8 bits con group size 64, mientras que las normas (0,13 MB) se mantienen en BF16. Segun el autor, casi todo el peso del drafter reside en capas lineales, por lo que el tamano escala de forma casi lineal con el nivel de bits. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens utilizados ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Decodificacion especulativa: propone bloques de 16 tokens que el modelo objetivo verifica en una sola pasada, conservando los aceptados.
- Aceleracion de inferencia sin alteracion de la salida: las respuestas son identicas a las de Gemma-4-31B-IT ejecutado en solitario.
- Compatibilidad con el modelo objetivo google/gemma-4-31B-it y con sus fine-tunes (incluidas versiones abliterated o uncensored), aunque la tasa de aceptacion puede reducirse en estos ultimos.
- Integracion con oMLX 0.8.6 o superior mediante el mecanismo DFlash, alternativo al drafter asistente VLM MTP de Google.
- Longitud de aceptacion reportada por z-lab: 4,2 tokens por paso de verificacion en MT-Bench y 8,6 en MATH-500.
- No es un modelo de generacion autonoma: no responde prompts por si mismo ni soporta tool calling, agentes o capacidades multimodales de forma directa.

## Casos de uso

- Aceleracion de inferencia local en Apple Silicon: desplegar Gemma-4-31B-IT en oMLX con este drafter reduce la latencia de decodificacion entre 1,5x y 3,6x segun el tipo de prompt, lo que hace viable su uso interactivo en un M3 Ultra.
- Generacion de codigo en estaciones de trabajo Mac: el autor reporta hasta 3,6x de aceleracion en prompts de codigo y matematicas, escenarios donde el drafter acierta mas tokens por bloque.
- Asistentes conversacionales de baja latencia: con una aceleracion de aproximadamente 1,5x a 2x en prosa, mejora la fluidez percibida en chat multi-turno sin cambiar el contenido de las respuestas.
- Evaluacion de fine-tunes de Gemma-4-31B-IT: permite comparar variantes (abliterated, uncensored) con mayor velocidad de muestreo, asumiendo una posible caida en la tasa de aceptacion.
- Servicio de inferencia con restricciones de memoria: la version de 8 bits ocupa 1.632 MB frente a 3.072 MB en BF16, lo que libera entre 1,4 y 2,2 GB de memoria a costa de un 3 a 17% menos de velocidad de decodificacion.
- Pipelines de generacion por lotes en local: al reducir el coste por token decodificado, abarata tareas de sintesis o reescritura de texto ejecutadas en hardware Apple.
- Investigacion sobre decodificacion especulativa: sirve como referencia practica para medir tasas de aceptacion y speedups de un drafter de difusion por bloques en MLX.

## Benchmarks y rendimiento

Mediciones del autor en oMLX 0.8.6rc1 sobre un M3 Ultra, peticion unica, decodificacion greedy, 3 prompts (codigo, explicacion, matematicas), media de tok/s sobre 448 tokens, una ejecucion por configuracion. Cache KV cuantizada a afino 8 bits salvo en las filas marcadas con 1. Objetivo: Gemma-4-31B-IT-Heretic-ARA en cuantizaciones oQe.

| Configuracion | oQ8e | oQ6e | oQ4e |
|---|---:|---:|---:|
| Sin especulacion | 18 (1,0x) | 21 (1,0x) | 26 (1,0x) |
| Sin especulacion, cache KV sin comprimir¹ | 19 | 23 | 29 |
| Drafter asistente de Google (VLM MTP)¹ | 45 (2,35x) | 50 (2,2x) | 53 (1,8x) |
| DFlash, drafter BF16 | 50 (2,85x) | 57 (2,7x) | 62 (2,4x) |
| DFlash, drafter 8 bits | 48 (2,75x) | 51 (2,4x) | 57 (2,2x) |
| DFlash, drafter 6 bits | 49 (2,75x) | 48 (2,25x) | 56 (2,15x) |
| DFlash, drafter 4 bits | 48 (2,7x) | 49 (2,35x) | 54 (2,1x) |

¹ oMLX no puede combinar el drafter asistente con compresion de cache KV, por lo que se ejecuta con cache sin comprimir; su speedup es relativo a la fila sin especulacion y sin compresion.

Datos adicionales aportados por el autor: la aceleracion oscila entre 1,5x y 2x en prosa y llega hasta 3,6x en codigo y matematicas. A diferencia del drafter de Qwen4, este es mas rapido en BF16; las versiones cuantizadas decodifican entre un 3 y un 17% mas lento. El drafter en BF16 supera al asistente de Google entre un 13 y un 19% en todos los objetivos, mientras que las versiones cuantizadas lo igualan aproximadamente. z-lab reporta una longitud de aceptacion de 4,2 (MT-Bench) a 8,6 (MATH-500) tokens por paso de verificacion y hasta 5,8x de speedup con concurrencia 1 en vLLM sobre una NVIDIA B300.

## Requisitos de hardware

- VRAM o memoria unificada: 1.632 MB para el drafter en 8 bits, adicionales a los del modelo objetivo Gemma-4-31B-IT.
- Hardware de referencia: Apple Silicon; las mediciones del autor se realizaron en un M3 Ultra.
- GPU NVIDIA: el drafter original de z-lab se midio en vLLM sobre una NVIDIA B300, pero esta version MLX esta pensada para el runtime oMLX en Apple Silicon.
- Cabe en GPU de consumo: no disponible para esta variante MLX; el requisito depende del modelo objetivo de 31B, no del drafter.
- Despliegue: oMLX 0.8.6 o superior, con VLM MTP desactivado, DFlash activado y la cuantizacion del drafter desactivada en la carga (el checkpoint ya viene cuantizado).
- Latencia y throughput: entre 48 y 57 tok/s de decodificacion en el M3 Ultra segun el objetivo (oQ8e a oQ4e) con el drafter en 8 bits, frente a 18-26 tok/s sin especulacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-31B-IT-DFlash-MLX-8bit (este) | 1,54B | no disponible | 2,75x sobre oQ8e, 2,4x sobre oQ6e, 2,2x sobre oQ4e | Apache 2.0 | Hugging Face, MLX |
| z-lab/gemma-4-31B-it-DFlash (BF16) | 1,54B | no disponible | 2,85x sobre oQ8e, 2,7x sobre oQ6e, 2,4x sobre oQ4e; hasta 5,8x en vLLM sobre B300 | no disponible | Hugging Face |
| Drafter asistente de Google (VLM MTP) | no disponible | no disponible | 2,35x sobre oQ8e, 2,2x sobre oQ6e, 1,8x sobre oQ4e | no disponible | Integrado en oMLX |
| Drafter de Qwen4 (referencia del autor) | no disponible | no disponible | Mas rapido en version cuantizada que en BF16, a diferencia de este | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo autonomo: solo funciona como drafter junto a Gemma-4-31B-IT y requiere oMLX 0.8.6 o superior.
- La tasa de aceptacion puede degradarse al emparejarlo con fine-tunes (abliterated, uncensored) distintos del modelo original sobre el que fue entrenado.
- El rendimiento medido corresponde a una unica ejecucion por configuracion en un M3 Ultra; no hay datos de concurrencia ni de otras plataformas para esta variante MLX.
- La version en 8 bits decodifica entre un 3 y un 17% mas lento que el drafter en BF16, a cambio de 1,4 a 2,2 GB menos de memoria.
- No se puede combinar con el drafter asistente VLM MTP de Google en oMLX; hay que elegir un unico metodo de especulacion.
- No hay informacion publicada sobre sesgos, riesgo de alucinacion ni composicion del dataset de entrenamiento del drafter original.
- Idiomas soportados no disponibles; dependen del modelo objetivo.
- Licencia Apache 2.0 permite uso comercial, pero el modelo objetivo Gemma-4-31B-IT se rige por su propia licencia, que debe verificarse por separado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/exalandru/Gemma-4-31B-IT-DFlash-MLX-8bit
- Modelo base (drafter original): https://huggingface.co/z-lab/gemma-4-31B-it-DFlash
- Modelo objetivo recomendado: https://huggingface.co/exalandru/Gemma-4-31B-IT-Heretic-ARA-oQ8e
- Modelo objetivo original: https://huggingface.co/google/gemma-4-31B-it
- Runtime oMLX: https://github.com/jundot/omlx
- Paper de DFlash: https://arxiv.org/abs/2602.06036
