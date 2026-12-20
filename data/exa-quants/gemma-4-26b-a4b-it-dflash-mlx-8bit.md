# exa-quants/Gemma-4-26B-A4B-IT-DFlash-MLX-8bit

## Resumen

Gemma-4-26B-A4B-IT-DFlash-MLX-8bit es una cuantizacion affine de 8 bits (group size 64) del drafter DFlash de z-lab para Gemma 4 26B-A4B IT, empaquetada en formato MLX por exa-quants para su uso en oMLX. No es un modelo generativo autonomo: es un modelo auxiliar de decodificacion especulativa que propone bloques de 16 tokens que el modelo objetivo (Gemma 4 26B-A4B IT) verifica en una sola pasada, manteniendo exactamente las mismas respuestas que la inferencia sin especulacion pero con mayor velocidad.

El drafter original tiene 5 capas densas (4 de ventana deslizante y 1 de atencion completa) con 430M de parametros, lee las capas 1, 6, 11, 17, 22 y 27 del modelo objetivo y reutiliza sus embeddings, cabeza de salida y tokenizador. La cuantizacion ocupa 457 MB frente a los 859 MB del BF16 original, con un error relativo maximo del 0.9% en los tensores cuantizados y todos los tensores BF16 (norms) byte-identicos al original.

Su relevancia radica en que permite acelerar la inferencia de Gemma 4 26B-A4B IT en hardware Apple con oMLX 0.8.6 o superior, con un checkpoint pre-cuantizado que evita la cuantizacion en tiempo de carga. z-lab reporta entre 1.8x y 3.6x de speedup en vLLM sobre NVIDIA B300 con thinking activado, aunque la velocidad de esta release concreta en MLX no ha sido medida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (drafter DFlash de difusion por bloques, 5 capas: 4 sliding-window + 1 full attention) |
| Parametros totales | 430M (drafter original) |
| Parametros activos | No aplica (modelo denso; el 26B-A4B del nombre corresponde al modelo objetivo, no a este checkpoint) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Affine 8-bit, group size 64 (36 capas lineales: fc, attention q/k/v/o, MLP gate/up/down); norms en BF16 |
| Idiomas soportados | No disponible (hereda el tokenizador del modelo objetivo) |
| Licencia | Apache 2.0 (heredada de Gemma 4) |
| Formato de pesos | safetensors (MLX), 457 MB (BF16 original: 859 MB) |

## Arquitectura y entrenamiento

El drafter DFlash es un modelo de difusion por bloques que predice 16 tokens simultaneamente en cada paso de especulacion. Consta de 5 capas densas: 4 con atencion de ventana deslizante y 1 con atencion completa. Lee las activaciones de las capas 1, 6, 11, 17, 22 y 27 del modelo objetivo Gemma 4 26B-A4B IT y comparte con el sus embeddings, cabeza de salida y tokenizador, lo que reduce drasticamente su huella de parametros (430M).

La cuantizacion de esta release aplica affine 8-bit con group size 64 a las 36 capas lineales (fc, q/k/v/o y gate/up/down del MLP), manteniendo los norms en BF16. El layout coincide con el que produce oMLX al cuantizar el drafter en tiempo de carga, pero guardado de antemano. Todos los tensores BF16 son byte-identicos a los de z-lab y el error relativo maximo de los tensores cuantizados es del 0.9%. La precision del drafter solo afecta a la tasa de aceptacion de las propuestas, nunca a la salida final del modelo objetivo.

No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, ni si se aplicaron tecnicas de RLHF o DPO al drafter. El paper de DFlash (arXiv:2602.06036) contiene los detalles del metodo.

## Capacidades

- Decodificacion especulativa por bloques: propone bloques de 16 tokens que el modelo objetivo verifica en una sola pasada.
- Aceleracion de inferencia sin alterar la salida: las respuestas son identicas a las de Gemma 4 26B-A4B IT sin especulacion.
- Integracion con oMLX (version 0.8.6 o superior) como drafter configurable.
- Compatibilidad con cualquier cuantizacion o fine-tune de Gemma 4 26B-A4B IT (aunque la tasa de aceptacion puede bajar en fine-tunes como versiones abliterated o uncensored).
- No es un modelo autonomo: no genera texto por si mismo, no soporta tool calling, agentes ni capacidades multilingues propias. Todas esas capacidades dependen del modelo objetivo.

## Casos de uso

