# lugman/Qwen2.5-1.5B-KK-SGR-Sol-Agent-GPT-OSS-3K-SFT-Run1

## Resumen

El modelo `lugman/Qwen2.5-1.5B-KK-SGR-Sol-Agent-GPT-OSS-3K-SFT-Run1` es un ajuste fino (SFT) del modelo base `unsloth/Qwen2.5-1.5B-Instruct`, publicado por el usuario lugman en Hugging Face. Se trata de un modelo de generación de texto de 1.543.714.304 parámetros (aproximadamente 1,5 mil millones) con arquitectura transformer tipo Qwen2, distribuido en formato safetensors y con licencia Apache 2.0. El nombre del modelo sugiere un entrenamiento orientado a tareas de agente y razonamiento (las siglas SGR y Sol-Agent apuntan a "solution agent" o razonamiento estructurado), aunque la model card no documenta el dataset ni el procedimiento de entrenamiento más allá de indicar que se usó Unsloth y TRL.

El modelo hereda las capacidades del Qwen2.5-1.5B-Instruct original: generación de texto conversacional, soporte multilingüe (aunque la model card declara únicamente inglés), contexto largo de hasta 32.768 tokens en la familia Qwen2.5 y cierta capacidad de seguir instrucciones. El ajuste fino adicional busca especializarlo en comportamiento de agente, presumiblemente con datos sintéticos generados por GPT-OSS y un conjunto de aproximadamente 3.000 muestras (según el sufijo "3K-SFT").

