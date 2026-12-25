# HariGovind777/Sutram-4B

## Resumen

Sutram-4B es un adaptador LoRA (125 MB en safetensors) entrenado sobre el modelo base `sarvamai/sarvam-translate`, de 4.000 millones de parametros y arquitectura Gemma-3. Lo desarrolla el usuario HariGovind777 y su objetivo concreto es traducir al ingles manglish de Kerala, es decir, malayalam romanizado coloquial mezclado con ingles tal y como se escribe en WhatsApp y en el habla cotidiana, incluyendo caidas de vocales, jerga local, sarcasmo, modismos y cambios de idioma a mitad de frase.

El adaptador se entrena con QLoRA de 4 bits (NF4) sobre un conjunto de 4.235 ejemplos de entrenamiento y 250 de validacion, y se distribuye acompanado de un wrapper MIT de troceado y reintento contra bucles de repeticion. Su relevancia reside en que el modelo base obtiene chrF++ de 21,39 en un benchmark propio de 50 frases de manglish, mientras que Sutram-4B alcanza 37,33 con un 0,00 % de bucles de repeticion, y en pasajes largos de escritura mixta sube de 54,01 a 62,95 de chrF++.

La ficha se basa exclusivamente en la model card y en los metadatos de Hugging Face; cualquier dato no publicado se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Gemma-3 (modelo base `sarvamai/sarvam-translate`) |
| Parametros totales | 4.000 millones en el modelo base (el adaptador LoRA pesa 125 MB) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Entrenado en QLoRA 4 bits NF4; inferencia en bf16/fp16 o carga en 4 bits via `--load-in-4bit` |
| Idiomas soportados | Malayalam (`ml`, incluidas variantes `ml-Latn` y `ml-Mlym`) e ingles (`en`) |
| Licencia | GPL-3.0 (hereda la del modelo base) |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se monta sobre `sarvamai/sarvam-translate`, un modelo de 4.000 millones de parametros con arquitectura Gemma-3, usando PEFT y la libreria `transformers` con `AutoModelForCausalLM`. El entrenamiento emplea QLoRA de 4 bits NF4 con `bitsandbytes` y `trl` (`SFTTrainer`), con `completion_only_loss=True`, gradient checkpointing, `attn_implementation="eager"` y seleccion del mejor checkpoint por `eval_loss`. La configuracion LoRA es `r=16`, `lora_alpha=32`, `lora_dropout=0.05`, con modulos objetivo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`.

El conjunto de datos consta de 4.235 ejemplos de entrenamiento y 250 de validacion sin fuga respecto a los conjuntos de evaluacion: transliteraciones limpias y aumentadas con ruido de pares malayalam de `ai4bharat/samanantar`, 500 pares curados de jerga, caida de vocales, sarcasmo, cambio de codigo y modismos de Kerala, y 400 parrafos de replay en escritura malayalam y mixta para evitar el olvido en textos largos. El entrenamiento se realizo durante 1,5 epocas en una NVIDIA T4 de 16 GB en Kaggle, en `fp16`, con `lr=1e-4` y programacion coseno, semilla 42, y la perdida de validacion convergio de 1,84 a 1,72 en unos 35 minutos. La innovacion principal no esta en la arquitectura sino en el dato y en el wrapper antiloop: el autor reporta 0,00 % de bucles de repeticion frente al 20 % del modelo base en pasajes largos.

## Capacidades

- Traduccion de manglish de Kerala (`ml-Latn`, malayalam romanizado coloquial) a ingles natural.
- Traduccion de documentos largos con escritura mixta malayalam (`ml-Mlym`) y manglish.
- Manejo de fenomenos coloquiales: caidas de vocales, jerga local, sarcasmo, modismos y cambio de codigo dentro de la frase.
- Generacion de texto conversacional en formato chat, con plantilla de chat y token de fin de turno de Gemma-3.
- Mitigacion de bucles de repeticion mediante el wrapper `sutram` de troceado y reintento.
- Capacidad multilingue limitada a malayalam e ingles; no se declaran otros idiomas.
- No se declara soporte de tool calling, agentes, vision ni audio.

## Casos de uso

- Moderacion y analisis de conversaciones de WhatsApp en Kerala: el adaptador traduce hilos de manglish a ingles para que equipos de soporte o auditoria puedan revisar contenido sin dominar la variante romanizada, manteniendo el sentido de sarcasmo y modismos.
- Atencion al cliente en comercio electronico regional: se integra como paso previo de traduccion en un pipeline que convierte mensajes de clientes en manglish a ingles antes de que un clasificador o un LLM gestionen la respuesta.
- Extraccion de informacion de documentos mixtos: contratos, notificaciones o actas escritas en malayalam con fragmentos en ingles se traducen a un ingles uniforme para alimentar sistemas de busqueda o RAG.
- Localizacion de productos y contenidos: traduccion de resenas, comentarios y publicaciones de usuarios en manglish a ingles para equipos de marketing que analizan opinion publica en Kerala.
- Procesamiento de datos para entrenamiento: generacion de pares paralelos limpios manglish-ingles a partir de corpus ruidosos mediante el wrapper antiloop, util para aumentar datasets de traduccion.
- Investigacion linguistica sobre variantes romanizadas: el modelo permite estudiar como se preservan caidas de vocales y cambio de codigo al pasar a ingles estandar, con una metrica de repeticion controlada.
- Soporte a sistemas de traduccion en produccion: al ser un adaptador de 125 MB sobre un modelo de 4B, se puede versionar y desplegar por separado del modelo base, facilitando pruebas A/B de calidad por categoria.

## Benchmarks y rendimiento

Resultados publicados por el autor en una NVIDIA T4 de 16 GB sobre un benchmark propio de 50 frases de manglish y 5 pasajes largos de escritura mixta:

| Sistema | Gold chrF++ | Gold BLEU | Gold bucles % | Long stress chrF++ | Long stress BLEU | Long stress bucles % |
|---|---:|---:|---:|---:|---:|---:|
| `sarvamai/sarvam-translate` (vanilla) | 21,39 | 3,42 | 0,00 % | 54,01 | 27,11 | 20,00 % |
| `sarvamai/sarvam-translate` + wrapper Sutram | 21,39 | 3,42 | 0,00 % | 56,41 | 27,52 | 0,00 % |
| `Sutram-4B` (QLoRA v2 + wrapper) | 37,33 | 19,77 | 0,00 % | 62,95 | 35,94 | 0,00 % |

Desglose por categoria sobre el conjunto de 50 frases:

| Categoria | chrF++ vanilla | chrF++ Sutram-4B | Delta chrF++ | BLEU vanilla | BLEU Sutram-4B |
|---|---:|---:|---:|---:|---:|
| `kerala_slang` | 16,12 | 30,58 | +14,46 | 2,35 | 14,04 |
| `vowel_drops` | 13,98 | 35,56 | +21,58 | 1,14 | 16,33 |
| `sarcasm` | 13,80 | 26,27 | +12,47 | 1,21 | 7,35 |
| `code_switching` | 40,72 | 64,93 | +24,21 | 8,28 | 47,09 |
| `idioms_and_mixed` | 19,98 | 28,05 | +8,07 | 3,59 | 11,28 |

El autor informa ademas de una tasa de victorias de 44 victorias, 6 empates y 0 regresiones frente al modelo base en las 50 frases, y 5 de 5 en los pasajes largos. No se han publicado resultados en benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: el modelo base de 4B en bf16 ocupa aproximadamente 8 GB de pesos; con la carga en 4 bits indicada por el autor (`--load-in-4bit`) el consumo baja a unos 3-4 GB de pesos mas el overhead de activaciones y cache KV.
- GPU recomendadas: NVIDIA T4 de 16 GB es la referencia usada por el autor para entrenar y evaluar; una RTX 4090, A10, L4 o A100/H100 ofrecen margen suficiente para inferencia en bf16.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o superiores en bf16 limitando la longitud de contexto, y en tarjetas de 6-8 GB si se usa cuantizacion de 4 bits; en tarjetas muy pequenas conviene el wrapper con troceado.
- Opciones de despliegue: `transformers` + `peft` (flujo documentado por el autor), vLLM con adaptadores LoRA, y TGI con soporte de adaptadores; no se documenta soporte GGUF/llama.cpp ni Ollama en la model card.
- Latencia y throughput: no disponibles; el unico dato temporal es el entrenamiento de 1,5 epocas en unos 35 minutos sobre una T4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Resultado en el benchmark del autor |
|---|---|---|---|---|---|
| `Sutram-4B` (adaptador sobre `sarvam-translate`) | 4B (adaptador 125 MB) | No disponible | Manglish de Kerala a ingles | GPL-3.0 | 37,33 chrF++ en gold; 62,95 en stress largo |
| `sarvamai/sarvam-translate` | 4B | No disponible | Traduccion indique | No disponible en la informacion | 21,39 chrF++ en gold; 54,01 en stress largo con 20 % de bucles |
| Otros adaptadores especializados en regionalismos | No disponible | No disponible | No disponible | No disponible | No disponible |

No se identifican en la informacion disponible otros modelos comparables especificamente entrenados para manglish de Kerala romanizado; la comparativa directa se limita al modelo base.

## Limitaciones y advertencias

- Dominio restringido a manglish de Kerala y malayalam; no debe usarse como traductor general ni esperar calidad en otros idiomas.
- El benchmark de evaluacion es propio del autor, con 50 frases y 5 pasajes largos; los numeros no son comparables con benchmarks publicos estandar y no hay validacion independiente.
- Riesgo de alucinacion y de deriva en entradas largas: el propio autor documenta un 20 % de bucles de repeticion en el modelo base sobre pasajes largos, que el adaptador y el wrapper reducen al 0 % en sus pruebas, pero conviene mantener el troceado en produccion.
- Uso obligatorio de `AutoModelForCausalLM` y del mensaje de sistema exacto "Translate the following text to English.", e inclusion de `<end_of_turn>` en `eos_token_id`; desviarse de este flujo puede degradar la salida.
- Licencia GPL-3.0: impone obligaciones de copyleft sobre el modelo derivado y puede afectar a su integracion en productos propietarios; ademas hereda las condiciones de `sarvamai/sarvam-translate`, cuya licencia exacta no aparece en la informacion proporcionada.
- Repositorio con 0 descargas y 0 likes en el momento de los metadatos; no hay evidencia de adopcion ni de mantenimiento continuado.
- No se documentan sesgos demograficos, de genero o dialectales especificos; al entrenar sobre datos de Kerala, es esperable sesgo hacia ese registro y hacia vocabulario coloquial informal.
- No hay soporte documentado de cuantizacion GGUF ni de despliegue en CPU; la inferencia asumida es en GPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HariGovind777/Sutram-4B
- Modelo base: https://huggingface.co/sarvamai/sarvam-translate
- Repositorio del wrapper antiloop (autor): https://github.com/Harigovind777/sutram
- Dataset de referencia citado: `ai4bharat/samanantar` (disponible en Hugging Face)
