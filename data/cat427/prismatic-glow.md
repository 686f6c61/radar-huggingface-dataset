# Cat427/prismatic-glow

## Resumen

Prismatic Glow (v0.1.0) es un modelo de lenguaje de tipo decoder-only transformer de aproximadamente 10 millones de parámetros, desarrollado por el usuario Cat427 como parte de la familia Prismatic. Está entrenado desde cero sobre el corpus TinyStories, un conjunto de cuentos infantiles sintéticos en inglés generados con GPT-4. El modelo no es un asistente ni sigue instrucciones: su única función es continuar texto en el registro de historias cortas infantiles.

La arquitectura emplea componentes propios de los transformers modernos: pre-normalización, RMSNorm, embeddings posicionales rotatorios (RoPE), MLP con activación SwiGLU y embeddings de entrada y salida compartidos. Con 10 capas, una anchura de 256 y 8 cabezas de atención, el modelo maneja una ventana de contexto de 512 tokens y un vocabulario de 8192 tokens entrenado con BPE a nivel de byte.

El interés de este modelo es fundamentalmente didáctico y experimental: demuestra que es posible entrenar un modelo generativo coherente en un único archivo de código y con una sola GPU de consumo (RTX 5070 Ti de 16 GB). No obstante, sus capacidades están estrictamente acotadas al dominio de TinyStories y no resulta adecuado para aplicaciones del mundo real.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only pre-norm con RMSNorm, RoPE y SwiGLU |
| Parámetros totales | 12.227.840 (según safetensors); la model card indica 10,1M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantización | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | inglés (en) |
| Licencia | CDLA-Sharing-1.0 |
| Formato de pesos | safetensors (model.safetensors), config.json, tokenizer.json |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 10 capas con anchura 256 y 8 cabezas de atención. Usa pre-normalización con RMSNorm, embeddings posicionales rotatorios (RoPE), MLP con SwiGLU y embeddings de entrada/salida compartidos (weight tying). El vocabulario de 8192 tokens se entrena con BPE a nivel de byte específicamente sobre el corpus.

El entrenamiento se realizó sobre `TinyStoriesV2-GPT4-train.txt` del dataset roneneldan/TinyStories, aproximadamente 540 millones de tokens con este tokenizador, reservando el último 0,5% para validación. Se usó AdamW (β=0,9/0,95, weight decay 0,1) con LR pico de 0,0004, warmup seguido de decaimiento coseno hasta el 10%, gradient clipping de 1,0 y autocast en bf16. El batch fue de 64 secuencias de 512 tokens (32.768 tokens por paso) durante 30.000 pasos planificados, lo que supone 983 millones de tokens vistos. Todo el entrenamiento se ejecutó en una única NVIDIA RTX 5070 Ti de 16 GB. No se menciona RLHF ni DPO.

## Capacidades

- Generación de texto narrativo corto en inglés, en el registro de cuentos infantiles.
- Continuación de prompts simples con coherencia local limitada.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agéntico.
- No es multilingüe: solo inglés.
- No dispone de modo de razonamiento (thinking), visión ni audio.
- No sigue instrucciones ni mantiene conversaciones multi-turno.

## Casos de uso

- Experimentación educativa: sirve para estudiar el ciclo completo de entrenamiento de un transformer desde cero, incluyendo tokenizador, bucle de entrenamiento y muestreo, todo en un único archivo `prismatic.py`.
- Generación de cuentos sintéticos para ampliar datasets: puede producir historias infantiles cortas que alimenten corpus de investigación sobre modelos pequeños.
- Pruebas de infraestructura de inferencia: por su tamaño reducido, es útil para validar pipelines de carga de safetensors, tokenización y decodificación antes de escalar a modelos mayores.
- Reproducción de experimentos: permite replicar curvas de pérdida y comparar configuraciones de arquitectura en hardware de consumo.
- Estudio de alucinación y coherencia en modelos pequeños: sus fallos (pérdida de personajes, contradicciones) son un caso de estudio controlado.
- Docencia sobre limitaciones de los LLM: ejemplifica de forma clara por qué un modelo entrenado en un dominio estrecho no generaliza.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento es la pérdida de validación, medida sobre 128 ventanas fijas de texto reservado:

| Versión | Paso | Tokens vistos | Pérdida de validación |
|---|---|---|---|
| v0.1.0 | 30.000 | 983M | 1,248 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en fp32 para los pesos (12,2M parámetros), holgada en cualquier GPU.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el entrenamiento se hizo en una RTX 5070 Ti de 16 GB.
- Cabe en cualquier GPU de consumo, e incluso en CPU para inferencia.
- Opciones de despliegue: el repositorio incluye código propio (`prismatic.py`) con funciones `prep`, `train` y `chat`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Prismatic Glow v0.1.0 | ~10-12M | 512 | CDLA-Sharing-1.0 | Hugging Face |
| Modelos TinyStories de referencia | ~1M-30M | variable | variable | Hugging Face |
| GPT-2 small | 124M | 1024 | MIT | Hugging Face |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas. La comparación con GPT-2 small es solo orientativa por tamaño y propósito general de generación de texto.

## Limitaciones y advertencias

- Entrenado exclusivamente con cuentos infantiles sintéticos: su vocabulario y conocimiento del mundo están limitados a ese dominio.
- Puede perder la pista de los personajes, contradecirse o repetirse en las generaciones.
- No es un asistente: no sigue instrucciones ni responde preguntas de conocimiento general.
- Solo inglés; no hay soporte multilingüe.
- Riesgo elevado de alucinación fuera del dominio narrativo.
- No apto para uso en producción real más allá de la experimentación.
- Licencia CDLA-Sharing-1.0: conviene revisar sus condiciones antes de cualquier uso comercial o de redistribución.
- Existe una discrepancia entre los parámetros indicados en la model card (10,1M) y los contabilizados en safetensors (12.227.840); conviene verificarlo antes de integrarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Cat427/prismatic-glow
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
