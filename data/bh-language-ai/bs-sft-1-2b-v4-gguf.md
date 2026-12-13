# BH-Language-AI/bs-sft-1.2b-v4-GGUF

## Resumen

bs-sft-1.2b-v4-GGUF es la version cuantizada en formato GGUF del modelo bs-sft-1.2b-v4, un modelo de lenguaje de 1.234 millones de parametros entrenado desde cero por BH-Language-AI especificamente para el bosnio. El modelo original fue preentrenado con aproximadamente 20.000 millones de tokens y posteriormente afinado mediante SFT (supervised fine-tuning). Esta version GGUF esta pensada para su ejecucion en llama.cpp, Ollama y LM Studio, lo que permite desplegarlo en hardware de consumo.

La relevancia del modelo reside en su enfoque de nicho: en lugar de ser un modelo multilingue generico, esta optimizado para el bosnio, incluyendo tareas de normalizacion de acentos diacriticos, variantes ijekavicas, clasificacion y tool calling. El autor publica mediciones propias en un benchmark especifico, BosnianBench v3 (2.704 items), comparando el rendimiento del modelo en transformers frente a distintas cuantizaciones GGUF.

Se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales, y el repositorio ocupa 2,1 GB con dos archivos principales: Q4_K_M (745 MB) y Q8_0 (1,3 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (detalles de capas no disponibles; metadata GGUF: 18 cabezas, head_dim 128, rms_eps 1e-5, rope.freq_base 10000) |
| Parametros totales | 1.233.992.448 (~1,2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (segun metadata GGUF) |
| Tipos de cuantizacion | Q4_K_M, Q8_0, f16 |
| Idiomas soportados | bosnio (bs) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only entrenado desde cero (no es un fine-tune de un modelo existente) con aproximadamente 20.000 millones de tokens de preentrenamiento, seguido de una fase de SFT. La metadata GGUF confirma un tokenizer propio de vocabulario 65k (bs-65k), 18 cabezas de atencion, dimension de cabeza 128, epsilon de RMSNorm de 1e-5 y frecuencia base de RoPE de 10000. No se detalla en la informacion disponible si se emplearon tecnicas de RLHF o DPO, ni la composicion exacta del dataset de entrenamiento.

La publicacion incluye una verificacion tecnica de la conversion a GGUF: los tensores token_embd, attn_v, attn_output, ffn_down y output_norm son identicos al modelo original; attn_q y attn_k estan en el layout interleave de llama.cpp con diferencia maxima de 0,00000 respecto al original, y los IDs del tokenizer coinciden con el modelo HF. El autor documenta que las diferencias de prediccion entre GGUF y transformers (alrededor del 10 %) se deben al runtime (ggml frente a torch), no a la conversion, y por eso publica los resultados separados por runtime.

## Capacidades

- Generacion de texto en bosnio, con soporte de variantes ijekavicas.
- Tool calling / function calling (medido en BosnianBench con un 74 % en transformers y 59,67 % en Q4_K_M).
- Clasificacion de texto (79,8 % en transformers, 73,6 % en Q4_K_M).
- Normalizacion de diacriticos bosnios (alrededor del 70 % en todas las variantes).
- Comprension lectora y tareas de lectura (reading).
- Clasificacion tematica (topic_sib200, en torno al 76 %).
- Capacidad multilingue limitada: el modelo esta disenado exclusivamente para bosnio.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Normalizacion y correccion de texto bosnio: el modelo puede estandarizar diacriticos (c, c, s, z) y variantes ijekavicas en corpus y contenidos editoriales, tarea en la que rinde de forma consistente (alrededor del 70-88 % segun la metrica).
- Clasificacion de documentos en bosnio: con un rendimiento del 73-80 % en clasificacion, es adecuado para etiquetado automatico de tickets, noticias o formularios en pipelines de procesamiento por lotes.
- Tool calling en asistentes ligeros: soporta function calling con un 60-74 % de acierto, suficiente para prototipos de agentes de dominio acotado que operen en bosnio.
- Despliegue en hardware de consumo: el archivo Q4_K_M (745 MB) se ejecuta en 2-4 GB de RAM, lo que permite integrarlo en aplicaciones de escritorio o portatiles sin GPU dedicada.
- Procesamiento por lotes a gran escala: con Ollama y 8 slots paralelos en una L40S alcanza unos 18 items/s (2.704 items en 150 s), util para anotar corpus bosnios de forma masiva.
- Educacion y herramientas linguisticas: generacion de ejercicios, resumenes o respuestas de comprension lectora en bosnio para plataformas de aprendizaje.
- Filtrado y moderacion de contenido: clasificacion tematica (topic_sib200) para enrutar o filtrar textos en aplicaciones de moderacion.

## Benchmarks y rendimiento

Resultados publicados por el autor en BosnianBench v3 (2.704 items, greedy, 128 tokens). Se comparan por runtime:

| Runtime | Overall | tool_call | classification | ijekavica | reading | topic_sib200 | diacritics |
|---|---|---|---|---|---|---|---|
| transformers (modelo original) | 60,39 | 74,00 | 79,80 | 88,75 | 0,83 | 76,47 | 70,86 |
| GGUF f16 | 58,65 | 63,00 | 79,20 | 88,25 | 0,83 | 76,96 | 69,43 |
| GGUF Q8_0 | 58,58 | 62,33 | 78,60 | 88,75 | 0,83 | 76,47 | 69,71 |
| GGUF Q4_K_M | 57,10 | 59,67 | 73,60 | 88,50 | 0,50 | 76,47 | 69,14 |

Observaciones del autor: la cuantizacion Q4_K_M pierde 1,5 puntos frente a Q8_0; GGUF f16 y Q8_0 coinciden en el 96 % de las predicciones; la diferencia entre GGUF y transformers (alrededor del 10 % de predicciones distintas) se atribuye al runtime y afecta sobre todo a tareas de coincidencia estricta como tool_call.

## Requisitos de hardware

- VRAM/RAM estimada: Q4_K_M requiere 2-4 GB de RAM; Q8_0 requiere 3-6 GB de RAM; f16 requiere aproximadamente 2,5 GB solo para pesos mas overhead.
- GPU recomendadas: no se especifican requisitos minimos de GPU; el autor reporta mediciones en una NVIDIA L40S (46 GB) con Ollama y 8 slots paralelos.
- GPU de consumo: el modelo cabe holgadamente en cualquier GPU consumer con 4 GB o mas de VRAM, y en CPU pura con 4-6 GB de RAM.
- Opciones de despliegue: llama.cpp (llama-cli), Ollama (via Modelfile), LM Studio y cualquier runtime compatible con GGUF.
- Latencia y throughput: en L40S con Ollama (8 slots paralelos) alcanza unos 18 items/s; en CPU (14 nucleos, VPS compartido) el mismo lote tarda aproximadamente 1,5 horas. El rendimiento depende fuertemente de la maquina.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| bs-sft-1.2b-v4-GGUF | 1,2B | 1024 | bosnio | Apache 2.0 | GGUF |
| Modelos multilingues pequenos (p. ej. Qwen2.5-1.5B, Llama-3.2-1B) | 1-1,5B | 32k-128k | decenas de idiomas | Apache 2.0 / Llama | safetensors, GGUF |

No se dispone en la informacion proporcionada de resultados comparativos directos con otros modelos en BosnianBench, por lo que no es posible establecer una comparacion cuantitativa fiable. Frente a los modelos multilingues pequenos de tamano similar, la ventaja de este modelo es su especializacion en bosnio (tokenizer propio de 65k y entrenamiento desde cero en el idioma), mientras que su desventaja es una ventana de contexto mucho menor (1024 tokens) y la ausencia de capacidades multilingues.

## Limitaciones y advertencias

- Ventana de contexto muy corta (1024 tokens), insuficiente para documentos largos o conversaciones multi-turno extensas.
- Modelo monoidioma: no esta pensado para otros idiomas distintos del bosnio; su rendimiento fuera de ese idioma no esta documentado.
- Riesgo de alucinacion inherente a un modelo de 1,2B entrenado con 20B tokens; no se documentan evaluaciones de veracidad.
- El tool calling pierde aproximadamente 10 puntos al pasar de transformers a GGUF (74 % frente a 60-63 %), lo que limita su uso en produccion con cuantizacion.
- La cuantizacion Q4_K_M degrada la comprension lectora (0,50 frente a 0,83 en f16) y la clasificacion (73,6 frente a 79,8).
- No se documentan sesgos conocidos, pero al entrenarse desde cero con datos no detallados, los sesgos del corpus de entrenamiento son desconocidos.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero conviene verificar la procedencia de los datos de entrenamiento, que no se detalla.
- Los resultados de benchmark son mediciones propias del autor en un benchmark tambien propio (BosnianBench), por lo que no son directamente comparables con evaluaciones externas independientes.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/BH-Language-AI/bs-sft-1.2b-v4-GGUF
- Modelo original (safetensors): https://huggingface.co/BH-Language-AI/bs-sft-1.2b-v4
- Dataset del benchmark: https://huggingface.co/datasets/BH-Language-AI/bosnianbench-retrieval
- Predicciones Q4_K_M: https://huggingface.co/datasets/BH-Language-AI/bosnianbench-retrieval/blob/main/predictions/1p2b-gguf-q4km.jsonl
- Predicciones Q8_0: https://huggingface.co/datasets/BH-Language-AI/bosnianbench-retrieval/blob/main/predictions/1p2b-gguf-q8.jsonl
- Predicciones f16: https://huggingface.co/datasets/BH-Language-AI/bosnianbench-retrieval/blob/main/predictions/1p2b-gguf-f16.jsonl
- Predicciones transformers: https://huggingface.co/datasets/BH-Language-AI/bosnianbench-retrieval/blob/main/predictions/1p2b-hf128.jsonl
