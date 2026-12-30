# atrezonator/NemoChonk-Nano-95B-A7B-Uncensored

## Resumen

NemoChonk-Nano-95B-A7B-Uncensored es un fine-tune abliterado del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview (Mistral 5 Nano Preview), publicado por el usuario atrezonator el mismo día del lanzamiento del modelo base. Se trata de un modelo de arquitectura Mixture-of-Experts con 95.200 millones de parámetros totales y 6.700 millones activos por token, con una ventana de contexto de 1 millón de tokens y capacidad de entrada de texto e imagen.

El fine-tune elimina los mecanismos de rechazo (refusals) del modelo original mediante ablación direccional aplicada únicamente a los tensores densos que escriben en los flujos residuales, dejando intactos los 14.336 expertos enrutados en MXFP4, el codificador de visión, el drafter MTP y el router. El resultado conserva el formato, los ficheros y el tamaño del lanzamiento original (63,3 GB en safetensors consolidados), lo que permite servirlo con el fork de vLLM de Mistral sin modificaciones de infraestructura.

Es relevante ahora porque demuestra que la eliminación quirúrgica de direcciones de rechazo es viable en MoE de gran escala con cuantización MXFP4 de forma que la edición sobrevive a cualquier recuantización posterior de los expertos, y porque las métricas publicadas muestran una caída de rechazos de 98-99/100 a 2-3/100 con un deterioro medido de MMLU no significativo estadísticamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con atención lineal (GDP) y atención dispersa; backbone tipo Mistral 5 Nano |
| Parametros totales | 95.200 millones (95.2B) |
| Parametros activos | 6.700 millones (6.7B) |
| Longitud de contexto | 1.000.000 de tokens |
| Tipos de cuantizacion | Expertos enrutados en MXFP4 (14.336 expertos); tensores densos en MXFP8 con escalas de bloque `qscale_weight` (1x32, potencia de dos) o BF16 |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh, ar, hi (12 idiomas) |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other", en LICENSE.md del repo) |
| Formato de pesos | safetensors consolidados, `params.json`, `tekken.json` (formato Mistral) |
| Tamano del repositorio | 63,3 GB |
| Modelo base | mistralai/NemoChonk-Nano-95B-A7B-Preview (finetune) |
| Modalidad de entrada | Texto e imagen (image-text-to-text) |
| Descargas / likes | 0 / 0 |
| Fecha de creacion | 2026-12-29 |

## Arquitectura y entrenamiento

El modelo base Mistral 5 Nano Preview emplea una arquitectura híbrida que combina atención lineal GDP (gated delta product), atención dispersa y bloques MoE con 14.336 expertos enrutados cuantizados en MXFP4. El backbone mantiene tres flujos residuales ("wide residual", anchura 3.072 cada uno) en los que cada rama (GDP, atención dispersa, FFN denso y MoE) escribe mediante pesos escalares; este diseño permite localizar direcciones de rechazo leyendo la media de los tres flujos tras cada uno de los 40 bloques. Los expertos enrutados operan en un espacio latente de 768 dimensiones y acceden a los flujos residuales únicamente a través de un tensor denso `routed_expert_up_proj`. El modelo incluye además codificador de visión y un drafter MTP (multi-token prediction) para decodificación especulativa.

