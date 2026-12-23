# hardikm21/gemma-3-1b-it-hindi-ner-filtered-seed0

## Resumen

`hardikm21/gemma-3-1b-it-hindi-ner-filtered-seed0` es un adaptador LoRA sobre el modelo base `google/gemma-3-1b-it` de Google, publicado por el usuario hardikm21, especializado en reconocimiento de entidades nombradas (NER) en hindi con salida en JSON. El adaptador devuelve las entidades de tipo PER (persona), ORG (organización) y LOC (localización) de una frase en hindi con el formato `{"entities": [{"text": "...", "type": "PER"}]}`.

El modelo resuelve un problema muy concreto: extraer entidades estructuradas en hindi de forma fiable y en un formato consumible por programas, con un modelo de solo 1.000 millones de parámetros que puede ejecutarse en hardware modesto. Se entrenó con Unsloth y TRL sobre 40.000 filas del dataset `hardikm21/naamapadam-hi-ner-json` (derivado de `ai4bharat/naamapadam`), con un máximo de 256 tokens por ejemplo.

Su relevancia radica en la mejora medida frente al modelo base: pasa de un F1 global de 0,313 en zero-shot (31,5 % de JSON inválido) a 0,761 en el conjunto de test, con solo un 1,038 % de salidas JSON inválidas. El repositorio ocupa 0,1 GB y la licencia es la de Gemma.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base `google/gemma-3-1b-it`) con adaptador LoRA (r=16, alpha=32, dropout 0) sobre todas las proyecciones de atención y MLP |
| Parámetros totales | 1.000 millones en el modelo base (tamaño del adaptador LoRA no disponible) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens (longitud máxima usada en entrenamiento; contexto nativo del modelo base no disponible en la información proporcionada) |
| Tipos de cuantización | No disponible (el adaptador se entrenó y se documenta en float32; no se especifican cuantizaciones publicadas) |
| Idiomas soportados | Hindi (`hi`) |
| Licencia | gemma |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-3-1b-it`, un transformer decoder-only de 1.000 millones de parámetros. El ajuste fino usa LoRA con rango 16, alpha 32 y dropout 0 sobre todas las proyecciones de atención y MLP, con la pérdida calculada únicamente sobre los tokens de la respuesta (loss on answer tokens only). El entrenamiento se realizó con Unsloth y TRL, en precisión float32 (Unsloth fuerza fp32 para Gemma 3 en GPUs sin bf16), durante 1 época, con learning rate 0,0002, scheduler coseno, warmup del 3 %, batch 16×2 y AdamW de 8 bits, con semilla 0.

Los datos de entrenamiento son 40.000 filas de la configuración `default` de `hardikm21/naamapadam-hi-ner-json`, con longitud máxima de 256 tokens. La selección de checkpoint se hizo por mejor F1 de entidades sobre 300 filas de validación (sin usar test), eligiendo `checkpoint-1250` con F1 0,716. El entrenamiento se ejecutó en una Tesla T4 durante 71,3 minutos con un pico de 9,1 GB de memoria. La variante `filtered` se compara en la model card con una variante `unfiltered`, lo que sugiere un filtrado del dataset de entrenamiento, aunque el criterio exacto de filtrado no está detallado en la información disponible.

## Capacidades

- Extracción de entidades nombradas en hindi de tipo PER, ORG y LOC.
- Generación de salida estructurada en JSON con el esquema `{"entities": [{"text": "...", "type": "..."}]}`.
- Generación de texto conversacional heredada del modelo base `gemma-3-1b-it` (pipeline `text-generation`, tag `conversational`).
- Procesamiento de frases en hindi de hasta 256 tokens.
- Inferencia con decodificación greedy usando el prompt exacto de `src/infer.py` del repositorio del proyecto.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento en la información disponible.

## Casos de uso

- Extracción de entidades en pipelines de procesamiento de documentos en hindi: el adaptador convierte frases en JSON con entidades PER/ORG/LOC, lo que permite indexar nombres de personas, organizaciones y lugares en bases de datos o motores de búsqueda sin postprocesado complejo.
- Enriquecimiento de corpus periodísticos en hindi: dado un artículo, se segmenta en frases de hasta 256 tokens y se extraen entidades para construir grafos de entidades o etiquetar noticias por persona, organización y localización.
- Anonimización y moderación de contenido: la detección de nombres de persona (PER) y organizaciones (ORG) permite enmascarar datos personales en textos en hindi antes de almacenarlos o compartirlos.
- Análisis de atención al cliente en hindi: extraer nombres de productos, organizaciones y localizaciones de transcripciones o mensajes para clasificar y enrutar tickets.
- Etiquetado asistido de datasets: el modelo puede preanotar entidades en hindi para que anotadores humanos revisen, reduciendo el coste de creación de corpus NER.
- Integración en servicios de extracción de información con hardware limitado: al ser un adaptador sobre un modelo de 1.000 millones de parámetros con pico de entrenamiento de 9,1 GB en T4, es viable desplegarlo en GPUs de gama media o en entornos con cuantización del modelo base.
- Búsqueda semántica sobre documentos en hindi: las entidades extraídas pueden usarse como facetas de filtrado en un sistema de recuperación de información.

## Benchmarks y rendimiento

Resultados en el conjunto de test de `naamapadam-hi` (867 frases etiquetadas por humanos). Coincidencia estricta de entidad (texto + tipo tras normalización NFC y de espacios); JSON inválido cuenta como cero entidades. Intervalos de confianza: 1.000 remuestreos bootstrap de las frases de test.

| Modelo | PER F1 | ORG F1 | LOC F1 | F1 global | IC 95 % F1 global | JSON inválido % |
|---|---|---|---|---|---|---|
| base zero-shot | 0,325 | 0,286 | 0,321 | 0,313 | [0,287, 0,338] | 31,488 |
| base 4-shot | 0,440 | 0,407 | 0,391 | 0,417 | [0,393, 0,443] | 13,610 |
| filtered_seed0 (este adaptador) | 0,788 | 0,685 | 0,794 | 0,761 | [0,735, 0,785] | 1,038 |
| filtered_seed1 | 0,799 | 0,712 | 0,806 | 0,777 | [0,755, 0,800] | 0,346 |
| unfiltered_seed0 | 0,775 | 0,678 | 0,784 | 0,751 | [0,725, 0,778] | 0,807 |
| filtered (media ± sd, 2 semillas) | 0,793 ± 0,008 | 0,699 ± 0,019 | 0,800 ± 0,009 | 0,769 ± 0,011 | – | 0,692 ± 0,489 |

Validación (300 filas, sin test): mejor checkpoint `checkpoint-1250` con F1 0,716.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la model card; el entrenamiento tuvo un pico de 9,1 GB en una Tesla T4 (float32). La inferencia del modelo base de 1.000 millones de parámetros en float32 requiere aproximadamente 4 GB de pesos, más overhead de activaciones y contexto.
- GPU recomendadas: Tesla T4 (hardware usado en entrenamiento, 9,1 GB de pico); cualquier GPU con al menos ~10 GB de VRAM para reproducir el entrenamiento en fp32.
- GPU de consumo: no se documenta explícitamente, pero un modelo base de 1.000 millones de parámetros en cuantización de 4 bits (no publicada en este repo) cabría en GPUs de consumo de 8 GB o más. Requiere verificar compatibilidad del adaptador LoRA con el modelo base cuantizado.
- Opciones de despliegue: PEFT + Transformers (documentado en la model card con `PeftModel.from_pretrained` sobre `google/gemma-3-1b-it` en float32). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Nota: el adaptador debe usarse con el prompt exacto de `src/infer.py` del repositorio del proyecto y decodificación greedy.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | F1 global (naamapadam-hi test) | JSON inválido % | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| gemma-3-1b-it base zero-shot | 1.000 M | 256 tokens (entrenamiento) | 0,313 | 31,488 | gemma | Hugging Face |
| gemma-3-1b-it base 4-shot | 1.000 M | 256 tokens (entrenamiento) | 0,417 | 13,610 | gemma | Hugging Face |
| Este adaptador (filtered_seed0) | 1.000 M + LoRA | 256 tokens | 0,761 | 1,038 | gemma | Hugging Face |
| Adaptador filtered_seed1 | 1.000 M + LoRA | 256 tokens | 0,777 | 0,346 | gemma | Hugging Face |
| Adaptador unfiltered_seed0 | 1.000 M + LoRA | 256 tokens | 0,751 | 0,807 | gemma | Hugging Face |

No se dispone de comparativas con modelos NER dedicados de terceros (por ejemplo, modelos basados en BERT o XLM-R para hindi) en la información proporcionada.

## Limitaciones y advertencias

- El adaptador está entrenado exclusivamente para hindi (`hi`); su rendimiento en otros idiomas no está documentado.
- La longitud máxima de entrenamiento es de 256 tokens; frases más largas deben segmentarse antes de la inferencia.
- La salida JSON inválida se produce en aproximadamente el 1,038 % de las frases de test (frente al 31,488 % del base zero-shot), por lo que en producción conviene validar el JSON y aplicar un fallback.
- El rendimiento en ORG (F1 0,685) es notablemente inferior al de PER (0,788) y LOC (0,794); las organizaciones son la categoría más difícil para este adaptador.
- La variabilidad entre semillas es pequeña pero existente: F1 global 0,769 ± 0,011 entre las dos semillas filtradas, con ORG variando 0,699 ± 0,019.
- La licencia es la de Gemma; es necesario revisar los términos de la licencia de Gemma para uso comercial y redistribución.
- El adaptador requiere el prompt exacto de `src/infer.py` y decodificación greedy; desviarse del prompt puede degradar el formato de salida.
- El modelo base puede heredar sesgos de sus datos de entrenamiento; no se documenta un análisis de sesgos específico para este adaptador.
- Riesgo de alucinación de entidades no presentes en el texto: no se documenta una evaluación específica de falsos positivos más allá del F1 estricto.
- El repositorio tiene solo 34 descargas y 0 likes, lo que indica un uso muy limitado y poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hardikm21/gemma-3-1b-it-hindi-ner-filtered-seed0
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/hardikm21/naamapadam-hi-ner-json
- Dataset original: https://huggingface.co/datasets/ai4bharat/naamapadam
- Repositorio del proyecto (referenciado en la model card, URL no disponible en la información proporcionada): `src/infer.py` y README con análisis de errores y varianza
