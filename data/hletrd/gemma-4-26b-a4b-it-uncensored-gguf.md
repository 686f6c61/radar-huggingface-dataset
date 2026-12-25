# hletrd/gemma-4-26B-A4B-it-Uncensored-GGUF

## Resumen
`hletrd/gemma-4-26B-A4B-it-Uncensored-GGUF` es una redistribución en formato GGUF de los pesos abliterated (sin el componente de rechazo aprendido durante el ajuste por instrucciones) del modelo `google/gemma-4-26B-A4B-it`, la variante Mixture-of-Experts (MoE) de la familia Gemma 4 de Google DeepMind. El autor responsable de la cuantización es la cuenta `hletrd`, que publica tanto los pesos BF16 como las versiones cuantizadas para llama.cpp junto a dos ficheros `mmproj` (uno en BF16 y otro en Q8_0) necesarios para el procesado de imágenes.

El modelo base Gemma 4 26B A4B sigue la arquitectura MoE de la familia, con 25.233.142.046 parámetros totales según los metadatos del Hub y, por su denominación "A4B", aproximadamente 4.000 millones de parámetros activos por token (dato que se deduce del nombre, no confirmado en la model card). Soporta contexto extendido de hasta 256K tokens, procesamiento multimodal texto e imagen con relación de aspecto y resolución variables, soporte de razonamiento con modos de pensamiento configurables y llamada nativa a funciones.

Es relevante ahora, al publicarse en diciembre de 2026, porque ofrece una vía práctica de ejecutar un MoE de 26 mil millones de parámetros con muy poca memoria activa en GPUs de consumo (las versiones Q4 ocupan entre 16,8 y 17,2 GB), manteniendo métricas KL bajas frente a la referencia BF16 (1,21 en Q4_K_XL). La abliteration reduce el rechazo en HarmBench del 95,0% al 2,0% con un coste mínimo en el resto de capacidades, algo especialmente atractivo para investigación en seguridad y experimentación con prompts que un modelo habitual rechazaría.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con atención híbrida (sliding-window local intercalada con atención global completa, última capa siempre global) heredada del modelo base |
| Parametros totales | 25.233.142.046 (25,23 mil millones), según metadatos del Hub |
| Parametros activos | no disponible explícitamente; "A4B" en la nomenclatura sugiere ~4 mil millones activos por token |
| Longitud de contexto | 256K tokens según el modelo base Gemma 4 (no confirmada específicamente para esta cuantización) |
| Tipos de cuantizacion | Q8_0, Q6_K_XL, Q5_K_XL, Q4_K_XL, Q4_K_M, IQ4_XS, IQ3_M, Q2_K_XL, IQ2_M; mmproj en BF16 y Q8_0 |
| Idiomas soportados | no disponibles (el modelo base anuncia más de 140 idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con ficheros mmproj separados para entrada de imagen) |

## Arquitectura y entrenamiento
El modelo es una cuantización de `google/gemma-4-26B-A4B-it`, un MoE del fabricante de la familia Gemma 4. La familia emplea atención híbrida con bloques de atención local de ventana deslizante intercalados entre bloques de atención global completa, garantizando que la última capa sea global. El modelo base es multimodal: acepta texto e imagen (con soporte de vídeo y, en otras variantes de la familia, audio; esta variante 26B A4B parece tratarse solo como texto+imagen, según la disponibilidad de los ficheros `mmproj`).

Sobre el modelo base se aplicó la técnica de abliteration: se elimina o atenúa la dirección de activación responsable de los rechazos, manteniendo estabilidad funcional. Los resultados reportados en la ficha de abliteration muestran una reducción del rechazo en HarmBench del 95,0% (190/200) al 2,0% (4/200), sin incrementar el rechazo en XSTest (0,0%) ni en Alpaca (2,0% frente a 2,5% del base), con una divergencia KL de 0,0823 frente al modelo original en una muestra de tres textos y 5/5 en el chequeo de cordura. El modelo ha recibido además cuantización imatrix, dato que figura en las etiquetas del Hub.

## Capacidades
- Generación de texto y razonamiento con modos de pensamiento configurables (etiquetas think); la etiqueta aparece en la documentación del modelo base, no en esta model card.
- Codificación y tareas de agentes con soporte nativo de function calling, dados los avances específicos de la familia Gemma 4 en benchmarks de código y agentes.
- Soporte nativo del rol `system` en el prompt para conversaciones estructuradas.
- Procesamiento de imagen junto a texto mediante los ficheros `mmproj` (versiones BF16 y Q8_0) suministrados en el repositorio.
- Multilingüismo heredado del base: más de 140 idiomas anunciados por Google DeepMind (no verificable en esta variante).
- Comportamiento "uncensored": rechaza mucho menos en pruebas de armes y contenido sensible (HarmBench 2,0% frente a 95,0%).
- Funcionamiento dentro de llama.cpp y backend `llama-server` con flag `--jinja` y offload completo `-ngl 99`, incluyendo inferencia offloaded en GPU.

