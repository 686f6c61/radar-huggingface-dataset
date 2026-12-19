# exa-quants/Muse-Glimmer-1.5-30B-assistant-MLX-4bit

## Resumen

Muse-Glimmer-1.5-30B-assistant-MLX-4bit es una cuantizacion en 4 bits del drafter (modelo borrador) DFlash 2 de Meta Superintelligence Labs para el modelo Muse Glimmer 1.5 30B, empaquetada en formato MLX para su uso con el runtime oMLX. No es un modelo generativo autonomo, sino un acelerador de decodificacion especulativa: propone bloques de hasta 16 tokens (un ancla mas 15 propuestas) que el modelo objetivo de 30B verifica en una sola pasada, manteniendo exactamente las mismas respuestas que la inferencia sin borrador.

El drafter original tiene 5 capas de ventana deslizante y 2,8 mil millones de parametros, y lee las capas 1, 13, 25, 37 y 49 del modelo objetivo, reutilizando sus embeddings, cabeza de salida y tokenizador. Esta version cuantizada ocupa 1,71 GB (frente a 5,54 GB en BF16) y aplica cuantizacion afin de 4 bits con grupo de 64 a las 47 capas lineales, manteniendo en BF16 los codebooks del selector de candidatos y las normas.

Su relevancia radica en que permite acelerar la generacion en equipos Apple Silicon mediante oMLX 0.8.6 o superior sin alterar la calidad de salida: la precision del borrador solo afecta a la tasa de aceptacion de propuestas, nunca al contenido generado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con 5 capas de ventana deslizante (DFlash 2 block drafter) |
| Parametros totales | 2,8 mil millones (drafter original) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit afin, grupo 64 (disponibles tambien 8-bit y 6-bit en repos separados) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo es un borrador de bloques DFlash 2 que consta de 5 capas con atencion de ventana deslizante. Lee las activaciones de las capas 1, 13, 25, 37 y 49 del modelo objetivo Muse Glimmer 1.5 30B y propone bloques de 16 tokens: un token ancla seguido de 15 propuestas. Un selector de candidatos elige una ruta coherente entre los candidatos principales. El drafter toma prestados del modelo objetivo los embeddings, la cabeza de salida y el tokenizador, por lo que no dispone de vocabulario propio.

La cuantizacion afecta a las 47 capas lineales (proyecciones `fc`, q/k/v/o de atencion, gate/up/down del MLP, proyecciones del kernel de convolucion y proyeccion del selector) con cuantizacion afin de 4 bits y grupo de 64. Los dos codebooks del selector de candidatos (2 x 202.048 x 256, 207 MB) y las normas y kernels base de convolucion permanecen en BF16, byte a byte identicos a los de Meta. El error relativo maximo de los pesos cuantizados es del 11%. Fue construido a partir del drafter BF16 de Meta, el emparejado con el modelo BF16; los drafters NVFP4 e INT4 entrenados por separado por Meta acompanan a sus propias releases de 4 bits. No se dispone de informacion sobre el dataset de entrenamiento ni sobre el proceso de alineacion del drafter.

## Capacidades

- Decodificacion especulativa por bloques: propone hasta 16 tokens por paso (ancla mas 15 propuestas) que el modelo objetivo verifica en una unica pasada.
- Seleccion de candidatos: un selector elige una ruta coherente entre los candidatos principales propuestos.
- Aceleracion de generacion de texto, codigo y respuestas largas en oMLX, manteniendo identicas las respuestas del modelo objetivo.
- Integracion con el ajuste DFlash de oMLX (no con el ajuste MTP, ya que es un block drafter DFlash2, no una cabeza MTP).
- No es un modelo autonomo: no genera texto por si mismo ni soporta tool calling, agentes, vision ni audio de forma independiente.

## Casos de uso

