# lugman/Qwen2.5-1.5B-MuSiQue-EGR-Luna

## Resumen

Qwen2.5-1.5B-MuSiQue-EGR-Luna es un ajuste fino (fine-tuning) del modelo Qwen2.5-1.5B-Instruct de Alibaba, desarrollado por el usuario lugman. Se trata de un modelo de generacion de texto de 1.543.714.304 parametros (aproximadamente 1.500 millones) construido sobre la arquitectura transformer densa de la familia Qwen2, y entrenado con la libreria Unsloth y TRL de Hugging Face, lo que segun el autor permitio un entrenamiento "2x mas rapido".

El modelo parte de la version Instruct de Qwen2.5-1.5B, por lo que hereda las capacidades conversacionales, de razonamiento y de generacion de codigo propias de esa familia, pero incorpora un ajuste especifico cuyo proposito exacto no se detalla en la model card. El nombre "MuSiQue-EGR-Luna" sugiere un entrenamiento orientado a tareas de razonamiento multi-salto (MuSiQue es un conocido benchmark de question answering multi-hop), aunque esta interpretacion no se confirma en la documentacion disponible.

Su relevancia practica reside en que es un modelo pequeno (1.500 millones de parametros) con licencia Apache 2.0, lo que permite ejecutarlo en hardware de consumo y desplegarlo comercialmente sin restricciones. No obstante, se trata de un modelo recien publicado (diciembre de 2026) sin descargas ni likes, y sin benchmarks publicados, por lo que su calidad real frente al modelo base no esta validada de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (el modelo base Qwen2.5-1.5B-Instruct soporta 32.768 tokens, segun la familia Qwen2.5) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion GGUF/AWQ/GPTQ mediante herramientas externas) |
| Idiomas soportados | en (segun la model card y los tags) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen2.5-1.5B-Instruct, un transformer denso decoder-only de la familia Qwen2. El modelo base emplea atencion con RoPE, normalizacion RMSNorm y una capa de salida con embeddings atados (tied embeddings), y fue preentrenado por Alibaba sobre un corpus multilingue de gran escala (la familia Qwen2.5 se entreno con hasta 18 billones de tokens segun la documentacion oficial de Alibaba, aunque esta cifra corresponde al modelo base y no al ajuste fino). Sobre esa base, el autor aplico un proceso de fine-tuning supervisado (SFT) utilizando Unsloth y la libreria TRL.

La model card no especifica el numero de tokens de entrenamiento, la composicion del dataset de ajuste, ni si se aplicaron tecnicas de RLHF o DPO adicionales. Tampoco se documentan innovaciones tecnicas propias del ajuste. La unica informacion tecnica concreta es que el entrenamiento se realizo con Unsloth, una libreria optimizada que reduce el uso de memoria y acelera el fine-tuning mediante kernels personalizados y tecnicas de ahorro de VRAM. El nombre del modelo sugiere una especializacion en razonamiento multi-salto (MuSiQue) y posiblemente en generacion aumentada por recuperacion (EGR, aunque la sigla no se define), pero no hay confirmacion documental.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base Instruct.
- Razonamiento basico y respuesta a preguntas, incluyendo potencialmente preguntas de varios saltos si el ajuste se realizo sobre MuSiQue.
- Generacion de codigo y matematicas a nivel de modelo pequeno (capacidad limitada por el tamano).
- Soporte de tool calling / function calling: no confirmado en la model card del ajuste, aunque el modelo base Qwen2.5-1.5B-Instruct lo soporta.
- Capacidades de agente y razonamiento multi-paso: no documentadas especificamente para este ajuste.
- Capacidades multilingues: la model card declara unicamente ingles (en); el modelo base Qwen2.5 es multilingue, pero este ajuste se declara solo en ingles.
- No se documentan capacidades de vision, audio ni modo "thinking" explicito.

## Casos de uso

