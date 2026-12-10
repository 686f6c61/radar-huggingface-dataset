# BH-Language-AI/bs-sft-1.2b-v4

## Resumen

bs-sft-1.2b-v4 es un modelo de lenguaje de 1,2 mil millones de parámetros entrenado desde cero por BH-Language-AI para el bosnio (código de idioma `bs`). No es un modelo basado en la librería Transformers estándar: implementa una arquitectura propia (`Transformer` en `modeling_bs.py`) con un tokenizador ByteLevel BPE de 65.536 entradas (bs-65k), y se carga mediante `load_model.py` en lugar de `AutoModel`. El modelo parte de un preentrenamiento de 20.000 millones de tokens (305.175 pasos, 97,9 horas en 8 GPU L40S) y se afina con SFT sobre un mix v4 de 9,3 millones de tokens en una época.

El problema que aborda es la escasez de modelos nativos para bosnio: la mayoría de los LLM disponibles cubren el serbocroata de forma indirecta y con sesgo hacia el serbio. Este modelo busca ofrecer una base ligera y entrenada específicamente para el idioma, con licencia Apache 2.0, pensada para despliegues con recursos limitados.

Su relevancia es doble: por un lado, es un ejercicio de entrenamiento from-scratch reproducible con métricas publicadas en un benchmark propio (BosnianBench v3, 2.704 ítems); por otro, sus resultados son modestos y con limitaciones documentadas por el propio autor, por lo que debe evaluarse con cautela antes de usarlo en producción. El modelo reporta un overall de 50,52 en dicho benchmark, frente a 3,89 del modelo base sin SFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer propio (custom, `modeling_bs.py`), no compatible con `AutoModel` |
| Parametros totales | 1.384.987.392 (1,2B; 1,234B sin contar embedding, 1,083B sin embedding) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens (seq 1024) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | bosnio (`bs`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso de 17 capas con dimensión de modelo 2.304, 18 cabezas de atención y feed-forward de 6.144, con embeddings atados (tied embeddings) y longitud de secuencia de 1.024. El tokenizador es un ByteLevel BPE propio de 65.536 tokens (bs-65k). El preentrenamiento consumió 20.000 millones de tokens en 305.175 pasos, con un `val_bpb` final de 0,9323, ejecutado durante 97,9 horas en 8 GPU L40S.

El ajuste SFT se realizó sobre un mix v4 de 9,3 millones de tokens durante 141 pasos (una época) con learning rate 1,5e-5, alcanzando un `val_bpb` de 0,7899. El autor documenta que el corpus de preentrenamiento es un 93 % ekavica (variante serbia), con una ratio medida de ijekavica/ekavica de 0,14 sobre 20.000 párrafos, lo que explica que el modelo rinda mejor en serbio que en bosnio estándar. No se mencionan innovaciones como decodificación especulativa, atención lineal o RLHF/DPO.

## Capacidades

- Generación de texto en bosnio/serbocroata, con calidad limitada por el sesgo ekavico del corpus.
- Clasificación de texto: 79,4 en el benchmark propio.
- Tool calling / function calling: 81,7 en el benchmark, aunque el autor advierte que el resultado se debe a la abundancia de ejemplos de ese formato en el mix SFT y no generaliza necesariamente.
- Tareas de topic (topic_sib200): 77,0.
- Diacríticos: 48,0 (manejo parcial de signos diacríticos).
- Comprensión lectora (`reading`): 0,8, prácticamente nula.
- No se documenta soporte de agentes multi-paso, visión, audio ni modo thinking.

## Casos de uso

- Clasificación de textos cortos en bosnio/serbocroata: el modelo obtiene 79,4 en clasificación y puede usarse para etiquetado de documentos, detección de tema o filtrado, con la cautela de que el benchmark es propio.
- Extracción de funciones y argumentos en pipelines de tool calling: con 81,7 en `tool_call`, es adecuado para prototipos de asistentes que invocan APIs, siempre que se valide fuera del mix SFT.
- Etiquetado temático (topic classification): 77,0 en topic_sib200 permite usarlo como clasificador de tópicos en corpus periodísticos o de redes.
- Generación de texto asistida en entornos con pocos recursos: al ser un modelo de 1,2B con licencia Apache 2.0, cabe en GPU de consumo y sirve para borradores o autocompletado en aplicaciones de escritorio.
- Investigación en entrenamiento from-scratch: su código de carga (`load_model.py`) y sus métricas reproducibles lo hacen útil como referencia para estudiar el impacto del SFT en modelos pequeños.
- Normalización de diacríticos: con 48,0 en el subtest correspondiente, puede apoyar tareas de restauración parcial de signos, aunque requiere revisión humana.

## Benchmarks y rendimiento

Resultados publicados por el autor en BosnianBench v3 (2.704 ítems, greedy, `max_new=128`):

| Modelo | Overall | tool_call | classification | ijekavica | reading | topic_sib200 | diacritics |
|---|---|---|---|---|---|---|---|
| bs-sft-375m-v4 | 48,32 | 53,7 | 89,6 | 74,8 | 0,4 | 77,0 | 34,1 |
| bs-sft-1.2b-v4 (1 época) | 50,52 | 81,7 | 79,4 | 56,5 | 0,8 | 77,0 | 48,0 |
| bs-sft-1.2b-v4-4ep (4 épocas, solo predicciones) | 48,56 | 81,7 | 75,4 | 55,8 | 3,5 | 83,8 | 39,4 |
| bs-base-1.2b-t20b (sin SFT) | 3,89 | 0,0 | 14,0 | 8,0 | 0,2 | 0,0 | 0,3 |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16/bf16, aproximadamente 2,8 GB de pesos más overhead; en cuantización de 8 bits o 4 bits, por debajo de 2 GB (no se documentan cuantizaciones oficiales).
- GPU recomendadas: el autor entrenó en 8×L40S; para inferencia basta una GPU consumer con 4-8 GB de VRAM.
- Cabe en GPU de consumo: sí, en tarjetas tipo RTX 3060, RTX 4060, RTX 4090 o superiores.
- Opciones de despliegue: no se documenta soporte para vLLM, llama.cpp, Ollama o TGI; la carga oficial es mediante `load_model.py` con PyTorch.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Overall (bench propio) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bs-sft-1.2b-v4 | 1,2B | 1.024 | 50,52 | Apache 2.0 | Hugging Face |
| bs-sft-375m-v4 | 375M | no disponible | 48,32 | no disponible | Hugging Face |
| bs-base-1.2b-t20b | 1,2B | 1.024 | 3,89 | no disponible | Hugging Face |

No se dispone de comparación con modelos de otros autores en la información proporcionada; el autor advierte que BosnianBench no es un benchmark limpio para modelos externos porque usa su tokenizador y su mix SFT.

## Limitaciones y advertencias

- El corpus de preentrenamiento es un 93 % ekavica; el modelo habla mejor serbio que bosnio y el subtest de ijekavica es el más débil (56,5).
- El modelo base sin SFT no sigue instrucciones (3,89 overall) y queda por debajo del azar en clasificación.
- El buen resultado en `tool_call` (81,7) puede deberse a la sobrerrepresentación de ese formato en el mix SFT y no generalizar a otros esquemas.
- Comprensión lectora prácticamente nula (0,8), probablemente por limitación de tamaño.
- No es un modelo Transformers estándar: no funciona con `AutoModel` ni con herramientas que asuman esa interfaz, lo que complica su integración en ecosistemas como vLLM o TGI.
- Ventana de contexto corta (1.024 tokens), insuficiente para documentos largos o conversaciones multi-turno extensas.
- Riesgo de alucinación no cuantificado, pero esperable en un modelo de 1,2B entrenado con 20B tokens.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías de calidad y recomienda leer las limitaciones antes de usar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/bs-sft-1.2b-v4
- Dataset del benchmark: https://huggingface.co/datasets/BH-Language-AI/bosnianbench-retrieval
- Predicciones por ítem: https://huggingface.co/datasets/BH-Language-AI/bosnianbench-retrieval/blob/main/predictions/1p2b-short.jsonl
