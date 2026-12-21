# Boakpe/Historinhas-102M

## Resumen

Historinhas-102M es un modelo de lenguaje decoder-only de 102 millones de parámetros entrenado desde cero por Boakpe para generar cuentos infantiles simples y coherentes en portugués brasileño. Sigue la estela del trabajo TinyStories (arXiv:2305.07759), que demostró que modelos muy pequeños pueden producir texto gramaticalmente correcto y narrativamente consistente si se entrenan con un corpus restringido y sintético de historias infantiles.

La arquitectura se inspira en LLaMA (RMSNorm, SwiGLU, rotary embeddings, weight tying) pero simplifica algunos elementos: usa multi-head attention en lugar de grouped query attention y prescinde de KV-cache. El modelo se entrenó durante unas 5 épocas (25 horas en una NVIDIA T4) sobre un dataset de 1.255.240 historias infantiles (más de 300 millones de tokens) generadas con modelos como Gemini 2.0 Flash y Gemma 3 27B.

Es relevante como ejemplo reproducible de entrenamiento de un LM pequeño en hardware de consumo, con código de entrenamiento abierto y dataset público, útil para investigar dinámicas de escalado en dominios acotados y para fines educativos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo LLaMA (RMSNorm, SwiGLU, rotary embeddings, weight tying, multi-head attention) |
| Parámetros totales | 102 millones |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | portugués brasileño (pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (pt) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con normalización RMSNorm aplicada antes de la adición residual, función de activación SwiGLU, rotary positional embeddings (RoPE) y weight tying entre la capa de entrada y la de salida. A diferencia de LLaMA, emplea multi-head attention clásica en lugar de grouped query attention y no implementa KV-cache, lo que simplifica la implementación a costa de eficiencia en inferencia autoregresiva. El tokenizer es BPE con un vocabulario de 20.000 tokens, entrenado con la librería Hugging Face Tokenizers.

El entrenamiento se realizó sobre el dataset Boakpe/historinhas, compuesto por 1.255.240 historias infantiles (más de 300 millones de tokens) generadas sintéticamente con modelos como Gemini 2.0 Flash y Gemma 3 27B. Se entrenó durante aproximadamente 5 épocas en unas 25 horas sobre una NVIDIA T4. El autor indica que no se observan signos de overfitting pese a una ratio de parámetros por token inferior a las recomendaciones habituales, y que el modelo generaliza a personajes no vistos durante el entrenamiento. No se documenta el uso de RLHF, DPO ni técnicas de alineación adicionales.

## Capacidades

- Generación de texto narrativo en portugués brasileño, orientada a cuentos infantiles.
- Coherencia narrativa a corto y medio plazo dentro del dominio de historias infantiles.
- Generalización a personajes y combinaciones no vistas en el entrenamiento.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe fuera del portugués.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Generación de cuentos infantiles en portugués: el modelo produce historias breves y coherentes a partir de una premisa o personaje, adecuado para prototipos de aplicaciones educativas o de lectura infantil.
- Investigación sobre escalado en dominios acotados: sirve como reproducción abierta del fenómeno TinyStories para estudiar cómo modelos de ~100M parámetros adquieren gramática y estructura narrativa con datos sintéticos.
- Educación y docencia en NLP: el código de entrenamiento y el dataset públicos permiten reproducir el pipeline completo en una GPU de gama media (T4 o similar) en menos de dos días.
- Generación de datos sintéticos de apoyo: puede utilizarse para ampliar corpus de historias infantiles en portugués en pipelines de aumento de datos.
- Prototipado de asistentes de escritura creativa para niños: integrable en aplicaciones ligeras que no requieren modelos de gran tamaño.
- Experimentación con tokenizers y arquitecturas simplificadas: la ausencia de KV-cache y el uso de MHA lo convierten en un banco de pruebas didáctico para comparar decisiones de diseño frente a LLaMA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,4 GB para los pesos (102M parámetros × 4 bytes), más overhead de activaciones.
- VRAM estimada en fp16/bf16: aproximadamente 0,2 GB para los pesos.
- Cabe holgadamente en cualquier GPU de consumo (GTX 1060 6 GB, RTX 3060, RTX 4090, etc.) y probablemente en CPU.
- GPU recomendada para entrenamiento: NVIDIA T4 (el autor la usó durante 25 horas para ~5 épocas).
- Opciones de despliegue: al estar en formato PyTorch, se puede cargar con transformers o ejecutar el notebook inference.ipynb del repositorio. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Historinhas-102M | 102M | no disponible | pt | Apache 2.0 | Hugging Face (Boakpe) |
| TinyStories (modelos de referencia) | 1M–33M (según variante) | no disponible | en | no disponible en la información | Paper arXiv:2305.07759 |
| Modelos LLaMA pequeños (p. ej. variantes <1B) | ≥ 1B | varios miles de tokens | multilingüe | licencias específicas de Meta | Hugging Face |

La comparación directa con TinyStories es la más pertinente por dominio y filosofía de entrenamiento, aunque Historinhas-102M es de mayor tamaño y está orientado al portugués. Frente a modelos LLaMA pequeños, Historinhas-102M es mucho más ligero pero su dominio está restringido a cuentos infantiles y no se documenta contexto largo ni capacidades generales.

## Limitaciones y advertencias

- Dominio muy restringido: entrenado exclusivamente con historias infantiles sintéticas, por lo que su rendimiento fuera de ese dominio será pobre.
- Sesgos: al proceder de datos generados por modelos como Gemini 2.0 Flash y Gemma 3 27B, puede heredar sesgos de esos modelos y de los prompts usados para generar las historias.
- Riesgo de alucinación: como todo LM generativo, puede producir contenido factualmente incorrecto, aunque en este caso el dominio narrativo reduce el impacto.
- Limitación de idioma: solo portugués brasileño; no se documenta soporte de otros idiomas.
- Longitud de contexto no documentada: no se especifica la ventana máxima, lo que limita su uso en tareas que requieran contexto largo.
- Sin KV-cache: la inferencia autoregresiva es menos eficiente que en implementaciones estándar.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no está alineado ni filtrado para producción; se recomienda supervisión humana en aplicaciones dirigidas a menores.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Boakpe/Historinhas-102M
- Dataset: https://huggingface.co/datasets/Boakpe/historinhas
- Código de entrenamiento: https://github.com/Boakpe/Historinhas-102M
- Paper TinyStories: https://arxiv.org/abs/2305.07759
- Paper GLU Variants Improve Transformer: https://arxiv.org/abs/2002.05202
- Paper RoFormer (Rotary Position Embedding): https://arxiv.org/abs/2104.09864
- Documentación de Hugging Face Tokenizers: https://huggingface.co/docs/tokenizers/index
