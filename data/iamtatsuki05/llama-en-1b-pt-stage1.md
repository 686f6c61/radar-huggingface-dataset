# iamtatsuki05/Llama-EN-1B-PT-stage1

## Resumen

Llama-EN-1B-PT-stage1 es un modelo de lenguaje de 1.407.538.944 parámetros (aproximadamente 1,4B) entrenado desde inicialización aleatoria por el desarrollador iamtatsuki05, dentro de la colección de modelos MIREI. Se trata de un checkpoint de preentrenamiento en fase 1 (stage1), es decir, un backbone decoder-only sin ajuste fino posterior, pensado como base para tareas generativas en inglés. El modelo se entrena sobre el subconjunto educativo de FineWeb (HuggingFaceFW/fineweb-edu) y observa aproximadamente 18.000 millones de tokens durante el preentrenamiento.

La relevancia de esta ficha es acotada: no es un modelo listo para producción, sino una pieza de investigación comparativa. La serie MIREI entrena la misma receta sobre dos arquitecturas distintas (Llama decoder-only y ModernBERT encoder) para analizar cómo afecta la arquitectura a las representaciones y a las capacidades generativas. El paper asociado (arXiv 2611.41554) estudia qué hace fuertes a los embeddings de frases basados en decoders frente a encoders.

Arquitectura transformer tipo Llama con 1.407 millones de parámetros, dimensión de embedding de 1792, tokenizador SentencePiece con vocabulario de 102.400 tokens y codificación posicional RoPE. La longitud máxima de secuencia declarada es de 8.192 tokens, aunque el preentrenamiento se realizó con ventanas de 1.024 tokens. Licencia MIT y pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformer decoder-only) |
| Parametros totales | 1.407.538.944 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens (maximo declarado); preentrenado con ventanas de 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; compatible con cuantizacion estandar via transformers/GGUF, no documentada por el autor) |
| Idiomas soportados | ingles |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dimension de embedding | 1792 |
| Tokenizador | SentencePiece, vocabulario de 102.400 tokens |
| Codificacion posicional | RoPE |
| Tokens de preentrenamiento | ~18.000 millones |
| Dataset | HuggingFaceFW/fineweb-edu |
| Tamano del repositorio | 2,8 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con la arquitectura Llama estandar: atención multi-cabeza con RoPE para la codificación posicional, normalización y capas feed-forward convencionales, con una dimensión de embedding de 1792. El tokenizador es SentencePiece con un vocabulario de 102.400 entradas, más amplio de lo habitual en modelos de este tamaño, lo que puede afectar a la eficiencia de compresión de texto. La implementación de referencia usa FlashAttention 2 para la inferencia.

El entrenamiento parte de inicialización aleatoria (no es un modelo derivado de otro checkpoint) y consume aproximadamente 18.000 millones de tokens de FineWeb-Edu, un subconjunto filtrado por calidad educativa del corpus FineWeb. Las ventanas de entrenamiento son de 1.024 tokens, aunque la model card declara una longitud máxima de secuencia de 8.192 tokens, presumiblemente por extrapolación de RoPE no validada explícitamente. No se documenta en la información disponible el uso de RLHF, DPO ni ajuste por instrucciones: es un checkpoint puro de preentrenamiento en fase 1, sin etapa de alineación.

## Capacidades

- Generación de texto en inglés a partir de un prompt, en modo completion (no instruccional).
- Modelo base de preentrenamiento: no está ajustado para seguir instrucciones ni para formato conversacional.
- Capacidad de razonamiento y código: no evaluada ni documentada por el autor; al ser un modelo de 1,4B preentrenado con 18B tokens, se espera un rendimiento limitado en tareas complejas.
- Tool calling / function calling: no soportado de forma nativa (no hay ajuste para ello).
- Soporte de agentes y razonamiento multi-paso: no disponible en este checkpoint.
- Capacidades multilingües: únicamente inglés según la model card.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.
- Uso como backbone para experimentos de embeddings de frases (contexto del paper MIREI), no como modelo de chat.

## Casos de uso

