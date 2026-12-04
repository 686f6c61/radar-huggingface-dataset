# exalandru/Muse-Glimmer-30B-assistant-MLX-8bit

## Resumen

Muse-Glimmer-30B-assistant-MLX-8bit es la conversión a MLX del drafter DFlash de Meta para el modelo Muse Glimmer 30B, cuantizada a 8 bits afines con tamaño de grupo 64. No es un modelo generativo autónomo, sino un modelo auxiliar de decodificación especulativa: propone bloques de tokens que el modelo objetivo verifica en paralelo, de modo que la salida final es idéntica a la del modelo objetivo sin especulación, y la precisión del drafter solo afecta a la tasa de aceptación y, por tanto, a la velocidad. Lo publica el usuario exalandru como conversión del modelo original de Meta Superintelligence Lab.

El modelo base, Muse Glimmer 30B, es un transformer causal denso de aproximadamente 29,6 mil millones de parámetros con un encoder de percepción dedicado de unos 1,8 mil millones de parámetros, diseñado para tareas agénticas autónomas en hardware de consumo, con ventana de contexto de 131.072 tokens o más y soporte de entrada multimodal texto-imagen. El drafter DFlash predice bloques completos de 16 tokens en un único paso forward, y el modelo principal verifica esas propuestas de forma paralela.

Esta conversión concreta ocupa 2,7 GB en el repositorio y contiene 2.555.985.152 parámetros según los safetensors, muy por debajo de los 30B del modelo objetivo, lo que confirma su naturaleza de componente ligero. Es relevante para quien despliegue Muse Glimmer en Apple Silicon con oMLX y quiera acelerar la decodificación: según la model card, con DFlash activo el modelo DarkGlimmer-30B decodifica aproximadamente 1,5 veces más rápido que sin especulación en una petición única.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash block-diffusion (drafter de decodificación especulativa) sobre transformer causal denso en el modelo objetivo |
| Parametros totales | 2.555.985.152 (drafter); modelo objetivo Muse Glimmer 30B: ~29,6B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible para el drafter; modelo objetivo: 131.072+ tokens |
| Tipos de cuantizacion | Affine 8-bit, group size 64; pesos RMSNorm en BF16 |
| Idiomas soportados | no disponible en la ficha del drafter; modelo objetivo entrenado en más de 100 idiomas |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería mlx) |

## Arquitectura y entrenamiento

El drafter se basa en DFlash, un modelo de difusión por bloques que predice bloques completos de 16 tokens en un único paso forward. El modelo objetivo verifica esas propuestas en paralelo, acepta los tokens correctos y corrige los incorrectos, de forma que la calidad de salida es idéntica a la generación token a token estándar. El checkpoint contiene 36 capas lineales (encoder.fc, atención q/k/v/o y MLP gate/up/down) cuantizadas a 8 bits afines con grupo 64, mientras que los pesos de RMSNorm se mantienen en BF16. La fidelidad frente al drafter original en BF16, medida sobre estados ocultos con entradas sintéticas, es de similitud coseno 0,9998 y error relativo del 2,1 %.

El modelo objetivo Muse Glimmer 30B es un transformer causal denso de 52 capas, dimensión oculta 6656, patrón de atención [Local, Local, Local, Global] con ventana deslizante de 2048, atención con compuertas, 32 cabezas de consulta y 2 de clave/valor (GQA 16:1), dimensión de cabeza 128, FFN SwiGLU con dimensión intermedia 19.968 y RoPE con theta 500.000 en las capas locales. Incluye un encoder de percepción ViT-G/14 de 50 capas y anchura 1536 con parche de 14 píxeles, vocabulario de 202.048 tokens (200.000 BPE más 2.048 especiales) y hasta 4.096 tokens visuales por imagen. El corte de conocimiento es el 4 de enero de 2026. No se detallan en la información disponible el número de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Decodificación especulativa: propone bloques de 16 tokens que el modelo objetivo verifica en paralelo, acelerando la generación sin alterar la salida.
- Generación de texto delegada: el drafter no genera de forma autónoma; su función es exclusivamente acelerar al modelo objetivo Muse Glimmer 30B.
- Compatibilidad con el modelo objetivo: se integra con cualquier target Muse Glimmer 30B en oMLX, incluidos los fine-tunes DarkGlimmer-30B en oQ4e, oQ6e y oQ8e.
- Capacidades heredadas del modelo objetivo (no del drafter): razonamiento multi-paso, uso fiable de herramientas y function calling, recuperación ante fallos, comprensión multimodal de texto e imágenes, y soporte multilingüe en más de 100 idiomas.
- Compatibilidad con scaffolds agénticos del modelo objetivo: OpenClaw, Hermes Agent y otros patrones de orquestación.
- Control de esfuerzo de razonamiento en el modelo objetivo para equilibrar calidad y velocidad.

## Casos de uso