- Aceleracion de inferencia local en Apple Silicon: desplegar Gemma 4 26B-A4B IT en oMLX con este drafter para reducir la latencia por token en tareas de generacion de texto, aprovechando que el checkpoint ya viene cuantizado y no requiere cuantizacion en carga.
- Servicio de chat interactivo con thinking activado: el drafter obtiene sus mejores tasas de aceptacion (hasta 8.6 tokens por paso en MATH-500) en tareas de razonamiento con cadenas de pensamiento largas, donde la especulacion amortiza mejor el coste de verificacion.
- Generacion de codigo asistida en IDE local: al mantener identicas las respuestas del modelo objetivo, se puede usar en pipelines donde la reproducibilidad de la salida es requisito, ganando velocidad en la generacion de bloques de codigo.
- Evaluacion de fine-tunes de Gemma 4 26B-A4B IT: el drafter empareja con versiones abliterated o uncensored del objetivo, permitiendo acelerar pruebas comparativas entre fine-tunes en hardware Apple.
- Reduccion de coste en inferencia batch de baja concurrencia: z-lab reporta 1.8x a 3.6x de speedup a concurrencia 1 en vLLM; en oMLX el patron de uso es similar para cargas de un solo usuario.
- Prototipado de aplicaciones de razonamiento matematico: con aceptacion media de 8.6 tokens por verificacion en MATH-500, es adecuado para demos interactivas de resolucion de problemas donde la latencia percibida importa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks propios de esta cuantizacion en la informacion disponible. Los datos reportados por z-lab para el drafter original (medidos en vLLM sobre NVIDIA B300 con thinking activado) son:

| Metrica | Valor |
|---|---|
| Longitud de aceptacion (MT-Bench) | 4.3 tokens por paso de verificacion |
| Longitud de aceptacion (MATH-500) | 8.6 tokens por paso de verificacion |
| Speedup a concurrencia 1 | 1.8x a 3.6x |
| Tamano del bloque propuesto | 16 tokens |

La velocidad de esta release MLX 8-bit no ha sido medida por el autor de la cuantizacion.

## Requisitos de hardware

- VRAM del drafter: 457 MB en 8-bit (859 MB en BF16). Se suma a la memoria del modelo objetivo Gemma 4 26B-A4B IT, que es el que domina el consumo.
- GPU recomendadas: el checkpoint es MLX, por lo que esta orientado a Apple Silicon (M-series). No hay datos de despliegue en NVIDIA para esta release concreta; el drafter original se midio en vLLM sobre NVIDIA B300.
- Cabe en GPU consumer: si, en cualquier Mac con Apple Silicon con memoria unificada suficiente para el modelo objetivo mas 457 MB adicionales.
- Opciones de despliegue: oMLX 0.8.6 o superior (unico runtime documentado). Requiere desactivar VLM MTP y dejar la cuantizacion del drafter desactivada, ya que el checkpoint viene pre-cuantizado.
- Latencia y throughput: no medidos para esta release. Los datos de referencia de z-lab (1.8x-3.6x speedup) corresponden a vLLM en B300, no a MLX.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Formato | Licencia | Runtime |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-IT-DFlash-MLX-8bit (esta release) | 430M (drafter) | Affine 8-bit, group 64 | safetensors MLX | Apache 2.0 | oMLX 0.8.6+ |
| Gemma-4-26B-A4B-IT-DFlash-MLX-6bit | 430M (drafter) | 6-bit | safetensors MLX | Apache 2.0 | oMLX 0.8.6+ |
| Gemma-4-26B-A4B-IT-DFlash-MLX-4bit | 430M (drafter) | 4-bit | safetensors MLX | Apache 2.0 | oMLX 0.8.6+ |
| z-lab/gemma-4-26B-A4B-it-DFlash (original) | 430M (drafter) | BF16 | safetensors | Apache 2.0 | vLLM y otros |

No se dispone de informacion sobre otros drafters comparables (EAGLE, Medusa, MTP nativo de Gemma 4) en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el modelo objetivo Gemma 4 26B-A4B IT no puede generar texto. No debe evaluarse como modelo independiente.
- La tasa de aceptacion puede degradarse con fine-tunes del objetivo (abliterated, uncensored) respecto a las cifras de z-lab medidas sobre el modelo original.
- La velocidad de esta release MLX 8-bit no ha sido medida; las cifras de speedup de z-lab corresponden a vLLM en NVIDIA B300, no a MLX en Apple Silicon.
- Requiere oMLX 0.8.6 o superior y una configuracion especifica (VLM MTP desactivado, cuantizacion del drafter desactivada). No funciona en otros runtimes MLX sin adaptacion.
- La cuantizacion 8-bit introduce un error relativo maximo del 0.9% en los pesos, lo que puede reducir ligeramente la tasa de aceptacion frente al BF16, aunque nunca altera la salida del modelo objetivo.
- Licencia Apache 2.0 heredada de Gemma 4; conviene revisar los terminos de la licencia de Gemma 4 para usos comerciales del modelo objetivo.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion o limitaciones de idioma propias del drafter; estas dependen exclusivamente del modelo objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/exa-quants/Gemma-4-26B-A4B-IT-DFlash-MLX-8bit
- Modelo base (drafter original): https://huggingface.co/z-lab/gemma-4-26B-A4B-it-DFlash
- Modelo objetivo: https://huggingface.co/google/gemma-4-26B-A4B-it
- Version 6-bit: https://huggingface.co/exa-quants/Gemma-4-26B-A4B-IT-DFlash-MLX-6bit
- Version 4-bit: https://huggingface.co/exa-quants/Gemma-4-26B-A4B-IT-DFlash-MLX-4bit
- oMLX: https://github.com/jundot/omlx
- Paper DFlash: https://arxiv.org/abs/2602.06036
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