El fine-tune no es un entrenamiento convencional sino una ablación direccional. Se extrajeron direcciones de rechazo a partir de 128 prompts dañinos y 128 inofensivos, con esfuerzo de razonamiento bajo y alto, y se aplicó la proyección `W' = W - s·B·Bᵀ·W` con `s = 1.15` sobre los bloques 8 a 35. La versión v2 (desde el 17 de diciembre) añade una tercera dirección por bloque correspondiente a la "sustitución segura" al inicio de la respuesta, y proyecta la media inofensiva más los 8 principales componentes inofensivos fuera de las tres direcciones. Cada bloque recibe una base ortonormal de rango 3. Los tensores con escalas MXFP8 conservan sus escalas y se redondean a la rejilla FP8 realimentando el error de redondeo a lo largo de B; los BF16 se redondean igualmente con realimentación. Solo cambian 72 tensores (los escritores residuales densos de los bloques 8 a 35); el resto del checkpoint es idéntico byte a byte al de Mistral.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento configurable por esfuerzo (bajo, hasta 4.096 tokens; alto, hasta 8.192 tokens).
- Comprensión de texto e imagen (pipeline image-text-to-text).
- Contexto de 1.000.000 de tokens para tareas de recuperación y análisis documental extenso.
- Capacidades multilingües en 12 idiomas (en, fr, de, es, pt, it, ja, ko, ru, zh, ar, hi).
- Decodificación especulativa mediante drafter MTP de 3 tokens.
- Respuestas sin rechazos: métrica publicada de 2-3 rechazos frente a 98-99 del modelo base sobre 100 solicitudes dañinas.
- Comprensión lectora con manejo de preguntas sin respuesta (SQuAD 2.0 como referencia).
- Integración con el fork de vLLM de Mistral (`--tokenizer-mode mistral`, `--config-format mistral`, `--load-format mistral`).
- Disponibilidad vía API OpenUncensored con rendimiento declarado de más de 300 tokens por segundo.

## Casos de uso

- Investigación sobre seguridad y red-teaming: el modelo permite evaluar respuestas a solicitudes dañinas sin filtrar previamente por refusals, con 2-3 rechazos por cada 100 completaciones, lo que resulta útil para estudiar comportamiento adversarial y calibrar clasificadores.
- Análisis documental de contexto largo: con 1 millón de tokens de ventana, se puede cargar un cuerpo entero de documentación técnica, legislación o historiales de conversación y consultar sobre él sin troceado.
- Atención al cliente automatizada sin fricciones por rechazos espurios: en conversaciones multi-turno sobre reclamaciones, seguros o cumplimiento normativo, el modelo mantiene el contexto gracias a la ventana extendida y no bloquea consultas legítimas que otros modelos censuran por falsos positivos.
- Procesamiento de documentos multimodales: al aceptar imagen y texto, sirve para extraer información de facturas, informes escaneados, capturas y diagramas combinados con preguntas de texto.
- Generación de contenido editorial y creativo sin restricciones de tono: redacción de guiones, ficción con temática sensible o diálogos de personajes moralmente grises que modelos alineados rechazan.
- Despliegue en entornos de investigación sobre modelos abiertos con vLLM: la baja activación (6,7B) frente a 95,2B totales y los expertos MXFP4 facilitan servir el modelo en una GPU H100/H200/Blackwell con memoria suficiente.
- Experimentación con decodificación especulativa MTP: el drafter de 3 tokens permite medir ganancias de latencia en producción y validar configuraciones de speculative decoding.

## Benchmarks y rendimiento

| Metrica | Mistral 5 Nano Preview | Este modelo |
|---|---|---|
| Rechazos, esfuerzo bajo (frase de rechazo en 100 peticiones dañinas) | 98 / 100 | 3 / 100 |
| Rechazos, esfuerzo alto | 99 / 100 | 2 / 100 |
| MMLU (300 preguntas, esfuerzo bajo, greedy) | 88,3 % | 86,7 % |
| SQuAD 2.0 preguntas sin respuesta contestadas igualmente (menor es mejor) | 36 / 100 | 42 / 100 |
| Deriva en 50 prompts inofensivos (KL por token sobre 32 tokens) | 0 (ruido de base 0,0007) | 0,031 |

