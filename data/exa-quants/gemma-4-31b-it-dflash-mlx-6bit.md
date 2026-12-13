# exa-quants/Gemma-4-31B-IT-DFlash-MLX-6bit

## Resumen

Gemma-4-31B-IT-DFlash-MLX-6bit es una cuantización en 6 bits del drafter DFlash de z-lab, publicada por exa-quants para su uso con el runtime oMLX en hardware Apple Silicon. No es un modelo generativo autónomo: es un modelo auxiliar de decodificación especulativa por bloques (block-diffusion) que predice hasta 15-16 tokens de golpe para que el modelo objetivo Gemma-4-31B-IT los verifique en una sola pasada. El resultado es una aceleración de la inferencia sin alterar la salida del modelo grande.

El drafter original tiene 5 capas (4 de ventana deslizante y 1 de atención completa) y 1.540 millones de parámetros, y consume las activaciones de las capas 1, 12, 23, 35, 46 y 57 del objetivo, reutilizando además sus embeddings, cabeza de salida y tokenizador. Esta versión cuantizada ocupa 1.248 MB frente a los 3.072 MB del original en BF16, gracias a una cuantización afín de 6 bits con group size 64 aplicada a las 36 capas lineales.

Es relevante porque permite ejecutar Gemma-4-31B-IT en Macs con memoria unificada a velocidades entre 1,5x y 3,6x superiores según el tipo de prompt, manteniendo respuestas idénticas palabra por palabra. La licencia Apache 2.0 y el formato MLX lo hacen directamente desplegable en oMLX 0.8.6 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash block-diffusion drafter (5 capas: 4 sliding-window, 1 full attention) sobre transformer |
| Parametros totales | 1.535.967.488 (1,54B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (hereda del objetivo Gemma-4-31B-IT) |
| Tipos de cuantizacion | Afín 6 bits, group size 64 (36 capas lineales); normas en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |
| Tamano del repo | 1,2 GB |
| Tamano de pesos | 1.248 MB (BF16 original: 3.072 MB) |
| Modelo base | z-lab/gemma-4-31B-it-DFlash (revision eabd6483) |
| Libreria | mlx |
| Runtime requerido | oMLX 0.8.6 o superior |

## Arquitectura y entrenamiento

El modelo es un drafter de decodificación especulativa basado en difusión por bloques. Consta de 5 capas transformer, de las cuales 4 usan atención de ventana deslizante y 1 atención completa. Lee las activaciones de las capas 1, 12, 23, 35, 46 y 57 del modelo objetivo Gemma-4-31B-IT y propone bloques de 16 tokens que el modelo grande verifica en una única pasada, conservando únicamente los tokens aceptados. Reutiliza los embeddings, la cabeza de salida y el tokenizador del objetivo, lo que explica su reducido tamaño.

El entrenamiento se realizó sobre el Gemma-4-31B-IT original. z-lab reporta una longitud de aceptación de 4,2 tokens por paso de verificación en MT-Bench y de 8,6 en MATH-500, con hasta 5,8x de aceleración a concurrencia 1 medida en vLLM sobre una NVIDIA B300. No se dispone de información sobre el volumen de tokens de entrenamiento ni sobre el uso de RLHF o DPO en la información proporcionada. Esta versión de exa-quants no reentrena el modelo: solo aplica cuantización afín de 6 bits con group size 64 a las 36 capas lineales, manteniendo las normas en BF16.

## Capacidades

- Predicción especulativa de bloques de 16 tokens para acelerar la decodificación del modelo objetivo Gemma-4-31B-IT.
- Verificación en una sola pasada por parte del modelo grande, con salida idéntica palabra por palabra a la de Gemma-4-31B-IT sin especulación.
- Compatibilidad con cualquier nivel de cuantización de google/gemma-4-31B-it y con fine-tunes del mismo (incluidas versiones abliterated o uncensored), aunque la tasa de aceptación puede ser menor en estos últimos.
- Funcionamiento con decodificación greedy; las métricas publicadas se midieron en ese modo.
- No soporta tool calling, agentes, visión ni audio por sí mismo: esas capacidades dependen del modelo objetivo.
- Capacidades multilingües heredadas del tokenizador y embeddings del objetivo; no se detallan idiomas específicos.

## Casos de uso

- Aceleración de asistentes conversacionales en local sobre Mac: el drafter permite responder con el mismo texto que Gemma-4-31B-IT pero entre 1,5x y 2x más rápido en prosa, ideal para chatbots de escritorio con memoria unificada limitada.
- Generación de código en el IDE: en prompts de código la aceleración alcanza hasta 3,6x, lo que reduce la latencia percibida en autocompletado y generación de funciones.
- Resolución de problemas matemáticos interactivos: con aceptación de hasta 8,6 tokens por paso en MATH-500, resulta adecuado para tutoring o cálculo paso a paso con retroalimentación rápida.
- Despliegue de Gemma-4-31B-IT en estaciones de trabajo Apple Silicon: al ocupar solo 1,2 GB adicionales, permite mantener el objetivo en cuantizaciones oQ8e, oQ6e u oQ4e sin agotar la memoria unificada.
- Evaluación de fine-tunes de Gemma-4-31B-IT: sirve para comparar latencia y calidad de variantes abliterated o uncensored manteniendo la misma velocidad de decodificación base.
- Prototipado de pipelines de decodificación especulativa: útil para investigadores que quieran medir tasas de aceptación y speedup en oMLX antes de integrar el drafter en producción.
- Servicio de inferencia mono-usuario de baja concurrencia: los mayores beneficios se obtienen a concurrencia 1, típico de entornos de desarrollo o demos locales.

## Benchmarks y rendimiento

Rendimiento medido en oMLX 0.8.6rc1 sobre un M3 Ultra, petición única, greedy, 3 prompts (código, explicación, matemáticas), media de tok/s de decodificación sobre 448 tokens, una ejecución por configuración. Objetivo: quants oQe de Gemma-4-31B-IT-Heretic-ARA.

| Configuracion | oQ8e | oQ6e | oQ4e |
|---|---:|---:|---:|
| Sin especulacion | 18 (1,0x) | 21 (1,0x) | 26 (1,0x) |
| Sin especulacion, KV cache sin comprimir | 19 | 23 | 29 |
| Drafter asistente de Google (VLM MTP) | 45 (2,35x) | 50 (2,2x) | 53 (1,8x) |
| DFlash, drafter BF16 | 50 (2,85x) | 57 (2,7x) | 62 (2,4x) |
| DFlash, drafter 8 bits | 48 (2,75x) | 51 (2,4x) | 57 (2,2x) |
| DFlash, drafter 6 bits | 49 (2,75x) | 48 (2,25x) | 56 (2,15x) |
| DFlash, drafter 4 bits | 48 (2,7x) | 49 (2,35x) | 54 (2,1x) |

Datos adicionales reportados por el autor: la aceleración oscila entre 1,5x y 2x en prosa y hasta 3,6x en código y matemáticas; el drafter en BF16 supera al drafter asistente de Google entre un 13% y un 19% en todos los objetivos, mientras que las versiones cuantizadas lo igualan aproximadamente. Las versiones cuantizadas decodifican entre un 3% y un 17% más lento que BF16, a cambio de 1,4 a 2,2 GB menos de memoria. z-lab reporta para el original una longitud de aceptación de 4,2 (MT-Bench) a 8,6 (MATH-500) y hasta 5,8x de speedup a concurrencia 1 en vLLM sobre NVIDIA B300.

## Requisitos de hardware

- VRAM/memoria adicional: 1,2 GB para este drafter en 6 bits (frente a 3,0 GB en BF16).
- Hardware objetivo: Apple Silicon con memoria unificada; las métricas publicadas se obtuvieron en un M3 Ultra.
- GPU NVIDIA no soportadas por esta versión: el formato es MLX y requiere oMLX, no vLLM ni TGI.
- Cabe en cualquier Mac con memoria suficiente para el modelo objetivo de 31B más 1,2 GB adicionales para el drafter.
- Despliegue: exclusivamente mediante oMLX 0.8.6 o superior, con VLM MTP desactivado y DFlash activado.
- Latencia y throughput: 48-56 tok/s en oQ6e/oQ4e con drafter de 6 bits en M3 Ultra; hasta 3,6x sobre la línea base sin especulación según el tipo de prompt.
- No compatible con cuantización del drafter en tiempo de carga: el checkpoint ya está cuantizado y la opción de cuantización del drafter debe quedar desactivada.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-31B-IT-DFlash-MLX-6bit (este) | 1,54B | MLX 6 bits | Apache 2.0 | Drafter DFlash cuantizado | Hugging Face, oMLX |
| z-lab/gemma-4-31B-it-DFlash | 1,54B | BF16 | no disponible en la informacion | Drafter DFlash original | Hugging Face, vLLM |
| Drafter asistente de Google (VLM MTP) | no disponible | integrado en Gemma | no disponible en la informacion | MTP multimodal | Runtime de Google |
| Drafter Qwen4 (mencionado por el autor) | no disponible | MLX | no disponible en la informacion | Decodificacion especulativa | oMLX |

El drafter BF16 de z-lab es la referencia de calidad y velocidad máxima; esta versión sacrifica entre un 3% y un 17% de velocidad a cambio de 1,4-2,2 GB menos de memoria. Frente al drafter asistente de Google, las versiones cuantizadas quedan aproximadamente a la par, mientras que el BF16 lo supera entre un 13% y un 19%.

## Limitaciones y advertencias

- No es un modelo autónomo: sin el objetivo Gemma-4-31B-IT no genera respuestas útiles.
- La tasa de aceptación puede degradarse al emparejarlo con fine-tunes (abliterated, uncensored) distintos del Gemma-4-31B-IT original.
- Solo funciona en oMLX 0.8.6 o superior y en hardware Apple Silicon; no hay soporte para CUDA, vLLM, llama.cpp ni Ollama.
- No se puede combinar con VLM MTP: oMLX ejecuta un solo método de especulación a la vez.
- Las métricas publicadas corresponden a una única ejecución por configuración y a decodificación greedy, por lo que la variabilidad entre ejecuciones no está cuantificada.
- La aceleración depende fuertemente del prompt: menor en prosa, mayor en código y matemáticas.
- No se dispone de información sobre sesgos, riesgo de alucinación ni idiomas soportados específicos de este drafter; estos aspectos dependen del modelo objetivo.
- La licencia Apache 2.0 permite uso comercial, pero el modelo objetivo Gemma-4-31B-IT tiene sus propias condiciones que deben respetarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/exa-quants/Gemma-4-31B-IT-DFlash-MLX-6bit
- Modelo base: https://huggingface.co/z-lab/gemma-4-31B-it-DFlash
- Modelo objetivo recomendado: https://huggingface.co/exa-quants/Gemma-4-31B-IT-Heretic-ARA-oQ6e
- Objetivo original: https://huggingface.co/google/gemma-4-31B-it
- Runtime oMLX: https://github.com/jundot/omlx
- Paper DFlash: https://arxiv.org/abs/2602.06036
