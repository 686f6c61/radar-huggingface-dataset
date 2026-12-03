# lugman/Qwen2.5-1.5B-MuSiQue-EGR-GPT-OSS-120B-2K-SFT-Seed42

## Resumen

El modelo `lugman/Qwen2.5-1.5B-MuSiQue-EGR-GPT-OSS-120B-2K-SFT-Seed42` es un ajuste fino (SFT) del modelo base `unsloth/Qwen2.5-1.5B-Instruct`, publicado por el usuario lugman en Hugging Face. Se trata de un modelo de generación de texto de 1.543.714.304 parámetros (aproximadamente 1,5 mil millones) construido sobre la arquitectura Qwen2 de Alibaba, y entrenado con las librerías Unsloth y TRL de Hugging Face para acelerar el proceso de ajuste.

El nombre del modelo sugiere un entrenamiento de tipo SFT sobre un conjunto de datos denominado "MuSiQue-EGR", con ventana de 2K tokens y semilla 42, aunque la model card no documenta la composición del dataset, el número de tokens de entrenamiento ni los hiperparámetros utilizados. El modelo se distribuye con licencia Apache 2.0 y está etiquetado únicamente para inglés.

Su relevancia es limitada: se trata de un experimento de ajuste fino con cero descargas y cero likes en el momento de la consulta, sin benchmarks publicados ni documentación técnica detallada. Resulta útil como ejemplo de pipeline de SFT con Unsloth sobre un modelo pequeño, pero no como modelo de producción sin una evaluación previa por parte del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el nombre indica entrenamiento con 2K tokens; el modelo base Qwen2.5-1.5B-Instruct soporta 32.768 tokens nativos) |
| Tipos de cuantizacion | no disponible en el repo (el modelo base admite GPTQ, AWQ, GGUF y bitsandbytes) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 del modelo base: un transformer decoder-only con atención de consultas agrupadas (GQA), activación SwiGLU, normalización RMSNorm y embeddings rotatorios (RoPE). El modelo base `Qwen2.5-1.5B-Instruct` fue preentrenado por Alibaba con aproximadamente 18 billones de tokens y posteriormente ajustado con instrucciones y preferencias (RLHF/DPO), pero esos detalles corresponden al modelo original y no al ajuste publicado aquí.

El ajuste fino se realizó con Unsloth y TRL, según indica la model card. No se documentan el número de tokens de entrenamiento, la composición del dataset "MuSiQue-EGR", la configuración de LoRA/QLoRA, la tasa de aprendizaje ni si se aplicaron etapas de alineación adicionales. El sufijo "Seed42" y "2K" del nombre apuntan a una ejecución concreta con semilla fija y ventana de 2K tokens, pero son inferencias a partir del nombre, no datos confirmados por el autor.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento básico y respuesta a instrucciones, condicionado por el dataset de ajuste (no documentado).
- Capacidad de código y matemáticas de nivel medio, limitada por el tamaño de 1,5B parámetros del modelo base.
- Soporte de tool calling y function calling heredado del formato de chat de Qwen2.5-Instruct (no verificado tras el ajuste).
- Capacidades multilingües del modelo base reducidas en la práctica: la model card solo declara inglés.
- No se documentan modos de razonamiento extendido, visión ni audio.

## Casos de uso

- Experimentación con pipelines de SFT: el modelo sirve como referencia para reproducir un ajuste fino con Unsloth y TRL sobre Qwen2.5-1.5B-Instruct, comparando hiperparámetros y semillas.
- Prototipado de asistentes conversacionales en inglés: con 1,5B parámetros puede ejecutarse en GPU de consumo y responder en entornos de desarrollo con latencia baja.
- Evaluación de datasets de razonamiento multi-hop: el nombre "MuSiQue" sugiere entrenamiento sobre preguntas encadenadas; el modelo puede probarse en tareas de ese tipo, aunque sin garantías de rendimiento.
- Generación de texto en aplicaciones de bajo coste: útil cuando el presupuesto de cómputo es limitado y no se requiere un modelo grande.
- Filtrado y clasificación de texto en inglés: tareas de etiquetado o resumen simple donde un modelo de 1,5B es suficiente.
- Base para nuevos ajustes: al ser Apache 2.0 y de pequeño tamaño, puede reajustarse con LoRA en una sola GPU para dominios específicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en fp16: aproximadamente 3,1 GB solo para pesos, más overhead de activaciones y KV cache (en torno a 4-5 GB en la práctica).
- VRAM estimada en cuantización de 8 bits: aproximadamente 1,6 GB de pesos.
- VRAM estimada en cuantización de 4 bits: aproximadamente 0,9 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas modernas con 8 GB o más.
- Opciones de despliegue: transformers, vLLM, TGI, llama.cpp u Ollama (previa conversión a GGUF), y endpoints compatibles según las etiquetas del repo.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| lugman/Qwen2.5-1.5B-MuSiQue-EGR-GPT-OSS-120B-2K-SFT-Seed42 | 1,54B | no disponible (base: 32K) | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen2.5-1.5B-Instruct (base) | 1,54B | 32.768 tokens | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3,09B | 32.768 tokens | Apache 2.0 (con condiciones para algunos tamaños) | Hugging Face |
| Llama 3.2 1B Instruct | 1,24B | 128K tokens | Llama 3.2 Community License | Hugging Face |

El modelo ajustado no aporta mejoras documentadas frente a su base; la comparación relevante es con el propio Qwen2.5-1.5B-Instruct, que cuenta con evaluación publicada y mayor soporte de la comunidad.

## Limitaciones y advertencias

- No se documentan sesgos conocidos; al derivar de Qwen2.5, puede heredar los sesgos del corpus de preentrenamiento de Alibaba.
- Riesgo de alucinación inherente a un modelo de 1,5B parámetros, especialmente en tareas de razonamiento multi-hop.
- La model card solo declara inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- El contexto de entrenamiento parece limitado a 2K tokens según el nombre, lo que puede degradar el rendimiento en ventanas más largas aunque el base soporte 32K.
- No hay benchmarks ni evaluación independiente: no se recomienda su uso en producción sin validación propia.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.
- El repositorio tiene 9,3 GB, un tamaño inusualmente grande para 1,5B parámetros en fp16 (esperable en torno a 3 GB), lo que sugiere pesos duplicados o artefactos de entrenamiento incluidos; conviene revisar los archivos antes de descargar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Qwen2.5-1.5B-MuSiQue-EGR-GPT-OSS-120B-2K-SFT-Seed42
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Documentación de TRL: https://huggingface.co/docs/trl
