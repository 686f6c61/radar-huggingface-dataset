# DeepNarra/Paham-Experimental

## Resumen

DeepNarra/Paham-Experimental es un modelo de lenguaje causal experimental de la familia Paham, publicado por DeepNarra en su etapa Stage-4 (`paham_stage4_open`, `global_step=268048`). Se trata de un modelo de arquitectura híbrida con mezcla de expertos (H-MoE) que combina 4 capas base con 2 bloques abiertos adicionales, sumando 6 capas en total, y que emplea un esquema de 23 macro-motores por 4 micro-expertos (92 sub-expertos) más un experto fundacional compartido, activando un solo experto por token.

El modelo tiene 1.008.730.574 parámetros únicos en FP32, pero solo 74.444.364 parámetros activos por token en texto, lo que lo sitúa en la categoría de modelos dispersos de baja activación. Su ventana de contexto es de 2.048 tokens, con un vocabulario BPE de 40.960 entradas y embeddings atados entre entrada y cabeza de salida. Está entrenado sobre HuggingFaceH4/ultrachat_200k y se distribuye bajo licencia Apache 2.0 en formato safetensors, con soporte nativo en `transformers` mediante `trust_remote_code=True`.

Su relevancia actual reside en que documenta una arquitectura MoE poco convencional (macro-motores con micro-expertos y experto compartido persistente) y en que advierte explícitamente sobre artefactos GGUF obsoletos, lo que lo convierte en un caso útil para evaluar modelos experimentales con requisitos de carga específicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PahamStage4OpenModel (`model_type: paham_stage4_open`), causal LM híbrido con MoE |
| Parametros totales | 1.008.730.574 (FP32, 402 tensores) |
| Parametros activos | 74.444.364 por token (texto) |
| Longitud de contexto | 2.048 tokens (`max_position_embeddings = 2048`) |
| Tipos de cuantizacion | No disponible en Stage-4; los GGUF `TQ1_0` existentes son obsoletos (84/402 tensores coinciden) |
| Idiomas soportados | Inglés (`en`) y multilingüe según etiquetas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 4.034.973.184 bytes); GGUF solo como artefactos obsoletos |

## Arquitectura y entrenamiento

La arquitectura `PahamStage4OpenModel` combina 4 capas base con `nn.MultiheadAttention` (embeddings posicionales absolutos aprendidos más embeddings posicionales extendidos) y 2 bloques abiertos con atención causal SDPA, RoPE (`theta=10000.0`) y QK-Norm mediante RMSNorm. El tamaño oculto es 768 con tamaño intermedio 1536, 8 cabezas de atención y 8 cabezas KV. La estructura MoE consta de 23 macro-motores, cada uno con 4 micro-expertos (92 sub-expertos en total) más un experto fundacional compartido persistente, con un único experto activo por token. La model card indica explícitamente que no hay pesos GLA ni Mamba-2.

Los embeddings de palabras están atados (`tok_embeddings.weight == lm_head.weight`, `max_abs = 0.0`) y el vocabulario es BPE de 40.960 tokens con `bos_token_id=1`, `eos_token_id=2`, `pad_token_id=3` y `model_max_length=2048`. El entrenamiento se realizó sobre HuggingFaceH4/ultrachat_200k; no se detalla el número de tokens, la composición del dataset ni si hubo RLHF o DPO. Los estados del optimizador fueron eliminados de `model.safetensors`. La evaluación reportada en `ultrachat_200k` (`test_sft`, 32×256) es de 2.77237 de entropía cruzada, y se verificó el funcionamiento de la KV-Cache hasta 2.048 tokens y el roundtrip exacto del tokenizador con el formato `User: {prompt}\nAssistant: `.

## Capacidades

- Generación de texto causal y conversacional en inglés y multilingüe según etiquetas.
- Formato de diálogo `User: {prompt}\nAssistant: ` con roundtrip de tokenizador verificado.
- Razonamiento y matemáticas básicas (el ejemplo de la model card usa `What is 2 + 2?`).
- KV-Cache verificada hasta 2.048 tokens, adecuada para conversaciones multi-turno cortas.
- Soporte nativo en `transformers` vía `AutoModelForCausalLM` con `trust_remote_code=True` y `auto_map` en `config.json`.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de pensamiento con etiquetas think.

