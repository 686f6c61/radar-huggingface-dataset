# Cortex-AI-Company/NOVA-Spark-5.1

## Resumen

NOVA-Spark-5.1 es un modelo de lenguaje de tipo chat desarrollado por Cortex-AI-Company (bajo la marca NOVA UNIVERSE, atribuida a Alexander Semenov). Se presenta como un fine-tune del modelo abierto `openai/gpt-oss-20b`, del que hereda una arquitectura transformer con mezcla de expertos (MoE) y un total de 20.914.757.184 parámetros. El modelo está orientado a conversación, con énfasis declarado en "inteligencia emocional", adherencia estricta al prompt de sistema y velocidad de generación.

El modelo se distribuye con licencia Apache 2.0 y está disponible en formatos safetensors (pesos completos) y GGUF (para inferencia con llama.cpp y derivados). Declara soporte para inglés, kazajo y ruso, y emplea el formato de plantilla ChatML. Su repositorio ocupa 57,7 GB, lo que refleja la presencia de múltiples artefactos de pesos.

La relevancia de esta ficha radica en que se trata de un fine-tune reciente (publicado en diciembre de 2026) sobre una base conocida, con un enfoque de producto (cliente propio NOVA UNIVERSE) y un pipeline de entrenamiento declarado basado en datos sintéticos propietarios. No obstante, la información técnica publicada por el autor es escasa y no incluye resultados de benchmarks, por lo que muchas especificaciones deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), heredada de `openai/gpt-oss-20b` |
| Parametros totales | 20.914.757.184 (~20,9 mil millones) |
| Parametros activos | no disponible (la model card no lo especifica; la base gpt-oss-20b emplea activación parcial, pero el dato exacto del fine-tune no se publica) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (repositorio con etiqueta `gguf-my-repo`); niveles concretos no especificados; safetensors en precisión original no detallada |
| Idiomas soportados | inglés (en), kazajo (kk), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de `openai/gpt-oss-20b`, un transformer con mezcla de expertos. La model card no detalla la configuración interna (número de expertos, dimensión oculta, cabezas de atención ni longitud de contexto nativa), por lo que esos datos deben considerarse no disponibles. El autor describe el proceso de ajuste como un pipeline multietapa sobre datos sintéticos propietarios, sin emplear datasets públicos estándar. Las etapas declaradas son: generación de árboles de tareas sintéticas (lógica técnica, programación y diálogos creativos multi-turno), "destilación de personalidad" (filtrado semántico para eliminar respuestas secas o robóticas) y un refuerzo de seguimiento de instrucciones (RL) orientado a respetar restricciones anidadas del prompt de sistema.

No se publican el número de tokens de entrenamiento, la composición exacta del dataset (`cortex-ai-nova/Insider-Nano` es el único referenciado), ni detalles sobre el algoritmo de RL empleado (PPO, DPO u otro). Tampoco se documentan innovaciones arquitectónicas propias: las mejoras de velocidad ("30-40% más rápido") se atribuyen a "optimizaciones de inferencia y limpieza de contexto", sin especificar mecanismos como decodificación especulativa o atención lineal. Cualquier afirmación sobre eficiencia debe tratarse como declaración del autor no verificada.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, ruso y kazajo.
- Seguimiento de instrucciones con énfasis declarado en la adherencia al prompt de sistema y resistencia a intentos de jailbreak.
- Estilo conversacional "emocional": el autor declara capacidad de mostrar empatía, humor e ironía y de adaptar el registro al usuario.
- Roleplay y diálogo creativo (etiqueta `roleplay`).
- Razonamiento técnico y de programación, según el pipeline de datos sintéticos declarado (sin benchmarks que lo respalden).
- Integración con el cliente propio NOVA UNIVERSE y compatibilidad con endpoints (`endpoints_compatible`).
- Soporte de inferencia vía text-generation-inference y llama.cpp (etiquetas del repositorio).
- Tool calling / function calling: no disponible (no se documenta).
- Capacidades de agente multi-paso: no disponible (no se documenta).
- Visión, audio o modo "thinking": no disponible (no se documenta).

## Casos de uso

