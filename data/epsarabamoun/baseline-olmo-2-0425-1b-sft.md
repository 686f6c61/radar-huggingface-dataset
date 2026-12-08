# epsarabamoun/baseline-OLMo-2-0425-1B-SFT

## Resumen

El repositorio `epsarabamoun/baseline-OLMo-2-0425-1B-SFT` es una réplica exacta del checkpoint SFT publicado por el Allen Institute for AI (Ai2) bajo el identificador `allenai/OLMo-2-0425-1B-SFT`, fijado a la revisión `0d85a3d037876ce6ac7d4311d994400fc66ac27f`. No se trata de un modelo nuevo ni de un ajuste adicional: el autor del repositorio lo publica como referencia externa con la misma etapa de entrenamiento (SFT-only) para evaluaciones reproducibles. Los pesos, la configuración y el tokenizador se conservan sin modificar respecto al origen.

El modelo pertenece a la familia OLMo 2 de Ai2, una línea de LLMs completamente abiertos (datos, código de entrenamiento y pesos). Esta variante de 1B parámetros está entrenada sobre una arquitectura transformer decoder-only en formato denso, con una ventana de contexto que, según la familia OLMo 2, alcanza los 4096 tokens. El checkpoint corresponde a la fase de supervised fine-tuning sobre el modelo base, por lo que está orientado a generación de texto y conversación, no a razonamiento extendido ni a tareas agénticas complejas.

Su relevancia es metodológica: sirve como baseline congelado para comparar experimentos de ajuste, evaluaciones o pipelines de alineamiento contra un punto de referencia estable y verificable. Al estar bajo licencia Apache 2.0 y conservar los ficheros originales, es adecuado para reproducibilidad en investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (OLMo 2) |
| Parametros totales | 1B (aproximadamente 1.000 millones) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4096 tokens (según familia OLMo 2; no confirmado en la información del repositorio) |
| Tipos de cuantizacion | no disponible en el repositorio; compatible con cuantización estándar de transformers (bitsandbytes, GPTQ, AWQ) |
| Idiomas soportados | no disponible (la familia OLMo 2 se entrena principalmente en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `.bin` (formato original de Ai2) |

## Arquitectura y entrenamiento

El checkpoint reproduce la arquitectura OLMo 2 de Ai2: un transformer decoder-only denso con atención causal estándar, normalización RMSNorm, activación SwiGLU y embeddings rotatorios (RoPE). La variante de 1B emplea un número reducido de capas y dimensiones ocultas respecto a los modelos mayores de la familia (7B y 13B), manteniendo el mismo diseño de bloques. El repositorio no aporta detalles adicionales sobre el dataset de preentrenamiento ni sobre la composición del corpus SFT; esa información debe consultarse en la model card original de Ai2.

El modelo ha pasado por la fase de supervised fine-tuning (SFT) sobre el modelo base, sin que el repositorio indique si se aplicaron etapas posteriores de DPO o RLHF. La única innovación destacable a nivel de repositorio es la fijación de la revisión exacta del checkpoint upstream para garantizar reproducibilidad bit a bit en evaluaciones.

## Capacidades

- Generación de texto en formato conversacional (chat), al ser un checkpoint SFT.
- Razonamiento básico y respuesta a instrucciones de complejidad baja-media, limitado por su tamaño de 1B.
- Generación de código y matemáticas elementales, sin garantías de robustez en tareas complejas.
- Soporte multilingüe limitado; el entrenamiento de la familia OLMo 2 está centrado en inglés.
- No se documenta soporte de tool calling, function calling ni capacidades agénticas multi-paso.
- No se documenta visión, audio ni modo de razonamiento extendido (thinking mode).
- Uso como baseline de evaluación: permite comparar métricas de otros modelos contra un punto de referencia fijo.

## Casos de uso

- Evaluación reproducible de experimentos: sirve como baseline congelado para medir la mejora de un ajuste propio (LoRA, SFT adicional) contra un checkpoint estable y verificable por revisión.
- Investigación en alineamiento: permite estudiar el efecto de etapas posteriores (DPO, RLHF) comparando contra un modelo que solo ha pasado por SFT.
- Generación de texto de bajo coste: adecuado para prototipos de chatbots simples donde el presupuesto de cómputo es reducido y no se requiere razonamiento profundo.
- Clasificación y extracción de información: con prompts adecuados puede usarse para tareas de etiquetado o extracción de entidades en inglés, aprovechando su contexto de 4096 tokens.
- Docencia y formación: modelo pequeño y abierto que cabe en GPU de consumo, útil para explicar pipelines de transformers, tokenización y fine-tuning.
- Pruebas de infraestructura: al ser un checkpoint de 1B en formato `.bin`, sirve para validar despliegues en vLLM, TGI o llama.cpp antes de escalar a modelos mayores.
- Reproducción de resultados de Ai2: permite verificar métricas publicadas sobre OLMo 2 en entornos controlados sin depender del repositorio original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio no incluye métricas propias; para datos de evaluación de la familia OLMo 2 debe consultarse la model card original de Ai2 y el informe técnico correspondiente.

## Requisitos de hardware

- VRAM estimada en fp16: aproximadamente 2 GB para los pesos (1B parámetros a 2 bytes), más overhead de activaciones y KV cache.
- VRAM estimada en cuantización de 8 bits: aproximadamente 1 GB.
- VRAM estimada en cuantización de 4 bits: aproximadamente 0,6 GB.
- GPU recomendadas: cabe holgadamente en RTX 3060, RTX 4060, RTX 4090 y cualquier GPU con 8 GB o más; también en A100 y H100 para despliegues por lotes.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 8 GB o más, incluso en fp16.
- Opciones de despliegue: transformers (nativo), vLLM, TGI, llama.cpp (previa conversión a GGUF), Ollama (previa conversión).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| baseline-OLMo-2-0425-1B-SFT (este) | 1B | 4096 (familia OLMo 2) | Apache 2.0 | Hugging Face |
| allenai/OLMo-2-0425-1B-SFT | 1B | 4096 (familia OLMo 2) | Apache 2.0 | Hugging Face |
| TinyLlama-1.1B-Chat | 1,1B | 2048 | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5B | 32768 | Apache 2.0 | Hugging Face |

La comparativa se limita a parámetros, contexto y licencia; no se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Es una réplica de un checkpoint ajeno: el autor del repositorio no ha entrenado ni modificado el modelo, por lo que cualquier sesgo o defecto proviene de Ai2.
- Riesgo de alucinación elevado en tareas de conocimiento factual, típico de modelos de 1B parámetros.
- Capacidad de razonamiento y código limitada por el tamaño; no es adecuado para tareas complejas sin verificación externa.
- Idiomas: entrenamiento centrado en inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Ventana de contexto de 4096 tokens: insuficiente para documentos largos o conversaciones multi-turno extensas.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar los términos del modelo upstream y citar a Ai2.
- No se documentan salvaguardas de seguridad ni filtros de contenido; en producción requiere capas de moderación adicionales.
- El repositorio tiene 0 descargas y 0 likes, y no cuenta con validación de la comunidad; conviene verificar la integridad de los pesos contra el repositorio original.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/epsarabamoun/baseline-OLMo-2-0425-1B-SFT
- Modelo original de Ai2: https://huggingface.co/allenai/OLMo-2-0425-1B-SFT/tree/0d85a3d037876ce6ac7d4311d994400fc66ac27f
- Model card original (referenciada en el repositorio): UPSTREAM_README.md
- Licencia Apache 2.0: LICENSE
- Informe técnico de OLMo 2: no disponible en la información proporcionada
