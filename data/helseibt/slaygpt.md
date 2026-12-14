# helseibt/SlayGPT

## Resumen

SlayGPT es un modelo de lenguaje de tipo decoder-only desarrollado por el usuario helseibt como experimento de escalado dentro de un curso. Con 91.245.312 parámetros, se entrenó desde cero sobre 3.000.008.704 tokens combinando los corpus FineWeb y FineWeb-Edu, y se publica como un checkpoint base sin ajuste por instrucciones. Su relevancia es fundamentalmente didáctica: documenta de forma transparente la configuración de entrenamiento (optimizador, tasa de aprendizaje, composición de lotes) y el resultado de validación local, lo que lo convierte en un caso de estudio reproducible para quienes quieren entender el coste y el rendimiento de un modelo pequeño entrenado en una sola GPU NVIDIA H200.

La arquitectura sigue el patrón estándar de los transformers causales modernos: 12 capas, anchura 768, 12 cabezas de atención de 64 canales, RoPE para codificación posicional, RMSNorm, activación SwiGLU y embeddings atados. El contexto está limitado a 512 tokens y el tokenizador es un BPE a nivel de byte con 8.192 entradas. El checkpoint final alcanzó 1,152737 bits por byte sobre el split de validación del curso (15.733.430 bytes UTF-8), una métrica local y no comparable con resultados de leaderboards públicos.

No se trata de un modelo orientado a producción ni a tareas de instrucción: el autor lo presenta explícitamente como material de evaluación educativa y completado de texto. La información disponible no incluye datos sobre licencia, benchmarks estándar (MMLU, HumanEval, GSM8K) ni capacidades de tool calling, agentes o multilingüismo más allá del inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal con RoPE, RMSNorm, SwiGLU y embeddings atados |
| Parametros totales | 91.245.312 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (checkpoint en PyTorch BF16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés (etiqueta `en`) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`best.pt`); tokenizador embebido en el checkpoint y también en `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only causal de 12 capas y anchura 768, con 12 cabezas de atención de 64 canales cada una. Emplea RoPE para la codificación posicional, RMSNorm como normalización, SwiGLU como activación y embeddings atados entre entrada y salida. El tokenizador es un BPE a nivel de byte con 8.192 entradas y la ventana de contexto es de 512 tokens.

El entrenamiento se realizó desde cero a lo largo de tres trabajos consecutivos sobre una única NVIDIA H200; el trabajo final reanudó el estado en el update 60.000 y las métricas publicadas corresponden solo a ese tramo final. Se usaron AdamW con autocast BF16, 64 secuencias por update y semilla 0. La tasa de aprendizaje tuvo 1.500 updates de warmup hasta 0,0006, meseta y decaimiento lineal a cero en el último quinto. Los lotes combinaron FineWeb y FineWeb-Edu, con texto educativo ocupando 8 de 64 ventanas por lote, aumentando a 16 durante el decaimiento. El autor advierte que varios ajustes cambiaron a la vez, por lo que la mejora en validación no puede atribuirse a una sola decisión. No se documentan fases de RLHF, DPO ni ajuste por instrucciones.

## Capacidades

- Generación de texto y completado de secuencias en inglés, con contexto máximo de 512 tokens.
- Modelo base sin ajuste por instrucciones: no sigue instrucciones de forma fiable ni mantiene roles de sistema/usuario.
- Razonamiento y matemáticas: no se documentan capacidades específicas ni evaluaciones.
- Código: no se documentan capacidades específicas ni evaluaciones.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Docencia y experimentación sobre escalado: el modelo sirve como referencia reproducible para estudiar cómo varía la pérdida en bits por byte al entrenar 91M parámetros sobre 3B tokens en una sola GPU; el autor documenta la configuración completa para replicar el experimento.
- Completado de texto en inglés con contexto corto: adecuado para demostraciones de autocompletado de frases o párrafos breves (hasta 512 tokens), por ejemplo en cuadernos de prácticas sobre modelos de lenguaje.
- Evaluación de tokenizadores BPE a nivel de byte: al incluir el tokenizador embebido y un `tokenizer.json` idéntico, permite comparar el comportamiento de un vocabulario de 8.192 entradas frente a otros tokenizadores en tareas de codificación y decodificación.
- Pruebas de infraestructura de inferencia en CPU: el script `source/tools.py` permite ejecutar generación y evaluación en CPU, lo que facilita validar pipelines de despliegue ligeros sin GPU.
- Estudio de la composición de datos educativos: al mezclar FineWeb con FineWeb-Edu y variar la proporción durante el entrenamiento, el checkpoint permite analizar cualitativamente el efecto del texto educativo en las continuaciones generadas.
- Referencia para comparativas de modelos pequeños: útil como línea base de 91M parámetros en experimentos académicos que comparen arquitecturas o presupuestos de cómputo similares, siempre que se use la métrica de bits por byte sobre el mismo split.

## Benchmarks y rendimiento

| Benchmark | Resultado | Contexto |
|---|---|---|
| Bits por byte (validación del curso) | 1,152737 | Split de 15.733.430 bytes UTF-8; métrica local, no de leaderboard |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor indica explícitamente que no se ejecutó ninguna evaluación de precisión factual ni de seguridad.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint en BF16 ocupa aproximadamente 0,18 GB (91,2M parámetros × 2 bytes), por lo que cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: cualquier GPU moderna es suficiente; el entrenamiento se realizó en una NVIDIA H200, pero la inferencia no requiere hardware de gama alta.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso en CPU, según el propio script de ejemplo.
- Opciones de despliegue: el repositorio incluye un script propio (`source/tools.py`) para generación y evaluación con PyTorch en CPU o GPU. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y no se publican pesos en formato GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SlayGPT | 91,2M | 512 | no disponible | Hugging Face (helseibt/SlayGPT) | Base, sin instrucción, solo inglés |
| GPT-2 small | 124M | 1.024 | MIT (según publicación original) | Ampliamente disponible | Referencia clásica de tamaño similar; contexto mayor |
| Pythia-70M | 70M | 2.048 | Apache 2.0 | Hugging Face (EleutherAI) | Suite con checkpoints intermedios y evaluaciones públicas |
| TinyLlama-1.1B | 1,1B | 2.048 | Apache 2.0 | Hugging Face (TinyLlama) | Un orden de magnitud mayor; no directamente comparable en coste |

La comparación es orientativa: no se dispone de resultados de benchmarks comunes entre SlayGPT y estos modelos, por lo que no es posible establecer una comparación de rendimiento cuantitativa.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no debe usarse como asistente conversacional ni para tareas que requieran seguir instrucciones.
- Riesgo de repetición, deriva temática y contenido incorrecto o inapropiado en continuaciones largas, tal como advierte el autor.
- No se ejecutó ninguna evaluación de precisión factual ni de seguridad, por lo que no hay garantías sobre la veracidad de las salidas.
- Contexto muy limitado (512 tokens), insuficiente para documentos largos o conversaciones multi-turno.
- Solo inglés; no se documenta soporte de otros idiomas.
- Licencia no disponible: no puede asumirse permiso para uso comercial sin consultar al autor.
- Los datos de entrenamiento y los estados del optimizador no se incluyen en el repositorio, lo que limita la reproducibilidad completa del entrenamiento.
- La métrica de bits por byte es local al split del curso y no es comparable con resultados de leaderboards públicos.
- El repositorio incluye código fuente propio; el autor recomienda revisarlo antes de ejecutarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/helseibt/SlayGPT
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
