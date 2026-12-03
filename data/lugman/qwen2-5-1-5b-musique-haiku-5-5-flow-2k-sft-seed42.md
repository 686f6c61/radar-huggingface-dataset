# lugman/Qwen2.5-1.5B-MuSiQue-Haiku-5.5-Flow-2K-SFT-Seed42

## Resumen

El modelo `lugman/Qwen2.5-1.5B-MuSiQue-Haiku-5.5-Flow-2K-SFT-Seed42` es un ajuste fino supervisado (SFT) del modelo base `unsloth/Qwen2.5-1.5B-Instruct`, desarrollado por el usuario lugman. Se trata de un experimento de personalización sobre la arquitectura Qwen2 de Alibaba, orientado a la generación de texto conversacional en inglés. El nombre del repositorio sugiere un entrenamiento sobre un conjunto de datos vinculado a MuSiQue (razonamiento multi-salto) y a un estilo poético "Haiku", con una ventana de 2K tokens y una semilla fija (Seed42), aunque la model card no documenta estos detalles.

El modelo conserva la arquitectura transformer densa del Qwen2.5-1.5B-Instruct original, con 1.543.714.304 parámetros totales, y se distribuye bajo licencia Apache 2.0. El ajuste se realizó con las herramientas de Unsloth y TRL de Hugging Face, lo que permite un entrenamiento aproximadamente el doble de rápido que el flujo estándar.

Por su tamaño compacto y su licencia permisiva, resulta relevante para entornos con recursos limitados que necesiten un modelo conversacional ligero, si bien su naturaleza experimental y la ausencia de benchmarks publicados limitan su uso en producción sin una evaluación previa. El repositorio no registra descargas ni interacciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2) |
| Parametros totales | 1.543.714.304 (1,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el nombre del repo sugiere 2K, sin confirmar) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/Qwen2.5-1.5B-Instruct`, un transformer denso de tipo decoder-only con 1,5 mil millones de parámetros, normalización RMSNorm, atención con RoPE y activación SwiGLU, característico de la familia Qwen2. El ajuste fino es de tipo supervisado (SFT), no se documenta ninguna fase de RLHF o DPO posterior, y se llevó a cabo con Unsloth y la librería TRL de Hugging Face.

La model card no especifica el número de tokens de entrenamiento, la composición exacta del dataset ni hiperparámetros como la tasa de aprendizaje o el número de épocas. El nombre del repositorio indica un entrenamiento sobre datos relacionados con MuSiQue (razonamiento multi-salto), un formato "Haiku" (posiblemente un estilo de respuesta poética o condensada), una ventana de 2K tokens y la semilla 42. No se detalla ninguna innovación técnica adicional más allá del uso de Unsloth para acelerar el entrenamiento.

## Capacidades

- Generación de texto conversacional en inglés, heredada del Qwen2.5-1.5B-Instruct base.
- Razonamiento de múltiples pasos, presumiblemente reforzado por el ajuste sobre datos tipo MuSiQue, aunque no hay evidencia publicada que lo confirme.
- Posible estilo de respuesta condensado o poético ("Haiku"), según indica el nombre del repositorio.
- Soporte de tool calling y function calling: no disponible en la información proporcionada (el modelo base Qwen2.5-Instruct lo soporta, pero no se confirma que se conserve tras el ajuste).
- Capacidades de agente y razonamiento multi-paso: no verificadas.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo de razonamiento explícito (etiquetas think): no disponible.

## Casos de uso

- Prototipado de asistentes conversacionales ligeros: el modelo puede gestionar diálogos multi-turno en inglés con un coste computacional bajo, adecuado para entornos de desarrollo y pruebas de concepto.
- Generación de respuestas con estilo creativo o condensado: si el ajuste "Haiku" se confirma, podría emplearse para producir textos breves y poéticos en aplicaciones editoriales o de ocio.
- Razonamiento sobre documentos cortos: el supuesto contexto de 2K tokens permite responder preguntas sobre fragmentos breves, útil en tareas de extracción de información acotada.
- Filtrado y clasificación de texto: al ser un modelo pequeño, puede integrarse en pipelines de preprocesamiento para tareas de etiquetado o resumen de baja latencia.
- Educación y demostraciones: su tamaño reducido facilita su despliegue en portátiles o GPUs de consumo para talleres y cursos sobre ajuste fino.
- Investigación en ajuste fino: sirve como caso de estudio reproducible (semilla fija, Unsloth, TRL) para experimentos de SFT sobre modelos Qwen2.
- Generación de texto en entornos con restricciones de memoria: al caber en GPUs de consumo, puede ejecutarse en estaciones de trabajo sin aceleradores de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 3,1 GB solo para pesos, más overhead de activaciones y caché KV (en torno a 4-5 GB en total).
- VRAM estimada en cuantización de 8 bits: aproximadamente 1,6 GB para pesos.
- VRAM estimada en cuantización de 4 bits: aproximadamente 0,8-1 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para FP16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son válidas según el presupuesto.
- Cabe en GPU de consumo: sí, en modelos como RTX 3060, RTX 4060, RTX 4070 o superiores.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM, llama.cpp u Ollama si se generan cuantizaciones GGUF (no publicadas).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| lugman/Qwen2.5-1.5B-MuSiQue-Haiku-5.5-Flow-2K-SFT-Seed42 | 1,5B | no disponible (sugerido 2K) | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct (Alibaba) | 1,5B | 32.768 tokens | Apache 2.0 | Hugging Face |
| Llama 3.2 1B Instruct (Meta) | 1,2B | 128.000 tokens | Llama 3.2 Community License | Hugging Face |
| SmolLM2-1.7B-Instruct (Hugging Face) | 1,7B | 8.192 tokens | Apache 2.0 | Hugging Face |

El modelo ajustado hereda el tamaño y la licencia del Qwen2.5-1.5B-Instruct, pero no documenta su ventana de contexto efectiva ni benchmarks, por lo que la comparación con las alternativas se limita a parámetros y licencia. Las alternativas citadas cuentan con model cards detalladas y evaluaciones publicadas.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay evidencia de que el ajuste fino mejore o degrade las capacidades del modelo base.
- Riesgo de alucinación inherente a los modelos de 1,5B parámetros, especialmente en tareas de razonamiento complejo.
- Idiomas: la model card solo declara inglés, por lo que el rendimiento en castellano u otros idiomas no está garantizado.
- Contexto limitado: el nombre del repositorio sugiere 2K tokens, muy por debajo de los 32K del modelo base; conviene verificar la configuración real antes de usarlo con documentos largos.
- Datos de entrenamiento no documentados: se desconoce la composición del dataset, lo que impide evaluar sesgos o contaminación.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte.
- Modelo experimental con cero descargas y cero interacciones: no ha sido validado por la comunidad.
- Posible sobreajuste al estilo "Haiku": el ajuste podría degradar la calidad de respuestas en dominios ajenos al dataset de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Qwen2.5-1.5B-MuSiQue-Haiku-5.5-Flow-2K-SFT-Seed42
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Repositorio de TRL: https://github.com/huggingface/trl
- Paper de Qwen2.5: no disponible en la información proporcionada
- Dataset MuSiQue: no disponible en la información proporcionada
- Demos: no disponibles