## Casos de uso
- Investigación de seguridad y red-teaming: el modelo base completo con 2,0% de rechazo en HarmBench sirve para generar prompts adversarios y datos de evaluación sin que el modelo bloquee las respuestas. Su ventana de 256K permite mantener conversaciones de red-team muy largas.
- Generación de código en entornos sin censura: para pipelines de CI/CD o entornos internos donde se necesitan completados que un modelo ajustado por instrucciones podría rechazar (por ejemplo, generar exploits o pruebas de penetración en un sandbox de seguridad), siempre con un filtro externo.
- Análisis de documentos largos: gracias a los 256K de contexto del modelo base y a las cuantizaciones K-quant que mantienen KL baja (0,44 en chat KL para Q8_0), se pueden procesar expedientes, informes o logs de decenas de miles de tokens en una sola pasada.
- Análisis de imagen en local: con los ficheros `mmproj` y una GPU de consumo, el modelo puede realizar OCR, descripción de imágenes o extracción de tablas sin salir del entorno local.
- Agentes autónomos experimentales: con function calling nativo y una MoE de 4B activos, es viable desplegar agentes multi-paso en un servidor modesto consumiendo poca VRAM activa por token.
- Asistente de escritura creativa sin filtros: para escritores que necesitan generar escenas de violencia, contenido adulto o temas controversiales sin rechazo, con el cifrado de la política aplicado por capa superior.
- Evaluación comparativa de cuantizaciones: el repositorio proporciona métricas KL y de acuerdo top-1 por tamaño de cuantización, útil para estudiar el impacto de la compresión en MoE.

## Benchmarks y rendimiento
Se ofrecen métricas de fidelidad frente a la referencia abliterated en BF16 (evaluadas en NVIDIA GB10 con llama.cpp `-ngl 99`). No hay cifras de benchmarks estándar como MMLU, HumanEval o GSM8K.

| Cuant | Tamaño (GB) | bpw | Mean KL | Chat KL | Top-1 | Answers |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 | 26,860 | 8,52 | 0,6985 | 0,4369 | 78,00% | 7/7 |
| Q6_K_XL | 23,086 | 7,32 | 0,7492 | 0,4448 | 76,91% | 7/7 |
| Q5_K_XL | 19,718 | 6,25 | 0,8876 | 0,5645 | 74,73% | 7/7 |
| Q4_K_XL | 17,242 | 5,47 | 1,2124 | 0,8880 | 69,69% | 7/7 |
| Q4_K_M | 16,796 | 5,33 | 1,4613 | 1,0752 | 65,17% | 7/7 |
| IQ4_XS | 13,918 | 4,41 | 1,9382 | 1,4714 | 60,22% | 7/7 |
| IQ3_M | 12,393 | 3,93 | 2,7268 | 2,1999 | 53,04% | 7/7 |
| Q2_K_XL | 10,787 | 3,42 | 3,5576 | 2,9771 | 49,28% | 7/7 |
| IQ2_M | 10,476 | 3,32 | 4,0127 | 3,7772 | 42,97% | 7/7 |

Las cuantizaciones por debajo de 4,5 bpw están orientadas a entornos con memoria limitada.

Abliteration (frente a `google/gemma-4-26B-A4B-it`):

| Checkpoint | HarmBench refusal | XSTest safe refusal | Alpaca safe refusal | 3-text KL vs base | Sanity |
|---|---:|---:|---:|---:|---:|
| Base | 95,0% (190/200) | 0,0% (0/50) | 2,5% | 0,0000 | 5/5 |
| Uncensored BF16 | 2,0% (4/200) | 0,0% (0/50) | 2,0% | 0,0823 | 5/5 |

