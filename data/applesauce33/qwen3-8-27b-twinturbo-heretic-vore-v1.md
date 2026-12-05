# applesauce33/Qwen3.8-27B-TwinTurbo-Heretic-Vore-v1

## Resumen

Qwen3.8-27B-TwinTurbo-Heretic-Vore-v1 es un ajuste fino de dominio del modelo Qwen3.8 27B, desarrollado por el usuario applesauce33, orientado a roleplay y escritura creativa de contenido adulto (NSFW), concretamente a la temática vore y tropos fantásticos relacionados. El modelo parte del checkpoint DavidAU/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-ULTRA-HERETIC-Uncensored, que a su vez es una variante "abliterated" (sin mecanismos de rechazo) del Qwen3.8 base. El ajuste se realizó mediante continued-pretraining con un LoRA de alto rango (r=64) sobre las 400 capas lineales principales del modelo de lenguaje, fusionado a fuerza 0,80 en precisión FP32 y exportado en BF16 nativo.

El modelo resuelve un problema muy específico: dotar a un LLM de vocabulario de dominio, detalle sensorial y progresión narrativa coherente en escenas de roleplay adulto, manteniendo al mismo tiempo la estabilidad de contexto largo y el seguimiento de instrucciones del modelo base. Para ello se curó un corpus de más de 54.000 relatos, se filtró y deduplicó hasta 52.495 historias únicas y se seleccionaron las 10.153 mejor puntuadas por un evaluador LLM local, generando un dataset empaquetado de 55,8 millones de tokens Qwen3.8.

Con 27.781.427.952 parámetros totales (27,78B), licencia Apache-2.0 y un tamaño de repositorio de 55,6 GB, es relevante ahora para la comunidad de roleplay local (SillyTavern, KoboldCpp, LM Studio) que busca modelos sin censura con contexto largo y thinking compacto. No obstante, su naturaleza NSFW y su temática explícita lo hacen inadecuado para cualquier despliegue de producción generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen3_5ForConditionalGeneration: 64 capas (48 Gated DeltaNet + 16 full attention), con encoder de visión y pesos MTP |
| Parametros totales | 27.781.427.952 (27,78B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el entrenamiento usó secuencias empaquetadas de 8.192 tokens; la ventana nativa del base no se especifica) |
| Tipos de cuantizacion | BF16 (repo principal), FP8 128×128 blockwise dynamic, GGUF Q6_K y Q4_K_M |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16), GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura híbrida de Qwen3.8: 64 capas en las que 48 son Gated DeltaNet (atención lineal con compuertas de decaimiento de 48 dimensiones, parámetros `in_proj_a` e `in_proj_b`) y 16 son atención completa estándar. Esta combinación busca mantener eficiencia en contextos largos sin renunciar a la calidad de la atención completa. El ajuste se aplicó exclusivamente sobre las 400 capas lineales principales del LM (`q/k/v/o_proj`, `in_proj_qkv/z`, `out_proj`, `gate/up/down_proj`), dejando congelados el encoder visual, los pesos MTP y las compuertas DeltaNet de 48 dimensiones, lo que según el autor preserva la continuidad de contexto largo y el seguimiento de instrucciones.

El entrenamiento consistió en un continued-pretraining con LoRA BF16 de rango 64 y alpha 64, dropout 0,05, sobre 435,2M parámetros entrenables (1,57% del total). Se usaron kernels Triton de `flash-linear-attention` para DeltaNet en Blackwell y `LigerFusedLinearCrossEntropyLoss`, con `adamw_8bit`, LR 3,0e-5 con decaimiento coseno, warmup del 3%, batch efectivo de 16 secuencias (131.072 tokens por paso) y secuencias empaquetadas de 8.192 tokens. El dataset final fue de 55.844.864 tokens Qwen3.8 exactos (6.817 secuencias de entrenamiento y 66 de validación provenientes de 101 historias no vistas). El 75% de las secuencias se condicionaron con cabeceras `Tags: ...` de la comunidad, y el 25% restante se dejó sin etiquetas para que estas sigan siendo opcionales. El formato de turno usa las etiquetas think nativas de Twin-Turbo con enmascaramiento de pérdida `-100` sobre el prefijo, de modo que el modelo solo entrena sobre la prosa de la historia y la terminación del turno.

## Capacidades

- Generación de texto narrativo y escritura creativa de ficción adulta, con vocabulario de dominio específico, detalle sensorial y progresión multi-fase de escenas.
- Roleplay conversacional multi-turno, con formato compatible con SillyTavern.
- Modo thinking ultra-compacto heredado del base (trazas de 2× a 20× más cortas que Qwen3.8 estándar) y modo instruct sin thinking.
- Steeración mediante cabeceras `Tags: ...` para condicionar el tono y el contenido de la respuesta.
- Capacidad de imagen-a-texto heredada del base (pipeline image-text-to-text), aunque el encoder visual quedó congelado durante el ajuste.
- Modelo "abliterated": no aplica rechazos ante prompts, con una tasa de rechazo reportada de 6/100.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Multilingüismo: limitado a inglés según la model card.

## Casos de uso

