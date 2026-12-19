# mogensraeder/MyAi-300M-VL-Instruct-GGUF

## Resumen

MyAi-300M-VL-Instruct es un modelo multimodal de vision-lenguaje de aproximadamente 300 millones de parametros, desarrollado desde cero en PyTorch por el autor mogensraeder. Combina un transformer decoder-only de arquitectura Llama con un codificador visual ViT y un proyector MLP, todo serializado de forma nativa en GGUF v3. El modelo esta disenado para tareas de image-text-to-text, es decir, recibir imagenes y texto y generar respuestas conversacionales.

El modelo se entreno con un presupuesto de aproximadamente 6.000 millones de tokens, seguido de un ajuste supervisado de instrucciones (SFT) y un fine-tuning multimodal de vision-lenguaje. Su contexto de 2048 tokens y su tamano reducido lo hacen adecuado para entornos con recursos limitados, como portatiles o GPUs de consumo, y para experimentacion con modelos multimodales pequenos.

Su relevancia actual radica en ser un ejemplo de entrenamiento from-scratch completamente abierto en formato GGUF, lo que facilita su despliegue en herramientas como LM Studio o llama.cpp sin necesidad de conversiones adicionales. No obstante, al ser un modelo de 300M parametros, sus capacidades estan muy acotadas en comparacion con modelos multimodales de mayor escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (RMSNorm, RoPE, SwiGLU, Grouped-Query Attention, tied embeddings) + ViT (clip) con proyector MLP |
| Parametros totales | 299.418.624 (~300M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | BF16 (F32 en normas); no se indican otras cuantizaciones en la informacion disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF v3 (BF16) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura decoder-only de tipo Llama con 24 capas, dimension oculta (d_model) de 1024, tamano de feed-forward de 2752, 16 cabezas de atencion de consulta y 4 cabezas KV (Grouped-Query Attention, head dim 64). Utiliza RMSNorm, RoPE, SwiGLU y embeddings atados. El tokenizador es un BPE a nivel de byte de tipo gpt2 con un vocabulario de 32.768 tokens.

El componente visual es un Vision Transformer (arquitectura clip) con 12 capas, d_model de 512, 8 cabezas y FFN de 2048, que procesa imagenes de 224x224 con patch_size de 16 (196 parches visuales). Un proyector MLP de 2 capas con activacion GELU mapea la salida visual a la dimension 1024 del LLM. El entrenamiento consta de un preentrenamiento de aproximadamente 6.000 millones de tokens, seguido de SFT de instrucciones y fine-tuning multimodal de vision-lenguaje. No se mencionan tecnicas como RLHF, DPO ni decodificacion especulativa en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en formato de chat simple (Usuario/Asistente).
- Comprension de imagenes y texto (image-text-to-text) mediante el proyector multimodal.
- Razonamiento basico y respuesta a instrucciones tras el ajuste SFT.
- Capacidades multilingues: no disponibles o no documentadas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento (etiquetas think): no disponible.
- Capacidades de audio: no disponibles.

## Casos de uso

- Descripcion de imagenes en local: el modelo puede recibir una imagen de 224x224 y generar una descripcion textual, adecuado para prototipos de accesibilidad o etiquetado automatico en entornos sin GPU dedicada.
- Asistente conversacional de bajo consumo: con 300M parametros y contexto de 2048 tokens, puede gestionar conversaciones multi-turno cortas en portatiles o dispositivos con poca VRAM.
- Clasificacion y respuesta visual simple: util para tareas de pregunta-respuesta sobre imagenes en experimentos academicos o demos educativas.
- Prototipado de pipelines multimodales: sirve como banco de pruebas para validar integraciones con llama.cpp, LM Studio u otras herramientas GGUF antes de escalar a modelos mayores.
- Educacion e investigacion: al estar entrenado from-scratch y ser completamente abierto en formato GGUF, es adecuado para estudiar el entrenamiento de modelos multimodales pequenos.
- Integracion en aplicaciones de escritorio: su tamano (~572 MB el LLM y ~76 MB el proyector) permite incluirlo en aplicaciones locales con requisitos de almacenamiento moderados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el LLM en BF16 ocupa ~572 MB y el proyector ~76 MB, por lo que se estima un uso de VRAM inferior a 2 GB incluyendo overhead de contexto y activaciones.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; funciona en GPUs de consumo como GTX 1650, RTX 3050, RTX 4060 o superiores.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna de gama media o baja.
- Opciones de despliegue: LM Studio (mencionado explicitamente en la model card), llama.cpp y cualquier runtime compatible con GGUF v3. No se mencionan vLLM ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la informacion proporcionada. Como referencia estructural, se trata de un modelo multimodal de ~300M parametros con contexto de 2048 tokens, categoria en la que existen alternativas como SmolVLM-256M o Moondream, pero no se dispone de datos verificados para establecer una comparacion numerica.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| MyAi-300M-VL-Instruct | ~300M | 2048 | No disponible | GGUF |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados, pero al entrenarse desde cero con ~6B tokens es probable que presente sesgos derivados de los datos de entrenamiento no especificados.
- Riesgo de alucinacion: elevado en un modelo de 300M parametros, especialmente en tareas de razonamiento complejo o generacion factual.
- Limitaciones de contexto: ventana de 2048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Limitaciones de idioma: no se especifican idiomas soportados; el tokenizador gpt2 y el presupuesto de entrenamiento sugieren un sesgo hacia el ingles.
- Restricciones de licencia: la licencia no esta disponible, por lo que no se puede confirmar el uso comercial; se recomienda contactar con el autor antes de usarlo en produccion.
- Caveat para produccion: el modelo tiene 0 descargas y 1 like en el Hub, lo que indica que es un proyecto experimental sin validacion comunitaria; no se recomienda su uso en produccion sin evaluacion propia.
- La resolucion de entrada visual esta fijada en 224x224, lo que limita el detalle en imagenes de alta resolucion.

## Enlaces

- Hugging Face: https://huggingface.co/mogensraeder/MyAi-300M-VL-Instruct-GGUF
- Demo en Hugging Face Space: https://huggingface.co/spaces/mogensraeder/MyAi