- Aceleración de inferencia local en Apple Silicon: activando DFlash en oMLX y apuntando al directorio de este drafter, el modelo objetivo decodifica aproximadamente 1,5 veces más rápido en peticiones únicas, lo que reduce la latencia percibida en asistentes interactivos.
- Despliegue de agentes autónomos en portátiles y equipos de sobremesa: al combinarse con Muse Glimmer 30B cuantizado, permite ejecutar flujos agénticos multi-paso (planificación, llamadas a herramientas, corrección de errores) sin infraestructura cloud.
- Asistentes de código en local: el modelo objetivo resuelve tareas tipo SWE-Bench y depuración multi-turno; el drafter acelera la generación de parches y explicaciones en el editor.
- Automatización de atención al cliente con contexto largo: el modelo objetivo mantiene conversaciones multi-turno gracias a su ventana de 131.072 tokens, y el drafter reduce el coste por respuesta en despliegues con hardware limitado.
- Procesamiento de documentos y capturas de pantalla: el encoder de percepción del modelo objetivo interpreta gráficos, tablas y documentos; el drafter acelera la generación de resúmenes y respuestas sobre ese contenido.
- Investigación sobre decodificación especulativa: sirve como banco de pruebas para medir tasas de aceptación y ganancias de velocidad de DFlash con distintos targets y cuantizaciones, incluidos fine-tunes.
- Evaluación de pipelines de cuantización MLX: al estar cuantizado a 8 bits con grupo 64, permite comparar fidelidad y velocidad frente al drafter en BF16 en entornos de desarrollo con MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para el drafter. La model card solo aporta métricas de fidelidad de cuantización y de velocidad:

| Metrica | Valor |
|---|---|
| Similitud coseno frente al drafter BF16 | 0,9998 |
| Error relativo de estados ocultos | 2,1 % |
| Aceleración de decodificación con DFlash en oMLX (DarkGlimmer-30B, petición única) | ~1,5x |

## Requisitos de hardware

- VRAM o memoria unificada para el drafter: aproximadamente 2,7 GB según el tamaño del repositorio, en formato MLX de 8 bits.
- Memoria adicional para el modelo objetivo: Muse Glimmer 30B cuantizado a 4 bits ocupa del orden de 15-17 GB, por lo que el conjunto drafter más target requiere alrededor de 18-20 GB de memoria unificada.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente (familias M-series Pro, Max y Ultra); el drafter está empaquetado para MLX, no para CUDA.
- Cabe en GPU de consumo: sí en equipos Apple Silicon con 24 GB o más de memoria unificada; no está pensado para GPUs NVIDIA de consumo en este formato.
- Opciones de despliegue: oMLX con DFlash activado; el ecosistema MLX en general. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: la model card reporta una aceleración de aproximadamente 1,5x en decodificación con DarkGlimmer-30B en oMLX; no se aportan tokens por segundo absolutos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-30B-assistant-MLX-8bit (este) | 2,56B (drafter) | no disponible | Decodificación especulativa DFlash para Muse Glimmer 30B | Apache 2.0 | Hugging Face, conversión de exalandru |
| Muse-Glimmer-30B-assistant (original, Meta) | ~29,6B | 131.072+ | Modelo agéntico multimodal con drafter DFlash | Apache 2.0 | Hugging Face, meta-models |
| DarkGlimmer-30B-oQ4e / oQ6e / oQ8e | ~30B (target) | no disponible | Fine-tunes de Muse Glimmer cuantizados para oMLX | no disponible | Hugging Face, exalandru |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El drafter no es un modelo generativo autónomo: no debe usarse solo para generar texto, sino siempre emparejado con un target Muse Glimmer 30B.
- La tasa de aceptación sobre fine-tunes como DarkGlimmer puede ser inferior a las cifras de Meta, porque el drafter se entrenó sobre el modelo original.
- La precisión del drafter afecta solo a la velocidad, no a la calidad de salida, ya que el target verifica todas las propuestas.
- En oMLX debe dejarse la cuantización del drafter desactivada, porque el checkpoint ya está cuantizado; activarla de nuevo degradaría la fidelidad.
- Riesgo de alucinación y sesgos: heredados del modelo objetivo, no evaluados en esta ficha; la model card no aporta análisis de sesgos.
- Idiomas: la ficha del drafter no declara idiomas soportados; el multilingüismo depende del modelo objetivo.
- Licencia Apache 2.0, que permite uso comercial, pero conviene verificar las condiciones del modelo objetivo y de los fine-tunes asociados antes de producción.
- El repositorio no registra descargas ni likes en el momento de la consulta, por lo que no hay validación comunitaria disponible.
- Fecha de creación del repositorio: 4 de diciembre de 2026; verificar actualizaciones y compatibilidad con versiones recientes de oMLX.

## Enlaces

- Hugging Face del drafter: https://huggingface.co/exalandru/Muse-Glimmer-30B-assistant-MLX-8bit
- Modelo base original: https://huggingface.co/meta-models/Muse-Glimmer-30B-assistant
- Fine-tune DarkGlimmer-30B-oQ4e: https://huggingface.co/exalandru/DarkGlimmer-30B-oQ4e
- Fine-tune DarkGlimmer-30B-oQ6e: https://huggingface.co/exalandru/DarkGlimmer-30B-oQ6e
- Fine-tune DarkGlimmer-30B-oQ8e: https://huggingface.co/exalandru/DarkGlimmer-30B-oQ8e
- Paper de referencia del encoder de percepción: https://arxiv.org/abs/2504.13181
- Referencias adicionales citadas en los tags: arxiv:2602.06036 y arxiv:2610.24628
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
