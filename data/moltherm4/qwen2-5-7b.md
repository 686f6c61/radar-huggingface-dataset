# moltherm4/Qwen2.5-7B

## Resumen

Qwen2.5-7B es un modelo de lenguaje causal de tipo transformer, en su variante base (solo preentrenamiento), desarrollado por el equipo Qwen (Alibaba). Esta ficha corresponde a la réplica publicada por el usuario `moltherm4` en Hugging Face bajo el identificador `moltherm4/Qwen2.5-7B`, que reproduce los pesos del modelo base oficial de 7.610 millones de parámetros.

El modelo emplea una arquitectura transformer con RoPE, SwiGLU, RMSNorm y sesgo QKV en la atención, con 28 capas y atención con query grouping (GQA) de 28 cabezas de consulta y 4 de clave/valor. Su ventana de contexto alcanza los 131.072 tokens y está pensado como base para aplicar post-entrenamiento (SFT, RLHF o preentrenamiento continuado) en lugar de para uso conversacional directo.

Es relevante porque la serie Qwen2.5 introduce mejoras notables en conocimiento, código, matemáticas, seguimiento de instrucciones y generación de textos largos respecto a Qwen2, y se distribuye con licencia Apache 2.0, lo que facilita su uso comercial y su adaptación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con RoPE, SwiGLU, RMSNorm y sesgo QKV en la atención |
| Parametros totales | 7.615.616.512 (7,61B); 6,53B sin embeddings |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens (generación de hasta 8K tokens) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | La model card declara soporte multilingue en más de 29 idiomas; los metadatos del Hub solo listan `en` |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería `transformers`) |
| Capas | 28 |
| Cabezas de atención | 28 para Q y 4 para KV (GQA) |
| Tamano del repositorio | 15,2 GB |

## Arquitectura y entrenamiento

Se trata de un modelo de lenguaje causal denso basado en transformer, con 28 capas, normalización RMSNorm, activación SwiGLU, codificación posicional rotatoria (RoPE) y sesgo en las proyecciones Q, K y V de la atención. La atención utiliza query grouping (GQA) con 28 cabezas de consulta y 4 de clave/valor, lo que reduce el coste de memoria de la caché KV durante la inferencia. El modelo tiene 7,61B de parámetros totales, de los cuales 6,53B son no-embedding.

Según la model card, esta variante corresponde únicamente a la etapa de preentrenamiento (base model). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que el modelo base no incluye post-entrenamiento. La model card recomienda explícitamente no usar modelos base para conversación y aplicar SFT, RLHF o preentrenamiento continuado antes de un uso conversacional.

## Capacidades

