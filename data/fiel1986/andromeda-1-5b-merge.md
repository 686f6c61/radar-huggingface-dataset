# fiel1986/Andromeda-1.5B-Merge

## Resumen

Andromeda-1.5B-Merge es un modelo de lenguaje de 1.543.714.304 parámetros (aproximadamente 1,5 mil millones) creado por el usuario fiel1986 mediante la fusión de tres modelos de la familia Qwen2.5 de Alibaba: Qwen2.5-1.5B-Instruct, Qwen2.5-Coder-1.5B-Instruct y Qwen2.5-Math-1.5B-Instruct. El objetivo declarado es combinar en un único checkpoint las capacidades de chat general, generación de código y razonamiento matemático que en origen están repartidas entre tres modelos especializados del mismo tamaño.

La técnica empleada es DARE_TIES, un método de fusión de pesos que combina la poda aleatoria de deltas (DARE) con la fusión TIES (trim, elect sign, merge), aplicada con una densidad de 0,8 (20 % de dropout) y pesos de 0,5 / 0,3 / 0,2 respectivamente. El resultado es un modelo denso de arquitectura transformer tipo Qwen2 con licencia Apache 2.0, publicado en formato safetensors y con un repositorio de 3,1 GB.

El interés de esta ficha es limitado pero concreto: se trata de un experimento de fusión de bajo perfil (7 descargas y 0 likes en el momento de la consulta) que puede resultar útil como alternativa compacta para entornos con recursos muy limitados, siempre que se validen sus capacidades de forma empírica, ya que no se han publicado evaluaciones. No debe confundirse con modelos de mayor escala ni asumirse que hereda íntegramente el rendimiento de sus tres modelos base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2), fusión DARE_TIES de tres checkpoints Qwen2.5-1.5B |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible (los modelos base Qwen2.5 soportan hasta 32.768 tokens, pero no se confirma en la model card) |
| Tipos de cuantizacion | no disponible (el autor solo publica pesos en float16/safetensors; no se listan GGUF ni otras variantes) |
| Idiomas soportados | en, es (según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (dtype float16) |

## Arquitectura y entrenamiento

El modelo no se ha entrenado desde cero: es el resultado de una fusión de pesos (weight merging) de tres modelos Qwen2.5-1.5B-Instruct, todos ellos transformers densos de la familia Qwen2 con 1,5 mil millones de parámetros. La fusión utiliza el método DARE_TIES con densidad 0,8, lo que implica descartar aleatoriamente el 20 % de los deltas de cada modelo base antes de aplicar la combinación TIES (recorte de deltas extremos, elección de signo por mayoría y media ponderada). Los pesos asignados son 0,5 para el modelo Instruct, 0,3 para el Coder y 0,2 para el Math.

No se especifican en la model card los datos de entrenamiento originales de los modelos base (número de tokens, composición del dataset, uso de RLHF/DPO), aunque se puede asumir que heredan el pipeline de Qwen2.5, que incluye preentrenamiento masivo y ajuste por instrucciones. Tampoco se documenta ningún proceso de ajuste posterior a la fusión, ni evaluación de regresión para verificar que las capacidades de los tres modelos se preservan tras el merge. La innovación técnica se limita, por tanto, al propio método de fusión.

## Capacidades

- Generación de texto y conversación multi-turno, heredada del modelo Instruct.
- Generación y comprensión de código, heredada del modelo Coder.
- Razonamiento matemático y resolución de problemas aritméticos, heredado del modelo Math.
- Soporte de tool calling / function calling: no confirmado explícitamente en la model card; los modelos Qwen2.5-Instruct lo soportan, pero no se garantiza que la fusión lo preserve.
- Capacidades de agente y razonamiento multi-paso: no confirmadas ni evaluadas.
- Capacidades multilingües: la model card declara inglés y español; el resto de idiomas de Qwen2.5 no se menciona.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Asistente de chat ligero en local: el modelo cabe en GPUs de consumo y puede desplegarse para conversaciones multi-turno en entornos con pocos recursos, siempre que se valide la calidad tras la fusión.
- Autocompletado y generación de código en editores: la componente Coder (30 % del peso) puede aportar sugerencias de código, aunque su peso reducido frente al Instruct hace recomendable probarlo antes de integrarlo en producción.
- Resolución de problemas matemáticos básicos: útil para prototipos educativos o de cálculo sencillo, con la advertencia de que la componente Math solo representa el 20 % de la fusión.
- Generación de texto en español: la model card declara soporte de español, lo que permite usarlo para redacción y resumen en este idioma en aplicaciones de bajo coste.
- Experimentación e investigación sobre técnicas de merge: sirve como caso de estudio reproducible de DARE_TIES con pesos conocidos para comparar con otras estrategias de fusión.
- Despliegue en dispositivos con poca VRAM: al ser un modelo de 1,5B en float16 (unos 3,1 GB), puede ejecutarse en GPUs de 4-8 GB o incluso en CPU con cuantización externa, para tareas de clasificación o extracción de información.
- Base para fine-tuning específico: al tener licencia Apache 2.0 y tamaño reducido, puede ajustarse para dominios concretos con costes de cómputo bajos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float16: aproximadamente 3,1 GB solo para los pesos, más overhead de activaciones y KV cache (estimación práctica de 4-6 GB según longitud de contexto).
- VRAM estimada en cuantizaciones de 8 bits: alrededor de 1,6 GB de pesos; en 4 bits, alrededor de 0,8-1 GB (requiere convertir los pesos, ya que el autor no publica GGUF).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para float16 (RTX 3060, RTX 4060, RTX 4090, A100, H100); en GPUs de gama alta el modelo estará limitado por memoria y no por cómputo.
- Cabe en GPU de consumo: sí, en RTX 3060/4060 y superiores en float16; en GPUs de 4 GB requeriría cuantización.
- Opciones de despliegue: transformers, vLLM y TGI para safetensors; llama.cpp/Ollama requerirían conversión previa a GGUF, no disponible en el repositorio.
- Latencia y throughput estimados: no disponibles; al ser un modelo de 1,5B, se espera un throughput alto en GPUs modernas, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Andromeda-1.5B-Merge | 1,54B | no disponible | Apache 2.0 | Hugging Face (7 descargas) | Fusión DARE_TIES sin evaluaciones publicadas |
| Qwen2.5-1.5B-Instruct | 1,54B | 32.768 tokens | Apache 2.0 | Hugging Face, ampliamente usado | Modelo base oficial, con benchmarks publicados |
| Qwen2.5-Coder-1.5B-Instruct | 1,54B | 32.768 tokens | Apache 2.0 | Hugging Face | Especializado en código, con evaluaciones oficiales |
| Qwen2.5-Math-1.5B-Instruct | 1,54B | no disponible | Apache 2.0 | Hugging Face | Especializado en matemáticas, con evaluaciones oficiales |

La comparación directa es con los tres modelos base: Andromeda aspira a combinar sus capacidades, pero al no publicar benchmarks no puede verificarse que iguale o supere a ninguno de ellos en su dominio respectivo. Frente a los modelos oficiales, la ventaja es la integración en un solo checkpoint y la desventaja es la ausencia de garantías de calidad y de soporte de la comunidad.

## Limitaciones y advertencias

- No se han publicado evaluaciones: se desconoce si la fusión preserva las capacidades de código y matemáticas de los modelos base o si el Instruct domina en exceso por su peso del 50 %.
- Riesgo de degradación por fusión: DARE_TIES con densidad 0,8 y pesos desbalanceados puede producir interferencias entre capacidades; es imprescindible validar con casos propios antes de usar en producción.
- Riesgo de alucinación: inherente a los modelos de 1,5B, especialmente en tareas de razonamiento complejo o contexto largo.
- Contexto no confirmado: aunque los modelos base soportan 32.768 tokens, la model card no lo declara para este merge; asumir ventanas largas sin verificación puede provocar fallos.
- Idiomas: solo se declaran inglés y español; el rendimiento en otros idiomas no está garantizado.
- Tool calling y comportamiento de agente no confirmados: no se documenta su preservación tras la fusión.
- Licencia Apache 2.0: permite uso comercial, pero el usuario asume la responsabilidad de validar el modelo; no hay garantías del autor.
- Baja tracción comunitaria (7 descargas, 0 likes): sin issues resueltos ni reportes de terceros que ayuden a calibrar su calidad.
- Formato limitado: solo safetensors en float16; no hay GGUF ni cuantizaciones listas, lo que añade trabajo para despliegues en CPU o GPUs pequeñas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fiel1986/Andromeda-1.5B-Merge
- Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Qwen2.5-Coder-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Qwen2.5-Math-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-Math-1.5B-Instruct
- Repositorio de Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Paper de DARE: https://arxiv.org/abs/2311.03099
- Paper de TIES-Merging: https://arxiv.org/abs/2306.01708