Es relevante por su tamaño reducido, que permite ejecución en hardware de consumo, y por su licencia permisiva, pero conviene señalar que se trata de un experimento de un autor individual, sin benchmarks publicados ni validación independiente. Las descargas y likes son cero en el momento de la consulta, lo que indica que no ha sido adoptado por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; el modelo base Qwen2.5-1.5B-Instruct soporta hasta 32.768 tokens |
| Tipos de cuantizacion | No disponible; al ser safetensors, admite cuantizacion a GGUF/AWQ/GPTQ mediante herramientas externas |
| Idiomas soportados | Inglés (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-1.5B-Instruct: un transformer decoder-only con atención causal estándar, normalización RMSNorm, activación SwiGLU y embeddings rotatorios (RoPE). El modelo base fue entrenado por Alibaba Qwen con un corpus multilingüe de varios billones de tokens y posteriormente alineado mediante instrucciones y preferencias. Sobre esa base, el autor aplicó un ajuste fino supervisado (SFT) usando Unsloth y la librería TRL de Hugging Face, que según la model card permite un entrenamiento "2x más rápido".

No se especifica en la información disponible el número exacto de tokens de entrenamiento, la composición del dataset, si hubo RLHF/DPO adicional ni las hiperparámetros del ajuste. El sufijo del nombre ("KK-SGR-Sol-Agent-GPT-OSS-3K-SFT-Run1") sugiere un dataset de aproximadamente 3.000 ejemplos orientados a razonamiento de agente y resolución de problemas, posiblemente generados con GPT-OSS, pero esto es una inferencia a partir del nombre y no un dato confirmado por el autor. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Seguimiento de instrucciones en inglés, con posible capacidad multilingüe residual del modelo base (no garantizada por el autor).
- Razonamiento de tipo agente y resolución de problemas, presumiblemente reforzado por el ajuste fino SFT orientado a tareas de agente.
- Soporte de tool calling / function calling: no documentado explícitamente en la model card, aunque el modelo base Qwen2.5-Instruct tiene cierta capacidad para ello.
- Capacidades de código y matemáticas: limitadas por el tamaño de 1,5B parámetros; no hay evaluación publicada.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (thinking mode).

## Casos de uso

- Prototipado rápido de agentes conversacionales: el modelo puede desplegarse en una GPU de consumo para iterar sobre prompts y flujos de agente sin coste de API, gracias a su tamaño de 1,5B parámetros.
- Asistente de atención al cliente de bajo coste: adecuado para dominios acotados en inglés donde la latencia importa y el contexto no supera unos miles de tokens.
- Generación de texto en entornos con recursos limitados: puede ejecutarse en CPU o GPU integrada mediante cuantización a 4 bits, útil para demos y entornos embebidos.
- Experimentación académica sobre ajuste fino: sirve como punto de partida para investigar SFT con Unsloth y TRL en modelos pequeños.
- Tareas de clasificación y extracción de información: con prompts adecuados puede usarse para etiquetado de texto o extracción de entidades en inglés, aunque sin garantías de precisión.
- Evaluación comparativa de técnicas de agente: al ser un modelo pequeño y abierto, permite medir el efecto de distintas estrategias de prompting y tool calling sin grandes costes de cómputo.
- Generación de código asistida en entornos locales: con expectativas moderadas, puede ayudar en autocompletado o explicación de fragmentos, aunque su tamaño limita la calidad frente a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 3,1 GB solo para pesos, más overhead de activaciones y KV cache (en torno a 4-5 GB en total para contextos moderados).
- VRAM estimada en cuantización 4 bits (GGUF Q4_K_M): aproximadamente 1 GB para pesos, con un total de 1,5-2,5 GB según longitud de contexto.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16 (RTX 3050, RTX 4060, T4); para 4 bits basta con 2 GB (GTX 1650, iGPU modernas). Para despliegue en producción con concurrencia, se recomienda A10G, L4 o A100.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas modernas, e incluso en CPU mediante llama.cpp.
- Opciones de despliegue: transformers, vLLM, TGI, llama.cpp, Ollama (previa conversión a GGUF), LM Studio.
- Latencia y throughput estimados: no disponibles; para un modelo de 1,5B en una RTX 4090 se espera un throughput del orden de miles de tokens por segundo en batch, pero no hay mediciones publicadas para este ajuste concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| lugman/Qwen2.5-1.5B-KK-SGR-Sol-Agent-GPT-OSS-3K-SFT-Run1 | 1,54B | No documentado (base: 32K) | Apache 2.0 | Hugging Face | Ajuste fino experimental, sin benchmarks |
| Qwen2.5-1.5B-Instruct | 1,54B | 32.768 tokens | Apache 2.0 | Hugging Face, Ollama | Modelo base oficial, con benchmarks publicados |
| Llama-3.2-1B-Instruct | 1,24B | 128.000 tokens | Llama 3.2 Community License | Hugging Face, Ollama | Contexto mayor, licencia con restricciones |
| SmolLM2-1.7B-Instruct | 1,71B | 8.192 tokens | Apache 2.0 | Hugging Face | Alternativa pequeña con buen rendimiento en inglés |
| Gemma-2-2B-it | 2,61B | 8.192 tokens | Gemma Terms of Use | Hugging Face | Mayor tamaño, licencia con restricciones de uso |

## Limitaciones y advertencias

- Modelo experimental de un autor individual, sin validación independiente ni benchmarks publicados; no se recomienda para producción sin evaluación propia.
- Riesgo elevado de alucinación inherente a modelos de 1,5B parámetros, especialmente en tareas de razonamiento complejo o matemáticas.
- La model card declara únicamente inglés; el rendimiento en castellano u otros idiomas no está garantizado y probablemente sea deficiente.
- No se documenta el dataset de ajuste fino, por lo que pueden existir sesgos desconocidos introducidos durante el SFT.
- El contexto máximo efectivo no está documentado; aunque el modelo base soporta 32K tokens, el ajuste fino podría degradar el rendimiento en contextos largos.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.
- El repositorio ocupa 9,3 GB, lo que sugiere que puede contener múltiples checkpoints o pesos en precisión completa; conviene verificar los archivos antes de descargar.
- El nombre del modelo sugiere un entrenamiento con datos generados por GPT-OSS; si se usaron datos sintéticos, podrían heredarse sesgos o artefactos del modelo generador.

## Enlaces

- Hugging Face: https://huggingface.co/lugman/Qwen2.5-1.5B-KK-SGR-Sol-Agent-GPT-OSS-3K-SFT-Run1
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct
- Repositorio Unsloth: https://github.com/unslothai/unsloth
- Librería TRL: https://github.com/huggingface/trl
- Documentación de Qwen2.5: https://qwen.readthedocs.io/
