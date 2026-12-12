# DALabCommunity/Haidass-Translate2.0-143M-INT8

## Resumen

Haidass-Translate2.0-143M-INT8 es la variante cuantizada a 8 bits del modelo de traducción automática Haidass-Translate2.0-143M, desarrollado por DALabCommunity. Se trata de un modelo especializado en traducción bidireccional chino-inglés (en→zh y zh→en) construido sobre una arquitectura propia denominada Haidass, con 146,87 millones de parámetros totales y una licencia Apache 2.0 que permite uso comercial sin restricciones.

La relevancia de esta versión INT8 radica en su relación entre calidad y eficiencia: comprime el archivo de pesos de 560,38 MiB a 144,65 MiB (3,87 veces menor) manteniendo una calidad prácticamente idéntica al modelo original en FP32. En la evaluación completa sobre FLORES+ devtest obtiene 33,83 BLEU en en→zh y 21,10 BLEU en zh→en, con un 0% de salidas vacías y un 0% de truncamientos, lo que la convierte en una opción viable para despliegues con recursos limitados.

El modelo está pensado para inferencia directa con `transformers` (versiones 4.57+ y 5.2+), sin necesidad de bibliotecas externas de cuantización, y funciona en CPU, CUDA, Apple Silicon MPS y Ascend NPU. Su tamaño reducido y su naturaleza especializada lo sitúan como alternativa a modelos de traducción mucho mayores en escenarios donde el rendimiento por vatio y la latencia importan más que la cobertura multilingüe amplia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Haidass (transformer con convoluciones Canon, head gates, value residuals y tabla N-gram) |
| Parametros totales | 146.874.706 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (límite usado en la generación de ejemplo) |
| Tipos de cuantizacion | INT8 per-channel (W8) en proyecciones lineales; INT8 per-row en embeddings y tabla N-gram; FP32/INT64 en norms, convoluciones Canon, head gates, value residuals y claves N-gram |
| Idiomas soportados | en, zh (chino simplificado) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (custom_code, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Haidass, una variante de transformer que incorpora componentes propios: convoluciones Canon, compuertas de cabeza (head gates), residuales de valor y una tabla N-gram auxiliar. La versión INT8 aplica cuantización simétrica per-channel de 8 bits sobre las proyecciones lineales de las 31 capas del transformer, y cuantización per-row de 8 bits sobre los embeddings atados y la tabla N-gram, manteniendo en FP32 o INT64 los elementos sensibles a la precisión (norms, convoluciones Canon, head gates, value residuals y claves N-gram). La implementación está integrada de forma nativa en `modeling_haidass.py`, por lo que no requiere librerías externas de cuantización.

El modelo base Haidass-Translate2.0-143M se fine-tuneó sobre datos paralelos a nivel de frase para traducción chino-inglés. La model card no detalla el volumen exacto de tokens de entrenamiento ni la composición completa del dataset, pero sí indica que el ajuste se realizó sobre datos de tipo sentence-level, lo que explica una de sus limitaciones conocidas: el rendimiento decae en párrafos largos de múltiples frases y en transcripciones de habla extensas. No se menciona el uso de RLHF ni DPO en la información disponible.

## Capacidades

- Traducción automática bidireccional chino-inglés (en→zh y zh→en) con decodificación greedy.
- Generación de texto conversacional mediante plantilla de chat (`apply_chat_template`).
- Soporte de prompts estructurados con roles de usuario para dirigir la dirección de traducción.
- Inferencia en CPU, CUDA, Apple Silicon MPS y Ascend NPU gracias a la implementación en PyTorch puro.
- Cuantización sin pérdida de calidad apreciable respecto al modelo FP32 en la evaluación FLORES+ devtest.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think) en la información disponible.

## Casos de uso

