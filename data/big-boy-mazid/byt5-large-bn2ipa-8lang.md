# big-boy-mazid/byt5-large-bn2ipa-8lang

## Resumen

ByT5-large bn2ipa-8lang es un modelo de traducción automática fine-tuneado a partir de google/byt5-large por Abdullah Al Mazid Zomader (BRAC University) para convertir texto en bengalí (Bangla) a transcripción fonética en Alfabeto Fonético Internacional (IPA) para ocho lenguas de Bangladesh: asamés, urdu dhakaiya, garo (variantes A'beng, Atong y Megam), kokborok (Tripura), marma y santali.

El modelo cubre las ocho lenguas con un único checkpoint: la lengua destino se selecciona mediante un prefijo en el texto de entrada (por ejemplo `<garo_abeng>`). Con 1.227.593.728 parámetros y arquitectura T5 byte-level, es el sistema con mejores resultados del estudio que lo acompaña, con 36,41 chrF++ en el conjunto de test frente a 26,5 de Qwen2.5-14B con prompting y 22,2 de recuperación por similitud.

Es relevante como referencia metodológica más que como herramienta de producción: el autor lo describe explícitamente como un modelo de investigación que muestra qué se puede aprender de un corpus elicitado de menos de 2.000 pares por lengua. No debe usarse como traductor fiable en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | T5 byte-level (ByT5), encoder-decoder transformer |
| Parámetros totales | 1.227.593.728 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card |
| Tipos de cuantización | no disponible oficialmente; el checkpoint está en safetensors y es convertible a GGUF |
| Idiomas soportados | bn (entrada); salida en as, grt (garo: abeng, attong, megum), trp (kokborok), rmz (marma), sat (santali), ur (dhakaiya urdu) |
| Licencia | apache-2.0 (heredada de google/byt5-large) |
| Formato de pesos | safetensors (repo de 4,9 GB) |

## Arquitectura y entrenamiento

Arquitectura ByT5 en configuración large: encoder-decoder transformer que opera directamente sobre bytes UTF-8 en lugar de tokens subword, lo que le permite procesar cualquier secuencia de texto sin dependencia de un vocabulario fijo. La entrada se prefija con el código de la lengua destino (`<assamese>`, `<dhakaiya_urdu>`, `<garo_abeng>`, `<garo_attong>`, `<garo_megum>`, `<kokborok_tripura>`, `<marma>`, `<santali>`) seguido del texto en bangla; la salida es la transcripción IPA.

El fine-tuning se realizó sobre 14.609 pares de entrenamiento de ocho lenguas procedentes del Multilingual Cloud Corpus (Rashid, 2026, arXiv:2603.05272), compuesto por oraciones y entradas de diccionario (palabras sueltas y frases cortas). Todos los idiomas comparten un mismo split train/dev/test generado a partir del prompt en bangla. No se menciona RLHF, DPO ni entrenamiento por preferencias; la model card no detalla hiperparámetros, aunque indica que los ajustes están en `train_config.json`.

## Capacidades

- Transliteración fonética de bangla a IPA para ocho lenguas de Bangladesh.
- Selección de la lengua destino condicionada por prefijo en la entrada, con un único modelo.
- Generación condicional seq2seq con decodificación por haz (el ejemplo usa `num_beams=4`).
- Capacidad multilingüe en un sentido: bangla como origen, ocho lenguas como destino.
- No es un traductor de texto a texto; la salida esperada son cadenas en IPA, no texto en lengua destino.
- Tool calling, agentes, vision o razonamiento multi-paso: no disponibles.

## Casos de uso

- Investigación comparativa de MT de bajo recurso: el modelo sirve como baseline de referencia al evaluar técnicas de data augmentation o transferencia cross-lingual sobre corpus elicitados.
- Documentación lingüística: apoyo para generar transcripciones fonéticas preliminares de listas de palabras bangla destinadas a lenguas minoritarias, a revisar siempre por hablantes nativos.
- Sistemas educativos de lenguas indígenas: prototipo de ejercicios de pronunciación donde se compara la salida IPA del modelo con la corrección de un experto.
- Construcción de léxicos fonéticos de bajo recurso: uso como primer borrador para ampliar diccionarios, posteriormente curados manualmente.
- Evaluación de modelos de referencia en MT de corpus pequeños: comparar la salida de LLMs de propósito general (como Qwen2.5-14B con prompting) frente a un fine-tuning específico.
- Investigación en tokenización byte-level: aprovechar la arquitectura ByT5 para estudiar la robustez frente a vocabulario fuera de dominio en lenguas de bajos recursos.

## Benchmarks y rendimiento

Resultados en el conjunto de test (1.649 elementos, las ocho lenguas):

| Sistema | chrF++ ↑ | CER ↓ | Exact match % ↑ |
|---|---:|---:|---:|
| ByT5-large bn2ipa-8lang | 36,41 | 49,16 | 13,22 |
| Qwen2.5-14B (prompting con ejemplos similares) | 26,5 | no disponible | no disponible |
| Recuperación del ejemplo de entrenamiento más similar | 22,2 | no disponible | no disponible |
| Respuestas aleatorias del conjunto de entrenamiento | 8,5 | no disponible | no disponible |

Las métricas por lengua están en `metrics_test.json` del repositorio. No se publican resultados de MMLU, HumanEval, GSM8K ni benchmarks generalistas, al no ser modelos de propósito general.

## Requisitos de hardware

- VRAM estimada para inferencia: con 1,23 mil millones de parámetros en fp32 la huella ronda los 4,9 GB; en bf16/fp16, unos 2,5 GB; en int8, aproximadamente 1,3 GB; en int4 (GGUF), por debajo de 1 GB de pesos más el overhead de activaciones.
- GPU recomendadas: no hay datos de referencia en la información disponible. La VRAM necesaria apunta a GPU consumer como RTX 3060, RTX 4060, RTX 4070 y superiores; también cabe en GPU de datacenter (A100, H100, L40S).
- Cabe en consumer GPU: sí, con cuantización int8/int4 en tarjetas con 4 GB o más; en bf16 en tarjetas con 6-8 GB de VRAM.
- Opciones de despliegue: transformers (referencia oficial en la model card), TGI (el tag `text-generation-inference` y `endpoints_compatible` están presentes), llama.cpp/Ollama mediante conversión a GGUF (no verificada en la model card).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (chrF++ en la misma tarea) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ByT5-large bn2ipa-8lang | 1,23B | no disponible | 36,41 | apache-2.0 | Hugging Face |
| Qwen2.5-14B (prompting) | 14B | no disponible | 26,5 | no disponible | Hugging Face |
| Recuperación por similitud (baseline no neuronal) | n/A | n/A | 22,2 | n/A | n/A |
| google/byt5-large (base, sin fine-tune) | 1,23B | no disponible | no evaluado en esta tarea | apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Modelo de investigación: el propio autor indica que no debe usarse como traductor. En palabras sueltas genuinas rara vez es exactamente correcto porque la mayoría de respuestas no aparecen en el entrenamiento.
- Aproximadamente el 71% de las respuestas de palabras sueltas del test no aparecen en el entrenamiento, y el modelo casi nunca las acierta.
- El corpus se elicitó con una única plantilla, por lo que el modelo rinde mejor en las formas verbales repetidas de la plantilla y peor en vocabulario nuevo.
- Marma agrupa dos variedades bajo una única etiqueta de lengua, con la ambigüedad que ello implica.
- Los datos de entrenamiento no se distribuyen con el modelo; la reproducibilidad del fine-tuning está limitada.
- El modelo sigue la licencia apache-2.0 de su base, pero también los términos del corpus utilizado para el entrenamiento.
- Riesgo de alucinación elevado en entradas fuera de distribución del corpus elicitado.

## Enlaces

- Hugging Face: https://huggingface.co/big-boy-mazid/byt5-large-bn2ipa-8lang
- Modelo base: https://huggingface.co/google/byt5-large
- Paper (PDF): https://drive.google.com/file/d/1beVxoY3p-lgoqh4tjOgeaolV_S4cKIXU/view?usp=drive_link
- Repositorio de código: https://github.com/matnos-lab-git/bangla-ipa-indigenous-mt
- Multilingual Cloud Corpus (arXiv): https://arxiv.org/abs/2603.05272
