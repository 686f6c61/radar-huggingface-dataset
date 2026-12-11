# keras/pythia_70m_en

## Resumen

Pythia 70M es el modelo de menor tamaño de la familia Pythia, una serie de modelos de lenguaje desarrollados por EleutherAI con el objetivo de facilitar la investigación sobre el comportamiento, la interpretabilidad y la evolución del entrenamiento de los transformers a lo largo de su curva de cómputo. La versión empaquetada por el equipo de Keras (`keras/pythia_70m_en`) adapta los pesos originales al formato de KerasHub, lo que permite cargarlo directamente con Keras 3 sobre backends como TensorFlow, JAX o PyTorch.

Se trata de un transformer decoder-only de 70 millones de parámetros, entrenado sobre el corpus The Pile y publicado con múltiples checkpoints intermedios (de 1 a 143 checkpoints según la variante), lo que lo convierte en una pieza habitual en estudios de escalado y análisis de dinámicas de entrenamiento. Su tamaño reducido permite ejecutarlo en hardware muy modesto, incluso en CPU, y sirve como banco de pruebas para experimentos de interpretabilidad o para validar pipelines de despliegue antes de pasar a modelos mayores.

La relevancia de esta ficha concreta es doble: por un lado documenta una de las adaptaciones a KerasHub de un modelo de referencia en la investigación abierta; por otro, conviene subrayar que la información publicada en el repositorio es mínima (sin licencia declarada, sin idiomas especificados y con una model card prácticamente vacía), por lo que muchos de los datos técnicos que siguen proceden de la familia Pythia original y no de una verificación directa sobre este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-NeoX-style, segun la familia Pythia) |
| Parametros totales | 70 millones (aproximado, segun nomenclatura del modelo) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en el repositorio; la familia Pythia original usa 2048 tokens |
| Tipos de cuantizacion | no disponible (pesos en formato KerasHub; cuantizacion posible via conversion externa) |
| Idiomas soportados | no disponible (el sufijo `_en` sugiere entrenamiento principalmente en ingles) |
| Licencia | no disponible en el repositorio |
| Formato de pesos | KerasHub (no safetensors ni GGUF en este repo) |

## Arquitectura y entrenamiento

La familia Pythia, de la que deriva este modelo, emplea una arquitectura transformer decoder-only con atención causal, normalización tipo rotary embeddings y una disposición de capas inspirada en GPT-NeoX. El modelo de 70M es el eslabón más pequeño de la serie (que va de 70M a 12B) y fue entrenado sobre The Pile, un corpus de aproximadamente 825 GiB de texto diverso en inglés. La familia se caracteriza por publicar checkpoints intermedios a lo largo del entrenamiento (hasta 143 en las variantes grandes), lo que la hace idónea para estudiar la evolución de las representaciones internas.

No se dispone de información en el repositorio sobre el número exacto de tokens vistos, la composición detallada del dataset para esta variante concreta, ni si se aplicaron fases de RLHF o DPO. La model card original de Pythia documenta que el entrenamiento se realizó sin ajuste por instrucciones ni alineación por preferencias, por lo que el modelo es un modelo base de generación de texto, no un asistente conversacional.

## Capacidades

- Generación de texto autoregresiva: completado de texto y continuación de secuencias cortas.
- Razonamiento básico y coherencia local limitada por su tamaño (70M de parámetros).
- Capacidad multilingüe muy reducida; el sufijo `_en` apunta a un entrenamiento predominantemente en inglés.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni razonamiento multi-paso.
- No dispone de modo thinking, visión, audio ni capacidades multimodales.
- Integración con el ecosistema Keras 3 y KerasHub para carga y fine-tuning.

## Casos de uso