- Traducción de documentación técnica y artículos entre chino e inglés: el modelo puede procesar frases y párrafos cortos con una calidad de 33,83 BLEU en en→zh y 21,10 BLEU en zh→en, adecuada para contenido informativo donde no se requiere traducción literaria.
- Localización de interfaces y cadenas de texto en aplicaciones: con 144,65 MiB de pesos, cabe en entornos con poca memoria y permite traducir lotes de cadenas cortas con baja latencia en CPU.
- Traducción en dispositivos de borde o sin GPU: la implementación en PyTorch puro y el tamaño reducido permiten ejecutarlo en portátiles, Raspberry Pi o entornos sin acelerador dedicado.
- Preprocesamiento multilingüe en pipelines de datos: puede usarse para generar pares chino-inglés en corpus de entrenamiento o para normalizar contenido antes de indexarlo en motores de búsqueda.
- Atención al cliente bilingüe: integrado en un sistema de chat, puede traducir mensajes de usuario entre chino e inglés en tiempo real, siempre que los mensajes sean de una o pocas frases.
- Traducción de subtítulos y transcripciones cortas: adecuado para segmentos de una sola frase, aunque la model card advierte de limitaciones en transcripciones largas de habla.
- Evaluación comparativa de técnicas de cuantización: sirve como referencia para estudiar el impacto de INT8 frente a FP32 e INT4 en tareas de traducción, con métricas detalladas publicadas.

## Benchmarks y rendimiento

Evaluación sobre FLORES+ devtest completo (1.012 pares en→zh y 1.012 zh→en), decodificación greedy (`do_sample=False`, `num_beams=1`) y SacreBLEU 2.6.0:

| Modelo | Parametros | Arquitectura | en→zh BLEU | en→zh chrF++ | zh→en BLEU | zh→en chrF++ |
|---|---:|---|---:|---:|---:|---:|
| HY-MT1.5-1.8B | 1800M | LLM | 37,36 | 26,08 | 20,33 | 51,48 |
| **Haidass-Translate2.0-143M-INT8** | **146M** | **Haidass** | **33,83** | **24,19** | **21,10** | **50,47** |
| Haidass-Translate2.0-143M (FP32) | 146M | Haidass | 33,69 | 24,10 | 21,21 | 50,55 |
| Haidass-Translate2.0-143M-INT4 | 146M | Haidass | 33,18 | 23,74 | 19,89 | 49,55 |
| Qwen3-0.6B | 600M | LLM | 31,76 | 21,48 | 19,66 | 48,14 |
| Haidass-Translate-143M (1.0) | 143M | LLM | 30,32 | 20,63 | 16,02 | 44,53 |
| Qwen2.5-0.5B-Instruct | 500M | LLM | 29,32 | 19,95 | 18,04 | 46,00 |
| M2M-100-418M | 418M | Seq2Seq | 28,29 | 20,60 | 19,52 | 47,87 |
| NLLB-200-distilled-600M | 600M | Seq2Seq | 23,07 | 16,94 | 24,30 | 51,48 |

Ablación de cuantización sobre subconjunto de 200 filas de FLORES+ devtest (100 en→zh + 100 zh→en):

