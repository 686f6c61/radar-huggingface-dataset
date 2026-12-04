# anaaaaaa13421312/zenz-kana-slm-190m-v3-morph8k

## Resumen

zenz-kana-slm-190m-v3-morph8k es un modelo de lenguaje pequeno (SLM) de aproximadamente 189 millones de parametros, desarrollado por el usuario anaaaaaa13421312, especializado en la generacion de texto en katakana segmentado por morfemas para japones. Se construye sobre la arquitectura Qwen3ForCausalLM y no genera texto japones convencional (kanji-kana mixto), sino una representacion intermedia en katakana con delimitadores de morfema (el caracter ▁, U+2581) que despues debe convertirse a escritura japonesa estandar mediante un decodificador externo tipo Zenz.

El modelo se preentreno sobre 3.600 millones de tokens procedentes de FineWeb-2 edu japones, Wikipedia y Aozora Bunko, todos procesados con SudachiPy (SplitMode.B) y un tokenizador BPE de katakana con vocabulario de 8.192 tokens. Posteriormente se aplico un ajuste supervisado (SFT) de 2 epocas sobre 135.868 dialogos japoneses convertidos al mismo formato, lo que le confiere capacidad conversacional dentro de su representacion katakana.

Su relevancia es acotada y muy especifica: no es un modelo de proposito general, sino un componente de un pipeline de conversion kana-a-kanji que busca reducir el coste computacional frente a modelos de mayor tamano. Es un experimento de investigacion con licencia compuesta y sin benchmarks publicados, orientado a entornos con recursos limitados (entrenado en TPU v5e-8 de Kaggle).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only, QK-Norm, embeddings atados) |
| Parametros totales | 188.779.520 (~189M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | japones (ja), exclusivamente en representacion katakana segmentada por morfemas |
| Licencia | other (licencia compuesta; ver LICENSE en el repositorio) |
| Formato de pesos | safetensors (libreria transformers) |

Detalles adicionales de arquitectura: 16 capas, dimension oculta h=1024, dimension intermedia 2816, 16 cabezas de atencion con 4 cabezas KV (GQA), head_dim=64, vocabulario de 8.192 tokens.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen3 (Qwen3ForCausalLM) con 16 capas, atencion con query-key normalization y embeddings atados. El tokenizador es un BPE de katakana con vocabulario de 8.192 tokens (kana-morph-8k), construido insertando el delimitador ▁ antes de cada morfema no puntuado tras segmentar con SudachiPy (SplitMode.B) y SudachiDict-full.

El preentrenamiento consumio 3.599.892.480 tokens (mezcla aproximada: ~70% FineWeb-2 edu japones, ~25% Wikipedia japonesa, ~5% Aozora Bunko), ejecutado en 11.969,6 segundos sobre un TPU v5e-8 de Kaggle. Se reportan metricas de validacion retenida: val_bpc_raw=2,40989, val_bpb_raw=0,87317 y val_ppl=11,352. El ajuste SFT se realizo durante 2 epocas (2.122 pasos) sobre 135.868 filas y 58.071.649 tokens validos, con perdida de entropia cruzada solo sobre el turno del asistente, en 947,2 segundos. La mejor validacion SFT (420.563 tokens de asistente, paso 2.122) alcanzo val_loss=1,17692 y val_ppl=3,244. Los datos SFT provienen de Magpie SFT v1.0, Magpie-Tanuki-8B, extraction-wiki-ja, Chatbot Arena JA y llm-jp-instructions, todos convertidos al formato conversations_kana_morph.

## Capacidades

- Generacion de texto conversacional en japones representado en katakana segmentado por morfemas.
- Dialogo multi-turno siguiendo la plantilla de prompt con tokens especiales (bos, user, end, assistant, eos).
- Generacion de respuestas de asistente entrenadas sobre instrucciones y conversaciones japonesas (SFT).
- Produccion de una representacion intermedia pensada para ser decodificada a kanji-kana mixto por un modelo Zenz externo.
- No soporta tool calling ni function calling de forma documentada.
- No soporta razonamiento multi-paso tipo agente de forma documentada.
- No dispone de capacidades de vision, audio ni modo de razonamiento extendido.
- Multilingue: solo japones; no se documenta soporte de otros idiomas.

## Casos de uso

- Conversion kana-a-kanji en pipelines de texto japones: el modelo genera katakana segmentado que se pasa a un decodificador Zenz (por ejemplo zenz-v3.2-small-gguf) para obtener escritura japonesa estandar, reduciendo el coste frente a un modelo grande de traduccion.
- Generacion de dialogos japoneses en entornos con recursos muy limitados: con ~189M parametros puede ejecutarse en CPU o GPU de gama baja para tareas de chat acotadas.
- Prototipado de asistentes conversacionales en japones: sirve como banco de pruebas de la plantilla de prompt y del flujo de decodificacion antes de escalar a modelos mayores.
- Normalizacion de texto japones en sistemas de TTS o ASR: la salida katakana segmentada por morfemas facilita la conversion grafema-a-fonema (G2P) en sintesis de voz.
- Investigacion sobre tokenizacion morfologica: permite estudiar el efecto de la segmentacion con SudachiPy y del vocabulario BPE de 8.192 tokens en modelos pequenos.
- Filtrado y anotacion de corpus japoneses: puede generar variantes katakana de frases para aumentar datos de entrenamiento de otros sistemas.
- Educacion y demostraciones de SLM: ejemplo reproducible de preentrenamiento y SFT sobre TPU v5e-8 con presupuesto reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Solo se reportan metricas internas de validacion:

| Metrica | Valor |
|---|---|
| Preentrenamiento: val_bpc_raw | 2,40989 |
| Preentrenamiento: val_bpb_raw | 0,87317 |
| Preentrenamiento: val_ppl | 11,352 |
| SFT: val_loss (paso 2.122) | 1,17692 |
| SFT: val_ppl (paso 2.122) | 3,244 |
| Tokens de preentrenamiento | 3.599.892.480 |
| Tokens validos SFT | 58.071.649 |

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en safetensors en precision original (~0,8 GB de repositorio), cabe en GPUs consumer de 4-8 GB; en cuantizacion de 8 bits o 4 bits (si se generan pesos GGUF, no publicados) cabria en menos de 1 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien CPU para inferencia por lotes pequenos.
- Cabe en GPU consumer: si, con amplio margen dado el tamano de ~189M parametros.
- Opciones de despliegue: transformers (libreria nativa), text-generation-inference (tag endpoints_compatible), y potencialmente llama.cpp/Ollama si se convierte a GGUF (no se proporcionan pesos GGUF en el repositorio).
- Latencia y throughput: no disponibles en la informacion proporcionada; el entrenamiento se realizo en TPU v5e-8, pero no se documentan metricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| zenz-kana-slm-190m-v3-morph8k | ~189M | no disponible | other (compuesta) | Hugging Face, safetensors |
| Qwen3 (variantes pequenas) | no disponible en la informacion | no disponible | no disponible | no disponible |
| Zenz v3.2 small (decodificador kana-kanji) | no disponible | no disponible | no disponible | GGUF en Miwa-Keita/zenz-v3.2-small-gguf |

No se dispone de datos de rendimiento comparativo con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no genera japones estandar: su salida es katakana con delimitadores ▁ que deben eliminarse y decodificarse con un modelo Zenz externo; sin ese paso el texto es inutilizable directamente.
- Licencia compuesta (license: other) con componentes CC-BY-SA 4.0, ODC-By v1.0, CC-BY 4.0 y Apache-2.0; es imprescindible revisar el archivo LICENSE del repositorio antes de cualquier uso comercial.
- Riesgo de alucinacion elevado por su tamano reducido y por el dominio limitado de los datos SFT.
- Solo soporta japones; no hay capacidades multilingues documentadas.
- Longitud de contexto no documentada, lo que impide planificar conversaciones largas con garantias.
- Sin benchmarks publicados: no hay evidencia objetiva de calidad frente a alternativas.
- Modelo de investigacion con 0 descargas y 0 likes en el momento de la consulta; no hay validacion de la comunidad.
- Posibles sesgos heredados de FineWeb-2, Wikipedia y los datasets Magpie, no evaluados por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anaaaaaa13421312/zenz-kana-slm-190m-v3-morph8k
- Rama de preentrenamiento: https://huggingface.co/anaaaaaa13421312/zenz-kana-slm-190m-v3-morph8k/tree/pretrain
- Dataset de preentrenamiento: https://huggingface.co/datasets/anaaaaaa13421312/zenz-kana-slm-v3-pretrain-shards
- Dataset SFT: https://huggingface.co/datasets/anaaaaaa13421312/zenz-kana-slm-v3-sft-ja
- Dataset de assets: https://huggingface.co/datasets/anaaaaaa13421312/zenz-kana-slm-v3-assets
- Decodificador Zenz (GGUF): https://huggingface.co/Miwa-Keita/zenz-v3.2-small-gguf
- SudachiPy: https://github.com/WorksApplications/SudachiPy
- FineWeb-2 edu japones: https://huggingface.co/datasets/hotchpotch/fineweb-2-edu-japanese
- Wikipedia japonesa 202506: https://huggingface.co/datasets/OmniAICreator/Japanese-Wikipedia-202506
- Aozora Bunko clean: https://huggingface.co/datasets/globis-university/aozorabunko-clean
- Magpie SFT v1.0: https://huggingface.co/datasets/llm-jp/magpie-sft-v1.0
- Magpie-Tanuki-8B: https://huggingface.co/datasets/Aratako/Magpie-Tanuki-8B-97k
- extraction-wiki-ja: https://huggingface.co/datasets/llm-jp/extraction-wiki-ja
- Chatbot Arena JA: https://huggingface.co/datasets/llm-jp/llm-jp-chatbot-arena-conversations
- llm-jp-instructions: https://huggingface.co/datasets/llm-jp/llm-jp-instructions
