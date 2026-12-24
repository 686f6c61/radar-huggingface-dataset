# big-boy-mazid/translategemma-12b-bn2ipa-8lang-qlora

## Resumen

`big-boy-mazid/translategemma-12b-bn2ipa-8lang-qlora` es un adaptador LoRA (QLoRA, r = 16) entrenado sobre el modelo base `google/translategemma-12b-it` para traducir texto en bengalí (Bangla) a ocho lenguas de Bangladés —asamés, urdu de Daca (Dhakaiya), garo (dialectos A'beng, Atong y Megam), kokborok (tripura), marma y santali— transcribiendo la salida en Alfabeto Fonético Internacional (IPA). Lo publica el autor `big-boy-mazid` (Abdullah Al Mazid Zomader, BRAC University) y el repositorio tan solo contiene los pesos del adaptador (0,3 GB), no el modelo base de 12B parámetros.

El modelo resuelve un problema de lenguas de muy bajos recursos: cubrir la transcripción fonética de idiomas con escasos pares alineados reutilizando un modelo de traducción de 12B parámetros como base. Es de interés porque demuestra el uso de QLoRA (entrenamiento con cuantización NF4 de 4 bits) para adaptar un modelo grande a un dominio tan reducido, y porque publica resultados de evaluación abiertos sobre un conjunto de test de 1.649 elementos (chrF++ 31,55, CER 54,08, coincidencia exacta 12,01 %).

El propio autor advierte de que es un prototipo de investigación y no un traductor utilizable: la coincidencia exacta del 12,01 % en el conjunto de test indica que la mayoría de las traducciones no son exactas sobre palabras sueltas, porque cerca del 71 % de las palabras individuales del test no aparecen en el conjunto de entrenamiento. El adaptador está pensado para experimentación y evaluación académica más que para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (QLoRA, r = 16) sobre `google/translategemma-12b-it` (transformer decoder-only fine-tuned con PEFT) |
| Parámetros totales | 12B en el modelo base (adaptador LoRA de r = 16 adicional, sin cuantificar por tamaño de repo 0,3 GB) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | El adaptador se entrenó con el modelo base en 4-bit NF4; el adaptador en sí es de precisión completa (safetensors) |
| Idiomas soportados | bn, as, grt (garo), trp (kokborok), rmz (marma), sat (santali), ur; con etiquetas para ocho variantes: Assamese, Dhakaiya Urdu, Garo (A'beng), Garo (Atong), Garo (Megam), Kokborok (Tripura), Marma y Santali |
| Licencia | `gemma` (sujeta a la licencia del modelo base) |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador de bajo rango (r = 16) entrenado mediante PEFT sobre el modelo base `google/translategemma-12b-it`, un transformer decoder-only de 12B parámetros orientado a traducción. El entrenamiento se realizó sobre el modelo base cuantizado en 4 bits NF4 (QLoRA), lo que reduce la huella de memoria durante el fine-tuning. El repositorio solo incluye el adaptador; las instrucciones de uso requieren descargar el modelo base por separado.

Los datos de entrenamiento proceden de ocho idiomas del Multilingual Cloud Corpus (Rashid, 2026, arXiv:2603.05272): 14.609 pares de entrenamiento en total, mezclando frases y elementos de diccionario (palabras sueltas y frases cortas), con un único split de train/dev/test compartido por todos los idiomas y construido a partir del prompt en bengalí. El corpus no se distribuye en este repositorio. El artículo de referencia está disponible (PDF en Google Drive), aunque el README no documenta el esquema completo de hiperparámetros (los parámetros de entrenamiento se detallan en `train_config.json`). No se menciona RLHF ni DPO.

## Capacidades

- Traducción de bengalí a ocho lenguas de Bangladés, con salida transcrita en IPA.
- Generación de texto condicionada por prompt en formato chat (`<start_of_turn>`/`<end_of_turn>`, etiquetas de turno del modelo base; el README usa las etiquetas `start_of_turn` y `end_of_turn` como tokens especiales).
- Selección de variedad dialectal mediante el nombre de idioma indicado en el prompt (por ejemplo "Garo (A'beng dialect)", "Dhakaiya Urdu", "Kokborok (Tripura)").
- Uso de decodificación con búsqueda por haces (num_beams = 4 en el ejemplo de uso).
- Capacidad multilingüe limitada a la pareja bengalí-origen → destino de los ocho idiomas listados; no cubre otras direcciones.
- No se documentan tool calling, uso como agente, multi-step reasoning, visión ni audio (aunque el código de ejemplo de Hugging Face emplea la clase `AutoModelForImageTextToText`, asociada al modelo base).

## Casos de uso

- Evaluación e investigación de traducción fonética de bajos recursos: el adaptador permite reproducir experimentos sobre el corpus Multilingual Cloud Corpus (14.609 pares de entrenamiento, 1.649 ítems de test) y comparar con ByT5-large (36,4 chrF++) o Qwen2.5-14B (26,5 chrF++).
- Síntesis de voz y textos para lenguas minoritarias: la salida en IPA puede alimentar sistemas de síntesis o conversión grafema-fonema para garo, marma, santali, etc.
- Estudio de dialectos del garo (A'beng, Atong, Megam) y de la variante urdu de Daca, permitiendo comparar transcripciones en una misma arquitectura.
- Documentación y conservación lingüística: generación de transcripciones IPA de vocabulario bengalí a lenguas indígenas con fines de archivo, aceptando el bajo índice de coincidencia exacta.
- Pipeline de evaluación de adaptadores LoRA: el adaptador sirve como caso de estudio reproducible de QLoRA sobre un modelo de 12B (Cf. `train_config.json` y `metrics_test.json`).
- Preentrenamiento o destilación de datos de entrenamiento fonético: la salida del modelo puede filtrarse manualmente para construir datasets más amplios de pares bengalí-IPA, dado su 12,01 % de exactitud.

## Benchmarks y rendimiento

Evaluación en el conjunto de test (1.649 ítems de las ocho lenguas):

| Métrica | Resultado |
|---|---:|
| chrF++ ↑ | 31,55 |
| CER ↓ | 54,08 |
| Coincidencia exacta (%) ↑ | 12,01 |

Referencias comparativas en el mismo test:

| Sistema | chrF++ |
|---|---:|
| Respuesta aleatoria del entrenamiento | 8,5 |
| Recuperación del ejemplo de entrenamiento más similar | 22,2 |
| Qwen2.5-14B con ejemplos similares en el prompt | 26,5 |
| ByT5-large (mejor sistema del artículo) | 36,4 |
| Este modelo (QLoRA sobre TranslateGemma 12B) | 31,55 |

Las métricas por idioma están en `metrics_test.json` y la configuración de entrenamiento en `train_config.json` (no incluidas en esta ficha).

## Requisitos de hardware

- El adaptador LoRA pesa 0,3 GB, pero la inferencia requiere cargar el modelo base `google/translategemma-12b-it` de 12B parámetros, por lo que la memoria está dominada por el modelo base.
- VRAM estimada para el modelo base en bf16: aproximadamente 24 GB; el ejemplo de uso del README emplea `dtype=torch.bfloat16` y `device_map="auto"`.
- En cuantización 4 bits (NF4/QLoRA) la inferencia cabe en GPUs de consumo como RTX 3090 o RTX 4090 (24 GB), y en 8 bits puede ejecutarse en GPUs de 24 GB con margen.
- GPU recomendadas: A100 40/80 GB, H100, RTX 4090 (24 GB); para 8 bits, GPUs con ≥24 GB.
- Opciones de despliegue: Hugging Face Transformers con PEFT (`PeftModel.from_pretrained`), según el ejemplo del README; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI para el adaptador.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Enfoque | chrF++ en el test del corpus | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| `big-boy-mazid/translategemma-12b-bn2ipa-8lang-qlora` | Base 12B + adaptador LoRA r=16 | Fine-tune QLoRA sobre TranslateGemma 12B | 31,55 | gemma | Hugging Face |
| ByT5-large (citado en el artículo) | No disponible | Fine-tune completo (referencia del estudio) | 36,4 | No disponible | No disponible en esta ficha |
| Qwen2.5-14B (prompted) | 14B | Few-shot con ejemplos similares | 26,5 | No disponible | Hugging Face |
| Recuperación del ejemplo más cercano | No aplica | Baseline sin modelo | 22,2 | No aplica | No aplica |

Nota: el modelo propuesto supera al baseline de recuperación y a Qwen2.5-14B con ejemplos en el prompt, pero queda por debajo de ByT5-large por unos 5 puntos de chrF++.

## Limitaciones y advertencias

- El autor declara explícitamente que es un modelo de investigación y no un traductor utilizable ("This is a research model, not a usable translator").
- Alrededor del 71 % de las palabras sueltas del conjunto de test no aparecen en el entrenamiento; el modelo rara vez las acierta.
- El corpus se generó con una única plantilla, por lo que el modelo funciona mejor con las formas verbales repetidas y peor con vocabulario nuevo.
- La etiqueta marma cubre dos variedades bajo un mismo idioma.
- Riesgo de alucinación y errores de transcripción IPA: la CER del 54,08 % y la coincidencia exacta del 12,01 % indican que la mayoría de las salidas no son exactas.
- Sesgos derivados de un corpus de 14.609 pares elicitado de una plantilla; no se documentan análisis de sesgo ni de diversidad de los datos.
- Restricciones de licencia: el adaptador hereda la licencia `gemma` de su modelo base, por lo que su uso comercial y la distribución están sujetos a los términos de Google. También se menciona la sujeción a los términos del corpus.
- Requiere aceptar la licencia de `google/translategemma-12b-it` en Hugging Face antes de descargar el modelo base.
- Al estar en desarrollo temprano (0 descargas, 0 likes, creado el 24 de diciembre de 2026), no hay validación externa ni soporte de la comunidad.
- Los diferentes dialectos del garo se seleccionan mediante el texto del prompt, no mediante configuración estructurada; la robustez de esta selección no está evaluada en esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/big-boy-mazid/translategemma-12b-bn2ipa-8lang-qlora
- Modelo base: https://huggingface.co/google/translategemma-12b-it
- Artículo (PDF): https://drive.google.com/file/d/1beVxoY3p-lgoqh4tjOgeaolV_S4cKIXU/view?usp=drive_link
- Repositorio de código: https://github.com/matnos-lab-git/bangla-ipa-indigenous-mt
- Corpus de referencia: https://arxiv.org/abs/2603.05272
