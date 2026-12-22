# nazish12/Null-Ai

## Resumen

Null-Ai es un ajuste fino experimental de tipo conversacional derivado de Qwen/Qwen3-4B, desarrollado por el usuario nazish12 y publicado en Hugging Face bajo licencia Apache 2.0. El modelo se ha entrenado mediante QLoRA sobre aproximadamente 4.500 muestras de instrucciones tomadas como referencia de HuggingFaceH4/ultrachat_200k, y se distribuye empaquetado como checkpoint GGUF cuantizado en Q4_K_M para inferencia local.

Con unos 4.000 millones de parámetros y una ventana de contexto heredada de la arquitectura Qwen3, el modelo busca ofrecer un asistente conversacional ligero que pueda ejecutarse en hardware de consumo mediante Ollama o llama.cpp. Su relevancia actual es limitada: se trata de un experimento con 578 descargas y 1 like en el momento de redactar esta ficha, sin benchmarks publicados y con la model card marcada explícitamente como "Experimental".

La propuesta resulta útil para quienes quieran probar ajustes QLoRA de bajo coste sobre Qwen3-4B o disponer de un checkpoint GGUF pequeño para pruebas de chat en local, pero no está pensado como sustituto de producción de modelos más validados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B) |
| Parametros totales | ~4B (según model card; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-4B) |
| Tipos de cuantizacion | Q4_K_M (única publicada en el repo) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo principal `nullai-q4_k_m.gguf`) |

## Arquitectura y entrenamiento

Null-Ai parte de Qwen/Qwen3-4B, un transformer decoder-only de la familia Qwen3, y aplica un ajuste fino supervisado con QLoRA sobre aproximadamente 4.500 muestras de instrucciones conversacionales. El dataset de referencia es HuggingFaceH4/ultrachat_200k, aunque la model card indica que la mezcla exacta debe actualizarse si se usa un corte o mix personalizado, lo que sugiere que la composición final del conjunto de entrenamiento no está documentada con precisión.

No se menciona en la información disponible el uso de RLHF, DPO u otras etapas de alineamiento posteriores al SFT, ni innovaciones técnicas propias más allá del propio ajuste QLoRA. La plantilla de chat empleada es la de estilo Qwen3 ChatML con etiquetas `<|im_start|>` y `<|im_end|>`, y se recomiendan los valores `temperature = 0.7`, `top_p = 0.9` y `repeat_penalty = 1.1` para inferencia.

## Capacidades

- Generación de texto conversacional multi-turno en inglés.
- Razonamiento general y respuesta a instrucciones, heredados del modelo base Qwen3-4B.
- Generación de código y matemáticas básicas, presumiblemente conservadas del base aunque no verificadas en el checkpoint.
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada; dependerá de si el ajuste QLoRA preserva las capacidades del base.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: limitadas al inglés según la etiqueta `language: en`.
- Capacidades especiales (thinking mode, visión, audio): no documentadas; el modelo base Qwen3-4B soporta modo de pensamiento con etiquetas think, pero no se confirma que el ajuste lo preserve.

## Casos de uso

- Chat conversacional en local: el modelo puede ejecutarse con Ollama mediante `ollama run hf.co/nazish12/Null-Ai:Q4_K_M`, lo que permite probar un asistente conversacional en inglés sin depender de la nube y con un peso de 2,5 GB en disco.
- Prototipado de ajustes QLoRA: sirve como referencia para desarrolladores que quieran replicar el pipeline de fine-tuning sobre Qwen3-4B con ultrachat_200k y comparar resultados cualitativos frente al base.
- Asistente personal en equipos de gama media: al caber en GPUs de consumo con cuantización Q4_K_M, puede usarse como chatbot de escritorio para tareas de redacción y resumen en inglés.
- Evaluación comparativa de cuantizaciones: al ser un GGUF Q4_K_M, permite medir degradación de calidad frente al modelo base en tareas conversacionales sencillas.
- Educación y experimentación: útil en entornos docentes para ilustrar el flujo completo de fine-tuning con QLoRA, conversión a GGUF y despliegue con Ollama.
- Generación de código asistida en inglés: aunque no está verificado, el modelo base Qwen3-4B tiene capacidades de código razonables; puede emplearse en tareas de autocompletado o generación de funciones simples siempre que se validen los resultados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han ejecutado MMLU, GSM8K ni HumanEval sobre este checkpoint, y que las secciones de evaluación cualitativa están vacías a la espera de resultados reales.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5 a 3 GB con cuantización Q4_K_M (tamaño del repo 2,5 GB más overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060, RTX 4070 o superiores funcionan con holgura. En A100 o H100 el modelo queda sobredimensionado para la GPU.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM; también puede ejecutarse en CPU con llama.cpp u Ollama a velocidades moderadas.
- Opciones de despliegue: Ollama (soporte oficial vía `hf.co/nazish12/Null-Ai:Q4_K_M`), llama.cpp y cualquier runtime compatible con GGUF. vLLM y Transformers no funcionan directamente porque el repo solo publica GGUF y no pesos safetensors fusionados; sería necesaria una conversión.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Null-Ai (nazish12) | ~4B | no disponible | GGUF Q4_K_M | Apache 2.0 | Ajuste QLoRA experimental sobre Qwen3-4B, solo inglés |
| Qwen/Qwen3-4B | ~4B | no disponible en esta ficha | Safetensors y GGUF | Apache 2.0 | Modelo base oficial, multilingüe, con benchmarks publicados |
| Llama 3.2 3B Instruct | ~3B | 128K (según documentación oficial de Meta) | Safetensors y GGUF | Llama 3.2 Community License | Alternativa ligera con amplio soporte de ecosistema |
| Phi-3.5-mini-instruct | ~3,8B | 128K (según documentación de Microsoft) | Safetensors y GGUF | MIT | Buen rendimiento en razonamiento y código en inglés |

Null-Ai se posiciona como una variante experimental del propio Qwen3-4B; frente al base no aporta mejoras documentadas y pierde el multilingüismo declarado, por lo que en la práctica el modelo oficial Qwen3-4B es la referencia natural para comparar.

## Limitaciones y advertencias

- Modelo marcado como experimental por el propio autor; no hay benchmarks ni evaluaciones cualitativas completadas.
- Entrenado sobre unas 4.500 muestras, un volumen reducido que puede provocar sobreajuste al estilo de ultrachat_200k y degradar capacidades del base (código, matemáticas, multilingüismo).
- Solo soporta inglés según la etiqueta de idioma, aunque el modelo base es multilingüe; el ajuste puede haber reducido esa cobertura.
- Riesgo de alucinación no cuantificado; al no haber evaluación, no se puede estimar su fiabilidad en producción.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-4B también es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- No se distribuyen pesos safetensors fusionados; usar con vLLM o Transformers requiere conversión previa desde GGUF.
- El recuento de parámetros está sin verificar según Hugging Face; no debe inferirse VRAM ni tamaño real a partir de esa cifra.
- La model card contiene secciones de ejemplo sin rellenar ("<paste response>"), lo que refuerza que el modelo no ha sido validado cualitativamente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nazish12/Null-Ai
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Dataset de referencia: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Documentación de Ollama: https://ollama.com
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
