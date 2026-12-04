# Lowkey-Loki/Ernie-5.5-Flash-Preview-Custom-IQ4_XS-GGUF

## Resumen

ERNIE-5.5-Flash-Preview es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por Baidu, publicado originalmente en formato FP8 y del que aquí se analiza una cuantización GGUF comunitaria realizada por Lowkey-Loki. El modelo cuenta con 279.591.527.903 parámetros totales (aproximadamente 280B) y 14B parámetros activos por token, lo que lo sitúa en la categoría de modelos MoE de gran escala con coste de inferencia contenido. Su ventana de contexto alcanza 1.048.576 tokens, una cifra destacable que lo habilita para tareas de contexto muy largo.

Esta ficha se centra en la versión cuantizada IQ4_XS publicada en Hugging Face, que distribuye los pesos en dos conjuntos diferenciados por el tipo de cuantización de los expertos enrutados: un conjunto con expertos en IQ3_S y otro con expertos en IQ3_XXS, ambos con las capas down de los expertos en IQ4_XS. El resto de pesos se mantienen en BF16 a partir de la dequantización exacta de los pesos FP8 originales. El resultado es un modelo de aproximadamente 135-143 GB que puede ejecutarse en configuraciones de múltiples GPU de consumo, algo inviable con los pesos originales.

La relevancia de esta ficha radica en que documenta una de las pocas alternativas prácticas para ejecutar un modelo de 280B parámetros en hardware asequible, con métricas de calidad (divergencia KL, perplejidad) y velocidad (tokens/s) medidas empíricamente. No obstante, la cuantización está ligada a un motor específico (Strata-X, un fork de Strata) y no es compatible con llama.cpp estándar, lo que limita su adopción generalizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; cadena de arquitectura `ernie55` |
| Parametros totales | 279.591.527.903 (~280B) |
| Parametros activos | 14B por token |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | IQ4_XS (expertos down), IQ3_S o IQ3_XXS (expertos gate y up), resto en BF16/F32 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (3 archivos por conjunto, 143,5 GB el IQ3_S y 135,1 GB el IQ3_XXS) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture of Experts con 280B parámetros totales y 14B activos por token, lo que implica un ratio de activación de aproximadamente el 5%. La arquitectura se distribuye en 42 capas con expertos enrutados, cada una con tensores de gate, up y down. La model card de la cuantización no detalla la composición del dataset de entrenamiento original ni si hubo fases de RLHF o DPO; esa información correspondería a la model card oficial de Baidu, no incluida en la información proporcionada.

La innovación técnica de esta publicación no reside en el entrenamiento del modelo base, sino en el proceso de cuantización. Los expertos se cuantizaron a partir de los valores FP8 dequantizados exactamente, utilizando una importance matrix calculada con 80 fragmentos de 4.096 tokens de calibración (16 procesados con el modelo de referencia en fp32 y 64 con el motor Strata-X). El conversor verificó que cada peso FP8 multiplicado por su escala de bloque de 128x128 de potencia de dos corresponde exactamente a un valor BF16. El tokenizer no se incluye en los archivos GGUF y debe descargarse del repositorio original. Tampoco se incluye la cabeza draft DSpark del release original.

## Capacidades

- Generación de texto en inglés y chino, con salida exclusivamente textual (text in, text out).
- Razonamiento multi-paso y modo de pensamiento largo (long thinking), aunque la model card advierte de que puede entrar en ciclos repetitivos de fragmentos cortos durante pensamientos prolongados.
- Procesamiento de contexto muy largo, hasta 1.048.576 tokens, adecuado para documentos extensos o conversaciones de muchas iteraciones.
- Compatibilidad con endpoints estilo OpenAI y Anthropic a través del servidor de Strata-X (`/v1/chat/completions`, `/v1/messages`, `/v1/responses`).
- No se documenta soporte explícito de tool calling, function calling, visión ni audio en la información disponible.
- Capacidades multilingües limitadas a inglés y chino según los metadatos del repositorio.

## Casos de uso

- Análisis de documentos extensos: con 1M tokens de contexto, el modelo puede ingerir informes anuales completos, expedientes legales o bases de código de gran tamaño en una sola pasada, sin necesidad de fragmentación ni recuperación externa.
- Asistentes conversacionales de largo recorrido: conversaciones multi-turno que acumulan decenas de miles de tokens mantienen coherencia gracias a la ventana extendida, como demuestra la prueba de 49.583 tokens citada en la model card.
- Investigación académica en contextos largos: útil para experimentar con tareas de recuperación en contexto (needle-in-a-haystack) o resumen jerárquico sobre corpus masivos en inglés y chino.
- Despliegue en laboratorios con hardware de consumo: dos RTX 3080 de 20 GB y 125 GB de RAM permiten ejecutar el modelo a 31-33 tokens/s, lo que lo hace viable para prototipado e investigación sin clústeres dedicados.
- Traducción y generación bilingüe inglés-chino: el soporte nativo de ambos idiomas lo hace adecuado para pipelines de localización o atención al cliente en mercados chinos y angloparlantes.
- Evaluación de técnicas de cuantización: los datos de divergencia KL y perplejidad publicados lo convierten en un banco de pruebas útil para estudiar el impacto de cuantizaciones agresivas en modelos MoE de gran escala.
- Generación de texto en producción con requisitos de privacidad: al poder ejecutarse en local con Strata-X, permite desplegar un modelo de 280B sin enviar datos a APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card proporciona métricas de calidad de la cuantización frente al modelo de referencia en fp32:

| Metrica | Conjunto IQ3_S | Conjunto IQ3_XXS | Referencia fp32 |
|---|---|---|---|
| Divergencia KL media | 0.0389 ± 0.0013 | 0.0629 ± 0.0020 | 0 |
| Mismo token top-1 | 95,07% | 93,20% | 100% |
| Perplejidad | 3,1392 | 3,1756 | 3,0853 |
| Divergencia KL en texto largo (posiciones 24,8K-49,6K) | 0,0276 | 0,0668 | 0 |

Las mediciones se realizaron sobre 6 fragmentos de 4.096 tokens reservados de la calibración (12.282 posiciones puntuadas), con Strata-X y un mismo diseño de expertos, el 27 de noviembre de 2026.

## Requisitos de hardware

- VRAM estimada: el conjunto IQ3_S ocupa 143,5 GB y el IQ3_XXS 135,1 GB, distribuidos en 3 archivos GGUF. Se requiere almacenamiento suficiente para el conjunto completo más el tokenizer del release original.
- Configuración medida: dos RTX 3080 de 20 GB con límite de potencia a 180 W, un Xeon Gold 6148 y 125 GB de RAM. En esta máquina, las GPU alojaron 4.899 expertos del conjunto IQ3_XXS frente a 4.569 del IQ3_S, con 1.634 y 401 copias de respaldo en RAM respectivamente.
- GPU recomendadas: no se documentan pruebas en A100, H100 ni RTX 4090. La única configuración validada es la de dos RTX 3080 de 20 GB.
- Cabe en GPU de consumo: sí, en configuraciones multi-GPU con al menos 40 GB de VRAM combinada más RAM de sistema abundante (125 GB en la prueba).
- Opciones de despliegue: exclusivamente Strata-X (fork open source de Strata), con servidor en `127.0.0.1:1234` y endpoints compatibles con OpenAI y Anthropic. No es compatible con llama.cpp estándar, vLLM, Ollama ni TGI, ya que usa una cadena de arquitectura propia (`ernie55`) y un layout de tensores no soportado por el llama.cpp del 21 de noviembre de 2026.
- Latencia y throughput medidos: decodificación de 31,1-31,7 tokens/s con IQ3_S y 32,3-33,2 tokens/s con IQ3_XXS (512 tokens greedy tras calentamiento de 256, tres ejecuciones). Lectura de prompt con IQ3_XXS: 381,8 tokens/s a 2.663 tokens y 591,0 tokens/s a 20.582 tokens en frío.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| ERNIE-5.5-Flash-Preview (esta cuantizacion) | ~280B | 14B | 1.048.576 | Apache 2.0 | GGUF (Strata-X) | Hugging Face, motor propio |
| ERNIE-5.5-Flash-Preview (original Baidu) | ~280B | 14B | 1.048.576 | Apache 2.0 | FP8 | Hugging Face |
| Alternativas MoE de escala similar | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada, por lo que no es posible establecer una comparación de rendimiento objetiva.

## Limitaciones y advertencias

- Compatibilidad restringida: los archivos solo han sido probados con Strata-X y no funcionan con llama.cpp estándar, vLLM, Ollama ni TGI. El soporte de la comunidad es mínimo (4 likes, 975 descargas en el momento de la consulta).
- Riesgo de bucles en pensamiento largo: la model card advierte explícitamente de que el modelo puede entrar en un ciclo de fragmentos cortos repetidos durante razonamientos prolongados, lo que puede degradar la calidad de las respuestas en tareas de razonamiento extenso.
- Idiomas limitados: solo inglés y chino; no hay soporte documentado de castellano ni de otros idiomas.
- Sin benchmarks estándar: no se han publicado resultados de MMLU, HumanEval, GSM8K ni similares, lo que impide evaluar su calidad frente a alternativas.
- Tokenizer externo: los archivos GGUF no incluyen el tokenizer; es necesario descargarlo del repositorio original de Baidu y exportarlo, lo que añade un paso manual al despliegue.
- Cabeza draft ausente: no se incluye la cabeza DSpark del release original, por lo que no se puede aprovechar la decodificación especulativa nativa del modelo.
- Sesgos y alucinaciones: no se documentan sesgos conocidos ni tasas de alucinación en la información disponible; al ser un modelo base de Baidu entrenado principalmente en inglés y chino, es probable que presente sesgos culturales y lingüísticos propios de esos corpus, pero no hay datos que lo confirmen.
- Licencia Apache 2.0: permite uso comercial, pero al ser una cuantización derivada, conviene verificar los términos del modelo base original de Baidu antes de desplegarlo en producción.
- Fecha de publicación futura: el repositorio data de noviembre de 2026, lo que sugiere que la información disponible puede ser incompleta o que el modelo es muy reciente.

## Enlaces

- Repositorio de la cuantización: https://huggingface.co/Lowkey-Loki/Ernie-5.5-Flash-Preview-Custom-IQ4_XS-GGUF
- Modelo base FP8: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview-FP8
- Modelo base (referencia): https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview
- Motor Strata-X: https://github.com/Lowkey-Loki-SN/Strata-X
- Instrucciones de ejecución: https://github.com/Lowkey-Loki-SN/Strata-X#how-to-run
- Documentación de cuantizaciones: https://github.com/Lowkey-Loki-SN/Strata-X/blob/main/moex/docs/QUANTS.md
- Notas del port de ERNIE-5.5: https://github.com/Lowkey-Loki-SN/Strata-X/blob/main/moex/docs/ERNIE55_PLAN.md