- Asistentes conversacionales en ruso y kazajo: el modelo declara competencia lingüística nativa en ambos idiomas, lo que lo hace adecuado para atención al usuario en mercados de Asia Central donde escasean modelos abiertos con ese soporte.
- Chatbots con personalidad de marca: la etapa de "destilación de personalidad" y el énfasis en tono cálido permiten desplegarlo en asistentes de consumo donde se busca un estilo humano y no corporativo.
- Roleplay y entretenimiento conversacional: la etiqueta `roleplay` y el entrenamiento en diálogos creativos sintéticos lo orientan a personajes y narrativa interactiva.
- Integración en el ecosistema NOVA UNIVERSE: el modelo está pensado para funcionar de forma nativa con el cliente gratuito del autor, lo que simplifica el despliegue en ese entorno concreto.
- Prototipado rápido en local con GGUF: la disponibilidad de pesos cuantizados permite ejecutarlo con llama.cpp u Ollama en estaciones de trabajo sin infraestructura GPU dedicada, útil para pruebas de concepto.
- Asistencia técnica en inglés con restricciones de sistema estrictas: su énfasis declarado en respetar reglas anidadas del prompt lo hace candidato para flujos donde el comportamiento debe ceñirse a políticas definidas.
- Generación de contenido multilingüe (en/ru/kk) para marketing o soporte: puede redactar y adaptar textos en los tres idiomas declarados, aunque sin garantías de calidad verificada por benchmarks.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~20,9 mil millones de parámetros totales, en FP16 se requieren aproximadamente 42 GB solo para pesos; en cuantización de 8 bits, ~21 GB; en 4 bits, ~11-12 GB. Estas cifras son estimaciones por tamaño y no están confirmadas por el autor.
- Al ser un modelo MoE, la VRAM necesaria depende de si se cargan todos los expertos en memoria (lo habitual en inferencia estándar) o se aplican técnicas de offload.
- GPU recomendadas: para FP16, A100 80 GB o H100; para cuantizaciones de 8 bits, A100 40 GB o RTX 6000 Ada; para 4 bits, RTX 4090 (24 GB) o RTX 3090.
- ¿Cabe en GPU de consumo? Sí, en cuantizaciones GGUF de 4 bits cabe en tarjetas de 12-16 GB (RTX 4070 Ti, RTX 4080); en 8 bits requiere 24 GB o más.
- Opciones de despliegue: llama.cpp, Ollama, text-generation-inference (TGI), y cualquier runtime compatible con GGUF o safetensors.
- Latencia y throughput: el autor declara una generación "30-40% más rápida" que arquitecturas base estándar, pero no se aportan tokens por segundo ni latencias medidas; dato no verificable.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Notas |
|---|---|---|---|---|
| NOVA-Spark-5.1 | ~20,9 B (MoE) | no disponible | Apache 2.0 | Fine-tune de gpt-oss-20b, foco conversacional y multilingüe en/ru/kk |
| openai/gpt-oss-20b | ~20 B (MoE) | no disponible en esta ficha | Apache 2.0 | Modelo base; referencia directa para comparar el efecto del fine-tune |
| Qwen2.5-14B-Instruct | ~14 B (denso) | 32 768 tokens (versión estándar) | Apache 2.0 | Alternativa abierta multilingüe con benchmarks publicados |
| Mistral-Small-24B-Instruct | ~24 B (denso) | 32 768 tokens | Apache 2.0 | Alternativa abierta de tamaño similar con soporte multilingüe |

La comparación de rendimiento con estas alternativas no puede establecerse porque NOVA-Spark-5.1 no publica benchmarks. La ventaja diferencial declarada es el soporte de kazajo y el ajuste de personalidad, no métricas objetivas.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay evidencia verificable de calidad en MMLU, HumanEval, GSM8K ni tareas multilingües.
- Entrenamiento sobre datos sintéticos propietarios sin documentación: no se conoce la composición del dataset ni el volumen de tokens, lo que impide evaluar cobertura y posibles sesgos.
- Riesgo de alucinación: no cuantificado; como todo modelo generativo sin evaluación publicada, debe asumirse un riesgo estándar y validar salidas en producción.
- Sesgos conocidos: no documentados por el autor; la naturaleza sintética del entrenamiento puede introducir sesgos de estilo o de dominio no identificados.
- Cobertura lingüística limitada a en, kk y ru: no declara soporte de español ni de otros idiomas, por lo que su uso en castellano no está respaldado.
- Longitud de contexto no especificada: no es posible planificar aplicaciones con documentos largos sin verificar empíricamente el límite real.
- Declaraciones de rendimiento ("30-40% más rápido", resistencia a jailbreak) no verificadas ni acompañadas de metodología.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base `openai/gpt-oss-20b` y de los datasets referenciados.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y validación comunitaria inexistentes, lo que incrementa el riesgo de adopción en producción.
- Fecha de creación futura respecto a la consulta (diciembre de 2026): metadatos a verificar antes de confiar en la ficha del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Cortex-AI-Company/NOVA-Spark-5.1
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Dataset referenciado: https://huggingface.co/datasets/cortex-ai-nova/Insider-Nano
- Organización en Hugging Face: https://huggingface.co/cortex-ai-nova
- Cliente NOVA UNIVERSE: https://nova-universe-ai.vercel.app