- Docencia y formación en NLP: permite explicar el funcionamiento de un transformer decoder-only con un modelo que cabe en memoria de un portátil, sin necesidad de GPU.
- Experimentos de interpretabilidad: al ser un modelo pequeño con checkpoints públicos de la familia Pythia, sirve para analizar cómo evolucionan las activaciones y la atención durante el entrenamiento.
- Pruebas de pipelines de despliegue: validar flujos de carga, tokenización y generación en KerasHub antes de migrar a modelos de mayor tamaño.
- Fine-tuning ligero: ajustar el modelo para tareas de clasificación o generación muy acotadas (por ejemplo, etiquetado de textos cortos) en entornos con recursos limitados.
- Generación de texto de relleno o prototipado: producir texto sintético para maquetas y demos donde la calidad lingüística no es crítica.
- Investigación sobre escalado: comparar el comportamiento de este modelo con sus hermanos mayores (160M, 410M, 1B, etc.) manteniendo el mismo corpus y receta de entrenamiento.
- Benchmark de infraestructura: medir latencia y throughput en CPU o en GPUs de gama baja para calibrar expectativas antes de invertir en modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio no incluye métricas de MMLU, HumanEval, GSM8K ni de evaluaciones estándar de la familia Pythia para esta variante concreta.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 140 MB de pesos, más overhead de activaciones y tokenizador; en la práctica cabe en cualquier GPU con 1 GB o más.
- VRAM estimada en FP32: en torno a 280 MB de pesos.
- GPU recomendadas: cualquier GPU consumer (GTX 1050, RTX 2060, RTX 3060, RTX 4090) es sobradamente suficiente; también funciona en CPU.
- Cabe en GPU consumer: sí, en todas las gamas actuales, e incluso en dispositivos embebidos con suficiente RAM.
- Opciones de despliegue: KerasHub (Keras 3 con backend TensorFlow, JAX o PyTorch). Para otros runtimes (llama.cpp, Ollama, vLLM, TGI) sería necesaria una conversión previa de los pesos a GGUF o safetensors, no incluida en este repositorio.
- Latencia y throughput: no disponibles de forma oficial; por el tamaño del modelo, se espera una latencia de milisegundos por token en GPU y de decenas de milisegundos en CPU, aunque no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| keras/pythia_70m_en | ~70M | no disponible (familia: 2048) | no disponible | KerasHub | Hugging Face (KerasHub) |
| EleutherAI/pythia-70m | ~70M | 2048 | Apache 2.0 (familia Pythia) | safetensors | Hugging Face |
| GPT-2 small (OpenAI) | 124M | 1024 | MIT | safetensors / TF | Hugging Face |
| TinyLlama 1.1B | 1.1B | 2048 | Apache 2.0 | safetensors / GGUF | Hugging Face |

La comparación con el Pythia-70m original de EleutherAI es la más directa: este repositorio de Keras es una adaptación del mismo, pero con licencia no declarada y sin model card detallada. Frente a GPT-2 small, Pythia-70m es más pequeño y está pensado para investigación reproductible con checkpoints intermedios; frente a TinyLlama, la diferencia de escala (70M vs 1.1B) hace que las capacidades de razonamiento y generación sean sustancialmente menores en Pythia 70M.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse sobre The Pile, el modelo puede reproducir sesgos de género, raza, religión y otros presentes en el corpus; no se ha documentado ningún proceso de mitigación en este repositorio.
- Riesgo de alucinación: alto en proporción a su tamaño; el modelo no está alineado ni ajustado por instrucciones, por lo que puede generar texto plausible pero incorrecto.
- Limitaciones de contexto e idioma: la ventana de contexto probable es de 2048 tokens (según la familia Pythia), y el entrenamiento es predominantemente en inglés; el rendimiento en castellano será muy limitado.
- Restricciones de licencia: la licencia no está declarada en este repositorio; antes de un uso comercial conviene verificar la licencia del Pythia-70m original (Apache 2.0) y confirmar que la adaptación a KerasHub la respeta.
- Caveat para producción: no es un modelo apto para aplicaciones de cara al usuario sin un fine-tuning específico y una capa de moderación; su uso principal es la investigación y la docencia.
- Model card incompleta: la información publicada es mínima, lo que dificulta la trazabilidad de la receta de entrenamiento y de los datos exactos utilizados en esta variante.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/keras/pythia_70m_en
- Modelo original Pythia-70m de EleutherAI: https://huggingface.co/EleutherAI/pythia-70m
- Paper de Pythia (EleutherAI): https://arxiv.org/abs/2304.01373
- Repositorio de KerasHub: https://github.com/keras-team/keras-hub
- Documentación de Keras 3: https://keras.io/keras_3/
- The Pile (dataset de entrenamiento): https://pile.eleuther.ai/
