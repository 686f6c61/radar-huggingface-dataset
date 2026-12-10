# KETI-NLP/qwen38-vision-captioner-lora

## Resumen

KETI-NLP/qwen38-vision-captioner-lora es un conjunto de dos adaptadores LoRA especializados en captioning visual y extraccion estructurada de texto (OCR) a partir de imagenes. Lo desarrolla KETI-NLP (Korea Electronics Technology Institute, division de procesamiento de lenguaje natural) y se publica como adaptador PEFT sobre el modelo multimodal Qwen/Qwen3.8-Flash-Next-FP8. El repositorio incluye dos adaptadores diferenciados: kor-v9-sft, orientado a documentos, tablas, menus, carteles y OCR de productos en coreano, y en-v7-final, orientado a escenas visuales naturales y contenido general en ingles.

El problema que resuelve es la generacion de descripciones visuales densas y sin perdida de informacion, separando observaciones directas de inferencias y transcribiendo literalmente todo el texto visible. Frente al modelo base, los adaptadores mejoran la precision de los hechos descritos (de 11,79 a 13,58 en coreano y de 10,86 a 12,87 en ingles en la metrica Net Facts) y reducen la tasa de captions rotos a cero en el conjunto de evaluacion ingles.

Es relevante porque demuestra un flujo de destilacion de captioning visual con adaptadores de rango alto (r=128, alpha=256, target_mode=all) que pueden servirse simultaneamente en una unica instancia de vLLM con un coste adicional de VRAM de aproximadamente 0,6 GB, lo que abarata el despliegue en produccion de pipelines de OCR y documentacion visual multilingue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal Qwen3.8-Flash-Next-FP8 |
| Parametros totales | no disponible (adaptadores LoRA; el modelo base no declara parametros en la informacion disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens en la configuracion de ejemplo (max_model_len); entrenamiento con max_length=16.384 |
| Tipos de cuantizacion | no disponible para los adaptadores; el modelo base se distribuye en FP8 |
| Idiomas soportados | coreano (ko) e ingles (en) |
| Licencia | Apache 2.0, sujeta a la licencia upstream de Qwen/Qwen3.8-Flash-Next-FP8 |
| Formato de pesos | safetensors (adaptadores PEFT) |
| Rango LoRA | r=128, alpha=256, target_mode=all |
| Tamano del repositorio | 2,7 GB |
| Libreria | peft |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

Los adaptadores se aplican sobre Qwen3.8-Flash-Next-FP8, un modelo vision-language multimodal de la familia Qwen. Cada adaptador es un LoRA de rango 128 y alpha 256 con target_mode=all, es decir, se inyectan matrices de bajo rango en todas las proyecciones compatibles del transformer subyacente. El repositorio empaqueta dos adaptadores independientes que comparten el mismo modelo base y se sirven de forma concurrente en vLLM mediante --enable-lora y max_loras=2.

El entrenamiento de kor-v9-sft emplea 31.878 filas sin truncar (18.878 en coreano y 13.000 en ingles) con max_length=16.384. El adaptador en-v7-final se entrena con 17.388 filas SFT sin truncar mas 1.584 pares de preferencia RPO (on-policy). La innovacion principal es el enfoque de destilacion de captioning con separacion explicita entre observaciones, interpretaciones (con campo basis), texto visible (con etiquetas clear/partial/unreadable) y un caption en prosa natural, forzando salida JSON estricta. El pipeline completo, incluido el enrutado automatico KOR/EN y la integracion de un critico visual, esta disponible en el repositorio visual-caption-distill.

## Capacidades

- Generacion de captions visuales ultra detallados y sin perdida de informacion, en formato JSON estructurado con claves observations, interpretations, visible_text y caption.
- OCR y transcripcion literal de texto visible en imagenes, con marcado de legibilidad (clear, partial, unreadable).
- Extraccion estructurada de tablas, documentos, menus, carteles y etiquetas de producto, con especialidad en coreano.
- Descripcion de escenas visuales naturales y contenido general en ingles.
- Separacion entre hechos observados e inferencias plausibles, con justificacion (basis) para cada interpretacion.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita; el flujo con critico visual y OCR dedicado actua como cascada de verificacion.
- Capacidades multilingues limitadas a coreano e ingles.
- Modo thinking desactivable (enable_thinking=False en la plantilla de chat); el modo thinking del modelo base no se documenta para estos adaptadores.
- Servido simultaneo de ambos adaptadores en una sola instancia de vLLM.

## Casos de uso

- Digitalizacion de documentos coreanos con tablas: el adaptador kor-v9-sft alcanza un 95,6% de Frontier en la categoria doc y un 98,38% de recall de OCR, por lo que es adecuado para convertir facturas, formularios e informes en JSON estructurado con texto transcrito literalmente.
- Lectura de menus y carteles en coreano: con un 66,6% de Frontier en la categoria menu y un 93,02% de QA, sirve para aplicaciones de traduccion o accesibilidad que necesitan extraer platos, precios y avisos de imagenes reales.
- OCR de etiquetas y envases de producto: la categoria object_text obtiene un 90,22% de recall y un 90,64% de QA, util para catalogacion de inventario o verificacion de ingredientes y caducidades.
- Accesibilidad visual: generar descripciones densas de imagenes para lectores de pantalla o audiodescripcion, con separacion entre lo observado y lo inferido para evitar afirmaciones no fundamentadas.
- Moderacion y auditoria de contenido visual: el adaptador en-v7-final, combinado con el critico visual, alcanza un 91,5% de Frontier y cero captions rotos sobre 3.169 muestras, lo que lo hace apto para pipelines que requieren descripciones fiables y verificables.
- Enriquecimiento de datasets multimodales: usar los adaptadores para destilar captions de alta calidad sobre grandes corpus de imagenes, con coste de API cero y salida JSON lista para entrenamiento posterior.
- Sistemas de documentacion tecnica o e-commerce: generar fichas de producto y descripciones de imagenes de catalogo en ingles con el adaptador en-v7-final, integrable en un pipeline vLLM con enrutado automatico por idioma.

## Benchmarks y rendimiento

### Coreano (kor120, n=120: 30 doc + 30 sign + 30 menu + 30 object_text)

| Modelo / pipeline | Coste API | Net Facts | Frontier % | Precision | OCR P / R | QA |
|---|---|---|---|---|---|---|
| Base Qwen3.8-Flash-Next-FP8 | 0 $ | 11,79 | 58,2% | 83,84% | 88,89% / 94,36% | 79,64% |
| kor-v9-sft (1 pasada) | 0 $ | 13,58 | 67,0% | 89,87% | 88,37% / 98,23% | 85,54% |
| kor-v9-sft + OCR dedicado + Critic | 0 $ | 14,99 | 74,0% | 90,17% | 92,78% / 95,57% | 92,77% |
| kor-v9-sft + OCR + Critic (cascada 19,2%) | 19,2% | 16,54 | 81,6% | 92,61% | 95,22% / 96,71% | 94,48% |

Desglose por categoria con el pipeline completo: doc 95,6% Frontier (Net Facts 15,27), menu 66,6% (15,17), object_text 66,6% (15,80) y sign 73,8% (13,73).

### Ingles (en120, n=115)

| Modelo / pipeline | Coste API | Net Facts | Frontier % | Precision | QA |
|---|---|---|---|---|---|
| Base Qwen3.8-Flash-Next-FP8 | 0 $ | 10,86 | 62,6% | 82,58% | 75,88% |
| en-v7-final (1 pasada) | 0 $ | 12,87 | 74,2% | 84,94% | 76,01% |
| en-v7-final + Visual Critic | 0 $ | 15,87 | 91,5% | 89,49% | 90,65% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las metricas anteriores son propias del autor sobre conjuntos de evaluacion de captioning y OCR.

## Requisitos de hardware

- El modelo base Qwen3.8-Flash-Next-FP8 se sirve en FP8 con dtype bfloat16 en la configuracion de ejemplo; la VRAM necesaria para el modelo base no se especifica en la informacion disponible.
- Los dos adaptadores LoRA anaden aproximadamente 0,6 GB de VRAM adicional cuando se sirven simultaneamente con --enable_lora y max_loras=2.
- El repositorio de adaptadores ocupa 2,7 GB en disco.
- GPU recomendadas: no disponible de forma explicita; por el formato FP8 del modelo base y la longitud de contexto de 32.768 tokens, se requiere una GPU con soporte FP8 (serie H100, A100 o equivalentes). No se confirma que quepa en GPU de consumo.
- Opciones de despliegue: vLLM con soporte LoRA (configuracion documentada con max_model_len=32768, max_lora_rank=128). Otros motores como llama.cpp, Ollama o TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KETI-NLP/qwen38-vision-captioner-lora | LoRA r=128 sobre Qwen3.8-Flash-Next-FP8 | 32.768 tokens (config. ejemplo) | Net Facts 13,58 (ko) y 12,87 (en) en 1 pasada; hasta 15,87 con Critic | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.8-Flash-Next-FP8 (base) | no disponible | no disponible | Net Facts 11,79 (ko) y 10,86 (en) | no disponible | Hugging Face |
| KETI-NLP/gemma4-31b-visual-critic | no disponible | no disponible | Critico de alucinaciones visuales, complementario | no disponible | Hugging Face |

No se dispone de datos de otros modelos de captioning comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Los adaptadores estan especializados en coreano e ingles; no se documenta soporte para otros idiomas.
- El rendimiento en categorias como menu y object_text es notablemente inferior al de documentos (66,6% frente a 95,6% de Frontier), por lo que la precision varia mucho segun el tipo de imagen.
- El modelo base puede alucinar; los propios autores publican un critico visual (gemma4-31b-visual-critic) para mitigar este riesgo, lo que implica que el uso en produccion sin verificacion adicional puede degradar la fiabilidad.
- La salida exige JSON estricto con claves fijas; desviaciones del prompt pueden producir respuestas no parseables.
- La licencia Apache 2.0 de los adaptadores esta sujeta a la licencia upstream del modelo base Qwen/Qwen3.8-Flash-Next-FP8, cuyos terminos no se detallan en la informacion disponible; conviene revisarlos antes de uso comercial.
- El repositorio registra 0 descargas y 0 likes, lo que indica ausencia de validacion externa por parte de la comunidad.
- No se han publicado benchmarks estandar (MMLU, HumanEval, GSM8K) ni datos de sesgos; las metricas disponibles son propietarias del autor.
- El despliegue documentado depende de vLLM con soporte LoRA; no se confirma compatibilidad con otros motores de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KETI-NLP/qwen38-vision-captioner-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8
- Critico visual complementario: https://huggingface.co/KETI-NLP/gemma4-31b-visual-critic
- Codigo y pipeline completo: https://github.com/KETI-NLP/visual-caption-distill