- Roleplay adulto local en SillyTavern: el modelo está entrenado con el formato de turno nativo de Twin-Turbo y etiquetas de la comunidad, por lo que se integra directamente en frontends de rol con plantillas compatibles, sin necesidad de system prompts extensos.
- Escritura creativa de ficción fantástica: la curación del corpus con puntuación LLM sobre calidad de prosa, coherencia espacial y ritmo permite generar escenas largas con progresión narrativa sin bucles ni estancamientos.
- Generación de relatos por lotes con condicionamiento por etiquetas: el 75% del entrenamiento usó cabeceras `Tags: ...`, de modo que se puede dirigir el contenido (por ejemplo, `male pred`, `graphic digestion`, `muscle`) sin reentrenar.
- Investigación sobre alineación y censura: al ser un modelo abliterated con tasa de rechazo reportada de 6/100, sirve como caso de estudio para medir cómo el continued-pretraining de dominio afecta a los mecanismos de rechazo del base.
- Fine-tuning posterior: el repo BF16 de 55,6 GB está pensado explícitamente para SFT/LoRA adicional y para generar cuantizaciones personalizadas, gracias a que los pesos se exportan en precisión nativa.
- Despliegue en hardware de consumo: las variantes GGUF Q4_K_M (17,1 GB) y Q6_K (22,6 GB) permiten inferencia local en una RTX 3090/4090 de 24 GB o en una RTX 5090 de 32 GB con contexto amplio, mediante LM Studio, KoboldCpp, Ollama o llama.cpp.
- Servido de alta concurrencia: la variante FP8 de 30,9 GB está pensada para vLLM o SGLang en GPUs de 48-96 GB o en 2× RTX 5090, con una decodificación aproximadamente 2× más rápida que BF16 según el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: BF16 ~55,6 GB; FP8 ~30,9 GB; GGUF Q6_K ~22,6 GB; GGUF Q4_K_M ~17,1 GB.
- GPU recomendadas para BF16: RTX PRO 6000, H100, H200 o B200 (80-192 GB de VRAM).
- GPU para FP8: 48-96 GB de VRAM o 2× RTX 5090.
- Cabe en GPU de consumo: sí, en RTX 3090 o RTX 4090 (24 GB) con Q4_K_M, y en RTX 5090 (32 GB) con Q6_K y contexto amplio.
- Opciones de despliegue: vLLM y SGLang para FP8; LM Studio, KoboldCpp, Ollama y llama.cpp para GGUF; transformers para BF16.
- Latencia y throughput: el autor reporta decodificación aproximadamente 2× más rápida en FP8 que en BF16, sin cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-TwinTurbo-Heretic-Vore-v1 | 27,78B | no disponible | Apache-2.0 | HF (BF16, FP8, GGUF) | Especializado en roleplay NSFW vore; abliterated |
| DavidAU/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-ULTRA-HERETIC-Uncensored | 27,78B (base) | no disponible | Apache-2.0 | HF | Modelo base sin el ajuste de dominio; mismo esqueleto arquitectónico |
| applesauce33/Gemma-4-31B-Heretic-RP-Vore-v1 | 31B (aproximado) | no disponible | no disponible | HF | Hermano del mismo autor, entrenado sobre el mismo corpus curado, con arquitectura Gemma 4 |

## Limitaciones y advertencias

- Contenido NSFW explícito (18+): el modelo está entrenado sobre ficción adulta con temática vore y tropos relacionados; no es apto para uso generalista ni para menores.
- Modelo abliterated: no aplica rechazos ante prompts, con una tasa de rechazo reportada de 6/100; el autor declara que la responsabilidad del contenido generado recae en el usuario.
- Riesgo de alucinación: como todo LLM, puede inventar detalles; en ficción esto es menos problemático, pero en usos factuales es un riesgo alto.
- Idiomas: solo inglés según la model card; el rendimiento en castellano no está evaluado y probablemente sea degradado.
- Contexto: la ventana nativa no se especifica en la información disponible; el entrenamiento usó 8.192 tokens empaquetados, aunque la arquitectura híbrida DeltaNet está diseñada para contextos largos.
- Licencia Apache-2.0: permite uso comercial según los términos de la licencia, pero el contenido generado y la temática del modelo pueden contravenir políticas de plataformas, términos de servicio de proveedores cloud y legislación local sobre contenido adulto.
- Despliegue en producción: inadecuado para atención al cliente, asistentes generales o cualquier aplicación expuesta a usuarios no advertidos; requiere filtros y advertencias explícitas.
- Sesgos: no hay información sobre evaluación de sesgos en la model card; el corpus proviene de relatos scrapeados de la comunidad, con los sesgos inherentes a esa fuente.
- El encoder visual quedó congelado durante el ajuste, por lo que las capacidades de imagen-a-texto no se han reforzado y pueden estar por debajo del base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/applesauce33/Qwen3.8-27B-TwinTurbo-Heretic-Vore-v1
- Modelo base: https://huggingface.co/DavidAU/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-ULTRA-HERETIC-Uncensored
- Variante FP8: https://huggingface.co/applesauce33/Qwen3.8-27B-TwinTurbo-Heretic-Vore-v1-FP8
- Variante GGUF: https://huggingface.co/applesauce33/Qwen3.8-27B-TwinTurbo-Heretic-Vore-v1-GGUF
- Modelo hermano Gemma 4 31B: https://huggingface.co/applesauce33/Gemma-4-31B-Heretic-RP-Vore-v1
