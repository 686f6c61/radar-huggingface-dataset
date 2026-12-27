# big-boy-mazid/translategemma-12b-bn2ipa-8lang-qlora

## Resumen

`big-boy-mazid/translategemma-12b-bn2ipa-8lang-qlora` es un adaptador LoRA (QLoRA) sobre `google/translategemma-12b-it` que traduce texto en bangla a transcripción en el Alfabeto Fonético Internacional (IPA) para ocho lenguas de Bangladés: asamés, urdu de Daca (Dhakaiya Urdu), garo (dialectos A'beng, Atong y Megam), kokborok (tripura), marma y santali. Lo publica el autor Abdullah Al Mazid Zomader (BRAC University) como artefacto de investigación asociado al artículo *What Can a Small Elicited Corpus Teach a Translation Model? An Empirical Study of Bangla-to-IPA Translation for Eight Low-Resource Languages of Bangladesh* (arXiv:2603.05272).

El modelo base es un transformer multimodal de 12.000 millones de parámetros de la familia Gemma, orientado a traducción en modo instrucción (`-it`). El adaptador se entrenó con LoRA de rango 16 sobre el base cuantizado en 4 bits NF4, con un corpus elicitado de 14.609 pares en total repartidos entre las ocho lenguas. El repositorio pesa 0,3 GB porque solo contiene los pesos del adaptador, no el base.

Su relevancia es metodológica más que práctica: sirve para medir cuánto puede aprender un modelo grande de traducción fonética con corpus de muy bajos recursos (menos de 2.000 pares por lengua) y para fijar una línea base reproducible en un dominio casi inexistente. El propio autor advierte que no es un traductor utilizable: sobre la muestra de test (1.649 ítems) obtiene 31,55 chrF++, 54,08 CER y solo un 12,01 % de coincidencia exacta, frente a 36,2 chrF++ de ByT5-large, el mejor sistema del artículo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de decoder (base: TranslateGemma 12B Instruct, multimodal) con adaptador LoRA (r = 16) en precisión 4 bits NF4 |
| Parametros totales | 12.000 millones (modelo base, según el nombre del ID); adaptador LoRA de rango 16, número de parámetros no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Base entrenado en 4 bits NF4; el adaptador se distribuye en safetensors (precisiones adicionales no disponibles) |
| Idiomas soportados | bn (entrada) y salida en IPA para as, grt, trp, rmz, sat, ur; etiquetas de idioma declaradas: bn, as, grt, trp, rmz, sat, ur |
| Licencia | gemma (licencia de Gemma, heredada del base) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA; el base no se incluye) |

## Arquitectura y entrenamiento

El núcleo es el modelo base `google/translategemma-12b-it`, cargado en la documentación con `AutoModelForImageTextToText` en bfloat16 y sobre el que se aplica un adaptador `PeftModel`. El entrenamiento se hizo en configuración QLoRA: base cuantizado en 4 bits NF4 y adaptadores LoRA de rango 16. No se documenta en la información disponible la arquitectura interna exacta del base ni detalles de cabezas de atención, positional encoding, decodificación especulativa o estrategia de atención, más allá de ser un transformer de la familia Gemma cargado en bfloat16 y con precisión reducida de cuantización en piercing.

Los datos provienen de las ocho lenguas del Multilingual Cloud Corpus (Rashid, 2026, arXiv:2603.05272): 14.609 pares de entrenamiento que mezclan oraciones completas y entradas tipo diccionario (palabras sueltas y frases cortas). Existe una única partición train/dev/test compartida por todas las lenguas, construida a partir del prompt en bangla. No se informa del número exacto de tokens, de la composición del dataset por lengua, ni de si hubo RLHF, DPO o ajuste por preferencias; la tarea es de aprendizaje supervisado sobre pares (bangla → IPA). Tampoco se documentan innovaciones técnicas adicionales al propio esquema LoRA/QLoRA y al uso de un modelo grande preentrenado sobre un corpus pequeño.

## Capacidades