| Variante | Tamaño | Compresión | en→zh BLEU | zh→en BLEU | Exactitud vs FP32 (en→zh / zh→en) | Truncados |
|---|---:|---:|---:|---:|---|---:|
| FP32 (original) | 560,38 MiB | 1,00× | 35,43 | 20,63 | 100,0% / 100,0% | 0,0% |
| BF16 | 282,64 MiB | 1,98× | 35,62 | 20,72 | 93,0% / 87,0% | 0,0% |
| INT8 (W8) | 144,65 MiB | 3,87× | 35,75 | 21,30 | 74,0% / 78,0% | 0,0% |
| INT4 mixto (W4 g=64 + W8 Emb/N-gram) | 94,35 MiB | 5,94× | 34,78 | 19,24 | 9,0% / 12,0% | 0,0% |
| INT4 mixto (W4 g=128 + W8 Emb/N-gram) | 92,69 MiB | 6,05× | 34,96 | 18,54 | 10,0% / 11,0% | 0,5% |
| INT4 total (W4 g=64) | 78,69 MiB | 7,12× | 34,74 | 18,10 | 8,0% / 12,0% | 0,5% |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 150-300 MiB para los pesos INT8, más la memoria de activaciones y caché KV, que depende de la longitud de la secuencia (contexto máximo de 2048 tokens).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM libre es suficiente; funciona en NVIDIA A100, H100, RTX 4090, RTX 3090, así como en GPUs de gama baja.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con más de 1 GB de VRAM; también en CPU, Apple Silicon MPS y Ascend NPU.
- Opciones de despliegue: inferencia directa con `transformers` (4.57+ y 5.2+) usando `trust_remote_code=True`; no se documenta soporte explícito para vLLM, llama.cpp, Ollama o TGI, y el uso de `custom_code` puede limitar la compatibilidad con motores de inferencia alternativos.
- Latencia y throughput: no se han publicado datos concretos de latencia o throughput en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | en→zh BLEU | zh→en BLEU | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| **Haidass-Translate2.0-143M-INT8** | 146M | 2048 | 33,83 | 21,10 | Apache 2.0 | Hugging Face |
| Haidass-Translate2.0-143M (FP32) | 146M | 2048 | 33,69 | 21,21 | Apache 2.0 | Hugging Face |
| Qwen3-0.6B | 600M | no disponible | 31,76 | 19,66 | no disponible en la información | Hugging Face |
| NLLB-200-distilled-600M | 600M | no disponible | 23,07 | 24,30 | no disponible en la información | Hugging Face |
| M2M-100-418M | 418M | no disponible | 28,29 | 19,52 | no disponible en la información | Hugging Face |

Frente a modelos mayores como Qwen3-0.6B o NLLB-200-distilled-600M, la variante INT8 de Haidass ofrece una calidad superior en en→zh y competitiva en zh→en con una fracción del tamaño. NLLB-200-distilled-600M mantiene una ventaja en zh→en (24,30 frente a 21,10 BLEU), pero a costa de un modelo cuatro veces mayor y sin la ventaja de la cuantización INT8 nativa.

## Limitaciones y advertencias

- Rendimiento degradado en párrafos largos de múltiples frases y en transcripciones de habla extensas: el modelo base se fine-tuneó sobre datos paralelos a nivel de frase, por lo que la decodificación greedy sobre textos largos puede producir traducciones incompletas o incoherentes.
- Cobertura lingüística limitada a chino e inglés: no soporta otros idiomas, lo que restringe su uso en entornos multilingües amplios.
- Riesgo de alucinación y de traducciones literales en dominios especializados (legal, médico, técnico) no representados en los datos de entrenamiento.
- Sesgos potenciales heredados de los corpus paralelos utilizados en el fine-tuning; la model card no documenta evaluaciones de sesgo.
- La cuantización INT8 reduce la exactitud de coincidencia con FP32 al 74% en en→zh y al 78% en zh→en en el subconjunto de ablación, aunque las métricas BLEU agregadas se mantienen estables.
- Requiere `trust_remote_code=True` y una versión de `transformers` 4.57+ o 5.2+; el código personalizado puede no ser compatible con motores de inferencia que no ejecuten código remoto.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la procedencia de los datos de entrenamiento del modelo base para cumplir con posibles restricciones de terceros.
- El contexto máximo documentado en los ejemplos es de 2048 tokens; la model card no especifica si el modelo soporta secuencias más largas.

## Enlaces

- Hugging Face (INT8): https://huggingface.co/DALabCommunity/Haidass-Translate2.0-143M-INT8
- Modelo base FP32: https://huggingface.co/DALabCommunity/Haidass-Translate2.0-143M
- Variante INT4: https://huggingface.co/DALabCommunity/Haidass-Translate2.0-143M-INT4
- Modelo Haidass-Translate-143M (1.0): no disponible en la información proporcionada
- Paper o blog técnico: no disponible en la información proporcionada
- Repositorio de código: no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada
