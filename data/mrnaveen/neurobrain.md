# MrNaveen/NeuroBrain

## Resumen

NeuroBrain V2 (HybridBrainLLMV2) es un modelo de lenguaje de 74,41 millones de parametros disenado y entrenado desde cero en PyTorch por el autor de Hugging Face MrNaveen. Se trata de una arquitectura hibrida propia que combina atencion local de ventana deslizante de 128 tokens con un modulo de memoria asociativa de pesos rapidos hebbianos de bajo rango, con el objetivo de mantener un coste computacional lineal O(N) y una cache KV constante O(1) frente a la complejidad cuadratica de un transformer estandar.

El modelo se ha entrenado en tres fases: preentrenamiento fundacional con 1.000 millones de tokens, una fase de enfriamiento con 300 millones de tokens de datos sinteticos y educativos, y un ajuste supervisado (SFT) sobre 67.631 pares de instrucciones en ingles. La ventana de contexto es de 1.024 tokens en preentrenamiento y 512 tokens en SFT, con un vocabulario de 16.384 tokens mediante un tokenizador SentencePiece BPE propio.

Su relevancia radica en ser un experimento reproducible de arquitectura alternativa a la atencion cuadratica, orientado a inferencia en CPU y dispositivos de borde, y publicado bajo licencia Apache 2.0. No obstante, el repositorio tiene cero descargas y cero likes en el momento de la consulta, y el modelo esta pensado para tareas cortas de generacion y resumen, no para conocimiento enciclopedico ni razonamiento matematico multi-paso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida propia: atencion local de ventana deslizante (128 tokens, RoPE) + memoria de pesos rapidos hebbianos de bajo rango + SwiGLU + RMSNorm |
| Parametros totales | 74,41 millones (embeddings de entrada y salida compartidos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens en preentrenamiento; 512 tokens en SFT |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoints PyTorch (.pt): latest_sft_v2.pt, latest_v2_stage2.pt, latest_v2.pt, latest_sft_clean.pt |

Detalles adicionales de arquitectura:

| Componente | Especificacion |
|---|---|
| Dimension oculta (embed_dim) | 640 |
| Capas | 12 bloques hibridos (res_scale = 1 / sqrt(2 * num_layers)) |
| Mezclador de sintaxis local | Atencion causal de ventana deslizante, num_heads=10, head_dim=64, window_size=128, RoPE |
| Memoria asociativa de largo alcance | Pesos rapidos hebbianos de bajo rango por chunks, rank=192, decay=0,98, alpha=0,1, chunk_size=128, con gating sigmoide aprendido |
| Red feed-forward | SwiGLU (mlp_ratio=2,8, hidden_dim=1792) + RMSNorm |
| Vocabulario | 16.384 tokens (SentencePiece BPE propio) |
| Precisicion de entrenamiento | bfloat16 |

## Arquitectura y entrenamiento

La arquitectura HybridBrainLLMV2 sustituye la atencion global cuadratica por dos mecanismos complementarios: una atencion causal de ventana deslizante de 128 tokens con RoPE para capturar sintaxis de corto alcance, y un modulo de memoria de pesos rapidos hebbianos por chunks (rank 192, decaimiento 0,98, alpha 0,1) que aporta contexto asociativo de largo alcance con memoria KV constante. El bloque se completa con SwiGLU (hidden_dim 1792) y RMSNorm, y los embeddings de entrada y salida estan atados. El resultado declarado es un coste O(N) en computo y O(1) en cache KV.

El entrenamiento parte de inicializacion aleatoria (perdida de entropia cruzada inicial cercana a 9,86) y se divide en tres etapas. La etapa 1 (preentrenamiento fundacional, 1.000 millones de tokens) usa un corpus mixto de FineWeb-Edu, SimpleStories, Wikipedia y PG-19, y baja la perdida de validacion de 9,86 a 3,0167. La etapa 2 (enfriamiento de gramatica y coherencia, 300 millones de tokens) mezcla 50 % Cosmopedia-v2, 30 % FineWeb-Edu y 20 % SimpleStories, y mejora la perdida de validacion a 2,6479 y la de test a 2,6284. La etapa 3 es un SFT sobre 67.631 pares libres de `<unk>` extraidos de yahma/alpaca-cleaned, databricks/databricks-dolly-15k, HuggingFaceH4/no_robots y mrdbourke/queensland-ai-meetup-sft-v2, con enmascaramiento de tokens de prompt (-100), alcanzando una perdida de validacion de 2,2643.

## Capacidades

- Generacion de texto en ingles con estilo instructivo y conversacional tras el SFT.
- Finalizacion de texto y continuacion de contexto en los checkpoints base (etapas 1 y 2).
- Respuestas cortas a preguntas factuales sencillas y explicaciones breves (la model card muestra ejemplos sobre fotosintesis o el rol de un ingeniero de software).
- Redaccion creativa breve, como cuentos infantiles.
- Resumenes y parafraseo de pasajes cortos dentro de la ventana de 512-1.024 tokens.
- Seguimiento basico de formato de turnos mediante cabeceras `<|system|>`, `<|user|>` y `<|assistant|>`, con parada en el token EOS de SentencePiece (eos_id = 2).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento explicito.

## Casos de uso

- Generacion de texto en dispositivos de borde: con 74,41 millones de parametros y coste O(N) con cache KV constante, el modelo es adecuado para completar texto o generar respuestas cortas en CPU o hardware embebido donde no cabe un transformer de mayor tamano.
- Asistentes conversacionales de dominio acotado: el checkpoint SFT puede gestionar intercambios breves de pregunta-respuesta en ingles dentro de su ventana de 512 tokens, por ejemplo en demos educativas o prototipos de chat.
- Redaccion creativa breve: la model card muestra ejemplos de cuentos infantiles; encaja en generacion de parrafos narrativos de menos de 120 tokens con los parametros de decodificacion recomendados.
- Resumen y reescritura de textos cortos: util para condensar notas, parrafos o descripciones tecnicas que quepan en 512-1.024 tokens, con la ventaja de ejecutarse en hardware modesto.
- Investigacion sobre arquitecturas lineales: el modelo sirve como banco de pruebas reproducible para estudiar atencion de ventana deslizante combinada con memoria hebbiana frente a transformers cuadraticos, dado que el autor publica checkpoints de cada etapa.
- Educacion y docencia: por su escala y su licencia Apache 2.0, es un candidato practico para explicar el ciclo completo de preentrenamiento, cooldown y SFT en un modelo entrenado desde cero.
- Prototipado rapido de pipelines de generacion: al cargarse como checkpoint PyTorch con un tokenizador SentencePiece propio, permite validar prompts, parametros de muestreo y formatos de turno antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Los unicos datos publicados son las perdidas y perplejidades del propio autor sobre sus conjuntos de validacion y test, sin comparacion con modelos externos:

| Checkpoint | Arquitectura | Tokens / muestras | Val loss | Test loss | Perplejidad |
|---|---|---|---|---|---|
| V1 Stage 1 (latest.pt) | MLP sin atencion + Hebbian (74,39M) | 1,0B tokens | 4,7620 | No disponible | 116,98 |
| V1 Stage 2 (latest_stage2.pt) | MLP sin atencion + Hebbian (74,39M) | 1,3B tokens | 4,5200 | 4,5012 | 90,13 |
| V2 Stage 1 (latest_v2.pt) | Atencion deslizante O(N) + Hebbian (74,41M) | 1,0B tokens | 3,0167 | 3,0966 | 20,42 |
| V2 Stage 2 (latest_v2_stage2.pt) | Atencion deslizante O(N) + Hebbian (74,41M) | 1,3B tokens | 2,6479 | 2,6284 | 13,85 |
| V2 SFT (latest_sft_v2.pt) | Atencion deslizante O(N) + Hebbian (74,41M) | 67,6K pares | 2,2643 | No disponible | 9,62 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 74,41 millones de parametros, en precision completa (fp32) los pesos ocupan aproximadamente 0,30 GB, y en bfloat16 unos 0,15 GB, a lo que habria que sumar la cache y los estados del modulo de memoria; las cifras exactas no estan publicadas.
- GPU recomendadas: no disponibles. El autor indica que el modelo esta disenado para inferencia rapida en CPU y dispositivos de borde, no para aceleradores de datacenter.
- Cabe en GPU de consumo: si, por el tamano de pesos, cabe en cualquier GPU de consumo actual (por ejemplo, RTX 3060, RTX 4090), aunque no se han publicado mediciones especificas por modelo.
- Opciones de despliegue: los checkpoints se distribuyen en formato PyTorch (.pt) con tokenizador SentencePiece propio, por lo que el despliegue natural es cargarlos directamente con PyTorch. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, y no hay versiones GGUF publicadas.
- Latencia y throughput estimados: no disponibles. La unica indicacion cualitativa es la complejidad O(N) y la cache KV constante O(1) declaradas por el autor.

## Comparativa con modelos similares

No se han publicado comparativas con modelos externos en la informacion disponible. A modo de referencia estructural, se puede contrastar con alternativas de escala similar, aunque no hay datos de rendimiento comparables publicados:

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NeuroBrain V2 (HybridBrainLLMV2) | 74,41M | 1.024 (preentrenamiento) / 512 (SFT) | Hibrida: atencion deslizante + memoria hebbiana | Apache 2.0 | Checkpoints .pt en Hugging Face |
| GPT-2 small | 124M | 1.024 | Transformer causal estandar | MIT | Ampliamente disponible (safetensors, GGUF) |
| SmolLM-135M | 135M | 2.048 | Transformer causal | Apache 2.0 | Ampliamente disponible (safetensors, GGUF, ONNX) |
| Qwen2.5-0.5B | 494M | 32.768 | Transformer causal | Apache 2.0 | Ampliamente disponible (safetensors, GGUF) |

Los datos de los modelos de referencia se incluyen solo como contexto de categoria; no hay resultados de benchmarks del modelo evaluado que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Escala reducida (74,41 millones de parametros): el propio autor advierte que el modelo esta pensado para explicaciones cortas, resumenes y escritura creativa, no para trivia enciclopedica, fechas exactas ni matematicas multi-paso.
- Riesgo de alucinacion: en un modelo de este tamano entrenado con 1,3B tokens, las respuestas factuales pueden ser incorrectas o inventadas; no debe usarse como fuente de verdad sin verificacion.
- Contexto limitado: 1.024 tokens en preentrenamiento y 512 en SFT restringen el uso a pasajes cortos; no es apto para documentos largos.
- Idioma: la model card declara solo ingles; no hay evidencia de capacidades multilingues.
- Formato de pesos propietario en la practica: los checkpoints son .pt con un tokenizador SentencePiece propio, sin conversiones publicadas a GGUF, safetensors ni integraciones en frameworks de servido estandar, lo que anade trabajo de integracion en produccion.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las licencias de los datasets de entrenamiento (FineWeb-Edu, Cosmopedia-v2, Alpaca, Dolly, No Robots, entre otros) si se distribuye el modelo en un producto.
- Madurez del proyecto: el repositorio registra cero descargas y cero likes, sin pipeline declarado ni resultados de benchmarks externos; no hay evidencia de uso en produccion ni de mantenimiento continuado.
- Parametros de decodificacion recomendados por el autor (max_new_tokens 120, temperature 0,50, top_k 15, top_p 0,90, repetition_penalty 1,15, no_repeat_ngram_size 3): desviarse de ellos puede degradar la calidad de las respuestas, segun la model card.

## Enlaces

- Hugging Face: https://huggingface.co/MrNaveen/NeuroBrain
- Dataset de evaluacion citado: https://huggingface.co/datasets/MrNaveen/HybridBrain
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset SimpleStories: https://huggingface.co/datasets/SimpleStories/SimpleStories
- Dataset Cosmopedia-v2: https://huggingface.co/datasets/HuggingFaceTB/cosmopedia-v2
- Dataset Alpaca cleaned: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Dataset Dolly 15K: https://huggingface.co/datasets/databricks/databricks-dolly-15k
- Dataset No Robots: https://huggingface.co/datasets/HuggingFaceH4/no_robots
- Dataset Queensland AI Meetup SFT v2: https://huggingface.co/datasets/mrdbourke/queensland-ai-meetup-sft-v2