- Traducción de bangla a transcripción IPA para ocho variedades lingüísticas de Bangladés con un único modelo, seleccionando la lengua destino mediante instrucción en lenguaje natural en el prompt.
- Generación de texto condicionada por instrucciones, heredada del base instrucción (pipeline `text-generation`).
- Soporte de nombres de idioma en el prompt, incluyendo los tres dialectos garo (A'beng, Atong y Megam) por separado.
- No se documenta soporte de tool calling ni function calling.
- No se documenta uso como agente ni razonamiento multi-paso.
- No se documentan modos de razonamiento (thinking) ni etiquetas think.
- No se documentan capacidades de visión o audio aprovechadas en este adaptador, pese a que el base sea multimodal.

## Casos de uso

- Investigación sobre traducción de bajos recursos: sirve como línea base reproducible para estudios que comparan corpus elicitados pequeños frente a modelos entrenados con más datos; el artículo publica configuraciones en `train_config.json` y métricas por lengua en `metrics_test.json` para replicar experimentos.
- Evaluación de aprendizaje de vocabulario nuevo: al medir cómo falla en palabras que no aparecen en entrenamiento (el 71 % de las respuestas de una palabra en test no están en train), permite estudiar la brecha entre memoria y generalización léxica.
- Estudio de transcripción fonética asistida por modelos generativos: útil para analizar la calidad de salidas IPA frente a enfoques como ByT5-large (36,2 chrF++) en el mismo conjunto de test.
- Prototipo para análisis lingüístico comparado: permite explorar, con cautela y revisión humana, formas IPA propuestas para lenguas del norte de Bangladés sin infraestructura previa de traducción.
- Revisión humana asistida en trabajo de campo: el modelo produce transcripciones candidatas con beam search (`num_beams=4`, `max_new_tokens=256`) que un lingüista puede contrastar, no como traductor final.
- Evaluación metodológica de QLoRA sobre bases de 12B: como caso de aplicación, muestra un flujo completo de adaptación económica (0,3 GB de adaptador) sobre un modelo grande cuantizado en NF4 para una tarea especializada.

## Benchmarks y rendimiento

Resultados del autor sobre el test (1.649 ítems, las ocho lenguas). El ciclo de entrenamiento del test corresponde al adaptador publicado.

| Sistema | chrF++ ↑ | CER ↓ | Exact match % ↑ |
|---|---:|---:|---:|
| Este adaptador (QLoRA r=16 sobre TranslateGemma 12B) | 31,55 | 54,08 | 12,01 |
| ByT5-large (mejor del artículo, media de 3 ejecuciones) | 36,2 | no disponible | no disponible |
| Qwen2.5-14B con ejemplos similares en el prompt | 26,5 | no disponible | no disponible |
| Recuperación del ejemplo de entrenamiento más próximo | 22,2 | no disponible | no disponible |
| Respuestas de entrenamiento aleatorias | 8,5 | no disponible | no disponible |

Los datos por lengua no se reproducen en la información proporcionada; el autor indica que están en `metrics_test.json`.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El flujo de uso del autor carga el base `google/translategemma-12b-it` en bfloat16 con `device_map="auto"` antes de aplicar el adaptador, lo que demanda alrededor de 24 GB para los 12B en bf16, más margen para la longitud del prompt y la caché.
- Si se aplica cuantización 4 bits NF4 en inferencia (la empleada en entrenamiento), la huella de pesos baja a unos 6-7 GB, aunque el kit de uso del README no la indica.
- GPU recomendadas: no disponibles en la buena documentación. Para bf16 se recomiendan tarjetas con al menos 40-80 GB (A100 40 GB / H100) si se desea margen; no hay benchmarks de los autores sobre GPU concretas.
- ¿Cabe en consumer GPU? En bf16 no en una tarjeta de 24 GB con el procedimiento del repositorio; en 4 bits cabría en una RTX 3090/4090 (24 GB), pero no está verificado por el autor.
- Opciones de despliegue: `transformers` + `peft` (flujo oficial documentado, con `AutoModelForImageTextToText`, `AutoTokenizer` y `PeftModel`); no se documentan vLLM, llama.cpp, Ollama ni TGI, ni existe variante GGUF publicada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Mecanismo | chrF++ (test) | CER | Exact match | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---:|---|---|
| Este adaptador (QLoRA) | 12B base + LoRA r=16 | Adaptación PEFT de TranslateGemma | 31,55 | 54,08 | 12,01 % | gemma | Repo HF (0,3 GB, solo adaptador) |
| ByT5-large (referencia del artículo) | ~0,9B | Encoder-decoder byte-level | 36,2 | no disponible | no disponible | no disponible en la información | Sistema de referencia del paper, no del repo |
| Qwen2.5-14B (prompting con ejemplos) | 14B | LLM generalista con few-shot | 26,5 | no disponible | no disponible | no disponible en la información | Público en HF, no específico de IPA |

## Limitaciones y advertencias

- El autor indica explícitamente que es un modelo de investigación, no un traductor usable, y que no debe usarse su salida como traducción.
- Sobre palabras sueltas reales rara vez acierta: cerca del 71 % de las respuestas de una palabra en test no aparecen en entrenamiento, y esas no las aprende.
- El corpus se elicitó con una única plantilla, por lo que el modelo rinde mejor en las formas verbales repetidas de la plantilla y peor en vocabulario nuevo.
- Marma agrupa dos variedades bajo una misma etiqueta de lengua, lo que introduce ambigüedad en la salida.
- La longitud de contexto no está documentada; el ejemplo del autor usa `max_new_tokens=256`, lo que sugiere entradas cortas.
- Riesgo de alucinación alto en IPA: CER del 54,08 y coincidencia exacta del 12,01 % implican transcripciones normalmente incorrectas a nivel de carácter.
- Restricciones de licencia: el adaptador hereda la licencia `gemma` del modelo base y debe aceptarse la licencia del base antes del uso; además debe respetarse la licencia y los términos del corpus (Multilingual Cloud Corpus). El uso comercial está sujeto a los términos de la licencia Gemma y del corpus, no se detalla aquí una autorización explícita.
- Despliegue: el repositorio no contiene el modelo base ni pesos GGUF; no hay herramientas de despliegue alternativas verificadas, y el journal `peft` requiere cargar primero `google/translategemma-12b-it`.
- Licencia del corpus: debe verificar condiciones de redistribución independientes de las del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/big-boy-mazid/translategemma-12b-bn2ipa-8lang-qlora
- Modelo base: https://huggingface.co/google/translategemma-12b-it
- Paper (PDF): https://drive.google.com/file/d/1beVxoY3p-lgoqh4tjOgeaolV_S4cKIXU/view?usp=drive_link
- Código en GitHub: https://github.com/matnos-lab-git/bangla-ipa-indigenous-mt
- Corpus de referencia (arXiv): https://arxiv.org/abs/2603.05272
- Atribución (BibTeX en el repo): https://github.com/matnos-lab-git/bangla-ipa-indigenous-mt