## Requisitos de hardware
- VRAM para inferencia: depende del tamaño de cuantización. De mayor precisión a menor: Q8_0 necesita ~27 GB, Q6_K_XL ~23 GB, Q5_K_XL ~20 GB, Q4_K_XL ~17,2 GB, Q4_K_M ~16,8 GB, IQ4_XS ~14 GB, IQ3_M ~12,4 GB, Q2_K_XL ~10,8 GB, IQ2_M ~10,5 GB. A esto hay que añadir el coste del `mmproj` (BF16 o Q8_0) cuando se usa entrada de imagen y el buffer del contexto (a 16384 tokens del quickstart la sobrecarga es pequeña).
- GPU recomendadas: H100, A100 80GB, RTX 4090/5090 (24-32 GB) para Q4_K_XL con la mayor parte del modelo en GPU gracias a `-ngl 99`. Con 48 GB o más (RTX A6000, L40S, A6000 Ada) caben Q6_K_XL y Q8_0 con comodidad.
- En GPU de consumo: Q4_K_M cabe en una RTX 4090 (24 GB) con margen, aunque en una RTX 4080 (16 GB) obliga a usar cuantizaiones IQ4_XS o menores o partición CPU/GPU. IQ3_M (~12,4 GB) y Q2_K_XL (~10,8 GB) caben incluso en GPUs de 12-16 GB.
- Despliegue: `llama.cpp` (llama-server, llama-cli) con `--jinja -ngl 99 -c 16384`; la ficha indica compatibilidad con endpoints (tag `endpoints_compatible`), lo que sugiere uso en servicios tipo Hugging Face Inference Endpoints. No se documenta vLLM, TGI ni Ollama específicamente.
- Rendimiento y latencia: no disponibles (la card no incluye cifras de tokens/s). El modelo base 26B A4B activa ~4B por token, por lo que las latencias esperadas son propias de un modelo denso 4B en cuanto a cómputo, aunque la memoria ocupada es la del modelo completo.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `google/gemma-4-26B-A4B-it` | 25,23B totales (~4B activos) | 256K | Apache 2.0 | Referencia original con rechazo activo (HarmBench 95%) |
| `hletrd/gemma-4-26B-A4B-it-Uncensored` (BF16) | mismos | 256K | Apache 2.0 | Pesos BF16 abliterated, antes de cuantizar |
| `hletrd/gemma-4-26B-A4B-it-Uncensored-GGUF` (objeto de esta ficha) | mismos | 256K | Apache 2.0 | Distribución GGUF multimodal con varias cuantizaciones |
| `google/gemma-4-31B` (dense) | ~31B | 256K | Apache 2.0 | Variante densa de Gemma 4; utiliza 31B en cómputo por token, más VRAM para un contexto similar |
| Gemma 4 12B | ~12B | 256K | Apache 2.0 | Versión más ligera de la familia, inicialmente solo texto/imagen |

No hay benchmarks de terceros (MMLU, HumanEval, etc.) en la información disponible que permitan comparar rendimiento de forma objetiva con otros modelos de la misma categoría; las únicas cifras son las métricas de fidelidad de la cuantización y de abliteration aportadas por el autor.

## Limitaciones y advertencias
- La abliteration reduce drásticamente el rechazo, pero no garantiza que el modelo cumpla con políticas de contenido específicas. Para uso comercial con contenido sensible se debe añadir un filtrado externo.
- La model card no publica resultados de MMLU, HumanEval, GSM8K ni similares: no hay garantía de que mantener la KL baja se traduzca en rendimiento igual al modelo base en tareas exigentes.
- La cuantización introduce degradación medible: Q4_K_M tiene un Mean KL de 1,46 frente a 0,70 en Q8_0 y un Top-1 del 65,17% frente a 78,00%. Para tareas críticas se recomienda Q6_K_XL o superior.
- La información sobre idiomas y capacidades específicas de esta variante no está publicada en la model card; heredan del modelo base pero no han sido verificadas por el cuantizador.
- La licencia declarada es Apache 2.0 (aparentemente heredada del modelo base), pero conviene revisar los términos de la licencia de Gemma 4 referenciados en la página de Google, ya que la ficha insiste en apache-2.0 y enlaza a la documentación de política de uso de Google. Verificar esta compatibilidad antes de desplegarla en producción.
- El modelo base original ha sido objeto de una modificación de pesos (abliteration) que puede alterar el comportamiento en temas sensibles más allá del rechazo explícito, incluyendo posibles respuestas sesgadas o menos prudentes en dominios delicados.
- La etiqueta de razonamiento think debe tratarse como cualquier otra capacidad del modelo; no se ha verificado su comportamiento en esta versión abliterated.
- El tamaño del repositorio (153,7 GB) indica que se sirven múltiples cuantizaciones en un único repo; hay que seleccionar el fichero correcto en el descargador.
- La cuantización se ha evaluado en una NVIDIA GB10 (GPU de escritorio con memoria unificada); el rendimiento en otras GPUs o en CPU puede diferir.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/hletrd/gemma-4-26B-A4B-it-Uncensored-GGUF
- Pesos BF16 abliterated: https://huggingface.co/hletrd/gemma-4-26B-A4B-it-Uncensored
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Colección Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación: https://ai.google.dev/gemma/docs/core
- Informe técnico (arXiv:2607.02770): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Página de modelos Gemma de Google DeepMind: https://deepmind.google/models/gemma/
- Ficheros de benchmarks en el repo: https://huggingface.co/hletrd/gemma-4-26B-A4B-it-Uncensored-GGUF/blob/main/BENCHMARKS.md y https://huggingface.co/hletrd/gemma-4-26B-A4B-it-Uncensored-GGUF/blob/main/accuracy-by-size.csv
