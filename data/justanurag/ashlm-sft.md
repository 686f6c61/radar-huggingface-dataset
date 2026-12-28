# justanurag/ashLM-sft

## Resumen

ashLM-sft es un modelo de conversación en inglés entrenado desde cero por Anurag (@oganuragmaurya). Se trata de la versión intermedia del proyecto ashLM: ha pasado por preentrenamiento y ajuste supervisado (SFT), pero todavía no por la fase de refuerzo (RL) sobre matemáticas de primaria, que sí incorpora el modelo final ashLM. El modelo base es justanurag/ashLM-base y la arquitectura es un transformer pre-norm de diseño propio con 26 capas, anchura 1664 (13 cabezas de 128) y vocabulario de 32.768 tokens BPE propio.

El repo pesa 5,2 GB y el modelo declara 1.681.786.938 parámetros totales (unos 918 millones en matrices de pesos y 1,68 mil millones incluyendo las tablas de embedding). El contexto máximo es de 2.048 tokens. Es relevante como ejemplo reproducible de un pipeline completo (preentrenamiento + SFT con hasta 925.000 conversaciones) ejecutado con unos 160 dólares de tiempo de GPU en un único nodo de 8 GPUs H200, y como caso práctico de uso de Muon + AdamW junto a técnicas de atención por ventana deslizante.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer pre-norm con RoPE, QK-norm, MLP ReLU², sliding-window attention (3 capas cortas de 512 tokens, luego 1 capa full), value embeddings, residual lambdas, embeddings sin atar y logit soft-cap |
| Parámetros totales | 1.681.786.938 (aproximadamente 918M en matrices de pesos; 1,68B incluyendo embeddings) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantización | no disponible (los pesos se publican en fp32/bf16; no se documentan cuantizaciones) |
| Idiomas soportados | inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, matrices en fp32 y embeddings en bf16), `config.json`, `tokenizer.tiktoken` |

## Arquitectura y entrenamiento

El modelo sigue un transformer pre-norm con normalización por query/key (QK-norm), atención por ventana deslizante en 3 de cada 4 capas (512 tokens en las capas cortas y ventana completa en la cuarta), value embeddings, lambdas residuales, embeddings de entrada y salida sin atar, logit soft-cap y tokenizador BPE propio de 32.768 tokens. No es MoE ni híbrido SSM: es un transformer denso de 26 capas.

El entrenamiento consta de dos fases documentadas: (1) preentrenamiento con 7,35B tokens de ClimbMix, aproximadamente 8 tokens por parámetro, durante 7.007 pasos en 181 minutos sobre 8 GPU H200, usando Muon y AdamW, con una pérdida de validación final de 0,699 bits por byte; y (2) SFT sobre unas 925.000 conversaciones que combinan SmolTalk (chat general), MMLU auxiliary train y ARC (opción múltiple), GSM8K (matemáticas con herramienta calculadora), tareas sintéticas de ortografía y aritmética, y conversaciones sobre la identidad del modelo. Se realizó una segunda pasada breve para recuperar la identidad, que se había degradado. El diseño sigue la línea de nanochat de Andrej Karpathy, aunque el código se escribió desde cero.

## Capacidades

- Generación de texto en inglés con formato de chat (roles usuario/asistente).
- Razonamiento básico de matemáticas de primaria cuando se le da acceso a la herramienta calculadora.
- Uso de herramientas (tool calling) limitado a una calculadora que hace aritmética y conteo de letras.
- Tareas de opción múltiple (MMLU, ARC) con acierto superior al azar (25 %).
- Conteo de letras en palabras ("cuántas r tiene strawberry") y aritmética directa.
- Identidad estable: en 26 de 28 muestras se identifica como ashLM, hecho por Anurag.
- No dispone de visión, audio, modo de razonamiento extendido ni capacidades multilingües.

## Casos de uso

- Prototipado de chatbots de laboratorio: el modelo funciona como base educativa para probar pipelines de chat, tokenización y SFT sin depender de transformers.
- Evaluación de técnicas de entrenamiento: sirve para reproducir el efecto de Muon frente a AdamW, ventanas deslizantes y QK-norm en modelos pequeños.
- Generación de preguntas de opción múltiple: acierta 65,6 % en ARC-Easy y 53,2 % en ARC-Challenge, útil como generador de ejercicios en entornos controlados.
- Tareas de aritmética asistida: con la calculadora integrada resuelve el 99,8 % de operaciones directas y problemas de palabras como "14 bolígrafos a 3 dólares", aunque GSM8K cae al 13,9 %.
- Investigación sobre tool calling en modelos pequeños: permite estudiar cómo un modelo de menos de 1.000M de pesos activa una herramienta y formatea la llamada.
- Educación sobre seguridad y alineación: al no tener entrenamiento de rechazo, sirve como caso de estudio de comportamiento no alineado en un entorno aislado y controlado.