## Casos de uso

- Evaluación de arquitecturas MoE experimentales: el modelo permite estudiar el comportamiento de 23 macro-motores con 4 micro-expertos y experto compartido persistente, comparando la activación de un experto por token frente a MoE convencionales.
- Investigación sobre eficiencia de parámetros activos: con 74,4 M parámetros activos por token frente a 1.008,7 M totales, sirve para medir la relación entre dispersión y calidad en tareas de generación corta.
- Fine-tuning de conversación en inglés: el checkpoint está entrenado sobre `ultrachat_200k` y expone un formato de diálogo verificado, lo que facilita experimentos de ajuste supervisado en dominios acotados.
- Prototipado de asistentes conversacionales de contexto corto: la ventana de 2.048 tokens y la KV-Cache verificada permiten construir demos de chat multi-turno limitadas a interacciones breves.
- Validación de pipelines de carga con código remoto: el modelo incluye `configuration_paham_stage4.py`, `modeling_paham_stage4.py` y `auto_map`, útil para probar integraciones de `transformers` con `trust_remote_code=True`.
- Auditoría de artefactos GGUF: la advertencia sobre GGUF `TQ1_0` obsoletos (solo 84/402 tensores coinciden con Stage-4) lo convierte en un caso práctico para validar procesos de conversión y verificación de pesos.
- Pruebas de tokenización y plantillas de prompt: el roundtrip exacto del tokenizador con el formato `User: ...\nAssistant: ` permite usarlo como referencia en tests de pipelines de datos.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| `ultrachat_200k` (`test_sft`, 32×256) | 2.77237 CE | Entropía cruzada reportada en la model card |
| KV-Cache | Verificada hasta 2.048 tokens | Coincide con `max_position_embeddings` |
| Tokenizer roundtrip | Exacto | Formato `User: {prompt}\nAssistant: ` |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 4 GB solo para pesos (4.034.973.184 bytes), más overhead de activaciones y KV-Cache; no se proporciona una cifra oficial.
- No se dispone de pesos cuantizados Stage-4 válidos: los GGUF `TQ1_0` existentes son obsoletos y no deben usarse, por lo que no hay estimaciones de VRAM para cuantizaciones reducidas.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño de pesos en FP32, cabría en GPUs consumer con 8 GB o más de VRAM, aunque no está verificado por el autor.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` y `dtype=torch.float32`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI para Stage-4.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (MoE experimental de ~1.000 M parámetros totales y ~74 M activos) ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Modelo experimental: la propia model card lo etiqueta como `paham-experimental` y `stage-4`, sin garantías de estabilidad ni de calidad en producción.
- Ventana de contexto limitada a 2.048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Advertencia explícita sobre GGUF obsoletos: los archivos `TQ1_0` existentes en Hugging Face son artefactos pre-Stage-4 con solo 84/402 tensores coincidentes, sin los 2 bloques abiertos, los embeddings posicionales extendidos ni el banco de habilidades; no deben usarse ni enlazarse como pesos Stage-4.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del autor al cargar el modelo.
- Evaluación muy limitada: solo se reporta entropía cruzada en `ultrachat_200k`; no hay benchmarks de razonamiento, código o matemáticas.
- Idiomas: aunque las etiquetas incluyen `multilingual`, la model card solo declara `en`; el soporte real de otros idiomas no está verificado.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones de sesgo ni de fidelidad factual.
- Licencia Apache 2.0: permite uso comercial, pero al tratarse de un modelo experimental sin garantías, el despliegue en producción requiere validación propia.
- Tamaño del repositorio de 4.059,2 GB, muy superior al de los pesos del checkpoint (4,03 GB), lo que sugiere artefactos adicionales no detallados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/DeepNarra/Paham-Experimental
- Organización DeepNarra: https://huggingface.co/DeepNarra
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
