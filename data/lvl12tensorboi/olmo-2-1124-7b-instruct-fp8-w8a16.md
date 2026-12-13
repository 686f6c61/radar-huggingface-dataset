# lvl12tensorboi/OLMo-2-1124-7B-Instruct-FP8-W8A16

## Resumen

OLMo-2-1124-7B-Instruct-FP8-W8A16 es una versión cuantizada a FP8 de los pesos del modelo allenai/OLMo-2-1124-7B-Instruct, publicada por el usuario lvl12tensorboi. Se trata de una compresión de solo pesos (W8A16): los pesos se almacenan en coma flotante de 8 bits, pero las activaciones permanecen en BF16, de modo que los cálculos se siguen ejecutando en 16 bits. El modelo base es el OLMo 2 de AI2 (Allen Institute for AI), un transformer decoder-only de 7B parámetros entrenado con datos abiertos y publicado bajo licencia Apache 2.0.

La relevancia de esta ficha es doble. Por un lado, demuestra una ruta de cuantización post-entrenamiento sin calibración (redondeo al más cercano, una escala por fila de pesos, `lm_head` sin cuantizar) realizada con llm-compressor 0.15.0. Por otro, su propósito declarado no es la producción, sino un estudio académico sobre cómo la cuantización afecta a la conformidad del modelo (la tendencia a abandonar su propia respuesta cuando otros agentes discrepan). El autor publica una colección completa de copias con distinto número de bits para aislar ese efecto.

El modelo hereda las capacidades del OLMo 2 Instruct: generación de texto, razonamiento, código y conversación multi-turno, con una ventana de contexto de 4096 tokens en la versión base. No se dispone de datos de benchmarks propios de esta copia FP8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (OLMo 2), pesos cuantizados a FP8 |
| Parametros totales | 7B (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (modelo base OLMo 2 7B) |
| Tipos de cuantizacion | FP8 W8A16 (pesos FP8, activaciones BF16), redondeo al más cercano, escala por fila |
| Idiomas soportados | no disponible (el modelo base está entrenado principalmente en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con compressed-tensors (FP8) |

## Arquitectura y entrenamiento

El modelo base OLMo 2 7B es un transformer decoder-only con atención multi-cabeza estándar, entrenado por AI2 sobre el corpus Dolma (datos web, código, papers y libros, con filtrado y deduplicación) y posteriormente ajustado con instrucciones y preferencias (SFT + DPO). Esta copia concreta no reentrena ni modifica la arquitectura: aplica cuantización post-entrenamiento con llm-compressor 0.15.0, redondeando cada peso al valor FP8 más cercano sin texto de calibración, con una escala por fila de la matriz de pesos. La capa `lm_head` se mantiene en BF16. El resultado es un checkpoint que reduce aproximadamente a la mitad el espacio de pesos respecto a BF16, pero que no acelera el cómputo (las operaciones siguen en BF16).

No hay innovaciones de decodificación especulativa, atención lineal ni modos de razonamiento extendido en esta copia; se limita a heredar el comportamiento del modelo base Instruct.

## Capacidades

- Generación de texto conversacional multi-turno, con formato de chat del modelo base.
- Razonamiento y respuesta a instrucciones (hereda el ajuste Instruct de OLMo 2).
- Generación de código y resolución de problemas matemáticos básicos, según las capacidades del modelo base.
- No se documenta soporte nativo de tool calling ni function calling en esta copia.
- No se documenta soporte de agentes ni multi-step reasoning explícito.
- Capacidades multilingües limitadas y no especificadas; el modelo base está centrado en inglés.
- Sin visión, audio ni modo thinking.
- Uso principal declarado: experimentación sobre conformidad bajo cuantización.

## Casos de uso

- Investigación sobre cuantización: comparar el comportamiento del modelo a distintos números de bits dentro de la colección "Conformity under quantization" del autor, manteniendo constante el resto de variables.
- Estudio de sesgos de conformidad: analizar con qué frecuencia el modelo abandona su respuesta inicial ante desacuerdos de otros agentes simulados.
- Despliegue de bajo coste de memoria en vLLM: servir el modelo con `vllm serve` reduciendo el espacio de pesos frente a BF16, útil en GPUs con VRAM ajustada.
- Prototipado de asistentes conversacionales en inglés: aprovechar el ajuste Instruct para chat multi-turno dentro de 4096 tokens de contexto.
- Evaluación de pipelines de compresión: usar `recipe.yaml` como referencia reproducible para probar cuantización W8A16 con llm-compressor.
- Docencia y experimentación académica: disponer de una copia abierta (Apache 2.0) para prácticas sobre efectos de la precisión numérica en LLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos FP8 de un modelo de 7B ocupan aproximadamente 7 GB; con activaciones BF16, caché KV y overhead de runtime, se recomienda al menos 12-16 GB de VRAM para inferencia cómoda.
- GPU recomendadas: NVIDIA A100, H100, L40S o RTX 4090 para despliegue con vLLM; GPUs con soporte de FP8 nativo (Hopper, Ada Lovelace) para máximo aprovechamiento.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y potencialmente en RTX 4080 (16 GB) con contexto reducido.
- Opciones de despliegue: vLLM (soporte nativo de compressed-tensors, comando indicado en la model card); no se documenta soporte en llama.cpp u Ollama para este formato FP8.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| OLMo-2-1124-7B-Instruct-FP8-W8A16 (este) | 7B | 4096 | Apache 2.0 | safetensors FP8 | Copia cuantizada, sin benchmarks propios |
| allenai/OLMo-2-1124-7B-Instruct | 7B | 4096 | Apache 2.0 | safetensors BF16 | Modelo base original, con benchmarks publicados por AI2 |
| Mistral-7B-Instruct | 7B | 32768 | Apache 2.0 | safetensors | Alternativa abierta de tamaño similar, contexto mayor |
| Llama-3.1-8B-Instruct | 8B | 131072 | Llama 3.1 Community | safetensors | Mayor contexto y ecosistema, licencia con restricciones |

## Limitaciones y advertencias

- Copia experimental de un usuario individual, no oficial de AI2; sin garantías de mantenimiento ni validación de calidad.
- No hay benchmarks publicados de esta versión FP8; el rendimiento puede diferir del modelo base BF16.
- La cuantización sin calibración (redondeo al más cercano) puede degradar ligeramente la calidad frente al original.
- Contexto limitado a 4096 tokens, insuficiente para tareas de contexto largo.
- Idiomas no especificados; probablemente centrado en inglés, con rendimiento limitado en castellano.
- Riesgo de alucinación inherente a modelos de 7B, no mitigado por la cuantización.
- Sesgos heredados del corpus Dolma y del ajuste del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar el `LICENSE` incluido y las condiciones del modelo base.
- No recomendado como modelo de producción sin evaluación previa propia.

## Enlaces

- Hugging Face: https://huggingface.co/lvl12tensorboi/OLMo-2-1124-7B-Instruct-FP8-W8A16
- Modelo base: https://huggingface.co/allenai/OLMo-2-1124-7B-Instruct
- Colección "Conformity under quantization": https://huggingface.co/collections/lvl12tensorboi/conformity-under-quantization-6b1d0fc96855ccb4f70abeca
- Herramienta de cuantización llm-compressor: https://github.com/vllm-project/llm-compressor