- Generación de texto autoregresiva en modo base (continuación de secuencia).
- Mejoras declaradas por el equipo Qwen en conocimiento, código y matemáticas respecto a Qwen2.
- Seguimiento de instrucciones mejorado y generación de textos largos de más de 8K tokens.
- Comprensión y generación de datos estructurados (tablas, JSON).
- Ventana de contexto de hasta 131.072 tokens.
- Soporte multilingüe declarado en más de 29 idiomas (chino, inglés, francés, español, portugués, alemán, italiano, ruso, japonés, coreano, vietnamita, tailandés, árabe, entre otros).
- Soporte de tool calling / function calling: no disponible en la información proporcionada para esta variante base.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada; al ser un modelo base, no está optimizado para ello.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Preentrenamiento continuado en dominio específico: al ser un modelo base con licencia Apache 2.0 y 7,61B de parámetros, es adecuado como punto de partida para ajuste con datos propios (legal, médico, financiero) antes de desplegarlo en producción.
- Generación de código asistida tras SFT: la serie Qwen2.5 declara mejoras en código y matemáticas; el modelo base puede afinarse con datasets de código para autocompletado o generación de funciones en IDE.
- Procesamiento de documentos largos: la ventana de 131.072 tokens permite tareas de resumen, extracción de entidades o preguntas y respuestas sobre contratos, informes o libros completos una vez ajustado.
- Generación de datos estructurados: su capacidad declarada para JSON y tablas lo hace útil, tras ajuste, en pipelines de extracción de información y normalización de registros.
- Investigación en técnicas de post-entrenamiento: el modelo base es un banco de pruebas de tamaño medio (7,61B) para experimentar con SFT, DPO o RLHF sin requerir grandes clústeres.
- Destilación y generación de datos sintéticos: puede usarse para producir corpus etiquetados o respuestas de referencia que alimenten modelos más pequeños.
- Traducción y tareas multilingües tras ajuste: el soporte declarado de más de 29 idiomas permite construir sistemas de traducción o atención multilingüe con un único modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al blog oficial de Qwen2.5 y a la documentación para ver los resultados detallados de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: alrededor de 15-16 GB solo para pesos, más la caché KV; con contexto de 131K tokens la caché KV puede añadir varios GB adicionales.
- VRAM estimada en cuantización de 8 bits: aproximadamente 8-9 GB; en 4 bits, aproximadamente 4-5 GB (estimaciones orientativas, no publicadas en la información disponible).
- GPU recomendadas para FP16: A100 40/80 GB, H100, L40S o A6000; para cuantización 4/8 bits, RTX 4090 (24 GB) o RTX 3090 (24 GB) son suficientes.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con cuantización de 8 o 4 bits; en FP16 completo requiere al menos 24 GB y aún así el contexto largo puede exceder la memoria.
- Opciones de despliegue: `transformers` (versión >= 4.37.0, requerida para evitar el error `KeyError: 'qwen2'`), text-generation-inference (TGI), vLLM, llama.cpp y Ollama (para formatos GGUF, no incluidos en este repositorio).
- Latencia y throughput estimados: no disponibles en la información proporcionada; la model card enlaza a la tabla de speed benchmark de la documentación de Qwen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen2.5-7B (este) | 7,61B | 131.072 | Apache 2.0 | Base, sin post-entrenamiento |
| Qwen2.5-7B-Instruct | 7,61B | 131.072 | Apache 2.0 | Variante ajustada para conversación |
| Llama 3.1 8B | 8B | 128.000 | Llama 3.1 Community License | Requiere cumplir política de uso aceptable |
| Mistral 7B v0.3 | 7,3B | 32.768 | Apache 2.0 | Contexto menor |

La comparativa se basa en datos públicos de cada familia; no se dispone de resultados de benchmarks del modelo concreto de esta ficha para comparar rendimiento numérico.

## Limitaciones y advertencias

- Es un modelo base: la model card desaconseja explícitamente su uso directo en conversación; sin SFT o RLHF puede producir continuaciones incoherentes o repetitivas ante prompts de chat.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado tasas de alucinación para esta variante.
- Sesgos conocidos: no se detallan en la información proporcionada; los modelos preentrenados en corpus web suelen arrastrar sesgos de género, idioma y cultura.
- Idiomas: aunque la model card declara más de 29 idiomas, los metadatos del Hub solo listan `en`; conviene validar el rendimiento en español antes de producción.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero debe conservarse el aviso de licencia.
- El repositorio es una réplica de un tercero (`moltherm4`) con 0 descargas y 0 likes; para producción se recomienda verificar la integridad de los pesos frente al repositorio oficial `Qwen/Qwen2.5-7B`.
- Requiere `transformers >= 4.37.0`; versiones anteriores fallan con `KeyError: 'qwen2'`.
- El contexto de 131K tokens implica un coste de memoria de caché KV considerable; en GPU de consumo puede ser necesario reducir el contexto efectivo o usar cuantización.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/moltherm4/Qwen2.5-7B
- Repositorio oficial: https://huggingface.co/Qwen/Qwen2.5-7B
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- GitHub de Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Documentación de Qwen: https://qwen.readthedocs.io/en/latest/
- Speed benchmark: https://qwen.readthedocs.io/en/latest/benchmark/speed_benchmark.html
- Paper Qwen2 (arXiv:2407.10671): https://arxiv.org/abs/2407.10671
- Licencia: https://huggingface.co/Qwen/Qwen2.5-7B/blob/main/LICENSE