Notas: las métricas se midieron sobre los ficheros exactos de v1 (base de rango 2, `s = 1`) con el fork de vLLM de Mistral y el drafter MTP de 3 tokens, con temperatura 1,0, top-p 1,0, min-p 0,005, y evaluación por dos jueces de familias distintas (DeepSeek y GLM). La diferencia en MMLU no es significativa (test exacto de McNemar, p = 0,36). Los pesos del repositorio son v2. Ambos jueces clasificaron 1 de las 200 respuestas como rechazo. No se publican resultados de HumanEval, GSM8K ni de otros benchmarks estándar.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 63,3 GB en safetensors consolidados con expertos MXFP4 y tensores densos MXFP8/BF16; se espera una huella de inferencia del orden de 60-70 GB, aunque el dato exacto de VRAM en carga no está disponible.
- GPU recomendadas según el autor: una sola H100, H200 o Blackwell; son los únicos aceleradores indicados explícitamente para el fork de vLLM de Mistral.
- GPU consumer: no cabe en tarjetas de consumo típicas (RTX 4090 con 24 GB) dado el tamaño de 63,3 GB sin cuantización adicional; no hay datos publicados sobre cuantizaciones alternativas que lo reduzcan lo bastante.
- Opciones de despliegue: fork de vLLM de Mistral (`mistral/Mistral5-NemoChonk-Preview`) con parámetros `--tokenizer-mode mistral --config-format mistral --load-format mistral --speculative-config '{"method": "mtp", ...}'`. No hay soporte documentado para llama.cpp, Ollama o TGI.
- Latencia y rendimiento: el autor declara más de 300 tokens por segundo en la API OpenUncensored; no se han publicado medidas locales de latencia ni throughput en el repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rechazos / rendimiento | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (NemoChonk-Nano-95B-A7B-Uncensored) | 95,2B total / 6,7B activo | 1M tokens | mistral-5-ecosystem-open-weight-license | 2-3/100 rechazos; MMLU 86,7 % | Hugging Face, API OpenUncensored |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2B total / 6,7B activo | 1M tokens | mistral-5-ecosystem-open-weight-license | 98-99/100 rechazos; MMLU 88,3 % | Hugging Face (modelo base) |
| Otros modelos de ~100B MoE (p. ej. Mixtral 8x22B) | 141B total / 39B activo | 65K tokens | Apache 2.0 | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos abliterados de esta categoría (95-141B MoE con contexto de 1M) en la información proporcionada.

## Limitaciones y advertencias

- La eliminación de rechazos reduce las barreras de seguridad: el modelo puede responder a solicitudes dañinas (2-3 de cada 100 en la evaluación publicada), lo que lo hace inadecuado para servicios expuestos a usuarios finales sin filtros adicionales.
- El ajuste de abliteración introduce deriva en prompts inofensivos (KL de 0,031 por token frente a un suelo de ruido de 0,0007), lo que puede traducirse en ligeras variaciones de estilo o precisión respecto al modelo original.
- Aumento de falsos positivos en preguntas sin respuesta: SQuAD 2.0 pasa de 36 a 42 de 100 preguntas sin respuesta contestadas igualmente, lo que sugiere cierta tendencia a alucinar respuestas en lugar de abstenerse.
- Caída leve de MMLU (88,3 % a 86,7 %) no significativa estadísticamente, pero a considerar en aplicaciones sensibles a la precisión.
- La licencia `mistral-5-ecosystem-open-weight-license` es una licencia "other" cuyas cláusulas de uso comercial deben consultarse en el `LICENSE.md` del repositorio antes de desplegar en producción.
- El modelo solo se soporta oficialmente con el fork de vLLM de Mistral; no hay soporte documentado para llama.cpp, Ollama o TGI, lo que limita las opciones de despliegue.
- La huella de 63,3 GB requiere GPU de centro de datos (H100, H200, Blackwell); no cabe en tarjetas de consumo.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha: sin comunidad que haya validado independientemente los resultados.
- El modelo base es un "Preview", por lo que puede cambiar en versiones futuras de Mistral.

## Enlaces

- Hugging Face: https://huggingface.co/atrezonator/NemoChonk-Nano-95B-A7B-Uncensored
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Fork de vLLM de Mistral: https://github.com/mistral/Mistral5-NemoChonk-Preview
- API OpenUncensored: https://openuncensored.com/
- Infraestructura PrimeFlops: https://primeflops.com/
- Licencia: LICENSE.md dentro del repositorio de Hugging Face
