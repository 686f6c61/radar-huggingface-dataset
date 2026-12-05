# murilodias123/apollo-ai

## Resumen

Apollo AI es un modelo de generación de texto publicado en Hugging Face por el usuario murilodias123 bajo el identificador `murilodias123/apollo-ai`. Se trata de un ajuste fino (fine-tuning) sobre la arquitectura Qwen2, según indica la etiqueta `qwen2` del repositorio, con un total de 3.085.938.688 parámetros (aproximadamente 3,09 mil millones). El modelo se distribuye en formato safetensors y es compatible con la librería transformers y con text-generation-inference.

El modelo ha sido entrenado mediante técnicas de aprendizaje supervisado (SFT) y optimización de preferencias ORPO, según las etiquetas `sft` y `orpo` del repositorio. Está orientado a generación de texto conversacional y su pipeline declarado es `text-generation`. El repositorio ocupa 12,8 GB, un tamaño coherente con pesos en precisión completa o media para un modelo de ~3B parámetros.

La relevancia de este modelo es limitada en el ecosistema actual: cuenta con 121 descargas y ningún "like", y la model card es la plantilla automática de Hugging Face sin información rellenada. No se dispone de datos sobre licencia, idiomas, composición del dataset de entrenamiento ni resultados de evaluación. Esta ficha se limita a documentar los datos verificables del repositorio y marca explícitamente como "no disponible" todo aquello que el autor no ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, familia Qwen2 (según etiqueta del repositorio) |
| Parametros totales | 3.085.938.688 (~3,09B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repositorio (no se publican pesos GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Pipeline | text-generation |
| Tecnicas de entrenamiento | SFT y ORPO (según etiquetas) |
| Tamano del repositorio | 12,8 GB |
| Descargas / likes | 121 / 0 |

## Arquitectura y entrenamiento

La etiqueta `qwen2` del repositorio sitúa la arquitectura base en la familia Qwen2 de Alibaba, un transformer decoder-only con atención causal estándar. Con 3.085.938.688 parámetros, el tamaño corresponde a una variante de aproximadamente 3B, aunque el autor no especifica la configuración exacta de capas, dimensiones ocultas ni cabezas de atención. Tampoco se documenta la longitud de contexto nativa.

En cuanto al entrenamiento, las etiquetas `sft` y `orpo` indican que el modelo pasó por una fase de ajuste supervisado seguida de optimización de preferencias con ORPO (Odds Ratio Preference Optimization), una técnica que combina el ajuste por instrucciones y la alineación de preferencias en una sola etapa sin necesidad de un modelo de referencia separado. No se publican datos sobre el número de tokens de entrenamiento, la composición del dataset, el modelo base exacto del que se parte ni los hiperparámetros utilizados. La model card es la plantilla automática generada por Hugging Face y no aporta ninguna información técnica adicional.

## Capacidades

- Generación de texto conversacional: el pipeline declarado es `text-generation` y las etiquetas incluyen `conversational`, lo que sugiere un ajuste orientado a diálogo multi-turno.
- Instrucciones y alineación de preferencias: el entrenamiento con SFT y ORPO apunta a un modelo ajustado para seguir instrucciones y producir respuestas alineadas con preferencias humanas.
- Generación de texto general: no se documentan capacidades específicas de código, matemáticas o razonamiento avanzado.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Prototipado de asistentes conversacionales: al ser un modelo de ~3B parámetros con ajuste conversacional, puede desplegarse en entornos de desarrollo para validar flujos de diálogo multi-turno antes de invertir en modelos mayores. Su tamaño reducido permite iterar rápidamente en una sola GPU.
- Generación de texto en aplicaciones de bajo tráfico: con 121 descargas y sin benchmarks publicados, su uso realista es en proyectos internos o experimentales donde el volumen de peticiones es moderado y no se exige un SLA estricto.
- Experimentación con técnicas de alineación: investigadores interesados en ORPO pueden usar el repositorio como referencia de un ajuste SFT + ORPO sobre Qwen2, aunque la ausencia de documentación limita su valor como caso de estudio reproducible.
- Fine-tuning posterior en dominios específicos: al ser un modelo pequeño en formato safetensors y compatible con transformers, sirve como punto de partida para ajustes adicionales en dominios verticales (atención al cliente, documentación técnica) con recursos de cómputo modestos.
- Evaluación comparativa de modelos pequeños: puede incluirse en baterías de pruebas internas para comparar respuestas de modelos de ~3B en tareas de instrucción, siempre que se asuma la falta de datos de rendimiento publicados.
- Despliegue en infraestructura con TGI: la etiqueta `text-generation-inference` y `endpoints_compatible` indica compatibilidad con Text Generation Inference de Hugging Face, lo que facilita su servicio como API HTTP en un entorno de pruebas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en safetensors suman aproximadamente 12,8 GB en el repositorio, lo que corresponde a precisión fp32 (3,09B × 4 bytes ≈ 12,3 GB). En fp16/bf16 la VRAM necesaria ronda los 6,2 GB solo para pesos; en cuantización de 8 bits, unos 3,1 GB; en 4 bits, unos 1,6 GB. A ello hay que sumar la memoria para el contexto KV cache, que depende de la longitud de contexto no documentada.
- GPU recomendadas: para fp16, una GPU con 8-12 GB de VRAM es suficiente (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, L4, A10). Para fp32 se recomienda una A100 40 GB o H100.
- Cabe en GPU de consumo: sí, en fp16 en GPUs con al menos 8 GB de VRAM; en cuantización 4 bits cabría en GPUs de 4-6 GB, aunque no se publican pesos cuantizados en el repositorio.
- Opciones de despliegue: transformers (nativo), Text Generation Inference (etiqueta `endpoints_compatible`). No se publican pesos GGUF, por lo que llama.cpp u Ollama requerirían conversión manual.
- Latencia y throughput estimados: no disponible (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Apollo AI (murilodias123) | ~3,09B | no disponible | no disponible | safetensors | Hugging Face, 121 descargas |
| Qwen2.5-3B-Instruct (Alibaba) | ~3,09B | 32.768 tokens (declarado por el autor original) | Apache 2.0 (Qwen2.5-3B) | safetensors, GGUF | Hugging Face, ampliamente usado |
| Llama-3.2-3B-Instruct (Meta) | ~3,21B | 128.000 tokens (declarado por el autor original) | Llama 3.2 Community License | safetensors, GGUF | Hugging Face, ampliamente usado |
| Phi-3.5-mini-instruct (Microsoft) | ~3,82B | 128.000 tokens (declarado por el autor original) | MIT | safetensors, GGUF | Hugging Face, ampliamente usado |

La comparación se basa en el tamaño de parámetros; los datos de contexto y licencia de los modelos alternativos provienen de sus respectivas model cards públicas, no de la información proporcionada para Apollo AI. No se dispone de benchmarks de Apollo AI para comparar rendimiento.

## Limitaciones y advertencias

- Ausencia total de documentación: la model card es la plantilla automática de Hugging Face sin rellenar; no hay información sobre dataset, hiperparámetros, evaluación ni uso previsto.
- Licencia no disponible: sin licencia declarada, no se puede asumir permiso para uso comercial. Cualquier despliegue en producción requiere contactar con el autor o abstenerse.
- Idiomas no declarados: se desconoce si el modelo está entrenado principalmente en inglés, español u otros idiomas, lo que impide garantizar calidad multilingüe.
- Contexto no documentado: se desconoce la ventana de contexto nativa, lo que complica dimensionar el KV cache y planificar aplicaciones con documentos largos.
- Riesgo de alucinación: sin datos de evaluación ni de alineación verificada, el riesgo de respuestas inventadas es desconocido y probablemente alto en dominios especializados.
- Sesgos: no se documenta ningún análisis de sesgos; al derivar de un ajuste sobre Qwen2, hereda los sesgos del modelo base y del dataset de ajuste, ambos desconocidos.
- Trazabilidad limitada: el autor no indica el checkpoint base exacto de Qwen2, lo que dificulta reproducir el entrenamiento o auditar el linaje del modelo.
- Adopción mínima: 121 descargas y 0 likes indican ausencia de validación por parte de la comunidad; no hay evidencia de uso en producción.
- Formato único: solo se publican pesos safetensors; no hay GGUF ni cuantizaciones listas, lo que añade fricción para despliegues en CPU o GPUs de gama baja.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/murilodias123/apollo-ai
- Paper de referencia citado en la model card (Lacoste et al., 2019, sobre impacto ambiental): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental ML: https://mlco2.github.io/impact
- Repositorio de TRL (técnicas SFT y ORPO): https://github.com/huggingface/trl
- Documentación de Text Generation Inference: https://huggingface.co/docs/text-generation-inference