- Aceleracion de respuestas largas de codigo en local: cargando Muse Glimmer 1.5 30B en oMLX con DFlash activado y este drafter como modelo borrador, una respuesta de programacion extensa se genera palabra por palabra igual que sin borrador, pero en menos tiempo.
- Asistentes conversacionales en Apple Silicon: al reducir el numero de pasos de verificacion del modelo de 30B, se mejora la latencia percibida en conversaciones multi-turno sin sacrificar calidad.
- Generacion de documentacion tecnica: respuestas largas y estructuradas se benefician de la propuesta de bloques de 16 tokens, manteniendo la coherencia del modelo objetivo.
- Pipelines de CI/CD con inferencia local en macOS: permite ejecutar el modelo de 30B con menor tiempo por token en runners con Apple Silicon.
- Prototipado de agentes con oMLX: el drafter acelera las fases de razonamiento multi-paso del modelo objetivo sin cambiar sus decisiones.
- Evaluacion comparativa de cuantizaciones: permite medir la tasa de aceptacion del drafter 4-bit frente a las versiones 6-bit y 8-bit en el mismo modelo objetivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que la precision del drafter afecta a la tasa de aceptacion de propuestas, no a la calidad de la salida, y que el error relativo maximo de los pesos cuantizados es del 11%.

## Requisitos de hardware

- VRAM/RAM estimada para el drafter: 1,71 GB en 4-bit (5,54 GB en BF16 original). El modelo objetivo de 30B requiere memoria adicional segun su cuantizacion.
- GPU recomendadas: Apple Silicon con soporte MLX (oMLX 0.8.6 o superior). No se especifican modelos concretos de GPU NVIDIA.
- Cabe en equipos consumer Apple Silicon con memoria unificada suficiente para el modelo objetivo mas el drafter.
- Opciones de despliegue: oMLX (unico runtime indicado en la model card), con el ajuste DFlash activado y la cuantizacion del drafter desactivada al cargar (ya viene cuantizado).
- Latencia y throughput: no disponibles; la model card solo afirma una aceleracion cualitativa ("less time") sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-assistant-MLX-4bit (este) | 2,8B (drafter) | 4-bit afin, grupo 64 | MLX safetensors | Apache 2.0 | Hugging Face (exa-quants) |
| Muse-Glimmer-1.5-30B-assistant-MLX-6bit | 2,8B (drafter) | 6-bit | MLX safetensors | Apache 2.0 | Hugging Face (exa-quants) |
| Muse-Glimmer-1.5-30B-assistant-MLX-8bit | 2,8B (drafter) | 8-bit | MLX safetensors | Apache 2.0 | Hugging Face (exa-quants) |
| meta-models/Muse-Glimmer-1.5-30B-assistant | 2,8B (drafter) | BF16 | safetensors | Apache 2.0 | Hugging Face (Meta) |

Los drafters NVFP4 e INT4 de Meta acompanan a sus propias releases de 4 bits del modelo y no son directamente comparables en formato. No se dispone de datos de rendimiento comparativo entre estas variantes.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el modelo objetivo Muse Glimmer 1.5 30B y el runtime oMLX 0.8.6 o superior con soporte DFlash2.
- Entrenado sobre el Muse Glimmer 1.5 original; empareja con fine-tunes del mismo, pero la tasa de aceptacion puede ser menor que con el modelo original.
- No esta pensado para Muse Glimmer 1.0, que tiene su propio drafter.
- Es un block drafter DFlash2, no una cabeza MTP: debe usarse con el ajuste DFlash de oMLX, no con el ajuste MTP.
- La cuantizacion 4-bit reduce la tasa de aceptacion de propuestas respecto a BF16, aunque no altera la salida final.
- La politica de uso de Meta se incluye en el repositorio; Muse Glimmer no esta destinado a personas menores de 18 anos.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni cobertura de idiomas del drafter (heredados del modelo objetivo).

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/exa-quants/Muse-Glimmer-1.5-30B-assistant-MLX-4bit
- Version 8-bit: https://huggingface.co/exa-quants/Muse-Glimmer-1.5-30B-assistant-MLX-8bit
- Version 6-bit: https://huggingface.co/exa-quants/Muse-Glimmer-1.5-30B-assistant-MLX-6bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Modelo objetivo (Muse Glimmer 1.5 30B): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Runtime oMLX: https://github.com/jundot/omlx
- Blog DFlash 2: https://inco.ai/blog/dflash2/
