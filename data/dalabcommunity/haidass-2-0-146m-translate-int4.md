# DALabCommunity/Haidass-2.0-146M-Translate-INT4

## Resumen

Haidass-2.0-146M-Translate-INT4 es la version cuantizada a INT4 mixto del modelo de traduccion automatica chino-ingles `DALabCommunity/Haidass-Translate2.0-143M`, desarrollado por DALabCommunity. Se trata de un modelo de lenguaje pequeno (SLM) de 146M de parametros nominales (92,57M de parametros en los pesos completos segun metadatos del Hub) especializado exclusivamente en traduccion bidireccional ingles-chino, con una arquitectura propia denominada Haidass de 31 capas Transformer.

Su relevancia radica en la compresion extrema: reduce `model.safetensors` de 560,38 MiB a 94,35 MiB (5,94x menor, por debajo de 100 MiB) manteniendo un rendimiento que, segun la model card, supera a modelos mucho mayores como Qwen3-0.6B (600M) en FLORES-200 dev y FLORES+ devtest en ambas direcciones. Esto lo posiciona como candidato para traduccion en dispositivo (on-device) con recursos muy limitados.

La cuantizacion emplea INT4 simetrico por grupos (`group_size=64`, empaquetado 2x4 bits en `uint8`) en las proyecciones lineales de las 31 capas, con INT8 por fila en los embeddings atados y la tabla N-gram, mientras que normas, convoluciones Canon, gates de cabeza, residuales de valor y claves N-gram se mantienen en FP32/INT64. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Haidass de 31 capas con convoluciones Canon, head gates, value residuals y tabla N-gram |
| Parametros totales | 146M nominales (92.568.658 parametros en pesos completos segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el ejemplo de uso limita a 2048 tokens de entrada mas generacion) |
| Tipos de cuantizacion | INT4 mixto (grupos de 64, empaquetado en uint8), INT8 por fila en embeddings y tabla N-gram, FP32/INT64 en capas sensibles |
| Idiomas soportados | Ingles (en) y chino simplificado (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch, `custom_code`, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo es un Transformer autoregresivo de 31 capas con arquitectura Haidass, que incorpora innovaciones estructurales especificas: convoluciones Canon, gates de cabeza (head gates), residuales de valor (value residuals) y una tabla N-gram auxiliar. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

La cuantizacion INT4 es de precision mixta: las proyecciones lineales de las 31 capas usan INT4 simetrico por grupos de 64 con empaquetado 2x4 bits en `uint8`; los embeddings atados y la tabla N-gram usan INT8 por fila; y las normas, convoluciones Canon, gates de cabeza, residuales de valor y claves N-gram permanecen en FP32/INT64 para preservar precision en componentes sensibles. El modelo base es `DALabCommunity/Haidass-Translate2.0-143M`. La model card menciona un modelo de control "Drafter-143M" entrenado desde inicializacion aleatoria con la misma configuracion y receta, usado para cuantificar la contribucion del preentrenamiento del modelo base.

## Capacidades

- Traduccion automatica bidireccional ingles-chino (en→zh y zh→en) con prompts especificos por direccion.
- Generacion de texto autoregresiva con decodificacion greedy (`do_sample=False`, `num_beams=1`).
- Formato conversacional mediante `apply_chat_template` con mensajes de rol `user`.
- Modelo especializado en traduccion: no se documentan capacidades de razonamiento general, codigo, matematicas, vision, audio, tool calling ni agentes.
- Soporte multilingue limitado a ingles y chino simplificado.
- Inferencia en dispositivo con huella de memoria inferior a 100 MiB en pesos.

## Casos de uso

- Traduccion en dispositivo movil o embebido: con 94 MiB de pesos en INT4, el modelo cabe en telefonos, Raspberry Pi o dispositivos IoT sin GPU dedicada, permitiendo traduccion en→zh y zh→en offline.
- Traduccion de subtitulos o chat en tiempo real: la ventana de 2048 tokens y la decodificacion greedy permiten traducir turnos conversacionales con baja latencia en CPU.
- Preprocesado multilingue en pipelines de datos: traduccion de corpus ingleses a chino (o viceversa) para aumentar datos de entrenamiento o normalizar datasets en entornos con memoria limitada.
- Integracion en navegadores o extensiones: el tamano inferior a 100 MiB facilita su despliegue en entornos web o aplicaciones de escritorio con recursos restringidos.
- Traduccion de documentacion tecnica y mensajes de interfaz: para cadenas cortas y textos de producto donde el coste computacional debe ser minimo.
- Servicio de traduccion de bajo coste en edge computing: despliegue en contenedores ligeros o funciones serverless con requisitos de memoria muy bajos.
- Evaluacion comparativa de cuantizacion: como referencia para medir la perdida de calidad BLEU al pasar de FP32 a INT8 e INT4 en modelos de traduccion pequenos.

## Benchmarks y rendimiento

Resultados en FLORES-200 dev (997 en→zh + 997 zh→en, decodificacion greedy, SacreBLEU 2.6.0):

| Modelo | Parametros | Arquitectura | en→zh BLEU | en→zh chrF++ | zh→en BLEU | zh→en chrF++ |
|---|---:|---|---:|---:|---:|---:|
| Hy-MT3-1.8B | 1800M | LLM | 49.81 | 32.73 | 33.70 | 60.86 |
| Qwen3.8-27B (w8a8) | 27B | LLM | 44.37 | 29.08 | 30.00 | 57.37 |
| Haidass-Translate2.0-143M | 146M | Haidass | 34.20 | 23.98 | 22.61 | 51.63 |
| Haidass-Translate2.0-143M-INT8 | 146M | Haidass | 34.16 | 24.00 | 22.57 | 51.55 |
| Haidass-Translate2.0-143M-INT4 | 146M | Haidass | 33.17 | 23.35 | 22.01 | 50.90 |
| Qwen3-0.6B | 600M | LLM | 30.94 | 21.10 | 20.21 | 48.62 |
| Haidass-Translate-143M (1.0) | 143M | LLM | 30.36 | 20.97 | 17.04 | 45.32 |
| Qwen2.5-0.5B-Instruct | 500M | LLM | 28.96 | 19.65 | 18.09 | 45.85 |
| M2M-100-418M | 418M | Seq2Seq | 28.04 | 20.53 | 20.58 | 48.79 |
| NLLB-200-distilled-600M | 600M | Seq2Seq | 22.44 | 16.74 | 25.71 | 52.28 |
| Drafter-143M | 143M | LLM | 12.04 | 9.43 | 5.47 | 27.31 |

Resultados en FLORES+ devtest (1.012 en→zh + 1.012 zh→en, sin solapamiento con dev):

| Modelo | Parametros | Arquitectura | en→zh BLEU | en→zh chrF++ | zh→en BLEU | zh→en chrF++ |
|---|---:|---|---:|---:|---:|---:|
| Qwen3.8-27B (w8a8) | 27B | LLM | 45.59 | 29.49 | 30.08 | 57.33 |
| Hy-MT3-1.8B | 1800M | LLM | 44.26 | 28.86 | 26.56 | 55.49 |
| Haidass-Translate2.0-143M-INT8 | 146M | Haidass | 33.83 | 24.19 | 21.10 | 50.47 |
| Haidass-Translate2.0-143M | 146M | Haidass | 33.69 | 24.10 | 21.21 | 50.55 |
| Haidass-Translate2.0-143M-INT4 | 146M | Haidass | 33.18 | 23.74 | 19.89 | 49.55 |
| Qwen3-0.6B | 600M | LLM | 31.76 | 21.48 | 19.66 | 48.14 |
| Haidass-Translate-143M (1.0) | 143M | LLM | 30.32 | 20.63 | 16.02 | 44.53 |
| Qwen2.5-0.5B-Instruct | 500M | LLM | 29.32 | 19.95 | 18.04 | 46.00 |
| M2M-100-418M | 418M | Seq2Seq | 28.29 | 20.60 | 19.52 | 47.87 |
| NLLB-200-distilled-600M | 600M | Seq2Seq | 23.07 | 16.94 | 24.30 | 51.48 |
| Drafter-143M | 143M | LLM | 10.93 | 9.00 | 5.82 | 26.83 |

## Requisitos de hardware

- VRAM estimada: inferior a 100 MiB solo en pesos (94,35 MiB en safetensors); con activaciones y overhead de PyTorch, el consumo total puede situarse en el rango de 300-600 MiB en FP32/INT4 mixto, aunque no se proporcionan cifras exactas.
- GPU recomendadas: cualquier GPU consumer (RTX 3050, RTX 4090) o incluso CPU; el modelo es lo suficientemente pequeno para ejecutarse sin GPU dedicada.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con mas de 1 GB de VRAM, y tambien en CPU.
- Opciones de despliegue: `transformers` (verificado con 4.57+ y 5.2+) con `trust_remote_code=True`; no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI, y el formato safetensors con codigo personalizado complica su uso fuera de PyTorch.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | en→zh BLEU (dev) | zh→en BLEU (dev) | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| Haidass-2.0-146M-Translate-INT4 | 146M | No disponible | 33.17 | 22.01 | Apache 2.0 | Hugging Face |
| Qwen3-0.6B | 600M | No disponible | 30.94 | 20.21 | No disponible | Hugging Face |
| NLLB-200-distilled-600M | 600M | No disponible | 22.44 | 25.71 | No disponible | Hugging Face |
| M2M-100-418M | 418M | No disponible | 28.04 | 20.58 | No disponible | Hugging Face |
| Hy-MT3-1.8B | 1800M | No disponible | 49.81 | 33.70 | No disponible | Hugging Face |

## Limitaciones y advertencias

- Solo soporta ingles y chino simplificado; no es un modelo multilingue general.
- Es un modelo especializado en traduccion; no se documentan capacidades de razonamiento, codigo, matematicas ni tool calling.
- La cuantizacion INT4 introduce una perdida medible frente a FP32 e INT8: en FLORES-200 dev, en→zh BLEU baja de 34,20 a 33,17 y zh→en BLEU de 22,61 a 22,01; en devtest, zh→en BLEU cae de 21,21 a 19,89.
- Requiere `trust_remote_code=True` y codigo personalizado (`custom_code`), lo que implica revisar el codigo del repositorio antes de usarlo en produccion.
- El ejemplo de uso fija `use_cache=False` y limita la generacion a `min(640, 2048 - input_len)`, lo que sugiere restricciones practicas en longitud de entrada y generacion.
- No se documentan sesgos conocidos ni tasas de alucinacion; al ser un modelo de traduccion, el riesgo principal es la traduccion inexacta o la omision de contenido en textos largos o dominios especializados.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar el cumplimiento de las condiciones de atribucion.
- Los datos de contexto maximo no estan publicados; el ejemplo sugiere un limite practico de 2048 tokens.

## Enlaces

- Hugging Face: https://huggingface.co/DALabCommunity/Haidass-2.0-146M-Translate-INT4
- Modelo base FP32: https://huggingface.co/DALabCommunity/Haidass-Translate2.0-143M
- Version INT8: https://huggingface.co/DALabCommunity/Haidass-Translate2.0-143M-INT8
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/umeiko/haidass-translate-app
- Repositorio Hy-MT3-1.8B (referencia comparativa): https://huggingface.co/tencent/Hy-MT3-1.8B