## Benchmarks y rendimiento

Evaluación sobre conjuntos completos de test con decodificación greedy:

| Test | ashLM-sft (este modelo) | ashLM (tras RL) |
|---|---|---|
| GSM8K (1.319 problemas, con calculadora) | 13,9 % | 17,4 % |
| ARC-Easy | 65,6 % | 65,9 % |
| ARC-Challenge | 53,2 % | 53,2 % |
| MMLU | 37,6 % | 37,8 % |
| Spelling bee ("cuántas r en strawberry") | 98,4 % | 98,6 % |
| Aritmética ("17 * 23") | 99,8 % | 99,9 % |

Como referencia, el azar rinde 25 % en ARC y MMLU. No se han publicado resultados de benchmarks comparativos con modelos de terceros en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 5,2 GB con pesos en fp32/bf16; la inferencia en bf16 requiere aproximadamente 3,5-4 GB de VRAM (1,68B parámetros a 2 bytes más overhead), y en fp32 en torno a 7 GB.
- GPU recomendadas: cualquier GPU con 8 GB o más (RTX 3070, RTX 4060 Ti, RTX 4090, A10, L4). El proyecto se entrenó sobre 8×H200, pero la inferencia cabe en tarjetas consumer.
- En CPU funciona mediante el backend de PyTorch attention; con Linux y GPU utiliza FlashAttention-3.
- Opciones de despliegue: exclusivamente mediante el código del proyecto (`ashlm`, `scripts.chat_cli`, `ashlm.engine.Engine`). No es compatible con `transformers`, vLLM, llama.cpp, Ollama ni TGI porque la arquitectura es propia.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Compatibilidad |
|---|---|---|---|---|---|
| ashLM-sft | 1,68B (918M en pesos) | 2.048 | inglés | Apache 2.0 | Código propio (no transformers) |
| ashLM (final) | 1,68B | 2.048 | inglés | Apache 2.0 | Código propio |
| ashLM-base | 1,68B | 2.048 | inglés | Apache 2.0 | Código propio |
| Modelos tipo SmolLM2-1.7B | 1,7B | 8.192-16.384 (hasta 30K con RoPE) | inglés y multilingüe | Apache 2.0 | transformers, llama.cpp, vLLM |

La comparativa con terceros es meramente informativa: no hay benchmarks públicos cruzados en la información proporcionada. La principal diferencia con modelos equivalentes de tamaño similar es la ausencia de soporte en el ecosistema estándar de transformers.

## Limitaciones y advertencias

- Es un modelo pequeño: comete errores de hechos y de razonamiento con frecuencia y se inventa contenidos con seguridad.
- Solo inglés y contexto de 2.048 tokens, insuficiente para documentos largos o conversaciones extensas.
- No tiene entrenamiento de seguridad ni de rechazo; no debe usarse donde una respuesta dañina pueda causar perjuicio.
- La herramienta calculadora solo hace aritmética y conteo de letras; no cubre otras operaciones.
- No compatible con `transformers`, vLLM, llama.cpp ni herramientas estándar de cuantización; el despliegue requiere el repositorio del proyecto.
- Licencia Apache 2.0 permisiva para uso comercial, pero los datasets de entrenamiento tienen licencias propias (ClimbMix MIT, SmolTalk Apache 2.0, MMLU MIT, GSM8K MIT, ARC CC BY-SA 4.0) y conviene verificar compatibilidad si se redistribuye.
- Precisión baja en matemáticas de palabras (13,9 % en GSM8K), aunque con operaciones directas ronda el 99,8 %.
- Solo 0 descargas y 0 likes en Hugging Face en el momento de la ficha, lo que indica ausencia de validación comunitaria.

## Enlaces

- Modelo: https://huggingface.co/justanurag/ashLM-sft
- Modelo final con RL: https://huggingface.co/justanurag/ashLM
- Modelo base: https://huggingface.co/justanurag/ashLM-base
- Código: https://github.com/justanuragmaurya/ashLM
- Autor en X: https://x.com/oganuragmaurya
- Inspiración: https://github.com/karpathy/nanochat
- Dataset ClimbMix: https://huggingface.co/datasets/karpathy/climbmix-400b-shuffle
- Dataset SmolTalk: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Dataset MMLU: https://huggingface.co/datasets/cais/mmlu
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset ARC: https://huggingface.co/datasets/allenai/ai2_arc
