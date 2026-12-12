# giezzi/educhat-r1-8b-GGUF

## Resumen

educhat-r1-8b-GGUF es una conversión al formato GGUF del modelo ecnu-icalk/educhat-r1-001-8b-qwen3.0, un modelo de lenguaje de aproximadamente 8.190 millones de parámetros construido sobre la arquitectura Qwen3. Lo publica el usuario giezzi en Hugging Face como artefacto listo para ejecutarse con llama.cpp y Ollama, con una única cuantización disponible (Q4_K_M). El modelo original procede del grupo ecnu-icalk (East China Normal University, iCalK), orientado a tareas educativas y de razonamiento.

La relevancia de esta ficha es práctica: el repositorio no aporta model card técnica propia, licencia declarada, idiomas ni resultados de evaluación, de modo que la información disponible se limita a la identidad del modelo base, el número real de parámetros (8.190.735.360 según los safetensors del modelo original) y el método de conversión. El tamaño del repositorio es de 5,0 GB, coherente con una cuantización Q4_K_M de un modelo de 8B.

Se trata, por tanto, de un artefacto de distribución más que de un modelo nuevo: no introduce cambios de pesos respecto al original, solo la reempaquetación en GGUF para inferencia local. Cualquier evaluación de capacidades debe remitirse al modelo base Qwen3 de 8B y al modelo educativo original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3, según tags y nombre del modelo base) |
| Parámetros totales | 8.190.735.360 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | Q4_K_M (única publicada) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (repo de 5,0 GB) |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura ni el proceso de entrenamiento. Por el nombre del modelo base (educhat-r1-001-8b-qwen3.0) y los tags (qwen3), se infiere que parte de un modelo Qwen3 de 8B parámetros, es decir, un transformer decoder-only con atención por grupos de consultas (GQA) y RoPE, típico de la familia Qwen3. El sufijo "r1" sugiere un ajuste orientado a razonamiento, posiblemente con datos de tipo cadena de pensamiento y etiquetas think, aunque esto no está confirmado en la información disponible.

No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF, DPO o SFT. La conversión a GGUF se realizó con llama.cpp, que preserva los pesos y aplica cuantización de bloques con escalas por grupo (Q4_K_M: 4 bits con mezcla de precisiones en determinadas capas). No hay innovaciones técnicas documentadas en el repositorio.

## Capacidades

- Generación de texto conversacional, según el tag "conversational" del repositorio.
- Razonamiento multi-paso, presumiblemente por herencia del linaje "r1" y de Qwen3, aunque no verificado en la información disponible.
- Generación de código y matemáticas: capacidad esperable en la familia Qwen3 de 8B, no confirmada para este ajuste educativo.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Modo thinking con etiquetas think: no confirmado.
- Visión o audio: no disponible.

## Casos de uso

- Despliegue local en entornos educativos sin conexión: al estar en GGUF y caber en 5 GB, puede ejecutarse con Ollama o llama.cpp en portátiles y estaciones de trabajo modestas, útil para aulas con requisitos de privacidad.
- Tutoría automatizada de refuerzo: el ajuste educativo del modelo base lo hace adecuado para generar explicaciones paso a paso y preguntas de práctica en asignaturas de ciencias y matemáticas.
- Prototipado rápido de asistentes conversacionales: la cuantización Q4_K_M permite levantar un endpoint compatible con la API de OpenAI (tag endpoints_compatible) en minutos para validar flujos de producto.
- Generación de material didáctico: redacción de ejercicios, resúmenes y rúbricas de evaluación a partir de apuntes, aprovechando la ventana de contexto del modelo base (no confirmada para este ajuste).
- Evaluación comparativa de cuantizaciones: como único artefacto Q4_K_M disponible, sirve para medir la degradación de calidad frente al modelo original en tareas de razonamiento.
- Investigación sobre modelos de razonamiento pequeños: permite estudiar el comportamiento de un 8B con posible modo thinking en hardware de consumo, sin depender de infraestructura en la nube.
- Integración en pipelines de CI/CD para revisión de código o generación de tests: solo si se confirma tool calling y calidad en código, no verificado en la información disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 4,5-5,5 GB con Q4_K_M (pesos de 5,0 GB más overhead de contexto y caché KV), dependiendo de la longitud de contexto configurada.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para uso en consumo; A100 o H100 para despliegue con alta concurrencia.
- Cabe en GPU de consumo: sí, en cualquier GPU con 6 GB o más de VRAM; también puede ejecutarse en CPU con llama.cpp, aunque con latencia mayor.
- Opciones de despliegue: llama.cpp, Ollama (`ollama run hf.co/giezzi/educhat-r1-8b-GGUF:Q4_K_M`), y servidores compatibles con la API de OpenAI según el tag endpoints_compatible; vLLM y TGI no soportan GGUF de forma nativa, requerirían el modelo original en safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| giezzi/educhat-r1-8b-GGUF | 8,19B | no disponible | no disponible | GGUF Q4_K_M | Este artefacto |
| ecnu-icalk/educhat-r1-001-8b-qwen3.0 | 8,19B | no disponible | no disponible | safetensors (presumible) | Modelo base original |
| Qwen3-8B (familia base) | ~8B | no disponible | no disponible | safetensors, GGUF | Linaje arquitectónico, capacidades no verificadas para este ajuste |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Licencia no declarada: no puede asumirse uso comercial sin verificar la licencia del modelo base ecnu-icalk/educhat-r1-001-8b-qwen3.0 y, en su caso, de Qwen3.
- Model card inexistente más allá de una nota de conversión: no hay información sobre sesgos, datos de entrenamiento ni evaluación de seguridad.
- Riesgo de alucinación: inherente a los modelos de 8B, especialmente en dominios educativos donde se espera precisión factual; requiere verificación humana.
- Idiomas no declarados: no puede garantizarse un rendimiento adecuado en castellano sin evaluación previa.
- Contexto no documentado: planificar el despliegue sin asumir una ventana concreta hasta confirmarla con el modelo base.
- Cuantización única Q4_K_M: pérdida de calidad esperable frente a FP16/BF16, especialmente en matemáticas y código; no hay opciones Q5/Q6/Q8 para comparar.
- Repositorio sin descargas ni likes: no hay evidencia de validación por la comunidad; tratar como artefacto no auditado.
- Modo thinking no confirmado: si el modelo base lo usa, la plantilla de chat debe respetarse para evitar degradación.

## Enlaces

- Repositorio GGUF: https://huggingface.co/giezzi/educhat-r1-8b-GGUF
- Modelo base: https://huggingface.co/ecnu-icalk/educhat-r1-001-8b-qwen3.0
- llama.cpp (herramienta de conversión): https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