- Investigación comparativa de arquitecturas: el modelo sirve como contraparte decoder-only del checkpoint ModernBERT-EN-1B-PT-stage1 de la misma serie, permitiendo comparar el efecto de la arquitectura sobre las representaciones con una receta de entrenamiento idéntica.
- Punto de partida para ajuste fino supervisado: al ser un checkpoint de fase 1 con licencia MIT, se puede continuar el entrenamiento con SFT o DPO para tareas específicas de generación en inglés, partiendo de un backbone ya preentrenado.
- Experimentos de embeddings de frases: el paper asociado analiza qué hace fuertes a los embeddings basados en decoders; este checkpoint permite reproducir esos análisis con un modelo de 1,4B y vocabulario amplio.
- Generación de texto exploratoria y completion: útil para estudiar el comportamiento de un modelo de 1,4B entrenado con solo 18B tokens, por ejemplo para analizar curvas de escalado o calidad de texto en dominios educativos.
- Reproducción de experimentos académicos: la receta y el dataset están documentados, lo que facilita replicar los resultados del paper MIREI en entornos con recursos limitados.
- Prototipado de bajo coste en un solo GPU: con 1,4B parámetros y pesos en bfloat16 (unos 2,8 GB), cabe en GPUs de consumo para pruebas de inferencia y ajuste fino ligero con cuantización o técnicas como LoRA.
- Base para destilación: por su tamaño contenido y licencia permisiva, puede emplearse como estudiante en pipelines de destilación desde modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni evaluaciones de perplejidad, y el paper asociado se centra en análisis de embeddings de frases, no en benchmarks generativos estándar.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 2,8 GB solo para los pesos, más overhead de activaciones y caché KV; en la práctica, unos 4-6 GB para secuencias cortas.
- VRAM estimada en cuantización de 8 bits: alrededor de 1,5 GB para pesos; en 4 bits, alrededor de 0,8-1 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bfloat16 (RTX 3060 Ti, RTX 4060, RTX 4090); A100 o H100 no son necesarias para este tamaño, aunque pueden usarse para ajuste fino completo.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas modernas con 8 GB o más; con cuantización, en GPUs de 4-6 GB.
- Opciones de despliegue: transformers con FlashAttention 2 (implementación de referencia), vLLM, TGI (el modelo está etiquetado como compatible con endpoints de text-generation-inference), llama.cpp u Ollama si se generan pesos GGUF (no publicados por el autor).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Llama-EN-1B-PT-stage1 | 1,41B | 8.192 (entrenado a 1.024) | MIT | Hugging Face | Checkpoint de preentrenamiento, solo inglés |
| ModernBERT-EN-1B-PT-stage1 (misma serie) | ~1B (no confirmado) | no disponible | MIT | Hugging Face | Misma receta, arquitectura encoder; objetivo comparativo del paper |
| TinyLlama-1.1B | 1,1B | 2.048 | Apache 2.0 | Hugging Face | Preentrenado con ~3T tokens y ajustado por instrucciones; mucho más entrenado |
| SmolLM-1.7B | 1,7B | 2.048 | Apache 2.0 | Hugging Face | Preentrenado con ~1T tokens; incluye versiones instruct |

La comparación con TinyLlama y SmolLM es la más relevante por tamaño: ambos han visto entre 55 y 160 veces más tokens que este checkpoint, por lo que la diferencia de calidad esperada en tareas generativas es sustancial. El valor de este modelo es comparativo dentro de la serie MIREI, no competitivo en rendimiento absoluto.

## Limitaciones y advertencias

- Es un checkpoint de preentrenamiento en fase 1: no sigue instrucciones, no mantiene formato conversacional y no está alineado con preferencias humanas.
- Riesgo alto de alucinación y de generar texto incoherente o repetitivo, especialmente en secuencias largas, dado el limitado presupuesto de entrenamiento (18B tokens para 1,4B parámetros).
- Ventana de entrenamiento efectiva de 1.024 tokens: aunque la model card declara 8.192 tokens máximos, el comportamiento más allá de 1.024 tokens no está validado y puede degradarse.
- Solo inglés: no hay capacidades multilingües documentadas.
- Sesgos: al entrenarse sobre FineWeb-Edu, puede heredar sesgos de la web filtrada por criterios educativos; no se documenta ningún proceso de mitigación.
- Licencia MIT: permite uso comercial y modificación sin restricciones adicionales, pero el autor no ofrece garantías sobre el rendimiento en producción.
- Vocabulario de 102.400 tokens: inusualmente grande para un modelo de 1,4B, lo que aumenta el tamaño de la capa de embeddings y puede reducir la eficiencia respecto a tokenizadores más compactos.
- No apto para producción sin ajuste fino y evaluación previa: carece de benchmarks publicados que respalden su calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iamtatsuki05/Llama-EN-1B-PT-stage1
- Colección MIREI: https://huggingface.co/collections/iamtatsuki05/mirei
- Repositorio GitHub: https://github.com/iamtatsuki05/MIREI
- Modelo hermano (ModernBERT): https://huggingface.co/iamtatsuki05/ModernBERT-EN-1B-PT-stage1
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Paper arXiv: https://arxiv.org/abs/2611.41554
- Licencia MIT: https://opensource.org/license/mit/