- Fine-tuning experimental y prototipado rapido: al ser un ajuste fino pequeno con licencia Apache 2.0, sirve como punto de partida para que desarrolladores experimenten con tecnicas de entrenamiento (Unsloth, LoRA, QLoRA) en hardware modesto.
- Respuesta a preguntas sobre documentos largos: si el ajuste conserva la ventana de contexto del modelo base (32.768 tokens), puede emplearse para extraer respuestas de contratos, manuales o articulos, aunque la capacidad real de este ajuste concreto no esta validada.
- Asistentes conversacionales ligeros: su tamano de 1.500 millones de parametros permite desplegarlo como chatbot de bajo coste en entornos con recursos limitados, siempre que el dominio sea en ingles.
- Generacion de codigo asistida en entornos de desarrollo: el modelo base Qwen2.5-1.5B-Instruct tiene capacidad de generacion de codigo; este ajuste puede integrarse en editores o pipelines de CI/CD para sugerencias simples, aunque la calidad no esta medida.
- Clasificacion y extraccion de informacion: tareas de NLP como etiquetado, resumen o extraccion de entidades en ingles, donde un modelo pequeno reduce costes de inferencia frente a modelos grandes.
- Educacion e investigacion: analisis de como el fine-tuning sobre datasets de razonamiento (MuSiQue) afecta a un modelo pequeno, util para estudiar degradacion o mejora de capacidades tras el ajuste.
- Despliegue en edge o dispositivos con poca VRAM: con cuantizacion a 4 bits (aproximadamente 1 GB de pesos), puede ejecutarse en GPUs de consumo muy basicas o incluso en CPU, para tareas de generacion de texto simple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16, aproximadamente 3,1 GB solo para pesos (1.543.714.304 parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica, unos 4-5 GB. En cuantizacion a 8 bits, unos 1,6 GB; en 4 bits, unos 0,8-1 GB.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para FP16 (RTX 3060, RTX 4060, RTX 2070). Para cuantizacion 4 bits, basta con 2-3 GB (GTX 1650, RTX 3050, incluso iGPU con suficiente memoria compartida).
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas de consumo, incluidas las de gama baja, especialmente con cuantizacion.
- Opciones de despliegue: transformers (nativo), vLLM, llama.cpp (tras conversion a GGUF), Ollama (tras conversion), TGI (el tag text-generation-inference esta presente), y frameworks de cuantizacion como bitsandbytes, AWQ o GPTQ.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Para un modelo de 1.500 millones de parametros en una RTX 4090, se puede esperar un throughput de decenas a cientos de tokens por segundo, pero no hay datos medidos para este ajuste concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| Qwen2.5-1.5B-MuSiQue-EGR-Luna (este) | 1.543.714.304 | no disponible | Apache 2.0 | en | Ajuste fino de lugman, sin benchmarks |
| Qwen2.5-1.5B-Instruct (base) | 1.543.714.304 | 32.768 tokens | Apache 2.0 | multilingue (29 idiomas) | Modelo oficial de Alibaba, con benchmarks publicados |
| Qwen2.5-1.5B (base preentrenado) | 1.543.714.304 | 32.768 tokens | Apache 2.0 | multilingue | Version sin ajuste instructivo |
| SmolLM2-1.7B-Instruct | 1.700 millones aprox. | 8.192 tokens | Apache 2.0 | en (principalmente) | Alternativa pequena de Hugging Face |
| Llama-3.2-1B-Instruct | 1.240 millones | 128.000 tokens | Llama 3.2 Community License | multilingue | Requiere aceptar licencia, no Apache 2.0 |

La comparativa se basa en caracteristicas publicas de los modelos; no hay datos de rendimiento de este ajuste concreto que permitan una comparacion cuantitativa. El modelo base Qwen2.5-1.5B-Instruct es la referencia mas directa, y cualquier evaluacion de este ajuste deberia hacerse contra el.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor. Al derivar de Qwen2.5, hereda los sesgos del corpus de preentrenamiento de Alibaba, no auditados en esta ficha.
- Riesgo de alucinacion: alto en modelos de 1.500 millones de parametros, especialmente en tareas de razonamiento complejo o conocimiento factual. El ajuste sobre MuSiQue (si se confirma) podria mitigar parcialmente alucinaciones en QA multi-hop, pero no hay evidencia.
- Limitaciones de contexto o idioma: la model card declara unicamente ingles; el uso en castellano no esta soportado oficialmente y probablemente degrade la calidad. La longitud de contexto efectiva del ajuste no esta documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial sin restricciones, pero se recomienda verificar que el modelo base Qwen2.5-1.5B-Instruct (tambien Apache 2.0) no imponga condiciones adicionales; en este caso, ambos son Apache 2.0.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes, fue publicado en diciembre de 2026 y no cuenta con evaluacion independiente. No se recomienda su uso en produccion sin una evaluacion propia frente al modelo base. El tamano del repositorio (9,3 GB) es desproporcionado para 1.500 millones de parametros en FP16 (que ocuparian unos 3 GB), lo que sugiere que puede contener multiples checkpoints, optimizadores u otros artefactos de entrenamiento, algo a revisar antes de desplegar.
- El nombre "MuSiQue-EGR-Luna" no se explica en la model card; el proposito exacto del ajuste es desconocido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Qwen2.5-1.5B-MuSiQue-EGR-Luna
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Libreria TRL de Hugging Face: https://github.com/huggingface/trl
- Documentacion de la familia Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- Benchmark MuSiQue (referencia del nombre): https://github.com/StonyBrookNLP/musique
