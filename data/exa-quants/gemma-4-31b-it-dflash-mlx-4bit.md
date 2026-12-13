# exa-quants/Gemma-4-31B-IT-DFlash-MLX-4bit

## Resumen

Gemma-4-31B-IT-DFlash-MLX-4bit es un modelo borrador (drafter) de decodificación especulativa, publicado por exa-quants, que acelera la inferencia de Gemma-4-31B-IT en el runtime oMLX sobre hardware Apple Silicon. No es un modelo de chat autonomo: es un componente auxiliar que propone bloques de hasta 16 tokens candidatos que el modelo objetivo verifica en una sola pasada, descartando los que no acepta. El resultado es una salida identica a la de Gemma-4-31B-IT, pero con mayor velocidad de decodificacion.

Se trata de una cuantizacion afina a 4 bits (group size 64) del drafter original z-lab/gemma-4-31B-it-DFlash, un modelo de difusion de bloques (DFlash) de 5 capas y 1.535.967.488 parametros que lee las capas 1, 12, 23, 35, 46 y 57 del modelo objetivo y reutiliza sus embeddings, cabeza de salida y tokenizador. El checkpoint ocupa 864 MB en disco, frente a los 3072 MB del original en BF16.

Su relevancia es practica: permite obtener aceleraciones de entre 2,1x y 2,85x sobre la decodificacion sin especulacion en un M3 Ultra, con una penalizacion de velocidad de solo el 3-17% respecto al drafter en BF16, a cambio de 1,4-2,2 GB menos de memoria. Esta pensado para emparejarse con la familia de cuantizaciones oQ4e/oQ6e/oQ8e de exa-quants sobre Gemma-4-31B-IT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash (difusion de bloques para decodificacion especulativa); 5 capas (4 de ventana deslizante, 1 de atencion completa) |
| Parametros totales | 1.535.967.488 (1,54B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (hereda el contexto del modelo objetivo Gemma-4-31B-IT) |
| Tipos de cuantizacion | Afina 4-bit, group size 64 (pesos lineales); normas en BF16 |
| Idiomas soportados | no disponible (heredados del tokenizador de Gemma-4-31B-IT) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El modelo es un drafter de difusion de bloques DFlash disenado para especulacion en Gemma-4-31B-IT. Consta de 5 capas: cuatro con atencion de ventana deslizante y una con atencion completa. Lee las activaciones de las capas 1, 12, 23, 35, 46 y 57 del modelo objetivo y propone bloques de 16 tokens de una sola vez, que el modelo grande verifica en una pasada. Reutiliza los embeddings, la cabeza de salida y el tokenizador del objetivo, por lo que no incorpora vocabulario propio.

El drafter original fue entrenado por z-lab sobre Gemma-4-31B-IT original. Segun la model card, z-lab reporta una longitud de aceptacion de 4,2 tokens (MT-Bench) a 8,6 tokens (MATH-500) por paso de verificacion, y hasta 5,8x de aceleracion con concurrencia 1 medida en vLLM sobre una NVIDIA B300. Esta version concreta es una cuantizacion afina a 4 bits realizada por exa-quants con el mismo esquema que oMLX aplica al cuantizar el drafter en tiempo de carga, pero guardada de antemano. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa en oMLX; no es un modelo de chat autonomo.
- Propuesta de bloques de 16 tokens por paso, verificados por el modelo objetivo.
- Preserva exactamente las respuestas del modelo objetivo (misma salida palabra por palabra).
- Compatible con cualquier nivel de cuantizacion de google/gemma-4-31B-it y sus fine-tunes.
- Funciona con fine-tunes del objetivo (abliterated, uncensored), aunque la aceptacion puede ser menor que la reportada por z-lab.
- No soporta tool calling, agentes ni vision por si mismo; esas capacidades dependen del modelo objetivo.
- Requiere oMLX 0.8.6 o superior y que el metodo VLM MTP este desactivado (oMLX ejecuta un solo metodo de especulacion a la vez).

## Casos de uso

- Aceleracion de inferencia local en Apple Silicon: desplegar Gemma-4-31B-IT (en oQ4e, oQ6e u oQ8e) junto a este drafter en oMLX para reducir la latencia de decodificacion entre 2,1x y 2,85x en un M3 Ultra.
- Generacion de codigo interactiva: en prompts de codigo la aceleracion puede llegar a 3,6x, lo que resulta adecuado para asistentes de programacion en local con bucles de edicion rapidos.
- Razonamiento matematico y explicaciones largas: con aceptacion de hasta 8,6 tokens por paso en MATH-500, reduce el tiempo de respuestas extensas en tareas de analisis.
- Servicio de chat en produccion sobre hardware Apple: al mantener la salida identica al modelo objetivo, permite acelerar sin cambiar la calidad ni el comportamiento del sistema.
- Evaluacion y comparacion de metodos de especulacion: sirve para medir DFlash frente al assistant drafter de Google (VLM MTP) en el mismo objetivo, con diferencias de 13-19% a favor de DFlash en BF16.
- Despliegue con restricciones de memoria: la version 4-bit ocupa 864 MB frente a 3072 MB en BF16, util en equipos con memoria unificada limitada donde el objetivo ya consume gran parte del presupuesto.

## Benchmarks y rendimiento

Rendimiento medido en oMLX 0.8.6rc1 sobre un M3 Ultra, peticion unica, greedy, 3 prompts (codigo, explicacion, matematicas), media de tok/s de decodificacion sobre 448 tokens, una ejecucion por configuracion. Cache KV cuantizada a afina 8-bit salvo en las filas marcadas con ¹. Objetivo: Gemma-4-31B-IT-Heretic-ARA en cuantizaciones oQe.

| Configuracion | oQ8e | oQ6e | oQ4e |
|---|---:|---:|---:|
| Sin especulacion | 18 (1,0x) | 21 (1,0x) | 26 (1,0x) |
| Sin especulacion, cache KV sin comprimir¹ | 19 | 23 | 29 |
| Assistant drafter de Google (VLM MTP)¹ | 45 (2,35x) | 50 (2,2x) | 53 (1,8x) |
| DFlash, drafter BF16 | 50 (2,85x) | 57 (2,7x) | 62 (2,4x) |
| DFlash, drafter 8-bit | 48 (2,75x) | 51 (2,4x) | 57 (2,2x) |
| DFlash, drafter 6-bit | 49 (2,75x) | 48 (2,25x) | 56 (2,15x) |
| DFlash, drafter 4-bit | 48 (2,7x) | 49 (2,35x) | 54 (2,1x) |

Datos de aceptacion reportados por z-lab para el drafter original: 4,2 tokens por paso en MT-Bench y 8,6 en MATH-500; hasta 5,8x de aceleracion con concurrencia 1 en vLLM sobre NVIDIA B300.

## Requisitos de hardware

- VRAM/memoria: 864 MB para el drafter en 4-bit (frente a 3072 MB en BF16); se suma a la memoria del modelo objetivo Gemma-4-31B-IT.
- Hardware de referencia: Apple Silicon; las mediciones se hicieron en un M3 Ultra con memoria unificada.
- GPU NVIDIA: el drafter original se evaluo en vLLM sobre una B300, pero esta version esta empaquetada para MLX y no es directamente usable en CUDA.
- Consumer GPU: no aplica de forma nativa; el formato MLX esta orientado a Mac. No se dispone de datos de ejecucion en RTX 4090 u otras GPU consumer.
- Despliegue: oMLX 0.8.6 o superior (requiere desactivar VLM MTP y activar DFlash). No se indica soporte para llama.cpp, Ollama, TGI o vLLM en esta version.
- Latencia/throughput: 48-62 tok/s de decodificacion en M3 Ultra segun cuantizacion del objetivo y del drafter (ver tabla de benchmarks).
- Compresion de cache KV: oMLX no puede combinar el assistant drafter con compresion de cache KV; DFlash si funciona con cache KV afina 8-bit.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-31B-IT-DFlash-MLX-4bit (este) | 1,54B | Drafter DFlash, MLX 4-bit | no disponible | Apache 2.0 | Hugging Face, exa-quants |
| z-lab/gemma-4-31B-it-DFlash | 1,54B | Drafter DFlash, BF16 | no disponible | no disponible | Hugging Face, z-lab |
| Assistant drafter de Google (VLM MTP) | no disponible | Drafter MTP integrado en oMLX | no disponible | no disponible | Incluido en oMLX |
| Qwen4 drafter (mencionado en la card) | no disponible | Drafter para objetivo Qwen | no disponible | no disponible | no disponible |

En rendimiento, el drafter BF16 supera al assistant drafter de Google entre un 13% y un 19% en todos los objetivos; las versiones cuantizadas de este checkpoint lo igualan aproximadamente. Frente al drafter de Qwen4, la card senala que este es mas rapido en BF16, mientras que las versiones cuantizadas decodifican entre un 3% y un 17% mas lento.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el modelo objetivo Gemma-4-31B-IT y el runtime oMLX 0.8.6 o superior.
- La aceptacion puede degradarse al emparejarlo con fine-tunes (abliterated, uncensored) respecto a las cifras de z-lab sobre el modelo original.
- Las versiones cuantizadas decodifican entre un 3% y un 17% mas lento que el drafter BF16, a cambio de 1,4-2,2 GB menos de memoria.
- Las mediciones son de una sola ejecucion por configuracion en un M3 Ultra; no hay datos de concurrencia, otros equipos ni otros prompts.
- No se puede combinar con VLM MTP ni con compresion de cache KV en el caso del assistant drafter de Google.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni idiomas soportados; dependen del modelo objetivo.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base z-lab y de Gemma-4-31B-IT antes de desplegar en produccion.
- El formato MLX limita su uso a Apple Silicon; no hay pesos GGUF ni safetensors compatibles con CUDA en este repo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/exa-quants/Gemma-4-31B-IT-DFlash-MLX-4bit
- Modelo base (z-lab): https://huggingface.co/z-lab/gemma-4-31B-it-DFlash
- Objetivo recomendado (oQ4e): https://huggingface.co/exa-quants/Gemma-4-31B-IT-Heretic-ARA-oQ4e
- Objetivo oQ8e: https://huggingface.co/exa-quants/Gemma-4-31B-IT-Heretic-ARA-oQ8e
- Objetivo oQ6e: https://huggingface.co/exa-quants/Gemma-4-31B-IT-Heretic-ARA-oQ6e
- Modelo objetivo original: https://huggingface.co/google/gemma-4-31B-it
- Runtime oMLX: https://github.com/jundot/omlx
- Paper DFlash: https://arxiv.org/abs/2602.06036
