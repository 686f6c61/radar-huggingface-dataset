# Kuantum-ai1/Spark1-14M

## Resumen

Spark1-14M es un modelo de lenguaje de tipo base, entrenado desde cero por el autor independiente Kuantum-ai1, con aproximadamente 13,9 millones de parámetros. Sigue una arquitectura transformer de estilo Llama (7 capas, dimensión oculta 320, 5 cabezas de atención, FFN SwiGLU de 864 unidades, RoPE y embeddings atados) y está diseñado exclusivamente para inglés, con una ventana de contexto de 1024 tokens. Su vocabulario es un BPE de 16k tokens. El modelo se distribuye con licencia Apache 2.0 y pesos en safetensors y GGUF.

La relevancia de este modelo no reside en su rendimiento, sino en su carácter didáctico y de referencia: es un ejemplo reproducible de entrenamiento de un LLM desde cero con un presupuesto muy reducido (420 millones de tokens sobre 2 GPU T4 en fp16). Sirve como banco de pruebas para pipelines de tokenización, entrenamiento, cuantización y despliegue a pequeña escala, y como punto de partida para experimentos de investigación sobre modelos minúsculos.

El autor advierte explícitamente en la model card de que se trata de un modelo base diminuto, sin ajuste por instrucciones, y que sus puntuaciones en benchmarks están cerca del nivel de azar. Por tanto, debe evaluarse como artefacto educativo y no como herramienta de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer estilo Llama (decoder-only), 7 capas, hidden 320, 5 cabezas, FFN SwiGLU 864, RoPE, embeddings atados |
| Parametros totales | 13.920.960 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | f16, Q8_0, Q4_K_M, Q4_0 (GGUF); pesos originales en safetensors |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso con 7 capas, dimensión oculta de 320, 5 cabezas de atención y una FFN SwiGLU de 864 unidades. Usa RoPE para la codificación posicional y embeddings atados entre la entrada y la salida, con un vocabulario BPE de 16k tokens. No emplea mezcla de expertos ni mecanismos de atención lineal; es una implementación convencional y minimalista de la familia Llama.

El entrenamiento se realizó desde cero sobre 420 millones de tokens, con una composición del 70 % de FineWeb-Edu y 30 % de Cosmopedia v2, en 2 GPU T4 en precisión fp16. La model card no menciona fases de RLHF, DPO ni ajuste por instrucciones, ni innovaciones técnicas adicionales como decodificación especulativa. El resultado es un modelo base puro, sin alineamiento.

## Capacidades

- Generación de texto en inglés a nivel de modelo base; no está ajustado para seguir instrucciones.
- Razonamiento y conocimiento factual muy limitados, coherentes con su tamaño y presupuesto de entrenamiento.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe nula más allá del inglés, según la model card.
- No dispone de modo de razonamiento (thinking), visión ni audio.
- Útil principalmente como modelo de referencia para experimentación y pruebas de infraestructura.

## Casos de uso

- Docencia y formación: sirve para ilustrar el ciclo completo de entrenamiento de un LLM desde cero (tokenización, entrenamiento, evaluación y cuantización) con un coste de cómputo mínimo.
- Pruebas de pipelines de despliegue: permite validar integraciones con transformers, llama.cpp, Ollama o TGI sin consumir recursos significativos.
- Validación de cuantizaciones: al incluir GGUF en f16, Q8_0, Q4_K_M y Q4_0, se puede comparar la degradación de calidad entre formatos en un modelo pequeño.
- Experimentos de investigación sobre modelos minúsculos: análisis de curvas de aprendizaje, efectos del vocabulario o de la composición del dataset en modelos de menos de 20M de parámetros.
- Generación de texto de relleno o sintético para pruebas de software: útil para poblar entornos de desarrollo con texto en inglés sin depender de APIs externas.
- Benchmarking de hardware: mide latencia y throughput de infraestructuras de inferencia con un modelo de huella mínima (repo de 0,1 GB).
- Reproducibilidad: sirve como referencia para comparar recetas de entrenamiento alternativas con el mismo presupuesto de tokens.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluación 0-shot):

| Benchmark | Puntuacion |
|---|---|
| HellaSwag (acc_norm) | 0.2633 |
| ARC-Easy (acc_norm) | 0.2786 |
| MMLU (acc) | 0.2295 |

El propio autor indica que estas puntuaciones están cerca del nivel de azar y que el modelo no está ajustado por instrucciones. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp16 (unos 28 MB de pesos) y aún menor en cuantizaciones GGUF Q4.
- GPU recomendadas: cualquier GPU consumer moderna; el modelo cabe holgadamente en tarjetas con 4 GB o menos, e incluso puede ejecutarse en CPU.
- Cabe en cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090, etc.) y en hardware de gama baja.
- Opciones de despliegue: transformers, llama.cpp, Ollama (a través de GGUF), text-generation-inference y endpoints compatibles.
- Latencia y throughput: no se han publicado mediciones en la información disponible; por el tamaño del modelo, se espera una latencia muy baja en GPU y aceptable en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| Spark1-14M | 13,9M | 1024 | Apache 2.0 | Ingles | Base, sin ajuste por instrucciones; benchmarks cerca del azar |
| SmolLM-135M | 135M | 2048 | Apache 2.0 | Ingles | Mayor tamaño y rendimiento; entrenado con SmolLM-Corpus |
| TinyLlama-1.1B | 1,1B | 2048 | Apache 2.0 | Ingles | Mucho mayor escala; requiere más recursos |
| GPT-2 small | 124M | 1024 | MIT | Ingles | Referencia histórica de modelos pequeños |

La comparación se ofrece a título orientativo: no se dispone de evaluaciones cruzadas publicadas entre Spark1-14M y estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no sigue órdenes de forma fiable y no debe usarse como asistente conversacional.
- Rendimiento cercano al azar en los benchmarks publicados (HellaSwag 0.2633, ARC-Easy 0.2786, MMLU 0.2295).
- Alto riesgo de alucinación y de generar texto incoherente o repetitivo.
- Contexto limitado a 1024 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Solo soporta inglés; no hay capacidades multilingües documentadas.
- Entrenado con FineWeb-Edu y Cosmopedia v2: puede heredar sesgos presentes en esos corpus web y sintéticos.
- Licencia Apache 2.0 permite uso comercial, pero el rendimiento del modelo hace inviable su uso en producción real.
- No se documentan medidas de seguridad, filtrado de contenido ni evaluaciones de sesgo.

## Enlaces

- Hugging Face: https://huggingface.co/Kuantum-ai1/Spark1-14M
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset SmolLM-Corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
